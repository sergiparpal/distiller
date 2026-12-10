# ruff: noqa: INP001
"""The check of the paired evaluation's copy, by the rules of
notes/2026-12-10-paired-copy-check.md (D-043, decision 3).

For one of the fifth bet's pilots, at the Ms of its CSV's oldest and newest
rows whose head the clone holds, it records the coverage three times, each in a
worktree and an environment of its own, by the harness's own modules: A1 with
the package as its source, B with `.`, and A2 with the package again. B' is the
copy of B that package_copy.py makes. Of A1, A2 and B' it works out the Terms
of Slice 1 with coverage's own API, not with the tool's code, and it gives the
tool each of them as its coverage, with the same other inputs. A recording
that a run of this script made before it stopped is read from its folder, not
made again. Run from the repository's root:
    PYTHONPATH=src .venv/bin/python notes/fifth-bet/check_copy.py
    --project <name> --clone <clone> --tool <checkout of the tool>
    --work <directory outside the repository> --out <JSON file>
"""

import argparse
import csv
import dataclasses
import json
import sys
from pathlib import Path
from typing import Any

from coverage import CoverageData
from coverage.exceptions import CoverageException
from package_copy import files_in_tree, make_package_copy, repository_path

from replay import checkout, environment, suite, tool
from replay.pilot import Pilot, read_pilot
from replay.steps import StepResult, ToolInputs

# Each pilot's folder of D-024's checks, which holds its configuration, its CSV
# and its checks, and its package's directory in its tree.
PILOTS = {
    "EvoScientist": ("notes/pilot-search", "EvoScientist"),
    "academic-commercialization-agent": (
        "notes/pilot-search/500-999",
        "src/academic_agent",
    ),
    "clangen": ("notes/pilot-search/250-499", "scripts"),
    "genai-prices": ("notes/pilot-search/250-499", "packages/python/genai_prices"),
    "kitaru": ("notes/pilot-search/250-499", "src/kitaru"),
}
LABELS = ("A1", "B", "A2")
REFERENCES = ("A1", "A2")
TEST_PHASES = ("setup", "run", "teardown")
EXAMPLES = 10
TAIL_CHARACTERS = 2000


@dataclasses.dataclass(frozen=True)
class Check:
    """What every step of one pilot's check takes."""

    pilot: Pilot  # with the tests that D-024's rule deselected
    package: str
    clone: str
    tool_checkout: str
    work: Path  # the pilot's folder in the work directory


@dataclasses.dataclass(frozen=True)
class RunAtM:
    """A CSV row's run, with its base commit and M as the harness finds them."""

    pull_request: int
    run_id: str
    head: str
    base: str
    m: str


@dataclasses.dataclass(frozen=True)
class Terms:
    """Slice 1's Terms of one coverage file: the row of each test that has one,
    by node id, the columns and the import-only files."""

    rows: dict[str, frozenset[str]]
    columns: frozenset[str]
    import_only: frozenset[str]
    measured_files: int


def log(message: str) -> None:
    sys.stderr.write(f"{message}\n")
    sys.stderr.flush()


