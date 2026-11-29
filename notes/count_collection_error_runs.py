# ruff: noqa: INP001
"""Count the failed tests beside the collection errors of Slice 3's runs.

It counts, reading only, the runs that Slice 3's replay rejected for
`collection-error`, by the rule of `notes/2026-11-29-collection-error-runs-count.md`
(note 112 of `TASKS.md`). Run it from the repository's root with the project's
Python, which has defusedxml:

    .venv/bin/python -I notes/count_collection_error_runs.py known
    .venv/bin/python -I notes/count_collection_error_runs.py others

`known` counts the 15 runs that `notes/2026-11-28-rejected-junit-check.md` read
and lists what differs from that note; `others` counts the other 49. Each writes
one JSON object on stdout. Nothing is run: no suite and no tool.
"""

import hashlib
import json
import sys
from dataclasses import dataclass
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
ALL_RUNS = 64

# The 15 runs that notes/2026-11-28-rejected-junit-check.md read, each with the
# number of modules that its table gives as collection errors.
KNOWN_MODULES = {
    ("electricitymaps-contrib", 8897): 89,
    ("pydantic", 14189): 1,
    ("zha-device-handlers", 5324): 51,
    ("zha-device-handlers", 5456): 54,
    ("zha-device-handlers", 5480): 54,
    ("zha-device-handlers", 5482): 54,
    ("zha-device-handlers", 5483): 54,
    ("zha-device-handlers", 5201): 52,
    ("zha-device-handlers", 5548): 1,
    ("zha-device-handlers", 5273): 55,
    ("zha-device-handlers", 5410): 54,
    ("zha-device-handlers", 5685): 57,
    ("zha-device-handlers", 5293): 57,
    ("zha-device-handlers", 5734): 63,
    ("zha-device-handlers", 5760): 63,
}
KNOWN_TOTAL_MODULES = 759
# The one run of the 15 with failed tests beside its collection errors.
RUN_WITH_FAILURES = ("zha-device-handlers", 5685)
ITS_FAILURES = 10
ITS_MODULE = "tests.test_tuya_spm01v2"

NO_FAILURE = "no failure beside"
ALL_DISCARDED = "all discarded"
RED_BESIDE = "red beside"

Pair = tuple[str, str]


class NotCountedError(Exception):
    """A run whose files the rule cannot count, with why."""


@dataclass(frozen=True)
class Run:
    pilot: str
    pull_request: int
    junit_sha256: str


@dataclass
class FullRun:
    modules: set[str]
    tests: set[Pair]
    failed: set[Pair]
    listed: list[str]


@dataclass
class Count:
    pilot: str
    pull_request: int
    modules: int
    tests: int
    failed: list[Pair]
    discarded: int
    standing: list[Pair]
    rerun: str
    listed: list[str]
    run_class: str


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def is_collection_error_rejection(record: dict[str, object]) -> bool:
    return (
        record.get("verdict") == "rejected"
        and record.get("reason") == "collection-error"
        and record.get("input") == "junit"
    )


def rejected_runs() -> list[Run]:
    """The records rejected for collection-error, from the copies in notes/."""
    runs: list[Run] = []
    for pilot in PILOTS:
        path = NOTES / f"2026-11-27-slice-3-records-{pilot}.jsonl"
        for line in read_lines(path):
            record = json.loads(line)
            if is_collection_error_rejection(record):
                run = Run(pilot, int(record["pr"]), str(record["junit_sha256"]))
                runs.append(run)
    return runs


def runs_to_count(which: str) -> list[Run]:
    known: list[Run] = []
    others: list[Run] = []
    for run in rejected_runs():
        if (run.pilot, run.pull_request) in KNOWN_MODULES:
            known.append(run)
        else:
            others.append(run)
    if len(known) + len(others) != ALL_RUNS or len(known) != len(KNOWN_MODULES):
        message = f"{len(known)} known and {len(others)} other runs, not 15 and 49"
        raise SystemExit(message)
    if which == "known":
        return known
    return others


def tool_steps(pilot: str) -> dict[int, list[dict[str, object]]]:
    """The `inputs` of each tool step of the pilot's log, by pull request."""
    steps: dict[int, list[dict[str, object]]] = {}
    for line in read_lines(WORK / f"{pilot}.log"):
        entry = json.loads(line)
        if entry.get("event") == "step" and entry.get("step") == "tool":
            number = int(entry["pull_request"])
            if number not in steps:
                steps[number] = []
            steps[number].append(entry["inputs"])
    return steps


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
        full_run.listed.append(f"test case with no classname or name: {name!r}")
        return
    if classname == "pytest" and name == "internal":
        full_run.listed.append("pytest's internal error")
        return
    if is_collection_error(case):
        full_run.modules.add(name)
        return
    pair = (classname, name)
    full_run.tests.add(pair)
    if has_failure_or_error(case):
        full_run.failed.add(pair)


