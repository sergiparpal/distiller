# ruff: noqa: INP001
"""Count how many of Slice 3's runs rejected for their coverage at M are red.

It counts, reading only, the 22 runs that Slice 3's replay rejected with
`unusable-input` and `coverage`, by the rule of
`notes/2026-11-29-coverage-rejected-runs-count.md` (note 108 of `TASKS.md`).
The functions that find and parse a run's files are those of
`count_collection_error_runs.py`, copied so that this script runs with `-I`.
Run it from the repository's root with the project's Python, which has
defusedxml:

    .venv/bin/python -I notes/count_coverage_rejected_runs.py evaluated
    .venv/bin/python -I notes/count_coverage_rejected_runs.py rejected

`evaluated` classifies the 372 evaluated records, each from its own files, and
lists each one whose class is not the one that its verdict gives; `rejected`
makes that check again and, only if nothing differs, counts the 22. Each writes
one JSON object on stdout. Nothing is run: no suite and no tool.
"""

import hashlib
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from xml.etree.ElementTree import Element, ParseError

from defusedxml import DefusedXmlException
from defusedxml.ElementTree import fromstring

NOTES = Path(__file__).resolve().parent
WORK = Path.home() / "code" / "distiller-replay" / "slice-3"
PILOTS = (
    "chonkie",
    "click",
    "electricitymaps-contrib",
    "mitmproxy",
    "pydantic",
    "pydantic-settings",
    "rally",
    "verifiers",
    "zha-device-handlers",
)
EVALUATED_RECORDS = 372
# The 22 runs of the rule's table, by pilot.
RULE_RUNS = {
    "pydantic": (12593, 12635, 12660, 12662, 12680, 12692, 12693),
    "pydantic-settings": (
        729,
        749,
        767,
        793,
        807,
        822,
        852,
        862,
        882,
        884,
        893,
        906,
        924,
        940,
        953,
    ),
}
RED_VERDICTS = ("caught", "missed")

RED = "red"
NOT_RED = "not red"
REJECTED_ANYWAY = "rejected anyway"
NOT_COUNTED = "not counted"
CLASSES = (RED, NOT_RED, REJECTED_ANYWAY, NOT_COUNTED)

Pair = tuple[str, str]
Steps = dict[int, list[dict[str, object]]]


class NotCountedError(Exception):
    """A run whose files cannot tell, with why."""


@dataclass(frozen=True)
class Run:
    pilot: str
    pull_request: int
    verdict: str
    junit_sha256: str | None


@dataclass
class PilotLog:
    tool_inputs: Steps
    full_runs: Steps


@dataclass
class FullRun:
    modules: set[str] = field(default_factory=set[str])
    tests: set[Pair] = field(default_factory=set[Pair])
    failed: set[Pair] = field(default_factory=set[Pair])
    problems: list[str] = field(default_factory=list[str])


@dataclass
class Count:
    pilot: str
    pull_request: int
    run_class: str
    tests: int = 0
    failed: list[Pair] = field(default_factory=list[Pair])
    discarded: int = 0
    standing: list[Pair] = field(default_factory=list[Pair])
    collection_errors: int = 0
    rerun: str = "none"
    red_beside: bool = False
    why: list[str] = field(default_factory=list[str])


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def is_coverage_rejection(record: dict[str, object]) -> bool:
    return (
        record.get("verdict") == "rejected"
        and record.get("reason") == "unusable-input"
        and record.get("input") == "coverage"
    )


def is_evaluated(record: dict[str, object]) -> bool:
    return record.get("verdict") != "rejected"


def runs_of(which: str) -> list[Run]:
    """The evaluated records, or the ones rejected for their coverage at M."""
    runs: list[Run] = []
    for pilot in PILOTS:
        path = NOTES / f"2026-11-27-slice-3-records-{pilot}.jsonl"
        for line in read_lines(path):
            record = json.loads(line)
            wanted = is_evaluated(record)
            if which == "rejected":
                wanted = is_coverage_rejection(record)
            if wanted:
                sha = record["junit_sha256"]
                run = Run(pilot, int(record["pr"]), str(record["verdict"]), sha)
                runs.append(run)
    return runs


def check_evaluated_runs(runs: list[Run]) -> None:
    if len(runs) != EVALUATED_RECORDS:
        message = f"{len(runs)} evaluated records, not {EVALUATED_RECORDS}"
        raise SystemExit(message)


def check_rejected_runs(runs: list[Run]) -> None:
    """Stop unless the records give the 22 runs of the rule's table."""
    expected: list[tuple[str, int]] = []
    for pilot, numbers in RULE_RUNS.items():
        expected.extend((pilot, number) for number in numbers)
    found = [(run.pilot, run.pull_request) for run in runs]
    if sorted(found) != sorted(expected):
        message = f"the records give {sorted(found)}, not the rule's 22 runs"
        raise SystemExit(message)


def add_step(steps: Steps, number: int, item: dict[str, object]) -> None:
    if number not in steps:
        steps[number] = []
    steps[number].append(item)


