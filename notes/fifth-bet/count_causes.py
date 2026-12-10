# ruff: noqa: INP001
"""Count, with git alone, the fifth bet's pull requests that its draw keeps out
before it draws (D-043, decision 8; D-048), and its CSVs' rows whose M has the
same causes.

The population is Slice 4's, as `notes/slice-4/draw.py` finds it: each pull
request of the pilot with a run that ended in success or failure, with its
latest such run, or with its CSV row when only the CSV holds it. For each of
them, and for each row of the pilot's CSV, the base commit and M are found as
the harness finds them, with replay's checkout, and the first of these that
holds is its cause:

- head not in the clone;
- no base commit before the run;
- no common history with the base;
- no uv.lock at M, the five pilots' lock file (note 120);
- an extra not defined at M: the pilot's configuration asks `uv sync` for an
  extra, with `--extra`, that M's `pyproject.toml` does not define in
  `[project.optional-dependencies]`, as at kitaru's #611;
- include as an error at M: M's `pyproject.toml` has `include` in
  `[tool.coverage.run]`, which coverage ignores with a warning once `--cov=.`
  sets its source, and "error" in `[tool.pytest.ini_options]`'s
  `filterwarnings`, which makes the warning an error, as at genai-prices' #307;
- SQLite tracker at M: M's `tests/` hold "SQLite outside fresh pytest root",
  the assertion of the test that stopped the coverage run at
  academic-commercialization-agent's #906 once coverage opened its own data
  file there;
- none.

A `pyproject.toml` that M lacks, or that is not valid TOML, gives no cause.
Nothing is drawn, run or fetched. Run from the repository's root:
    PYTHONPATH=src:notes/fifth-bet .venv/bin/python notes/fifth-bet/count_causes.py
    --clones <folder with each pilot's clone, named after it> --out <JSON file>
"""

import argparse
import dataclasses
import json
import subprocess
import sys
import tomllib
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from check_copy import PILOTS, rows_of

from replay import checkout
from replay.pilot import Pilot, read_pilot

FINISHED = ("success", "failure")
LOCK_FILE = "uv.lock"
TRACKER = "SQLite outside fresh pytest root"

HEAD_NOT_IN_CLONE = "head not in the clone"
NO_BASE_COMMIT = "no base commit before the run"
NO_COMMON_HISTORY = "no common history with the base"
NO_LOCK_FILE = "no uv.lock at M"
EXTRA_NOT_DEFINED = "an extra not defined at M"
INCLUDE_AS_ERROR = "include as an error at M"
SQLITE_TRACKER = "SQLite tracker at M"
NO_CAUSE = "none"
CAUSES = (
    HEAD_NOT_IN_CLONE,
    NO_BASE_COMMIT,
    NO_COMMON_HISTORY,
    NO_LOCK_FILE,
    EXTRA_NOT_DEFINED,
    INCLUDE_AS_ERROR,
    SQLITE_TRACKER,
    NO_CAUSE,
)
# The causes that keep a pull request out of the draw: note 120's by D-043's
# decision 8, the others by D-048. A head not in the clone does not.
KEPT_OUT = (
    NO_BASE_COMMIT,
    NO_COMMON_HISTORY,
    NO_LOCK_FILE,
    EXTRA_NOT_DEFINED,
    INCLUDE_AS_ERROR,
    SQLITE_TRACKER,
)


@dataclasses.dataclass
class PilotClone:
    """What finding a cause takes for one pilot, and the causes found so far at
    each M, since many pull requests share their M."""

    path: str
    branch: str
    extras: list[str]
    causes_by_m: dict[str, str] = dataclasses.field(default_factory=dict)


