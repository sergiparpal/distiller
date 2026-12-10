# ruff: noqa: INP001
"""Evaluates Slice 4's kept inputs again, by the rules of
notes/2026-12-10-paired-copy-check.md.

For each pilot's log in the replay's work directory, every tool step that
ended with exit 0 or 3 runs again, in the log's order, with the step's own
inputs, the clone among them, but a new record file, by `tool.evaluate` and
the checkout of the tool given. The kept inputs and the clone are enough to
evaluate again when the new record file is, byte for byte, the replay's. Run
from the repository's root:
    PYTHONPATH=src .venv/bin/python notes/fifth-bet/evaluate_again.py
    --replay <the replay's work directory> --tool <checkout of the tool>
    --again <directory outside the repository> --out <JSON file>
"""

import argparse
import json
import sys
from itertools import zip_longest
from pathlib import Path
from typing import Any

from replay import tool
from replay.steps import ToolInputs

PROJECTS = ("gdsfactory", "maigret", "python-sdk", "wemake-python-styleguide")
# The tool's exit codes after which the record file holds the run's record:
# appended, or, for a rejected run, found there already.
RECORD_IN_FILE = (0, 3)


def log(message: str) -> None:
    sys.stderr.write(f"{message}\n")
    sys.stderr.flush()


def is_tool_step(entry: dict[str, Any]) -> bool:
    return (
        entry.get("event") == "step"
        and entry.get("step") == "tool"
        and entry.get("exit_code") in RECORD_IN_FILE
    )


def tool_steps(log_file: Path) -> list[dict[str, Any]]:
    """The log's tool steps that ended with exit 0 or 3, in the log's order."""
    with log_file.open(encoding="utf-8") as file:
        entries = [json.loads(line) for line in file]
    return [entry for entry in entries if is_tool_step(entry)]


def inputs_into(logged: dict[str, Any], records: Path) -> ToolInputs:
    """The step's own inputs, with the new record file in place of the
    replay's."""
    return ToolInputs(
        pull_request=logged["pull_request"],
        head=logged["head"],
        base=logged["base"],
        m=logged["m"],
        coverage_file=logged["coverage_file"],
        junit_file=logged["junit_file"],
        rerun_file=logged["rerun_file"],
        floor_config=logged["floor_config"],
        records=str(records),
        checkout=logged["checkout"],
    )


def lines_differing(first: bytes, second: bytes) -> int:
    pairs = zip_longest(first.split(b"\n"), second.split(b"\n"))
    return sum(1 for one, other in pairs if one != other)


def evaluate_again(
    project: str, replay: Path, tool_checkout: str, again: Path
) -> dict[str, Any]:
    records = again / f"{project}.jsonl"
    if records.exists():
        message = f"{records} exists: evaluating again needs a new record file"
        raise FileExistsError(message)
    steps = tool_steps(replay / f"{project}.log")
    same_exit_code = 0
    for step in steps:
        ran = tool.evaluate(tool_checkout, inputs_into(step["inputs"], records))
        if ran.exit_code == step["exit_code"]:
            same_exit_code += 1
    original = (replay / "records" / f"{project}.jsonl").read_bytes()
    new = records.read_bytes() if records.is_file() else b""
    result = {
        "project": project,
        "tool_steps": len(steps),
        "same_exit_code": same_exit_code,
        "records_in_replay": original.count(b"\n"),
        "records_again": new.count(b"\n"),
        "lines_differing": lines_differing(original, new),
        "same_bytes": new == original,
    }
    log(f"{project}: {result}")
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", type=Path, required=True)
    parser.add_argument("--tool", type=Path, required=True)
    parser.add_argument("--again", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()
    again = arguments.again.resolve()
    again.mkdir(parents=True, exist_ok=True)
    replay = arguments.replay.resolve()
    tool_checkout = str(arguments.tool.resolve())
    results = [
        evaluate_again(project, replay, tool_checkout, again) for project in PROJECTS
    ]
    text = json.dumps({"projects": results}, indent=1) + "\n"
    arguments.out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