def read_log(pilot: str) -> PilotLog:
    """The inputs of each tool step and each full run step, by pull request."""
    log = PilotLog(tool_inputs={}, full_runs={})
    for line in read_lines(WORK / f"{pilot}.log"):
        entry = json.loads(line)
        if entry.get("event") != "step":
            continue
        number = int(entry["pull_request"])
        if entry.get("step") == "tool":
            add_step(log.tool_inputs, number, entry["inputs"])
        if entry.get("step") == "full run":
            add_step(log.full_runs, number, entry)
    return log


def read_logs() -> dict[str, PilotLog]:
    logs: dict[str, PilotLog] = {}
    for pilot in PILOTS:
        logs[pilot] = read_log(pilot)
    return logs


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files_of(run: Run, inputs: list[dict[str, object]]) -> tuple[Path, Path | None]:
    """The full run's JUnit and the rerun file of the tool step that read them."""
    for step in inputs:
        junit = Path(str(step["junit_file"]))
        if junit.is_file() and sha256_of(junit) == run.junit_sha256:
            rerun = step["rerun_file"]
            if rerun is None:
                return junit, None
            return junit, Path(str(rerun))
    message = "no tool step whose JUnit file has the record's SHA-256"
    raise NotCountedError(message)


def parse(path: Path) -> Element:
    """Parse a JUnit file as the tool does, with no entity resolved."""
    return fromstring(
        path.read_bytes(),
        forbid_dtd=False,
        forbid_entities=True,
        forbid_external=True,
    )


def has_child(case: Element, tag: str) -> bool:
    return case.find(tag) is not None


def has_failure_or_error(case: Element) -> bool:
    return has_child(case, "failure") or has_child(case, "error")


def is_collection_error(case: Element) -> bool:
    if case.get("classname") != "":
        return False
    messages = [error.get("message") for error in case.findall("error")]
    return "collection failure" in messages


def add_test_case(full_run: FullRun, case: Element) -> None:
    classname = case.get("classname")
    name = case.get("name")
    if classname is None or name is None:
        full_run.problems.append(f"a test case with no classname or name: {name!r}")
        return
    if classname == "pytest" and name == "internal":
        full_run.problems.append("pytest's internal error")
        return
    if is_collection_error(case):
        full_run.modules.add(name)
        return
    pair = (classname, name)
    full_run.tests.add(pair)
    if has_failure_or_error(case):
        full_run.failed.add(pair)


def read_full_run(path: Path) -> FullRun:
    full_run = FullRun()
    for case in parse(path).iter("testcase"):
        add_test_case(full_run, case)
    return full_run


def passes_in_rerun(path: Path) -> set[Pair]:
    """The tests that pass in a rerun file: held there, and none of their test
    cases there has a failure, an error or a skipped."""
    held: set[Pair] = set()
    not_passing: set[Pair] = set()
    for case in parse(path).iter("testcase"):
        classname = case.get("classname")
        name = case.get("name")
        if classname is None or name is None:
            continue
        pair = (classname, name)
        held.add(pair)
        if has_failure_or_error(case) or has_child(case, "skipped"):
            not_passing.add(pair)
    return held - not_passing


def rerun_passes(rerun: Path | None) -> tuple[set[Pair], str]:
    """What the rerun file discards, and how it was read."""
    if rerun is None:
        return set(), "none"
    if not rerun.is_file():
        message = f"the rerun file that the step names is missing: {rerun}"
        raise NotCountedError(message)
    try:
        passes = passes_in_rerun(rerun)
    except (ParseError, DefusedXmlException):
        return set(), "not parsed"
    return passes, "read"


def why_rejected_anyway(full_run: FullRun, rerun_read: str) -> list[str]:
    """Why the tool would reject the run even with a usable coverage at M."""
    why: list[str] = []
    if full_run.modules:
        why.append(f"its JUnit holds {len(full_run.modules)} collection errors")
    why.extend(full_run.problems)
    if rerun_read == "not parsed":
        why.append("its rerun file does not parse")
    return why


def class_of(standing: set[Pair], why: list[str]) -> str:
    if why:
        return REJECTED_ANYWAY
    if standing:
        return RED
    return NOT_RED


def count_from_files(run: Run, junit: Path, rerun: Path | None) -> Count:
    try:
        full_run = read_full_run(junit)
    except (ParseError, DefusedXmlException):
        why = ["its JUnit does not parse"]
        return Count(run.pilot, run.pull_request, REJECTED_ANYWAY, why=why)
    passes, rerun_read = rerun_passes(rerun)
    discarded = full_run.failed & passes
    standing = full_run.failed - discarded
    why = why_rejected_anyway(full_run, rerun_read)
    return Count(
        pilot=run.pilot,
        pull_request=run.pull_request,
        run_class=class_of(standing, why),
        tests=len(full_run.tests),
        failed=sorted(full_run.failed),
        discarded=len(discarded),
        standing=sorted(standing),
        collection_errors=len(full_run.modules),
        rerun=rerun_read,
        red_beside=bool(full_run.modules) and bool(standing),
        why=why,
    )


def last_line(output: str) -> str:
    for line in reversed(output.splitlines()):
        if line.strip():
            return line.strip()
    return "(no output)"