def git(clone: str, *arguments: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(  # noqa: S603
        ["git", "-C", clone, *arguments],  # noqa: S607
        capture_output=True,
        check=False,
    )


def is_later(run: dict[str, Any], known: dict[str, Any]) -> bool:
    """Whether GitHub created `run` after `known`; the run id breaks a tie."""
    run_key = (str(run["created_at"]), int(str(run["run_id"])))
    known_key = (str(known["created_at"]), int(str(known["run_id"])))
    return run_key > known_key


def latest_finished_runs(runs: list[dict[str, Any]]) -> dict[int, dict[str, Any]]:
    """Each pull request's latest run that ended in success or failure."""
    latest: dict[int, dict[str, Any]] = {}
    for run in runs:
        number = run["pull_request"]
        if not isinstance(number, int) or run["conclusion"] not in FINISHED:
            continue
        known = latest.get(number)
        if known is None or is_later(run, known):
            latest[number] = run
    return latest


def chosen_run(run: dict[str, Any]) -> dict[str, str]:
    """The two fields of a run that finding its M takes."""
    return {"run_started": str(run["run_started"]), "head": str(run["head"])}


def population_of(folder: str, project: str) -> list[dict[str, str]]:
    """Each pull request with a finished run, with its run chosen as Slice 4's
    draw chose it."""
    path = Path(f"{folder}/{project}-pull-request-runs.json")
    runs = json.loads(path.read_text(encoding="utf-8"))
    chosen: dict[int, dict[str, str]] = {}
    for number, run in latest_finished_runs(runs).items():
        chosen[number] = chosen_run(run)
    for row in rows_of(Path(f"{folder}/{project}-red-runs.csv")):
        number = int(row["pull_request"])
        if number not in chosen:
            chosen[number] = chosen_run(row)
    return [chosen[number] for number in sorted(chosen)]


def extras_in(command: Sequence[str]) -> list[str]:
    """The extras that one command asks for: each word after `--extra`."""
    return [
        command[index + 1]
        for index, word in enumerate(command[:-1])
        if word == "--extra"
    ]


def asked_extras(pilot: Pilot) -> list[str]:
    """The extras that the pilot's environment commands ask for."""
    extras: list[str] = []
    for command in pilot.environment:
        extras.extend(extras_in(command))
    return extras


def has_lock_file(clone: str, commit: str) -> bool:
    return git(clone, "cat-file", "-e", f"{commit}:{LOCK_FILE}").returncode == 0


def settings_at(clone: str, commit: str) -> dict[str, Any]:
    """The commit's `pyproject.toml` read as TOML, or nothing when the commit
    has none or one that is not valid TOML."""
    shown = git(clone, "show", f"{commit}:pyproject.toml")
    if shown.returncode != 0:
        return {}
    try:
        settings = tomllib.loads(shown.stdout.decode("utf-8"))
    except (UnicodeDecodeError, tomllib.TOMLDecodeError):
        return {}
    return settings


def table_in(settings: dict[str, Any], *keys: str) -> dict[str, Any]:
    """The table that the keys lead to, or an empty one when any is missing."""
    current: Any = settings
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return {}
        current = current[key]
    if not isinstance(current, dict):
        return {}
    return current


def lacks_an_extra(settings: dict[str, Any], extras: list[str]) -> bool:
    defined = table_in(settings, "project", "optional-dependencies")
    return any(extra not in defined for extra in extras)


def warning_filters(settings: dict[str, Any]) -> list[str]:
    """pytest's `filterwarnings`: a list in `pyproject.toml`, or the lines of
    one string."""
    pytest_settings = table_in(settings, "tool", "pytest", "ini_options")
    filters = pytest_settings.get("filterwarnings", [])
    if isinstance(filters, str):
        return filters.splitlines()
    return [str(entry) for entry in filters]


def ignores_include_as_error(settings: dict[str, Any]) -> bool:
    has_include = "include" in table_in(settings, "tool", "coverage", "run")
    filters = [entry.strip() for entry in warning_filters(settings)]
    return has_include and "error" in filters


def holds_tracker(clone: str, commit: str) -> bool:
    found = git(clone, "grep", "-q", "-F", TRACKER, commit, "--", "tests")
    return found.returncode == 0


def cause_at_m(clone: PilotClone, m: str) -> str:
    """The first cause that M holds, of those that git alone finds there."""
    if not has_lock_file(clone.path, m):
        return NO_LOCK_FILE
    settings = settings_at(clone.path, m)
    if lacks_an_extra(settings, clone.extras):
        return EXTRA_NOT_DEFINED
    if ignores_include_as_error(settings):
        return INCLUDE_AS_ERROR
    if holds_tracker(clone.path, m):
        return SQLITE_TRACKER
    return NO_CAUSE


def cause_of(clone: PilotClone, run: dict[str, str]) -> str:
    """The run's cause, with its base commit and M found as the harness finds
    them."""
    if not checkout.has_commit(clone.path, run["head"]):
        return HEAD_NOT_IN_CLONE
    base = checkout.base_commit(clone.path, clone.branch, run["run_started"])
    if base is None:
        return NO_BASE_COMMIT
    m = checkout.merge_base(clone.path, base, run["head"])
    if m is None:
        return NO_COMMON_HISTORY
    if m not in clone.causes_by_m:
        clone.causes_by_m[m] = cause_at_m(clone, m)
    return clone.causes_by_m[m]


def counts_by_cause(clone: PilotClone, runs: list[dict[str, str]]) -> dict[str, Any]:
    """How many of the runs have each cause, and when the first and the last of
    them started."""
    starts_by_cause: dict[str, list[str]] = {}
    for run in runs:
        cause = cause_of(clone, run)
        starts_by_cause.setdefault(cause, []).append(run["run_started"])
    by_cause: dict[str, Any] = {}
    for cause in CAUSES:
        starts = starts_by_cause.get(cause, [])
        if starts:
            by_cause[cause] = {
                "count": len(starts),
                "first_run_started": min(starts),
                "last_run_started": max(starts),
            }
    return {"count": len(runs), "by_cause": by_cause}


def kept_out_of(counts: dict[str, Any]) -> int:
    """How many of the counted pull requests the draw keeps out."""
    total = 0
    for cause in KEPT_OUT:
        if cause in counts["by_cause"]:
            total += counts["by_cause"][cause]["count"]
    return total


def pilot_report(project: str, folder: str, clone: PilotClone) -> dict[str, Any]:
    population = counts_by_cause(clone, population_of(folder, project))
    population["left_to_draw"] = population["count"] - kept_out_of(population)
    rows = rows_of(Path(f"{folder}/{project}-red-runs.csv"))
    return {
        "project": project,
        "extras_asked": clone.extras,
        "population": population,
        "csv": counts_by_cause(clone, rows),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--clones", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()
    report: dict[str, Any] = {"pilots": []}
    for project, (folder, _package) in PILOTS.items():
        pilot = read_pilot(f"{folder}/pilots/{project}.toml")
        clone = PilotClone(
            path=str((arguments.clones / project).resolve()),
            branch=pilot.base_branch,
            extras=asked_extras(pilot),
        )
        report["pilots"].append(pilot_report(project, folder, clone))
        sys.stderr.write(f"{project}: counted\n")
    text = json.dumps(report, indent=1) + "\n"
    arguments.out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
