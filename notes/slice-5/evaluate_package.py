# ruff: noqa: INP001
"""The paired evaluation: evaluates a pilot's kept inputs again with its
package's column (D-043, decision 3; D-047).

For the pilot's log in a replay's work directory, every tool step that ended
with exit 0 or 3 runs again, in the log's order, by `tool.evaluate` and the
checkout of the tool given, with the step's own inputs but two. In place of the
coverage at M, the tool reads the copy of it that
`notes/fifth-bet/package_copy.py` cuts to the pilot's package, the one that
`notes/fifth-bet/check_copy.py` holds. In place of the replay's record file, it
appends to the pilot's record file of the package's column,
`<work>/records-package/<project>.jsonl`. Each copy is deleted once the tool has
read it: the kept coverage, which nothing here changes, gives it again.

The record file is written in a temporary folder, and goes to its place only
once every step has run and its runs are, line by line, those of the replay's
own record file, so that a script that stops leaves nothing there. A record file
that already holds records stops the script before any step: the tool appends
nothing for a run that it finds in the file, with exit 0, so the file could end
with the records of two evaluations. Run from the repository's root:

    PYTHONPATH=src:notes/fifth-bet .venv/bin/python
    notes/slice-5/evaluate_package.py --project <name>
    --work <the replay's work directory> --tool <checkout of the tool>
    [--records <another folder for the record file>]

With --no-copy, which needs --records, the tool reads the kept coverage itself,
for any pilot, and gives the replay's own records again: that checks this script
on a replay that is done, as Slice 4's.
"""

import argparse
import dataclasses
import json
import shutil
import tempfile
from pathlib import Path
from typing import Any

from check_copy import PILOTS
from evaluate_again import RECORD_IN_FILE, inputs_into, log, tool_steps
from package_copy import files_in_tree, make_package_copy

from replay import tool
from replay.steps import ToolInputs


def cut_to_package(
    inputs: ToolInputs, package: str, folder: str
) -> tuple[ToolInputs, int]:
    """The same inputs with, as their coverage, a copy made in the folder that
    keeps the package's files alone; and how many measured files it purged."""
    copy_file = str(Path(folder) / "m-package.coverage")
    tree = files_in_tree(inputs.checkout, inputs.m)
    purged = make_package_copy(inputs.coverage_file, copy_file, package, tree)
    return dataclasses.replace(inputs, coverage_file=copy_file), purged


def run_tool(tool_checkout: str, inputs: ToolInputs) -> int:
    """The tool's exit code, 0 or 3; any other stops the script, since the tool
    then appended no record."""
    ran = tool.evaluate(tool_checkout, inputs)
    if ran.exit_code not in RECORD_IN_FILE:
        message = f"exit {ran.exit_code} at #{inputs.pull_request}:\n{ran.output}"
        raise RuntimeError(message)
    return ran.exit_code


def evaluate_steps(
    steps: list[dict[str, Any]], package: str | None, tool_checkout: str, records: Path
) -> dict[str, int]:
    """Evaluates each step again into the record file, with the package's copy
    or, with no package, with the kept coverage itself; returns the counts to
    print, none of them a figure of the selector."""
    same_exit_code = 0
    purged_nothing = 0
    for step in steps:
        inputs = inputs_into(step["inputs"], records)
        with tempfile.TemporaryDirectory() as folder:
            if package is not None:
                inputs, purged = cut_to_package(inputs, package, folder)
                if purged == 0:
                    purged_nothing += 1
            exit_code = run_tool(tool_checkout, inputs)
        if exit_code == step["exit_code"]:
            same_exit_code += 1
    counts = {"tool_steps": len(steps), "same_exit_code": same_exit_code}
    if package is not None:
        counts["copies_that_purged_nothing"] = purged_nothing
    return counts


def runs_in(records: Path) -> list[tuple[int, str, str | None]]:
    """The run of each record, its pull request and its key, in the file's
    order; none for a file that does not exist, which the tool takes as empty."""
    if not records.is_file():
        return []
    with records.open(encoding="utf-8") as file:
        parsed = [json.loads(line) for line in file]
    return [(record["pr"], record["head"], record["junit_sha256"]) for record in parsed]


def evaluate_package(
    project: str, package: str | None, work: Path, tool_checkout: str, folder: Path
) -> dict[str, int]:
    """Evaluates the pilot's log again and puts its record file in the folder,
    once its runs are the replay's."""
    place = folder / f"{project}.jsonl"
    if place.exists() and place.stat().st_size > 0:
        message = f"{place} holds records: evaluating again needs an empty file"
        raise FileExistsError(message)
    steps = tool_steps(work / f"{project}.log")
    with tempfile.TemporaryDirectory() as temporary:
        records = Path(temporary) / place.name
        counts = evaluate_steps(steps, package, tool_checkout, records)
        if runs_in(records) != runs_in(work / "records" / place.name):
            message = f"{project}: the runs evaluated again are not the replay's"
            raise ValueError(message)
        if records.is_file():
            folder.mkdir(parents=True, exist_ok=True)
            shutil.move(records, place)
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--tool", type=Path, required=True)
    parser.add_argument("--records", type=Path)
    parser.add_argument("--no-copy", action="store_true")
    arguments = parser.parse_args()
    project = arguments.project
    work = arguments.work.resolve()
    if arguments.no_copy:
        if arguments.records is None:
            parser.error("--no-copy needs --records: its records are not the package's")
        package = None
    elif project in PILOTS:
        package = PILOTS[project][1]
    else:
        parser.error(f"no package for {project}: the pilots are {', '.join(PILOTS)}")
    folder = (arguments.records or work / "records-package").resolve()
    tool_checkout = str(arguments.tool.resolve())
    counts = evaluate_package(project, package, work, tool_checkout, folder)
    log(f"{project}: {counts}")


if __name__ == "__main__":
    main()