def full_run_lines(steps: list[dict[str, object]]) -> list[str]:
    """Each full run step's exit code and its output's last line."""
    if not steps:
        return ["no full run step in the log"]
    lines: list[str] = []
    for step in steps:
        exit_code = step["exit_code"]
        output = last_line(str(step["output"]))
        lines.append(f"full run step: exit code {exit_code}, last line: {output}")
    return lines


def count_with_no_junit(run: Run, log: PilotLog) -> Count:
    why = ["no full-run JUnit that the tool could read: junit_sha256 is null"]
    why.extend(full_run_lines(log.full_runs.get(run.pull_request, [])))
    return Count(run.pilot, run.pull_request, REJECTED_ANYWAY, why=why)


def count_run(run: Run, log: PilotLog) -> Count:
    if run.junit_sha256 is None:
        return count_with_no_junit(run, log)
    try:
        inputs = log.tool_inputs.get(run.pull_request, [])
        junit, rerun = files_of(run, inputs)
        return count_from_files(run, junit, rerun)
    except NotCountedError as problem:
        return Count(run.pilot, run.pull_request, NOT_COUNTED, why=[str(problem)])


def count_runs(runs: list[Run], logs: dict[str, PilotLog]) -> list[Count]:
    return [count_run(run, logs[run.pilot]) for run in runs]


def expected_class(run: Run) -> str:
    if run.verdict in RED_VERDICTS:
        return RED
    return NOT_RED


def evaluated_differences(runs: list[Run], counts: list[Count]) -> list[str]:
    """Each evaluated record whose class is not the one its verdict gives."""
    differences: list[str] = []
    for run, count in zip(runs, counts, strict=True):
        if count.run_class != expected_class(run):
            run_name = f"{run.pilot} #{run.pull_request}"
            difference = f"{run_name}: {run.verdict}, but {count.run_class}"
            differences.append(f"{difference}: {count.why}")
    return differences


def classes_of(counts: list[Count]) -> dict[str, int]:
    classes: dict[str, int] = {}
    for run_class in CLASSES:
        classes[run_class] = 0
    for count in counts:
        classes[count.run_class] += 1
    return classes


def empty_totals() -> dict[str, int]:
    totals = {"runs": 0}
    for run_class in CLASSES:
        totals[run_class] = 0
    totals["red beside"] = 0
    totals["failed"] = 0
    totals["discarded"] = 0
    totals["standing"] = 0
    return totals


def add_to_totals(totals: dict[str, int], count: Count) -> None:
    totals["runs"] += 1
    totals[count.run_class] += 1
    if count.red_beside:
        totals["red beside"] += 1
    totals["failed"] += len(count.failed)
    totals["discarded"] += count.discarded
    totals["standing"] += len(count.standing)


def totals_of(counts: list[Count]) -> dict[str, dict[str, int]]:
    """The totals for each pilot and for all the runs counted."""
    totals: dict[str, dict[str, int]] = {"all": empty_totals()}
    for count in counts:
        if count.pilot not in totals:
            totals[count.pilot] = empty_totals()
        add_to_totals(totals[count.pilot], count)
        add_to_totals(totals["all"], count)
    return totals


def standing_by_classname(count: Count) -> dict[str, int]:
    grouped: dict[str, int] = {}
    for classname, _name in count.standing:
        if classname not in grouped:
            grouped[classname] = 0
        grouped[classname] += 1
    return grouped


def as_json(count: Count) -> dict[str, object]:
    return {
        "pilot": count.pilot,
        "pull_request": count.pull_request,
        "class": count.run_class,
        "tests": count.tests,
        "failed": len(count.failed),
        "discarded": count.discarded,
        "standing": len(count.standing),
        "collection_errors": count.collection_errors,
        "rerun_file": count.rerun,
        "red_beside": count.red_beside,
        "why": count.why,
        "standing_by_classname": standing_by_classname(count),
        "standing_tests": [list(pair) for pair in count.standing],
    }


def count_the_rejected(logs: dict[str, PilotLog]) -> dict[str, object]:
    runs = runs_of("rejected")
    check_rejected_runs(runs)
    counts = count_runs(runs, logs)
    return {
        "runs": len(runs),
        "totals": totals_of(counts),
        "counts": [as_json(count) for count in counts],
    }


def main(arguments: list[str]) -> int:
    if arguments not in (["evaluated"], ["rejected"]):
        sys.stderr.write("usage: count_coverage_rejected_runs.py evaluated|rejected\n")
        return 2
    evaluated = runs_of("evaluated")
    check_evaluated_runs(evaluated)
    logs = read_logs()
    evaluated_counts = count_runs(evaluated, logs)
    differences = evaluated_differences(evaluated, evaluated_counts)
    result: dict[str, object] = {
        "evaluated_records": len(evaluated),
        "evaluated_classes": classes_of(evaluated_counts),
        "differences": differences,
    }
    if arguments == ["rejected"]:
        result["rejected"] = "not read: the evaluated records differ from the rule"
        if not differences:
            result["rejected"] = count_the_rejected(logs)
    sys.stdout.write(json.dumps(result, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