def rows_of(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    return sorted(rows, key=lambda row: (row["run_started"], row["run_id"]))


def rows_in_clone(rows: list[dict[str, str]], clone: str) -> list[dict[str, str]]:
    return [row for row in rows if checkout.has_commit(clone, row["head"])]


def deselected_tests(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as file:
        return json.load(file)["deselected"]


def with_deselected(pilot: Pilot, tests: list[str]) -> Pilot:
    options = list(pilot.pytest)
    for test in tests:
        options += ["--deselect", test]
    return dataclasses.replace(pilot, pytest=tuple(options))


def run_at_m(clone: str, branch: str, row: dict[str, str]) -> RunAtM | None:
    """The row's run with its base commit and M, or None when the branch has
    no commit before the run started or no common history with the head."""
    base = checkout.base_commit(clone, branch, row["run_started"])
    if base is None:
        return None
    m = checkout.merge_base(clone, base, row["head"])
    if m is None:
        return None
    return RunAtM(int(row["pull_request"]), row["run_id"], row["head"], base, m)


def tail_of(step: StepResult) -> str:
    """The end of what a step printed, with the home written as `~`, so that no
    user name in a local path reaches the repository."""
    return step.output.replace(str(Path.home()), "~")[-TAIL_CHARACTERS:]


def recording_of(check: Check, run: RunAtM, label: str) -> dict[str, Any]:
    """The recording with that label at the run's M: made now, in a worktree
    and an environment of its own, or read from its folder when a run of this
    script already made it."""
    folder = check.work / run.run_id / label
    summary = folder / "recording.json"
    if summary.is_file():
        return json.loads(summary.read_text(encoding="utf-8"))
    folder.mkdir(parents=True)
    source = "." if label == "B" else check.pilot.coverage_source
    pilot = dataclasses.replace(check.pilot, coverage_source=source)
    worktree = str(folder / "m")
    checkout.add_worktree(check.clone, run.m, worktree)
    try:
        result = build_and_record(pilot, worktree, folder)
    finally:
        checkout.remove_worktree(check.clone, worktree)
    summary.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    log(
        f"{run.run_id} {label}: build {result['build']}, "
        f"exit {result.get('exit_code')}, {result.get('seconds')} s"
    )
    return result


def build_and_record(pilot: Pilot, worktree: str, folder: Path) -> dict[str, Any]:
    """Builds the worktree's environment with Rule 4's plugins and records the
    coverage at M into the folder, as the replay does; what each step printed
    is kept in the folder too."""
    result: dict[str, Any] = {"source": pilot.coverage_source}
    built = environment.build(pilot, worktree, for_coverage=True)
    (folder / "build-output.txt").write_text(built.output, encoding="utf-8")
    result["build"] = built.exit_code
    result["build_seconds"] = round(built.seconds)
    if built.exit_code != 0:
        result["output_tail"] = tail_of(built)
        return result
    ran = suite.record_coverage(
        pilot,
        worktree,
        str(folder),
        str(folder / "m.coverage"),
        str(folder / "junit-m.xml"),
    )
    (folder / "record-output.txt").write_text(ran.output, encoding="utf-8")
    result["exit_code"] = ran.exit_code
    result["seconds"] = round(ran.seconds)
    result["failed"] = list(ran.failed)
    if ran.exit_code not in (0, 1):
        result["output_tail"] = tail_of(ran)
    return result


def is_coverage_data(coverage_file: Path) -> bool:
    """Whether the file is a coverage data file as the SPEC's Terms define one:
    coverage reads it without an error and it lists at least one measured
    file."""
    if not coverage_file.is_file():
        return False
    data = CoverageData(basename=str(coverage_file))
    try:
        data.read()
    except CoverageException:
        return False
    return bool(data.measured_files())


def failed(recording: dict[str, Any], coverage_file: Path) -> bool:
    """Whether the recording failed: its environment not built, pytest ended
    with an exit code other than 0 or 1, or no coverage data file left."""
    if recording["build"] != 0:
        return True
    if recording["exit_code"] not in (0, 1):
        return True
    return not is_coverage_data(coverage_file)


def node_id_of(context: str) -> str | None:
    """The node id of a test context, split at its last `|`, or None for any
    other context, which is outside any test."""
    node_id, bar, phase = context.rpartition("|")
    if bar and phase in TEST_PHASES:
        return node_id
    return None


def contexts_of(data: CoverageData, recorded: str) -> set[str]:
    """Every context in which at least one line of the file was recorded."""
    contexts: set[str] = set()
    for line_contexts in data.contexts_by_lineno(recorded).values():
        contexts.update(line_contexts)
    return contexts


def add_to_rows(rows: dict[str, set[str]], path: str, contexts: set[str]) -> None:
    """Puts the repository file in the row of each test among the contexts."""
    for context in contexts:
        node_id = node_id_of(context)
        if node_id is not None:
            rows.setdefault(node_id, set()).add(path)


def terms_of(coverage_file: Path, tree: set[str]) -> Terms:
    data = CoverageData(basename=str(coverage_file))
    data.read()
    rows: dict[str, set[str]] = {}
    files_with_lines: set[str] = set()
    for recorded in sorted(data.measured_files()):
        path = repository_path(recorded, tree)
        if path is None:
            continue
        contexts = contexts_of(data, recorded)
        if contexts:
            files_with_lines.add(path)
            add_to_rows(rows, path, contexts)
    columns: set[str] = set()
    for files in rows.values():
        columns.update(files)
    return Terms(
        rows={node_id: frozenset(files) for node_id, files in rows.items()},
        columns=frozenset(columns),
        import_only=frozenset(files_with_lines - columns),
        measured_files=len(data.measured_files()),
    )


def counts_of(terms: Terms) -> dict[str, int]:
    return {
        "measured_files": terms.measured_files,
        "tests_with_row": len(terms.rows),
        "columns": len(terms.columns),
        "import_only": len(terms.import_only),
    }


def differs_from_every(value: object, others: list[object]) -> bool:
    return all(value != other for other in others)


def tests_apart(copy: Terms, references: list[Terms]) -> list[str]:
    """The node ids whose row in the copy differs from their row in every
    reference; a test with no row in one of them has a row that differs."""
    node_ids = set(copy.rows)
    for reference in references:
        node_ids.update(reference.rows)
    return [
        node_id
        for node_id in sorted(node_ids)
        if differs_from_every(
            copy.rows.get(node_id),
            [reference.rows.get(node_id) for reference in references],
        )
    ]


def files_apart(copy: frozenset[str], references: list[frozenset[str]]) -> list[str]:
    """The files in the copy's set and in no reference's, or in every
    reference's and not in the copy's."""
    paths = set(copy)
    for files in references:
        paths.update(files)
    return [
        path
        for path in sorted(paths)
        if differs_from_every(path in copy, [path in files for files in references])
    ]


def apart(copy: Terms, references: list[Terms]) -> dict[str, Any]:
    """The tests, the columns and the import-only files that set the copy apart
    from every reference: how many, and the first of each."""
    tests = tests_apart(copy, references)
    columns = files_apart(copy.columns, [terms.columns for terms in references])
    import_only = files_apart(
        copy.import_only, [terms.import_only for terms in references]
    )
    return {
        "tests": len(tests),
        "test_examples": tests[:EXAMPLES],
        "columns": len(columns),
        "column_examples": columns[:EXAMPLES],
        "import_only": len(import_only),
        "import_only_examples": import_only[:EXAMPLES],
    }


def tool_record(
    check: Check, run: RunAtM, coverage_file: Path, junit_file: Path
) -> dict[str, Any]:
    """The tool's record of the run with that coverage file, appended to a
    record file of its own beside it."""
    records = coverage_file.with_name(f"{coverage_file.name}-records.jsonl")
    records.unlink(missing_ok=True)
    inputs = ToolInputs(
        pull_request=run.pull_request,
        head=run.head,
        base=run.base,
        m=run.m,
        coverage_file=str(coverage_file),
        junit_file=str(junit_file),
        rerun_file=None,
        floor_config=check.pilot.floor_config,
        records=str(records),
        checkout=check.clone,
    )
    ran = tool.evaluate(check.tool_checkout, inputs)
    text = records.read_text(encoding="utf-8") if records.is_file() else ""
    return {"exit_code": ran.exit_code, "record": text}


def tool_reading(
    check: Check, run: RunAtM, coverages: dict[str, Path], junit_file: Path
) -> dict[str, Any]:
    """The tool's record with each coverage file, and whether the copy's
    differs from the line that the references' records are, or None when they
    are not one line."""
    reading = {
        label: tool_record(check, run, coverage_file, junit_file)
        for label, coverage_file in coverages.items()
    }
    lines = {reading[label]["record"] for label in coverages if label != "copy"}
    copy_apart = None
    if len(lines) == 1:
        copy_apart = reading["copy"]["record"] not in lines
    return {"records": reading, "copy_apart": copy_apart}


def verdict_of(comparison: dict[str, Any]) -> str:
    rule = comparison["apart"]
    if rule["tests"] or rule["columns"] or rule["import_only"]:
        return "does not hold"
    if comparison["tool"]["copy_apart"]:
        return "does not hold"
    return "holds"


def compare(check: Check, run: RunAtM, references: list[str]) -> dict[str, Any]:
    """B' made from B, and the Terms and the tool's records of B' and of the
    references, compared by the rules."""
    folder = check.work / run.run_id
    tree = files_in_tree(check.clone, run.m)
    copy_file = folder / "B" / "m-package.coverage"
    purged = make_package_copy(
        str(folder / "B" / "m.coverage"), str(copy_file), check.package, tree
    )
    coverages = {label: folder / label / "m.coverage" for label in references}
    coverages["copy"] = copy_file
    terms = {label: terms_of(path, tree) for label, path in coverages.items()}
    comparison: dict[str, Any] = {
        "purged_files": purged,
        "terms": {label: counts_of(terms[label]) for label in terms},
        "between": {
            f"copy and {label}": apart(terms["copy"], [terms[label]])
            for label in references
        },
        "apart": apart(terms["copy"], [terms[label] for label in references]),
    }
    if len(references) == len(REFERENCES):
        comparison["between"]["A2 and A1"] = apart(terms["A2"], [terms["A1"]])
    junit_file = folder / references[0] / "junit-m.xml"
    comparison["tool"] = tool_reading(check, run, coverages, junit_file)
    comparison["verdict"] = verdict_of(comparison)
    return comparison


def check_at(check: Check, row: dict[str, str]) -> dict[str, Any]:
    run = run_at_m(check.clone, check.pilot.base_branch, row)
    if run is None:
        return {"run_id": row["run_id"], "verdict": "not checked: no M"}
    result: dict[str, Any] = dataclasses.asdict(run)
    recordings = {label: recording_of(check, run, label) for label in LABELS}
    folder = check.work / run.run_id
    failures = {
        label: failed(recordings[label], folder / label / "m.coverage")
        for label in LABELS
    }
    result["recordings"] = recordings
    result["failed"] = failures
    references = [label for label in REFERENCES if not failures[label]]
    if not references:
        result["verdict"] = "not checked: A1 and A2 failed"
    elif failures["B"]:
        result["verdict"] = "does not hold"
    else:
        result.update(compare(check, run, references))
    log(f"{run.run_id}: {result['verdict']}")
    return result


def write_report(path: Path, report: dict[str, Any]) -> None:
    path.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True, choices=sorted(PILOTS))
    parser.add_argument("--clone", type=Path, required=True)
    parser.add_argument("--tool", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()
    project = arguments.project
    folder, package = PILOTS[project]
    clone = str(arguments.clone.resolve())
    tests = deselected_tests(Path(f"{folder}/{project}-feasibility.json"))
    check = Check(
        pilot=with_deselected(read_pilot(f"{folder}/pilots/{project}.toml"), tests),
        package=package,
        clone=clone,
        tool_checkout=str(arguments.tool.resolve()),
        work=arguments.work.resolve() / project,
    )
    rows = rows_in_clone(rows_of(Path(f"{folder}/{project}-red-runs.csv")), clone)
    report: dict[str, Any] = {
        "project": project,
        "package": package,
        "deselected": len(tests),
        "ms": [],
    }
    for row in (rows[0], rows[-1]):
        report["ms"].append(check_at(check, row))
        write_report(arguments.out, report)
    holding = sum(1 for at_m in report["ms"] if at_m["verdict"] == "holds")
    log(f"done: the copy holds at {holding} of {len(report['ms'])} Ms")


if __name__ == "__main__":
    main()
