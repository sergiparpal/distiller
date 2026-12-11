import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import sysconfig
import xml.etree.ElementTree as ET
from collections.abc import Callable, Iterator
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, cast

import pytest
from coverage import CoverageData

from replay import harness, tool
from replay.pilot import Pilot
from replay.steps import ToolInputs

# The tests replay a small pilot, shop, through harness.replay: its clone holds
# a base branch and the heads of eight pull requests, each of a shape that the
# SPEC names. Its environments are built with no network, from local commands
# and a fake uv; its suites run inside bubblewrap; and the real tool, this
# repository, evaluates each run. The replay runs twice, first for one pull
# request alone, so that the second starts again. Decided by the user on
# 2026-11-19, for the SPEC: one work directory for both pilots, a log for each,
# <work>/<project>.log, a JSON object a line, and a summary of every log there,
# <work>/summary.txt; no replay starts when the log names another manifest, nor
# when the record file holds records and the work directory no log of the
# pilot; a pull request with no base commit or no merge-base is not replayed
# either; a red pull request is one whose record says caught or missed; and a
# failure is inherited when its test failed in the full run and in the
# coverage run at M.

# A replay of shop builds 13 environments and runs 13 suites.
pytestmark = pytest.mark.timeout(600)

GIT = shutil.which("git") or "git"

# This repository: the real tool, with its own .venv.
REPOSITORY = Path(__file__).resolve().parents[2]

# The site-packages of the environment that runs these tests, which shop's
# environments add to their own: pytest and its plugins, no network.
TESTS_SITE_PACKAGES = sysconfig.get_paths()["purelib"]

# When the window's runs started: after every commit of the base branch.
RUN_STARTED = "2026-11-10T00:00:00Z"

UNKNOWN_COMMIT = "0123456789abcdef0123456789abcdef01234567"

PYPROJECT = '[tool.pytest.ini_options]\npythonpath = ["."]\n'
BASE_LOCK = "the base's lock\n"
HEAD_LOCK = "the head's lock\n"

RESPONSE = """\
TEXTS = {200: "OK", 201: "Created", 202: "Accepted", 203: "Partial", 204: "Empty"}


def status_text(code):
    return TEXTS[code]
"""
# Every text in lower case: the five tests of test/test_response.py fail.
RESPONSE_BROKEN = """\
TEXTS = {200: "ok", 201: "created", 202: "accepted", 203: "partial", 204: "empty"}


def status_text(code):
    return TEXTS[code]
"""
RESPONSE_TESTS = """\
import pytest

from shop.response import status_text

TEXTS = [
    (200, "OK"),
    (201, "Created"),
    (202, "Accepted"),
    (203, "Partial"),
    (204, "Empty"),
]


@pytest.mark.parametrize(("code", "text"), TEXTS)
def test_status_text(code, text):
    assert status_text(code) == text
"""
TAX_BROKEN = "RATE = 0\n\n\ndef vat(amount):\n    return amount * RATE // 100\n"
TAX = "RATE = 21\n\n\ndef vat(amount):\n    return amount * RATE // 100\n"
TAX_TESTS = "from shop.tax import vat\n\n\ndef test_vat():\n    assert vat(100) == 21\n"
ADDED_TESTS = """\
from shop.response import status_text


def test_added_one():
    assert status_text(200) == "Okay"


def test_added_two():
    assert status_text(204) == "Nothing"
"""
INTERNAL_ERROR_CONFTEST = """\
def pytest_collection_modifyitems(items):
    raise RuntimeError("an internal error of pytest")
"""

# shop's environment, built with no network: a lock file that holds "broken"
# fails it, then a venv whose .pth file adds these tests' own site-packages.
CHECK_LOCK = (
    "import pathlib, sys; "
    "sys.exit('broken' in pathlib.Path('uv.lock').read_text(encoding='utf-8'))"
)
WRITE_PTH = (
    "import pathlib, sys; "
    "version = 'python%d.%d' % sys.version_info[:2]; "
    "site = pathlib.Path('.venv', 'lib', version, 'site-packages'); "
    "pth = site / 'tests-packages.pth'; "
    "pth.write_text(sys.argv[1] + chr(10), encoding='utf-8')"
)
ENVIRONMENT = (
    (sys.executable, "-c", CHECK_LOCK),
    (sys.executable, "-m", "venv", "--without-pip", ".venv"),
    (sys.executable, "-c", WRITE_PTH, TESTS_SITE_PACKAGES),
)

PILOT = Pilot(
    project="shop",
    repository="example/shop",
    base_branch="main",
    job="Ubuntu 3.12",
    python="3.12",
    environment=ENVIRONMENT,
    pytest=("--color=yes",),  # colour codes, which the log must not keep
    coverage_source="shop",
    seconds_per_test=30,
    adds_timeout_plugin=False,
    floor_config=None,
)

# A uv that installs nothing: the plugins are in the environment already.
FAKE_UV = "#!{python} -I\nimport sys\nsys.exit(0)\n"

# Each pull request of shop's window, by number, with its run, and the shape
# that the SPEC names: K16's five failed tests in test/test_response.py,
# Replaying 1's two added tests that fail, K17's internal error of pytest, an
# environment that cannot be built at the head, a head not in the clone,
# Replaying 5's failure inherited from M, a run that started before the base
# branch's first commit, and a head with no history in common with the base.
RUNS = {
    5375: 1001,
    10980: 1002,
    11226: 1003,
    9001: 1004,
    9002: 1005,
    9003: 1006,
    9004: 1007,
    9005: 1008,
}
STARTED = {9004: "2026-01-01T00:00:00Z"}

MANIFEST_COLUMNS: tuple[str, ...] = (
    "project",
    "pull_request",
    "run_id",
    "run_started",
    "head",
    "job",
    "failed_steps",
)


@dataclass(frozen=True)
class Replayed:
    """What the two replays of shop left, and where."""

    work: Path
    clone: Path
    records: Path
    manifest: Path
    heads: dict[int, str]  # each pull request's tested head, by number
    main: str  # the base branch's last commit
    exit_codes: tuple[int, int]


@pytest.fixture(scope="module")
def replayed(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Replayed]:
    root = tmp_path_factory.mktemp("harness")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        clone = root / "clone"
        heads, main = build_clone(clone)
        manifest = write_manifest(root / "manifest.csv", rows_of(heads))
        work = root / "work"
        work.mkdir()
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        first = run_replay(manifest, clone, work, records, only=[5375])
        write_other_pilots_log(work)
        second = run_replay(manifest, clone, work, records, only=None)
        yield Replayed(
            work=work,
            clone=clone,
            records=records,
            manifest=manifest,
            heads=heads,
            main=main,
            exit_codes=(first, second),
        )


def isolate(patch: pytest.MonkeyPatch, root: Path) -> None:
    """Keep git to the repositories' own settings, hide the user's home, and
    put a uv that installs nothing first on PATH."""
    for name in list(os.environ):
        if name.startswith("GIT_"):
            patch.delenv(name)
    home = root / "home"
    home.mkdir()
    patch.setenv("HOME", str(home))
    patch.setenv("XDG_CONFIG_HOME", str(home / ".config"))
    patch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    patch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    patch.setenv("GIT_CEILING_DIRECTORIES", str(root))
    for role in ("AUTHOR", "COMMITTER"):
        patch.setenv(f"GIT_{role}_NAME", "Distiller Tests")
        patch.setenv(f"GIT_{role}_EMAIL", "tests@distiller.invalid")
    fake_bin = root / "fake-bin"
    fake_bin.mkdir()
    fake_uv = fake_bin / "uv"
    fake_uv.write_text(FAKE_UV.format(python=sys.executable), encoding="utf-8")
    fake_uv.chmod(0o700)
    patch.setenv("PATH", f"{fake_bin}{os.pathsep}{os.environ['PATH']}")


def run_git(
    directory: Path, *arguments: str, environment: dict[str, str] | None = None
) -> str:
    """Run the real git in directory, as the tests' setup does; return its stdout."""
    result = subprocess.run(  # noqa: S603
        [GIT, "-C", str(directory), *arguments],
        capture_output=True,
        check=False,
        env={**os.environ, **(environment or {})},
    )
    assert result.returncode == 0, os.fsdecode(result.stderr)
    return os.fsdecode(result.stdout)