def read_full_run(path: Path) -> FullRun:
    full_run = FullRun(modules=set(), tests=set(), failed=set(), listed=[])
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
        message = f"its rerun file is missing: {rerun}"
        raise NotCountedError(message)
    try:
        passes = passes_in_rerun(rerun)
    except (ParseError, DefusedXmlException):
        return set(), "not parsed"
    return passes, "read"


def class_of(failed: set[Pair], standing: set[Pair]) -> str:
    if not failed:
        return NO_FAILURE
    if not standing:
        return ALL_DISCARDED
    return RED_BESIDE


def count_run(run: Run, inputs: list[dict[str, object]]) -> Count:
    junit, rerun = files_of(run, inputs)
    full_run = read_full_run(junit)
    passes, rerun_read = rerun_passes(rerun)
    discarded = full_run.failed & passes
    standing = full_run.failed - discarded
    return Count(
        pilot=run.pilot,
        pull_request=run.pull_request,
        modules=len(full_run.modules),
        tests=len(full_run.tests),
        failed=sorted(full_run.failed),
        discarded=len(discarded),
        standing=sorted(standing),
        rerun=rerun_read,
        listed=full_run.listed,
        run_class=class_of(full_run.failed, standing),
    )


def count_runs(runs: list[Run]) -> tuple[list[Count], list[str]]:
    counts: list[Count] = []
    not_counted: list[str] = []
    steps_by_pilot: dict[str, dict[int, list[dict[str, object]]]] = {}
    for run in runs:
        if run.pilot not in steps_by_pilot:
            steps_by_pilot[run.pilot] = tool_steps(run.pilot)
        inputs = steps_by_pilot[run.pilot].get(run.pull_request, [])
        try:
            counts.append(count_run(run, inputs))
        except NotCountedError as problem:
            not_counted.append(f"{run.pilot} #{run.pull_request}: {problem}")
    return counts, not_counted


def in_module(classname: str, module: str) -> bool:
    return classname == module or classname.startswith(module + ".")


def failure_differences(count: Count) -> list[str]:
    """What differs from the note in a known run's failed tests beside."""
    run = f"{count.pilot} #{count.pull_request}"
    if (count.pilot, count.pull_request) != RUN_WITH_FAILURES:
        if count.failed:
            return [f"{run}: {len(count.failed)} failed tests beside, not 0"]
        return []
    differences: list[str] = []
    if len(count.failed) != ITS_FAILURES:
        differences.append(f"{run}: {len(count.failed)} failed, not {ITS_FAILURES}")
    for classname, name in count.failed:
        if not in_module(classname, ITS_MODULE):
            differences.append(f"{run}: failed outside {ITS_MODULE}: {name}")
    return differences


def known_differences(counts: list[Count], not_counted: list[str]) -> list[str]:
    """What differs from notes/2026-11-28-rejected-junit-check.md, if anything."""
    differences = list(not_counted)
    total = 0
    for count in counts:
        total += count.modules
        expected = KNOWN_MODULES[(count.pilot, count.pull_request)]
        if count.modules != expected:
            run = f"{count.pilot} #{count.pull_request}"
            differences.append(f"{run}: {count.modules} modules, not {expected}")
        differences.extend(failure_differences(count))
    if total != KNOWN_TOTAL_MODULES:
        differences.append(f"{total} modules in all, not {KNOWN_TOTAL_MODULES}")
    return differences


def empty_totals() -> dict[str, int]:
    return {
        "runs": 0,
        NO_FAILURE: 0,
        ALL_DISCARDED: 0,
        RED_BESIDE: 0,
        "failed": 0,
        "discarded": 0,
        "standing": 0,
    }


def add_to_totals(totals: dict[str, int], count: Count) -> None:
    totals["runs"] += 1
    totals[count.run_class] += 1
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


def standing_by_classname(count: Count) -> dict[str, list[str]]:
    grouped: dict[str, list[str]] = {}
    for classname, name in count.standing:
        if classname not in grouped:
            grouped[classname] = []
        grouped[classname].append(name)
    return grouped


def as_json(count: Count) -> dict[str, object]:
    return {
        "pilot": count.pilot,
        "pull_request": count.pull_request,
        "collection_errors": count.modules,
        "tests_beside": count.tests,
        "failed": len(count.failed),
        "discarded": count.discarded,
        "standing": len(count.standing),
        "class": count.run_class,
        "rerun_file": count.rerun,
        "listed": count.listed,
        "standing_by_classname": standing_by_classname(count),
    }


def main(arguments: list[str]) -> int:
    if arguments not in (["known"], ["others"]):
        sys.stderr.write("usage: count_collection_error_runs.py known|others\n")
        return 2
    which = arguments[0]
    runs = runs_to_count(which)
    counts, not_counted = count_runs(runs)
    result: dict[str, object] = {
        "which": which,
        "runs": len(runs),
        "not_counted": not_counted,
        "totals": totals_of(counts),
        "counts": [as_json(count) for count in counts],
    }
    if which == "known":
        result["differences_from_the_note"] = known_differences(counts, not_counted)
    sys.stdout.write(json.dumps(result, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
