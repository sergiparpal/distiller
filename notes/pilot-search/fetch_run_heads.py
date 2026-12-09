# ruff: noqa: INP001
"""Keep in a finalist's clone the head of every pull request run that its
<project>-pull-request-runs.json lists, each by a ref of its own,
`refs/runs/<run id>`, as section 6 of notes/2026-12-03-bet-after-next-options.md
kept the heads of the first search's five finalists.

The heads that the clone lacks are fetched from origin by commit id, in one
call; a call that GitHub refuses is split in halves, down to one commit. The
heads still missing are then fetched with their pull requests' `pull/<n>/head`,
the same way. No tag or branch is fetched, and no `refs/window/` ref changes.
Run from the repository's root, once fetch_heads.py has made the clone:
    .venv/bin/python notes/pilot-search/fetch_run_heads.py
    --runs notes/pilot-search/500-999/<project>-pull-request-runs.json
    --clone <directory>
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from fetch_heads import SECONDS_PER_COMMAND, git, has_commit


def fetch_from_origin(clone: Path, refspecs: list[str]) -> None:
    """Fetch the refspecs from origin in one call. A refused call is split in
    halves, down to one refspec, so that one refusal does not stop the rest."""
    if not refspecs:
        return
    fetched = subprocess.run(  # noqa: S603
        ["git", "-C", str(clone), "fetch", "--quiet", "--no-tags", "--stdin", "origin"],  # noqa: S607
        input="\n".join(refspecs) + "\n",
        capture_output=True,
        text=True,
        timeout=SECONDS_PER_COMMAND,
        check=False,
    )
    if fetched.returncode == 0 or len(refspecs) == 1:
        return
    middle = len(refspecs) // 2
    fetch_from_origin(clone, refspecs[:middle])
    fetch_from_origin(clone, refspecs[middle:])


def missing_heads(clone: Path, runs: list[dict[str, Any]]) -> list[str]:
    heads = sorted({run["head"] for run in runs})
    return [head for head in heads if not has_commit(clone, head)]


def pull_requests_of(runs: list[dict[str, Any]], heads: set[str]) -> list[int]:
    numbers = {
        run["pull_request"]
        for run in runs
        if run["head"] in heads and run["pull_request"] is not None
    }
    return sorted(numbers)


def keep_refs(clone: Path, runs: list[dict[str, Any]]) -> int:
    kept = 0
    for run in runs:
        if has_commit(clone, run["head"]):
            ref = f"refs/runs/{run['run_id']}"
            git(["-C", str(clone), "update-ref", ref, run["head"]])
            kept += 1
    return kept


def refs_that_differ(clone: Path, runs: list[dict[str, Any]]) -> list[int]:
    """The runs whose ref, where there is one, does not point at their head."""
    listed = git(
        [
            "-C",
            str(clone),
            "for-each-ref",
            "--format=%(refname:lstrip=2) %(objectname)",
            "refs/runs/",
        ]
    )
    commit_of_ref: dict[str, str] = {}
    for line in listed.stdout.splitlines():
        run_id, commit = line.split(" ")
        commit_of_ref[run_id] = commit
    return [
        run["run_id"]
        for run in runs
        if commit_of_ref.get(str(run["run_id"]), run["head"]) != run["head"]
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--clone", type=Path, required=True)
    arguments = parser.parse_args()
    clone = arguments.clone
    runs = json.loads(arguments.runs.read_text(encoding="utf-8"))
    missing_before = missing_heads(clone, runs)
    fetch_from_origin(clone, missing_before)
    still_missing = set(missing_heads(clone, runs))
    numbers = pull_requests_of(runs, still_missing)
    fetch_from_origin(clone, [f"pull/{number}/head" for number in numbers])
    not_given = missing_heads(clone, runs)
    refs = keep_refs(clone, runs)
    heads = len({run["head"] for run in runs})
    sys.stdout.write(
        f"{clone.name}: {len(runs)} runs, {heads} heads, "
        f"{len(missing_before)} missing before, {len(not_given)} not given, "
        f"{refs} refs\n"
    )
    differ = refs_that_differ(clone, runs)
    if differ:
        sys.stdout.write(f"refs that do not point at their run's head: {differ}\n")
    if not_given:
        sys.stdout.write(f"heads that origin did not give: {not_given}\n")


if __name__ == "__main__":
    main()