def commit_at(repository: Path, date: str, files: dict[str, str]) -> str:
    """Commit the files at date; return the new commit's full id."""
    for name, text in files.items():
        path = repository / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    run_git(repository, "add", "--all")
    dates = {"GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    run_git(repository, "commit", "--quiet", "--message", "Change", environment=dates)
    return run_git(repository, "rev-parse", "HEAD").strip()


def head_from(clone: Path, start: str, pull_request: int, files: dict[str, str]) -> str:
    """A pull request's head made from start, kept by its run's ref alone."""
    run_git(clone, "switch", "--quiet", "--detach", start)
    head = commit_at(clone, "2026-03-03T10:00:00+00:00", files)
    run_git(clone, "update-ref", f"refs/window/{RUNS[pull_request]}", head)
    return head


def build_clone(clone: Path) -> tuple[dict[int, str], str]:
    """shop's clone: main, whose second commit fixes a test that its first
    fails, and the heads of the window's pull requests."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    first = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": PYPROJECT,
            "uv.lock": BASE_LOCK,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX_BROKEN,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    main = commit_at(clone, "2026-03-02T10:00:00+00:00", {"shop/tax.py": TAX})
    heads = {
        5375: head_from(clone, main, 5375, {"shop/response.py": RESPONSE_BROKEN}),
        10980: head_from(
            clone,
            main,
            10980,
            {"test/test_added.py": ADDED_TESTS, "uv.lock": HEAD_LOCK},
        ),
        11226: head_from(clone, main, 11226, {"conftest.py": INTERNAL_ERROR_CONFTEST}),
        9001: head_from(clone, main, 9001, {"uv.lock": "broken\n"}),
        9002: UNKNOWN_COMMIT,
        9003: head_from(clone, first, 9003, {"README.md": "A shop.\n"}),
    }
    heads[9004] = heads[5375]
    run_git(clone, "switch", "--quiet", "--orphan", "unrelated")
    heads[9005] = commit_at(
        clone, "2026-03-03T10:00:00+00:00", {"NOTES.md": "Elsewhere.\n"}
    )
    run_git(clone, "update-ref", f"refs/window/{RUNS[9005]}", heads[9005])
    run_git(clone, "switch", "--quiet", "main")
    run_git(clone, "branch", "--quiet", "--delete", "--force", "unrelated")
    return heads, main


def rows_of(heads: dict[int, str]) -> list[dict[str, str]]:
    return [
        {
            "project": "shop",
            "pull_request": str(number),
            "run_id": str(RUNS[number]),
            "run_started": STARTED.get(number, RUN_STARTED),
            "head": heads[number],
            "job": "failed in a test step",
            "failed_steps": "",
        }
        for number in RUNS
    ]


def write_manifest(path: Path, rows: list[dict[str, str]]) -> Path:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=MANIFEST_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    return path


def write_other_pilots_log(work: Path) -> None:
    """The log of another pilot's replay in the same work directory: one pull
    request replayed, red, with an inherited failure, and one not replayed."""
    entries: list[dict[str, object]] = [
        {"event": "start", "manifest_sha256": "0" * 64, "pilot": "other"},
        {
            "event": "done",
            "pull_request": 1,
            "replayed": True,
            "why": None,
            "verdict": "caught",
            "inherited": ["test/test_a.py::test_a"],
        },
        {
            "event": "done",
            "pull_request": 2,
            "replayed": False,
            "why": "head not in the clone",
            "verdict": None,
            "inherited": [],
        },
    ]
    lines = "".join(json.dumps(entry) + "\n" for entry in entries)
    (work / "other.log").write_text(lines, encoding="utf-8")


def run_replay(
    manifest: Path, clone: Path, work: Path, records: Path, only: list[int] | None
) -> int:
    return harness.replay(
        PILOT,
        manifest=str(manifest),
        clone=str(clone),
        work=str(work),
        records=str(records),
        tool=str(REPOSITORY),
        only=only,
    )


def log_of(work: Path, pilot: str = "shop") -> list[dict[str, Any]]:
    lines = (work / f"{pilot}.log").read_text(encoding="utf-8").splitlines()
    return [cast("dict[str, Any]", json.loads(line)) for line in lines]


def done_of(replayed: Replayed, pull_request: int) -> dict[str, Any]:
    """The pull request's done entry, which the log must hold once."""
    (done,) = [
        entry
        for entry in log_of(replayed.work)
        if entry["event"] == "done" and entry["pull_request"] == pull_request
    ]
    return done


def steps_of(replayed: Replayed, pull_request: int, step: str) -> list[dict[str, Any]]:
    return [
        entry
        for entry in log_of(replayed.work)
        if entry["event"] == "step"
        and entry["pull_request"] == pull_request
        and entry["step"] == step
    ]


def inputs_of(replayed: Replayed, pull_request: int) -> dict[str, Any]:
    """The inputs that the replay gave the tool for the pull request."""
    (tool_step,) = steps_of(replayed, pull_request, "tool")
    return cast("dict[str, Any]", tool_step["inputs"])


def records_of(path: Path) -> list[dict[str, Any]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [cast("dict[str, Any]", json.loads(line)) for line in lines]


def outcomes(junit: str) -> dict[str, str]:
    """Each test case of a JUnit file, as classname::name, with how it ended:
    passed, failure, error or skipped."""
    # The file comes from the replay's own pytest run, so xml's parser will do.
    root = ET.parse(junit).getroot()  # noqa: S314
    found: dict[str, str] = {}
    for case in root.iter("testcase"):
        outcome = "passed"
        for child in case:
            if child.tag in ("failure", "error", "skipped"):
                outcome = child.tag
        found[f"{case.get('classname')}::{case.get('name')}"] = outcome
    return found


def failures_in(junit: str) -> set[str]:
    return {name for name, outcome in outcomes(junit).items() if outcome == "failure"}


def sha256_of(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def test_both_replays_end_with_exit_code_0(replayed: Replayed) -> None:
    assert replayed.exit_codes == (0, 0)


def test_the_logs_first_line_names_the_manifests_sha256(replayed: Replayed) -> None:
    # Rule 2.
    first = log_of(replayed.work)[0]

    assert first["event"] == "start"
    assert (
        first["manifest_sha256"]
        == hashlib.sha256(replayed.manifest.read_bytes()).hexdigest()
    )


def test_k16s_full_run_fails_five_tests_of_test_response_and_the_rerun_again(
    replayed: Replayed,
) -> None:
    # K16's shape: the full run's JUnit holds 5 failed tests, all in
    # test/test_response.py, the rerun file holds those 5 run again, and one
    # record is appended to the pilot's record file.
    inputs = inputs_of(replayed, 5375)

    failed = failures_in(inputs["junit_file"])
    assert len(failed) == 5
    assert all(name.startswith("test.test_response::") for name in failed)
    assert outcomes(inputs["rerun_file"]) == dict.fromkeys(failed, "failure")
    pull_requests = [record["pr"] for record in records_of(replayed.records)]
    assert pull_requests.count(5375) == 1


def test_the_tests_that_a_pull_request_adds_fail_in_the_full_run_and_again(
    replayed: Replayed,
) -> None:
    # Replaying 1's shape: the full run fails the two tests that the pull
    # request adds, the rerun fails them again, and one record is appended.
    inputs = inputs_of(replayed, 10980)

    added = {"test.test_added::test_added_one", "test.test_added::test_added_two"}
    assert failures_in(inputs["junit_file"]) == added
    assert outcomes(inputs["rerun_file"]) == dict.fromkeys(added, "failure")
    pull_requests = [record["pr"] for record in records_of(replayed.records)]
    assert pull_requests.count(10980) == 1


def test_k17s_internal_error_of_pytest_is_rejected_as_unusable_junit(
    replayed: Replayed,
) -> None:
    (record,) = [
        record for record in records_of(replayed.records) if record["pr"] == 11226
    ]

    assert record["verdict"] == "rejected"
    assert record["reason"] == "unusable-input"
    assert record["input"] == "junit"
    assert done_of(replayed, 11226)["verdict"] == "rejected"


def test_the_log_names_the_sha256_of_each_environments_lock_file(
    replayed: Replayed,
) -> None:
    # Replaying 2: a tested head whose lock file differs from its M's.
    (at_m,) = steps_of(replayed, 10980, "environment at M")
    (at_head,) = steps_of(replayed, 10980, "environment at the head")

    assert at_m["lock_files"] == {"uv.lock": sha256_of(BASE_LOCK)}
    assert at_head["lock_files"] == {"uv.lock": sha256_of(HEAD_LOCK)}


def test_a_failure_at_the_tested_head_and_at_m_is_marked_inherited(
    replayed: Replayed,
) -> None:
    # Replaying 5: test_vat fails at the head of 9003 and at its M, main's
    # first commit.
    assert done_of(replayed, 9003)["inherited"] == ["test/test_tax.py::test_vat"]
    assert done_of(replayed, 5375)["inherited"] == []


@pytest.mark.parametrize(
    ("pull_request", "why"),
    [
        (9001, "environment at the head not built"),
        (9002, "head not in the clone"),
        (9004, "no base commit before the run"),
        (9005, "no common history with the base"),
    ],
)
def test_a_pull_request_not_replayed_has_its_reason_and_no_record(
    replayed: Replayed, pull_request: int, why: str
) -> None:
    done = done_of(replayed, pull_request)

    assert done["replayed"] is False
    assert done["why"] == why
    pull_requests = [record["pr"] for record in records_of(replayed.records)]
    assert pull_request not in pull_requests


def test_a_head_not_in_the_clone_is_listed_before_any_run_starts(
    replayed: Replayed,
) -> None:
    # Manifest 4: in the second replay, 9002's done entry comes before its
    # first step.
    entries = log_of(replayed.work)
    last_start = max(
        index for index, entry in enumerate(entries) if entry["event"] == "start"
    )
    after = entries[last_start:]
    first_step = next(
        index for index, entry in enumerate(after) if entry["event"] == "step"
    )
    missing = next(
        index
        for index, entry in enumerate(after)
        if entry["event"] == "done" and entry["pull_request"] == 9002
    )
    assert missing < first_step


def test_an_environment_that_cannot_be_built_is_logged_with_its_exit_code(
    replayed: Replayed,
) -> None:
    (at_head,) = steps_of(replayed, 9001, "environment at the head")

    assert at_head["exit_code"] == 1


def test_one_record_is_appended_for_each_pull_request_replayed(
    replayed: Replayed,
) -> None:
    pull_requests = [record["pr"] for record in records_of(replayed.records)]

    assert pull_requests == [5375, 10980, 11226, 9003]


def test_a_replay_started_again_starts_at_the_first_pull_request_not_done(
    replayed: Replayed,
) -> None:
    # Replaying 6: the first replay did 5375 alone; the second did not do it
    # again.
    entries = log_of(replayed.work)

    assert [entry["event"] for entry in entries].count("start") == 2
    assert len(steps_of(replayed, 5375, "tool")) == 1
    done_entries = [entry for entry in entries if entry["event"] == "done"]
    assert sorted(entry["pull_request"] for entry in done_entries) == sorted(RUNS)


def test_the_kept_inputs_evaluated_again_give_a_byte_identical_record_file(
    replayed: Replayed, tmp_path: Path
) -> None:
    # Invariants 1.
    again = tmp_path / "again.jsonl"
    tool_steps = [
        entry
        for entry in log_of(replayed.work)
        if entry["event"] == "step" and entry["step"] == "tool"
    ]

    for tool_step in tool_steps:
        kept = ToolInputs(**cast("dict[str, Any]", tool_step["inputs"]))
        tool.evaluate(str(REPOSITORY), replace(kept, records=str(again)))

    assert again.read_bytes() == replayed.records.read_bytes()


def test_the_clones_checkout_is_as_it_was(replayed: Replayed) -> None:
    # Invariants 3: whatever each pull request's outcome, its worktrees are
    # removed.
    assert run_git(replayed.clone, "rev-parse", "HEAD").strip() == replayed.main
    assert run_git(replayed.clone, "status", "--porcelain") == ""
    listing = run_git(replayed.clone, "worktree", "list", "--porcelain")
    assert [line for line in listing.splitlines() if line.startswith("worktree ")] == [
        f"worktree {replayed.clone}"
    ]


def test_the_log_keeps_each_steps_output_without_colour_codes(
    replayed: Replayed,
) -> None:
    # Rule 9: pytest ran with --color=yes.
    outputs = [
        entry["output"] for entry in log_of(replayed.work) if entry["event"] == "step"
    ]

    assert any("passed" in output for output in outputs)
    assert not any("\x1b" in output for output in outputs)


def test_the_summary_counts_each_pilot_and_both(replayed: Replayed) -> None:
    # Summary 2: replayed, not replayed and why, red, and inherited failures,
    # for each pilot and for both.
    summary = (replayed.work / "summary.txt").read_text(encoding="utf-8")

    assert summary.splitlines() == [
        "other: replayed 1, not replayed 1, red 1, inherited failures 1",
        "other: not replayed, head not in the clone: 1",
        "shop: replayed 4, not replayed 4, red 3, inherited failures 1",
        "shop: not replayed, environment at the head not built: 1",
        "shop: not replayed, head not in the clone: 1",
        "shop: not replayed, no base commit before the run: 1",
        "shop: not replayed, no common history with the base: 1",
        "both: replayed 5, not replayed 5, red 4, inherited failures 2",
        "both: not replayed, environment at the head not built: 1",
        "both: not replayed, head not in the clone: 2",
        "both: not replayed, no base commit before the run: 1",
        "both: not replayed, no common history with the base: 1",
    ]


def test_another_manifest_over_the_same_work_replays_nothing_and_says_so(
    replayed: Replayed, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # Rule 2 and Invariants 4: one more row makes another manifest.
    rows = rows_of(replayed.heads)
    other = write_manifest(
        tmp_path / "manifest.csv", [*rows, {**rows[0], "pull_request": "9006"}]
    )
    log_before = (replayed.work / "shop.log").read_bytes()
    records_before = replayed.records.read_bytes()
    capsys.readouterr()

    code = run_replay(other, replayed.clone, replayed.work, replayed.records, None)

    assert code == 1
    assert (replayed.work / "shop.log").read_bytes() == log_before
    assert replayed.records.read_bytes() == records_before
    assert capsys.readouterr().err != ""


def test_a_record_file_with_records_and_no_log_replays_nothing(
    replayed: Replayed, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # Which manifest the records came from, no log in this work directory says.
    work = tmp_path / "work"
    work.mkdir()
    records_before = replayed.records.read_bytes()
    capsys.readouterr()

    code = run_replay(replayed.manifest, replayed.clone, work, replayed.records, None)

    assert code == 1
    assert replayed.records.read_bytes() == records_before
    assert not (work / "shop.log").exists()
    assert capsys.readouterr().err != ""


def test_a_problem_of_the_manifest_stops_the_replay_before_it_starts(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # A row with no pull request number: the replay does not start.
    heads = dict.fromkeys(RUNS, UNKNOWN_COMMIT)
    rows = rows_of(heads)
    manifest = write_manifest(
        tmp_path / "manifest.csv", [{**rows[0], "pull_request": ""}, *rows[1:]]
    )
    work = tmp_path / "work"
    work.mkdir()

    code = run_replay(
        manifest, tmp_path / "no-clone", work, tmp_path / "records.jsonl", None
    )

    assert code == 1
    assert list(work.iterdir()) == []
    assert capsys.readouterr().err != ""


def test_a_pull_request_that_the_pilots_lines_lack_stops_the_replay(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    manifest = write_manifest(
        tmp_path / "manifest.csv", rows_of(dict.fromkeys(RUNS, UNKNOWN_COMMIT))
    )
    work = tmp_path / "work"
    work.mkdir()

    code = harness.replay(
        PILOT,
        manifest=str(manifest),
        clone=str(tmp_path / "no-clone"),
        work=str(work),
        records=str(tmp_path / "records.jsonl"),
        tool=str(REPOSITORY),
        only=[1234],
    )

    assert code == 1
    assert not (work / "shop.log").exists()
    assert capsys.readouterr().err != ""


# K18's shape (Slice 3, D-031): a pull request of a pilot whose pyproject.toml
# asks for a required-version that the uv on the PATH does not meet, as
# pydantic's #14290 asks uv 0.11.23 for >=0.13.0. The pilot adds pytest-timeout,
# as pydantic's does, so that both of its environments get a plugin; and its
# uv, as uv itself does, refuses to run in such a project, which it looks for in
# its working folder and in each folder above it.
K18_RUN = 1009
K18_PYPROJECT = PYPROJECT + '\n[tool.uv]\nrequired-version = ">=99"\n'
K18_PILOT = replace(PILOT, adds_timeout_plugin=True)
REFUSING_UV = """\
#!{python} -I
import sys
from pathlib import Path

here = Path.cwd()
for folder in (here, *here.parents):
    project = folder / "pyproject.toml"
    if project.is_file():
        if "required-version" in project.read_text(encoding="utf-8"):
            print("error: Required uv version", file=sys.stderr)
            sys.exit(2)
sys.exit(0)
"""


@dataclass(frozen=True)
class ReplayedK18:
    """What the replay of K18's shape left."""

    work: Path
    records: Path
    exit_code: int


@pytest.fixture(scope="module")
def replayed_k18(tmp_path_factory: pytest.TempPathFactory) -> Iterator[ReplayedK18]:
    root = tmp_path_factory.mktemp("harness-k18")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        refusing_uv = root / "fake-bin" / "uv"
        refusing_uv.write_text(
            REFUSING_UV.format(python=sys.executable), encoding="utf-8"
        )
        clone = root / "clone"
        head = build_k18_clone(clone)
        row = {
            "project": "shop",
            "pull_request": "14290",
            "run_id": str(K18_RUN),
            "run_started": RUN_STARTED,
            "head": head,
            "job": "failed in a test step",
            "failed_steps": "",
        }
        manifest = write_manifest(root / "manifest.csv", [row])
        work = root / "work"
        work.mkdir()
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        code = harness.replay(
            K18_PILOT,
            manifest=str(manifest),
            clone=str(clone),
            work=str(work),
            records=str(records),
            tool=str(REPOSITORY),
            only=None,
        )
        yield ReplayedK18(work=work, records=records, exit_code=code)


def build_k18_clone(clone: Path) -> str:
    """A clone whose pyproject.toml asks for a required-version, with the head of
    one pull request, K16's change, kept by its run's ref; return that head."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    main = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": K18_PYPROJECT,
            "uv.lock": BASE_LOCK,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    run_git(clone, "switch", "--quiet", "--detach", main)
    head = commit_at(
        clone, "2026-03-03T10:00:00+00:00", {"shop/response.py": RESPONSE_BROKEN}
    )
    run_git(clone, "update-ref", f"refs/window/{K18_RUN}", head)
    run_git(clone, "switch", "--quiet", "main")
    return head


def test_k18s_environments_are_built_with_their_plugins_and_one_record_appended(
    replayed_k18: ReplayedK18,
) -> None:
    # K18's shape: both of its environments are built, the plugins' install
    # among their steps, and one record is appended to the pilot's record file.
    built = [
        entry
        for entry in log_of(replayed_k18.work)
        if entry["event"] == "step"
        and entry["step"] in ("environment at M", "environment at the head")
    ]

    assert replayed_k18.exit_code == 0
    assert [entry["step"] for entry in built] == [
        "environment at M",
        "environment at the head",
    ]
    assert all(entry["exit_code"] == 0 for entry in built)
    assert all("pip install" in entry["output"] for entry in built)
    assert [record["pr"] for record in records_of(replayed_k18.records)] == [14290]


# K19's shape (Slice 4, D-037): a line of a pilot's sample whose run passed in
# the CI, with the outcome that notes/slice-4/draw.py writes for a run that
# succeeded, at a head that changes no test's outcome and that the clone keeps
# by refs/runs/<run id> alone, as Slice 4's clones keep the sample's heads.
K19_RUN = 1010
K19_PULL_REQUEST = 1882


@dataclass(frozen=True)
class ReplayedK19:
    """What the replay of K19's shape left."""

    work: Path
    records: Path
    exit_code: int


@pytest.fixture(scope="module")
def replayed_k19(tmp_path_factory: pytest.TempPathFactory) -> Iterator[ReplayedK19]:
    root = tmp_path_factory.mktemp("harness-k19")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        clone = root / "clone"
        head = build_k19_clone(clone)
        row = {
            "project": "shop",
            "pull_request": str(K19_PULL_REQUEST),
            "run_id": str(K19_RUN),
            "run_started": RUN_STARTED,
            "head": head,
            "job": "run succeeded",
            "failed_steps": "",
        }
        manifest = write_manifest(root / "manifest.csv", [row])
        work = root / "work"
        work.mkdir()
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        code = harness.replay(
            PILOT,
            manifest=str(manifest),
            clone=str(clone),
            work=str(work),
            records=str(records),
            tool=str(REPOSITORY),
            only=None,
        )
        yield ReplayedK19(work=work, records=records, exit_code=code)


def build_k19_clone(clone: Path) -> str:
    """shop's clone, whose main passes every test, with the head of one pull
    request that changes only the README, kept by its run's refs/runs/ ref
    alone; return that head."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    main = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": PYPROJECT,
            "uv.lock": BASE_LOCK,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    run_git(clone, "switch", "--quiet", "--detach", main)
    head = commit_at(clone, "2026-03-03T10:00:00+00:00", {"README.md": "A shop.\n"})
    run_git(clone, "update-ref", f"refs/runs/{K19_RUN}", head)
    run_git(clone, "switch", "--quiet", "main")
    return head


def test_k19s_environments_are_built_its_full_run_writes_its_junit_and_one_record(
    replayed_k19: ReplayedK19,
) -> None:
    # K19's shape: both of its environments are built, its full run writes its
    # JUnit, and one record is appended to the pilot's record file.
    steps = [entry for entry in log_of(replayed_k19.work) if entry["event"] == "step"]
    built = [
        entry
        for entry in steps
        if entry["step"] in ("environment at M", "environment at the head")
    ]
    (tool_step,) = [entry for entry in steps if entry["step"] == "tool"]
    junit = cast("dict[str, Any]", tool_step["inputs"])["junit_file"]

    assert replayed_k19.exit_code == 0
    assert [entry["step"] for entry in built] == [
        "environment at M",
        "environment at the head",
    ]
    assert all(entry["exit_code"] == 0 for entry in built)
    assert outcomes(junit)
    assert [record["pr"] for record in records_of(replayed_k19.records)] == [
        K19_PULL_REQUEST
    ]


# K20's shape (Slice 5, D-043): K19's line, a pull request of a pilot's sample
# whose run passed in the CI, replayed with the coverage source ".", so that the
# coverage at M measures the files of M's worktree outside the package, the
# tests' own among them. Its number is the fixture's own, as 9001 to 9005 are.
K20_RUN = 1011
K20_PULL_REQUEST = 9006
K20_PILOT = replace(PILOT, coverage_source=".")


@dataclass(frozen=True)
class ReplayedK20:
    """What the replay of K20's shape left."""

    work: Path
    records: Path
    exit_code: int


@pytest.fixture(scope="module")
def replayed_k20(tmp_path_factory: pytest.TempPathFactory) -> Iterator[ReplayedK20]:
    root = tmp_path_factory.mktemp("harness-k20")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        clone = root / "clone"
        head = build_k20_clone(clone)
        row = {
            "project": "shop",
            "pull_request": str(K20_PULL_REQUEST),
            "run_id": str(K20_RUN),
            "run_started": RUN_STARTED,
            "head": head,
            "job": "run succeeded",
            "failed_steps": "",
        }
        manifest = write_manifest(root / "manifest.csv", [row])
        work = root / "work"
        work.mkdir()
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        code = harness.replay(
            K20_PILOT,
            manifest=str(manifest),
            clone=str(clone),
            work=str(work),
            records=str(records),
            tool=str(REPOSITORY),
            only=None,
        )
        yield ReplayedK20(work=work, records=records, exit_code=code)


def build_k20_clone(clone: Path) -> str:
    """shop's clone, whose main passes every test, with the head of one pull
    request that changes only the README, kept by its run's refs/runs/ ref
    alone; return that head."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    main = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": PYPROJECT,
            "uv.lock": BASE_LOCK,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    run_git(clone, "switch", "--quiet", "--detach", main)
    head = commit_at(clone, "2026-03-03T10:00:00+00:00", {"README.md": "A shop.\n"})
    run_git(clone, "update-ref", f"refs/runs/{K20_RUN}", head)
    run_git(clone, "switch", "--quiet", "main")
    return head


def test_k20s_coverage_at_m_measures_files_outside_the_package_and_one_record(
    replayed_k20: ReplayedK20,
) -> None:
    # K20's shape: the coverage at M measures files of M's worktree outside the
    # package, the tests' own in test/, and one record is appended to the
    # pilot's record file.
    (tool_step,) = [
        entry
        for entry in log_of(replayed_k20.work)
        if entry["event"] == "step" and entry["step"] == "tool"
    ]
    coverage_file = cast("dict[str, Any]", tool_step["inputs"])["coverage_file"]
    data = CoverageData(basename=coverage_file)
    data.read()
    measured = {Path(name) for name in data.measured_files()}
    files_in_test = {path.name for path in measured if path.parent.name == "test"}

    assert replayed_k20.exit_code == 0
    assert all(path.is_relative_to(replayed_k20.work) for path in measured), measured
    assert files_in_test == {"test_response.py", "test_tax.py"}
    assert [record["pr"] for record in records_of(replayed_k20.records)] == [
        K20_PULL_REQUEST
    ]


# Slice 5's hidden interpreters (D-043, decision 8; note 107): at urllib3's
# #3758, uv's .venv/bin/python led to uv's own Python under the home, which the
# suites' sandbox hides. Where a commit's uv.lock says hidden, the environment's
# last command turns .venv/bin/python into a link to a Python under the home,
# in a folder like uv's, which links to the real one. main's first commit has
# such a lock and its second the base's: one pull request's M is the first, so
# its interpreter at M is hidden; another's head has such a lock; and a third,
# which changes only the README, has both of its interpreters run.
HIDDEN_AT_M = 9007
HIDDEN_AT_THE_HEAD = 9008
NOTHING_HIDDEN = 9009
HIDDEN_RUNS = {HIDDEN_AT_M: 1012, HIDDEN_AT_THE_HEAD: 1013, NOTHING_HIDDEN: 1014}
HIDING_LOCK = "hidden\n"
HIDE_INTERPRETER = """\
import pathlib
import sys

if "hidden" in pathlib.Path("uv.lock").read_text(encoding="utf-8"):
    python = pathlib.Path(".venv", "bin", "python")
    real = python.resolve()
    home = pathlib.Path(sys.argv[1])
    pythons = home / ".local" / "share" / "uv" / "python" / "cpython-3.12" / "bin"
    pythons.mkdir(parents=True, exist_ok=True)
    uv_python = pythons / "python3.12"
    if not uv_python.is_symlink():
        uv_python.symlink_to(real)
    python.unlink()
    python.symlink_to(uv_python)
"""


@dataclass(frozen=True)
class ReplayedHidden:
    """What the replay of the hidden interpreters left."""

    work: Path
    records: Path
    exit_code: int


@pytest.fixture(scope="module")
def replayed_hidden(
    tmp_path_factory: pytest.TempPathFactory,
) -> Iterator[ReplayedHidden]:
    root = tmp_path_factory.mktemp("harness-hidden")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        clone = root / "clone"
        heads = build_hidden_clone(clone)
        rows = [
            {
                "project": "shop",
                "pull_request": str(number),
                "run_id": str(run_id),
                "run_started": RUN_STARTED,
                "head": heads[number],
                "job": "run succeeded",
                "failed_steps": "",
            }
            for number, run_id in HIDDEN_RUNS.items()
        ]
        manifest = write_manifest(root / "manifest.csv", rows)
        work = root / "work"
        work.mkdir()
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        hiding = (sys.executable, "-c", HIDE_INTERPRETER, str(root / "home"))
        code = harness.replay(
            replace(PILOT, environment=(*ENVIRONMENT, hiding)),
            manifest=str(manifest),
            clone=str(clone),
            work=str(work),
            records=str(records),
            tool=str(REPOSITORY),
            only=None,
        )
        yield ReplayedHidden(work=work, records=records, exit_code=code)


def hidden_head_from(
    clone: Path, start: str, pull_request: int, files: dict[str, str]
) -> str:
    """One of these pull requests' heads, made from start and kept by its run's
    refs/runs/ ref alone."""
    run_git(clone, "switch", "--quiet", "--detach", start)
    head = commit_at(clone, "2026-03-03T10:00:00+00:00", files)
    run_git(clone, "update-ref", f"refs/runs/{HIDDEN_RUNS[pull_request]}", head)
    return head


def build_hidden_clone(clone: Path) -> dict[int, str]:
    """shop's clone, whose main's first commit has a lock file that says hidden
    and whose second has the base's, with the three pull requests' heads;
    return them, by number."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    first = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": PYPROJECT,
            "uv.lock": HIDING_LOCK,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    main = commit_at(clone, "2026-03-02T10:00:00+00:00", {"uv.lock": BASE_LOCK})
    readme = {"README.md": "A shop.\n"}
    heads = {
        HIDDEN_AT_M: hidden_head_from(clone, first, HIDDEN_AT_M, readme),
        HIDDEN_AT_THE_HEAD: hidden_head_from(
            clone, main, HIDDEN_AT_THE_HEAD, {"uv.lock": HIDING_LOCK}
        ),
        NOTHING_HIDDEN: hidden_head_from(clone, main, NOTHING_HIDDEN, readme),
    }
    run_git(clone, "switch", "--quiet", "main")
    return heads


def steps_in(work: Path, pull_request: int) -> list[dict[str, Any]]:
    """The pull request's step entries, in the log's order."""
    return [
        entry
        for entry in log_of(work)
        if entry["event"] == "step" and entry["pull_request"] == pull_request
    ]


def done_in(work: Path, pull_request: int) -> dict[str, Any]:
    """The pull request's done entry, which the log must hold once."""
    (done,) = [
        entry
        for entry in log_of(work)
        if entry["event"] == "done" and entry["pull_request"] == pull_request
    ]
    return done


def test_an_interpreter_hidden_at_m_ends_the_pull_request_after_its_check(
    replayed_hidden: ReplayedHidden,
) -> None:
    # Rejecting no pull request in silence 4: no step after the interpreter's
    # check runs, though the environment at M was built.
    steps = steps_in(replayed_hidden.work, HIDDEN_AT_M)

    assert [entry["step"] for entry in steps] == [
        "environment at M",
        "interpreter at M",
    ]
    assert steps[0]["exit_code"] == 0
    assert steps[1]["exit_code"] != 0


def test_an_interpreter_hidden_at_the_head_ends_the_pull_request_after_its_check(
    replayed_hidden: ReplayedHidden,
) -> None:
    # Rejecting no pull request in silence 4: no step after the interpreter's
    # check runs, and every step before it ended with 0.
    steps = steps_in(replayed_hidden.work, HIDDEN_AT_THE_HEAD)

    assert [entry["step"] for entry in steps] == [
        "environment at M",
        "interpreter at M",
        "coverage at M",
        "environment at the head",
        "interpreter at the head",
    ]
    assert [entry["exit_code"] for entry in steps[:4]] == [0, 0, 0, 0]
    assert steps[4]["exit_code"] != 0


@pytest.mark.parametrize(
    ("pull_request", "why"),
    [
        (HIDDEN_AT_M, "interpreter at M hidden by the sandbox"),
        (HIDDEN_AT_THE_HEAD, "interpreter at the head hidden by the sandbox"),
    ],
)
def test_a_pull_request_whose_interpreter_is_hidden_has_its_reason_and_no_record(
    replayed_hidden: ReplayedHidden, pull_request: int, why: str
) -> None:
    done = done_in(replayed_hidden.work, pull_request)

    assert done["replayed"] is False
    assert done["why"] == why
    pull_requests = [record["pr"] for record in records_of(replayed_hidden.records)]
    assert pull_request not in pull_requests


def test_each_interpreter_is_checked_after_its_environment_and_before_its_suite(
    replayed_hidden: ReplayedHidden,
) -> None:
    # How a replay goes 4 and 5: a pull request whose interpreters both run is
    # replayed, and one record is appended.
    steps = steps_in(replayed_hidden.work, NOTHING_HIDDEN)

    assert [entry["step"] for entry in steps[:6]] == [
        "environment at M",
        "interpreter at M",
        "coverage at M",
        "environment at the head",
        "interpreter at the head",
        "full run",
    ]
    assert steps[1]["exit_code"] == 0
    assert steps[4]["exit_code"] == 0
    pull_requests = [record["pr"] for record in records_of(replayed_hidden.records)]
    assert pull_requests == [NOTHING_HIDDEN]


def test_the_summary_counts_each_hidden_interpreter_as_not_replayed(
    replayed_hidden: ReplayedHidden,
) -> None:
    # Rejecting no pull request in silence 4, in a replay that ends with 0.
    summary = (replayed_hidden.work / "summary.txt").read_text(encoding="utf-8")
    shops = [line for line in summary.splitlines() if line.startswith("shop: ")]

    assert replayed_hidden.exit_code == 0
    assert shops == [
        "shop: replayed 1, not replayed 2, red 0, inherited failures 0",
        "shop: not replayed, interpreter at M hidden by the sandbox: 1",
        "shop: not replayed, interpreter at the head hidden by the sandbox: 1",
    ]


# Slice 5's coverage at M that fails (D-043, decision 8; D-048; note 108). In
# Slice 3, pydantic-settings' 15 coverage runs at M ended with exit 1 and left
# no coverage file, and the replay went on to their heads. Here each M has a
# conftest that acts once pytest has ended, after pytest-cov has written the
# coverage file, and only in the coverage run, the one run that COVERAGE_FILE
# reaches (Rules 5 and 8): one removes the file, one says whether the file is
# left, and one says so and then ends the process with exit 3. main's first
# commit fails test_vat and removes the file, K21's shape; its second passes and
# removes it; its third says that the file is left and ends with exit 3; its
# fourth fails test_vat and says that the file is left, as when a test fails at
# M; and its fifth, the base, passes. Each pull request's M is the commit that
# its head starts from. A fifth pull request, replayed apart, has its coverage
# run at M reported past its time limit once that run has ended.
NO_FILE_EXIT_1 = 9010
NO_FILE_EXIT_0 = 9011
FILE_LEFT_EXIT_3 = 9012
FILE_LEFT_EXIT_1 = 9013
PAST_TIME_LIMIT = 9014
COVERAGE_RUNS = {
    NO_FILE_EXIT_1: 1015,
    NO_FILE_EXIT_0: 1016,
    FILE_LEFT_EXIT_3: 1017,
    FILE_LEFT_EXIT_1: 1018,
    PAST_TIME_LIMIT: 1019,
}
NOT_RECORDED = "coverage at M not recorded"
REMOVED = "coverage file removed"
LEFT = "coverage file left: yes"
REMOVING_CONFTEST = """\
import os

import pytest


@pytest.hookimpl(trylast=True)
def pytest_unconfigure(config):
    name = os.environ.get("COVERAGE_FILE")
    if name is not None and os.path.exists(name):
        os.remove(name)
        print("coverage file removed", flush=True)
"""
REPORTING_CONFTEST = """\
import os

import pytest


@pytest.hookimpl(trylast=True)
def pytest_unconfigure(config):
    name = os.environ.get("COVERAGE_FILE")
    if name is not None:
        left = "yes" if os.path.exists(name) else "no"
        print("coverage file left: " + left, flush=True)
"""
EXITING_CONFTEST = """\
import os

import pytest


@pytest.hookimpl(trylast=True)
def pytest_unconfigure(config):
    name = os.environ.get("COVERAGE_FILE")
    if name is not None:
        left = "yes" if os.path.exists(name) else "no"
        print("coverage file left: " + left, flush=True)
        os._exit(3)
"""


@dataclass(frozen=True)
class ReplayedCoverage:
    """What the replay of the four coverage runs at M left."""

    work: Path
    clone: Path
    records: Path
    exit_code: int


@pytest.fixture(scope="module")
def replayed_coverage(
    tmp_path_factory: pytest.TempPathFactory,
) -> Iterator[ReplayedCoverage]:
    root = tmp_path_factory.mktemp("harness-coverage")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        clone = root / "clone"
        heads = build_coverage_clone(clone)
        rows = [coverage_row(number, head) for number, head in heads.items()]
        manifest = write_manifest(root / "manifest.csv", rows)
        work = root / "work"
        work.mkdir()
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        code = harness.replay(
            PILOT,
            manifest=str(manifest),
            clone=str(clone),
            work=str(work),
            records=str(records),
            tool=str(REPOSITORY),
            only=None,
        )
        yield ReplayedCoverage(work=work, clone=clone, records=records, exit_code=code)


@dataclass(frozen=True)
class ReplayedPastTimeLimit:
    """What the replay of the coverage run at M past its time limit left."""

    work: Path
    clone: Path
    records: Path
    exit_code: int
    coverage_outputs: tuple[str, ...]  # what each coverage run printed


@pytest.fixture(scope="module")
def replayed_past_time_limit(
    tmp_path_factory: pytest.TempPathFactory,
) -> Iterator[ReplayedPastTimeLimit]:
    root = tmp_path_factory.mktemp("harness-time-limit")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        clone = root / "clone"
        head = build_time_limit_clone(clone)
        rows = [coverage_row(PAST_TIME_LIMIT, head)]
        manifest = write_manifest(root / "manifest.csv", rows)
        work = root / "work"
        work.mkdir()
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        outputs: list[str] = []
        stopping_run = run_coverage_past_its_time_limit(outputs)
        # subprocess.run stays changed for this replay alone, since the module's
        # other replays may still have their fixtures' patches in place.
        with pytest.MonkeyPatch.context() as timing:
            timing.setattr(subprocess, "run", stopping_run)
            code = harness.replay(
                PILOT,
                manifest=str(manifest),
                clone=str(clone),
                work=str(work),
                records=str(records),
                tool=str(REPOSITORY),
                only=None,
            )
        yield ReplayedPastTimeLimit(
            work=work,
            clone=clone,
            records=records,
            exit_code=code,
            coverage_outputs=tuple(outputs),
        )


def coverage_row(pull_request: int, head: str) -> dict[str, str]:
    """The manifest row of one of these pull requests, whose run succeeded."""
    return {
        "project": "shop",
        "pull_request": str(pull_request),
        "run_id": str(COVERAGE_RUNS[pull_request]),
        "run_started": RUN_STARTED,
        "head": head,
        "job": "run succeeded",
        "failed_steps": "",
    }


def coverage_head_from(
    clone: Path, start: str, pull_request: int, files: dict[str, str]
) -> str:
    """One of these pull requests' heads, made from start, its M, and kept by
    its run's refs/runs/ ref alone."""
    run_git(clone, "switch", "--quiet", "--detach", start)
    head = commit_at(clone, "2026-03-06T10:00:00+00:00", files)
    run_git(clone, "update-ref", f"refs/runs/{COVERAGE_RUNS[pull_request]}", head)
    return head


def build_coverage_clone(clone: Path) -> dict[int, str]:
    """shop's clone, whose main's five commits are the Ms above, the base last,
    with the heads of the four pull requests replayed together; return them, by
    number."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    first = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": PYPROJECT,
            "uv.lock": BASE_LOCK,
            "conftest.py": REMOVING_CONFTEST,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX_BROKEN,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    second = commit_at(clone, "2026-03-02T10:00:00+00:00", {"shop/tax.py": TAX})
    third = commit_at(
        clone, "2026-03-03T10:00:00+00:00", {"conftest.py": EXITING_CONFTEST}
    )
    fourth = commit_at(
        clone,
        "2026-03-04T10:00:00+00:00",
        {"conftest.py": REPORTING_CONFTEST, "shop/tax.py": TAX_BROKEN},
    )
    commit_at(clone, "2026-03-05T10:00:00+00:00", {"shop/tax.py": TAX})
    readme = {"README.md": "A shop.\n"}
    heads = {
        NO_FILE_EXIT_1: coverage_head_from(clone, first, NO_FILE_EXIT_1, readme),
        NO_FILE_EXIT_0: coverage_head_from(clone, second, NO_FILE_EXIT_0, readme),
        FILE_LEFT_EXIT_3: coverage_head_from(clone, third, FILE_LEFT_EXIT_3, readme),
        FILE_LEFT_EXIT_1: coverage_head_from(
            clone, fourth, FILE_LEFT_EXIT_1, {"shop/tax.py": TAX}
        ),
    }
    run_git(clone, "switch", "--quiet", "main")
    return heads


def build_time_limit_clone(clone: Path) -> str:
    """shop's clone, whose main passes every test and says that its coverage run
    left the coverage file, with the head of the pull request replayed apart;
    return that head."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    main = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": PYPROJECT,
            "uv.lock": BASE_LOCK,
            "conftest.py": REPORTING_CONFTEST,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    readme = {"README.md": "A shop.\n"}
    head = coverage_head_from(clone, main, PAST_TIME_LIMIT, readme)
    run_git(clone, "switch", "--quiet", "main")
    return head


def run_coverage_past_its_time_limit(
    outputs: list[str],
) -> Callable[..., subprocess.CompletedProcess[Any]]:
    """A subprocess.run that runs each command as the real one does, and then
    reports a coverage run past its time limit, as subprocess.run reports a run
    that it stopped there, keeping what that run printed in outputs."""
    # One type for subprocess.run's overloads, which, given arguments of any
    # type, would leave its result unknown to pyright.
    real_run = cast("Callable[..., subprocess.CompletedProcess[Any]]", subprocess.run)

    def run_then_stop_a_coverage_run(
        *args: Any,  # noqa: ANN401
        **kwargs: Any,  # noqa: ANN401
    ) -> subprocess.CompletedProcess[Any]:
        command = args[0] if args else kwargs["args"]
        completed = real_run(*args, **kwargs)
        if not is_coverage_run(command):
            return completed
        outputs.append(printed_text(completed.stdout) + printed_text(completed.stderr))
        raise subprocess.TimeoutExpired(cmd=command, timeout=kwargs.get("timeout") or 1)

    return run_then_stop_a_coverage_run


def is_coverage_run(command: object) -> bool:
    """Whether the command passes pytest-cov's --cov, as the coverage run at M
    alone does (Rule 8)."""
    if not isinstance(command, list | tuple):
        return False
    arguments = cast("list[object] | tuple[object, ...]", command)
    return any(
        str(argument) == "--cov" or str(argument).startswith("--cov=")
        for argument in arguments
    )


def printed_text(output: object) -> str:
    """What a process printed, as subprocess.run gives it: bytes, text or None."""
    if isinstance(output, bytes):
        return output.decode("utf-8", errors="replace")
    if isinstance(output, str):
        return output
    return ""


def recorded(path: Path) -> list[int]:
    """The pull request of each record in the record file, in its order: none
    when the replay appended no record, and so wrote no file."""
    if not path.exists():
        return []
    return [record["pr"] for record in records_of(path)]


@pytest.mark.parametrize(
    ("pull_request", "exit_code", "said"),
    [
        (NO_FILE_EXIT_1, 1, REMOVED),
        (NO_FILE_EXIT_0, 0, REMOVED),
        (FILE_LEFT_EXIT_3, 3, LEFT),
        (FILE_LEFT_EXIT_1, 1, LEFT),
    ],
)
def test_each_coverage_run_at_m_ends_as_its_given_says(
    replayed_coverage: ReplayedCoverage, pull_request: int, exit_code: int, said: str
) -> None:
    # The givens of K21 and of Rejecting no pull request in silence 2 and 3: how
    # the coverage run at M ended, and what its conftest said of the coverage
    # file once pytest had ended.
    (coverage_step,) = [
        entry
        for entry in steps_in(replayed_coverage.work, pull_request)
        if entry["step"] == "coverage at M"
    ]

    assert coverage_step["exit_code"] == exit_code
    assert said in coverage_step["output"]


def test_the_coverage_run_at_m_past_its_time_limit_had_left_its_file(
    replayed_past_time_limit: ReplayedPastTimeLimit,
) -> None:
    # The given of Rejecting no pull request in silence 2, past the time limit:
    # the replay's one coverage run ran, and its conftest said that it left the
    # coverage file, before the test's subprocess.run reported it past its limit.
    (output,) = replayed_past_time_limit.coverage_outputs

    assert LEFT in output


def test_k21s_coverage_at_m_with_no_file_ends_its_pull_request_with_no_record(
    replayed_coverage: ReplayedCoverage,
) -> None:
    # K21's shape: the coverage run at M ends with exit 1, as when a test fails,
    # and leaves no coverage file; no step of the tested head runs, and no record
    # is appended. The summary's count is a test of its own.
    steps = steps_in(replayed_coverage.work, NO_FILE_EXIT_1)
    done = done_in(replayed_coverage.work, NO_FILE_EXIT_1)

    assert [entry["step"] for entry in steps] == [
        "environment at M",
        "interpreter at M",
        "coverage at M",
    ]
    assert done["replayed"] is False
    assert done["why"] == NOT_RECORDED
    assert NO_FILE_EXIT_1 not in recorded(replayed_coverage.records)


@pytest.mark.parametrize("pull_request", [NO_FILE_EXIT_0, FILE_LEFT_EXIT_3])
def test_a_coverage_at_m_that_fails_ends_its_pull_request_not_replayed(
    replayed_coverage: ReplayedCoverage, pull_request: int
) -> None:
    # Slice 5's Terms: a coverage run at M that leaves no coverage file fails,
    # whatever its exit code, here 0; and Rejecting no pull request in silence 2:
    # so does one whose exit code is neither 0 nor 1, here 3, whether or not it
    # left the file, here left.
    steps = steps_in(replayed_coverage.work, pull_request)
    done = done_in(replayed_coverage.work, pull_request)

    assert [entry["step"] for entry in steps] == [
        "environment at M",
        "interpreter at M",
        "coverage at M",
    ]
    assert done["replayed"] is False
    assert done["why"] == NOT_RECORDED
    assert pull_request not in recorded(replayed_coverage.records)


def test_a_coverage_run_at_m_past_its_time_limit_ends_its_pull_request(
    replayed_past_time_limit: ReplayedPastTimeLimit,
) -> None:
    # Rejecting no pull request in silence 2: the coverage run at M gives no exit
    # code, though it left the coverage file, and the pull request is not
    # replayed.
    replayed = replayed_past_time_limit
    steps = steps_in(replayed.work, PAST_TIME_LIMIT)
    done = done_in(replayed.work, PAST_TIME_LIMIT)

    assert replayed.exit_code == 0
    assert [entry["step"] for entry in steps] == [
        "environment at M",
        "interpreter at M",
        "coverage at M",
    ]
    assert steps[2]["exit_code"] is None
    assert done["replayed"] is False
    assert done["why"] == NOT_RECORDED
    assert recorded(replayed.records) == []


def test_a_coverage_run_at_m_with_exit_1_and_its_file_goes_on_to_the_tested_head(
    replayed_coverage: ReplayedCoverage,
) -> None:
    # Rejecting no pull request in silence 3, as in Slices 2 to 4: test_vat fails
    # at M, the run leaves its coverage file, and the pull request is replayed.
    steps = steps_in(replayed_coverage.work, FILE_LEFT_EXIT_1)
    names = [entry["step"] for entry in steps]

    assert names[:6] == [
        "environment at M",
        "interpreter at M",
        "coverage at M",
        "environment at the head",
        "interpreter at the head",
        "full run",
    ]
    assert names[-1] == "tool"
    assert done_in(replayed_coverage.work, FILE_LEFT_EXIT_1)["replayed"] is True
    assert recorded(replayed_coverage.records).count(FILE_LEFT_EXIT_1) == 1


def test_the_summary_counts_each_coverage_at_m_that_failed_as_not_replayed(
    replayed_coverage: ReplayedCoverage,
) -> None:
    # K21 and Rejecting no pull request in silence 2, in a replay that ends with
    # exit code 0: the three pull requests whose coverage at M failed are counted
    # under their reason.
    summary = (replayed_coverage.work / "summary.txt").read_text(encoding="utf-8")
    shops = [line for line in summary.splitlines() if line.startswith("shop: ")]

    assert replayed_coverage.exit_code == 0
    assert shops == [
        "shop: replayed 1, not replayed 3, red 0, inherited failures 0",
        "shop: not replayed, coverage at M not recorded: 3",
    ]


def test_no_worktree_is_left_once_a_coverage_at_m_has_failed(
    replayed_coverage: ReplayedCoverage,
    replayed_past_time_limit: ReplayedPastTimeLimit,
) -> None:
    # Invariants 3, and How a replay goes 7: whatever happened, both worktrees of
    # a pull request are removed, here once its coverage at M has failed.
    for clone in (replayed_coverage.clone, replayed_past_time_limit.clone):
        listing = run_git(clone, "worktree", "list", "--porcelain")
        worktrees = [
            line for line in listing.splitlines() if line.startswith("worktree ")
        ]
        assert worktrees == [f"worktree {clone}"]


# Slice 5's runs rejected for collection errors (D-043, decision 8; note 112).
# The tool rejects with collection-error a run whose full-run JUnit holds a
# collection error, and the run counts in no figure; the done entry keeps its
# record's reason, and the summary counts such runs. Two pull requests add a
# test module that pytest cannot collect, one that imports a module that the
# commit lacks and one with a syntax error, so that pytest runs no test and the
# full run's JUnit holds the collection error alone; a third's head is not in
# the clone. Beside shop's log, the work directory holds two logs written by
# hand before the replay: older's, written before Slice 5, whose done entries
# hold no reason, one of them a rejected run's; and other's, written from Slice
# 5, with one run rejected for collection-error, one rejected for another
# reason and one green.
IMPORT_ERROR = 9015
SYNTAX_ERROR = 9016
NOT_IN_THE_CLONE = 9017
COLLECTION_RUNS = {IMPORT_ERROR: 1020, SYNTAX_ERROR: 1021, NOT_IN_THE_CLONE: 1022}
IMPORT_ERROR_TESTS = """\
from shop.missing import nothing


def test_nothing():
    assert nothing is None
"""
SYNTAX_ERROR_TESTS = """\
def test_unfinished(:
    pass
"""
OLDER_LOG: tuple[dict[str, object], ...] = (
    {"event": "start", "manifest_sha256": "1" * 64, "pilot": "older"},
    {
        "event": "done",
        "pull_request": 1,
        "replayed": True,
        "why": None,
        "verdict": "rejected",
        "inherited": [],
    },
    {
        "event": "done",
        "pull_request": 2,
        "replayed": True,
        "why": None,
        "verdict": "caught",
        "inherited": [],
    },
)
OTHER_LOG: tuple[dict[str, object], ...] = (
    {"event": "start", "manifest_sha256": "2" * 64, "pilot": "other"},
    {
        "event": "done",
        "pull_request": 3,
        "replayed": True,
        "why": None,
        "verdict": "rejected",
        "reason": "collection-error",
        "inherited": [],
    },
    {
        "event": "done",
        "pull_request": 4,
        "replayed": True,
        "why": None,
        "verdict": "rejected",
        "reason": "unusable-input",
        "inherited": [],
    },
    {
        "event": "done",
        "pull_request": 5,
        "replayed": True,
        "why": None,
        "verdict": "green",
        "reason": None,
        "inherited": [],
    },
)


@dataclass(frozen=True)
class ReplayedCollection:
    """What the replay of the collection errors left."""

    work: Path
    records: Path
    exit_code: int


@pytest.fixture(scope="module")
def replayed_collection(
    tmp_path_factory: pytest.TempPathFactory,
) -> Iterator[ReplayedCollection]:
    root = tmp_path_factory.mktemp("harness-collection")
    with pytest.MonkeyPatch.context() as patch:
        isolate(patch, root)
        clone = root / "clone"
        heads = build_collection_clone(clone)
        rows = [collection_row(number, head) for number, head in heads.items()]
        manifest = write_manifest(root / "manifest.csv", rows)
        work = root / "work"
        work.mkdir()
        write_log(work, "older", OLDER_LOG)
        write_log(work, "other", OTHER_LOG)
        records = root / "records" / "shop.jsonl"
        records.parent.mkdir()
        code = harness.replay(
            PILOT,
            manifest=str(manifest),
            clone=str(clone),
            work=str(work),
            records=str(records),
            tool=str(REPOSITORY),
            only=None,
        )
        yield ReplayedCollection(work=work, records=records, exit_code=code)


def write_log(work: Path, pilot: str, entries: tuple[dict[str, object], ...]) -> None:
    """A pilot's log in the work directory, written by hand, one entry a line."""
    lines = "".join(json.dumps(entry) + "\n" for entry in entries)
    (work / f"{pilot}.log").write_text(lines, encoding="utf-8")


def collection_row(pull_request: int, head: str) -> dict[str, str]:
    """The manifest row of one of these pull requests, whose job failed."""
    return {
        "project": "shop",
        "pull_request": str(pull_request),
        "run_id": str(COLLECTION_RUNS[pull_request]),
        "run_started": RUN_STARTED,
        "head": head,
        "job": "failed in a test step",
        "failed_steps": "",
    }


def collection_head_from(
    clone: Path, start: str, pull_request: int, files: dict[str, str]
) -> str:
    """One of these pull requests' heads, made from start and kept by its run's
    refs/runs/ ref alone."""
    run_git(clone, "switch", "--quiet", "--detach", start)
    head = commit_at(clone, "2026-03-03T10:00:00+00:00", files)
    run_git(clone, "update-ref", f"refs/runs/{COLLECTION_RUNS[pull_request]}", head)
    return head


def build_collection_clone(clone: Path) -> dict[int, str]:
    """shop's clone, whose main passes every test, with the heads of the two
    pull requests that pytest cannot collect and a head that the clone lacks;
    return them, by number."""
    clone.mkdir()
    run_git(clone, "init", "--quiet", "--initial-branch=main")
    main = commit_at(
        clone,
        "2026-03-01T10:00:00+00:00",
        {
            "pyproject.toml": PYPROJECT,
            "uv.lock": BASE_LOCK,
            "shop/__init__.py": "",
            "shop/response.py": RESPONSE,
            "shop/tax.py": TAX,
            "test/test_response.py": RESPONSE_TESTS,
            "test/test_tax.py": TAX_TESTS,
        },
    )
    heads = {
        IMPORT_ERROR: collection_head_from(
            clone, main, IMPORT_ERROR, {"test/test_nothing.py": IMPORT_ERROR_TESTS}
        ),
        SYNTAX_ERROR: collection_head_from(
            clone, main, SYNTAX_ERROR, {"test/test_unfinished.py": SYNTAX_ERROR_TESTS}
        ),
        NOT_IN_THE_CLONE: UNKNOWN_COMMIT,
    }
    run_git(clone, "switch", "--quiet", "main")
    return heads


def cases_in(junit: str) -> list[tuple[str, list[str]]]:
    """Each test case of a JUnit file, as its classname and the message of each
    error that it holds."""
    # The file comes from the replay's own pytest run, so xml's parser will do.
    root = ET.parse(junit).getroot()  # noqa: S314
    return [
        (
            case.get("classname", ""),
            [child.get("message", "") for child in case if child.tag == "error"],
        )
        for case in root.iter("testcase")
    ]


@pytest.mark.parametrize("pull_request", [IMPORT_ERROR, SYNTAX_ERROR])
def test_each_run_that_pytest_cannot_collect_is_rejected_as_its_given_says(
    replayed_collection: ReplayedCollection, pull_request: int
) -> None:
    # The given of Rejecting no pull request in silence 5: the full run's JUnit
    # holds the collection error alone, an empty classname and an error whose
    # message is "collection failure", and the tool rejects the run with
    # collection-error and the input junit.
    (tool_step,) = [
        entry
        for entry in steps_in(replayed_collection.work, pull_request)
        if entry["step"] == "tool"
    ]
    (record,) = [
        record
        for record in records_of(replayed_collection.records)
        if record["pr"] == pull_request
    ]

    assert cases_in(tool_step["inputs"]["junit_file"]) == [("", ["collection failure"])]
    assert record["verdict"] == "rejected"
    assert record["reason"] == "collection-error"
    assert record["input"] == "junit"


@pytest.mark.parametrize("pull_request", [IMPORT_ERROR, SYNTAX_ERROR])
def test_a_run_rejected_for_a_collection_error_has_that_reason_in_its_done_entry(
    replayed_collection: ReplayedCollection, pull_request: int
) -> None:
    # The log's done entry: from Slice 5, reason is its record's reason when the
    # tool rejected the run.
    done = done_in(replayed_collection.work, pull_request)

    assert done["replayed"] is True
    assert done["verdict"] == "rejected"
    assert done["reason"] == "collection-error"


def test_a_run_rejected_for_another_reason_has_that_reason_in_its_done_entry(
    replayed: Replayed,
) -> None:
    # The log's done entry: K17's internal error of pytest, rejected with
    # unusable-input.
    done = done_of(replayed, 11226)

    assert done["verdict"] == "rejected"
    assert done["reason"] == "unusable-input"


@pytest.mark.parametrize("pull_request", [5375, 9001, 9002])
def test_a_done_entry_whose_run_the_tool_did_not_reject_has_no_reason(
    replayed: Replayed, pull_request: int
) -> None:
    # The log's done entry: reason is none for a run that the tool did not
    # reject, here one caught, one whose environment at the head was not built,
    # and one whose head is not in the clone.
    done = done_of(replayed, pull_request)

    assert "reason" in done
    assert done["reason"] is None


def test_the_summary_counts_the_runs_rejected_for_collection_errors(
    replayed_collection: ReplayedCollection,
) -> None:
    # Rejecting no pull request in silence 5, in a replay that ends with 0: the
    # pilot's lines and the lines for all count the runs rejected for
    # collection-error, after the reasons for not replaying; a pilot with no
    # such run has no such line, and a run rejected for another reason counts in
    # none.
    summary = (replayed_collection.work / "summary.txt").read_text(encoding="utf-8")

    assert replayed_collection.exit_code == 0
    assert summary.splitlines() == [
        "older: replayed 2, not replayed 0, red 1, inherited failures 0",
        "other: replayed 3, not replayed 0, red 0, inherited failures 0",
        "other: rejected, collection-error: 1",
        "shop: replayed 2, not replayed 1, red 0, inherited failures 0",
        "shop: not replayed, head not in the clone: 1",
        "shop: rejected, collection-error: 2",
        "both: replayed 7, not replayed 1, red 1, inherited failures 0",
        "both: not replayed, head not in the clone: 1",
        "both: rejected, collection-error: 3",
    ]


def test_a_log_written_before_slice_5_counts_its_done_entries_as_ones_with_no_reason(
    replayed_collection: ReplayedCollection,
) -> None:
    # Rejecting no pull request in silence 6: older's done entries hold no
    # reason, and its rejected run counts as one with none, so in no line of
    # collection errors, of older's or of all.
    lines = (
        (replayed_collection.work / "summary.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )

    assert [line for line in lines if line.startswith("older: ")] == [
        "older: replayed 2, not replayed 0, red 1, inherited failures 0"
    ]
    assert "both: rejected, collection-error: 3" in lines
