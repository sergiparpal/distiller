# ruff: noqa: INP001
"""The candidates of the search over the band of 500 to 999 stars (D-043).

D-024's search run again over new candidates: every repository that GitHub's
search gives for D-024's query with stars:500..999 in place of stars:>=1000,
and its push date a month before the day the search runs. Left out, so that
every candidate is new: urllib3, poetry and the account's repositories, as
D-024 left them out; every repository that the first search's candidates.json
names, whose CI that search read; and every repository that a configuration in
pilots/ names, whose figures have been seen. The projects of 2026-11-16 are not
added, since the first search read them.

For each candidate with a lock file at the root of its default branch, it reads
whether pytest is named there too, with the queries and readers of
candidates.py, taken as they are.

Run from the repository's root:
    .venv/bin/python notes/pilot-search/candidates_500_999.py
    --out notes/pilot-search/500-999
"""

import argparse
import json
import tomllib
from pathlib import Path
from typing import Any

from candidates import add_files, count_repositories, files_of, search_all
from github import GitHub, log

SEARCHED_ON = "2026-12-09"
SEARCH = "language:Python pushed:>=2026-11-09 archived:false"
FIRST_STAR_RANGE = (500, 999)
MOST_RESULTS_PER_SEARCH = 1000
SEEN = {"urllib3/urllib3", "python-poetry/poetry"}
ACCOUNT = "sergiparpal"
FIRST_SEARCH = Path("notes/pilot-search/candidates.json")
PILOTS = Path("pilots")


def star_query(low: int, high: int) -> str:
    return f"{SEARCH} stars:{low}..{high}"


def halves(low: int, high: int) -> list[tuple[int, int]]:
    middle = (low + high) // 2
    return [(low, middle), (middle + 1, high)]


def star_ranges(github: GitHub) -> list[tuple[int, int]]:
    """Ranges of stars small enough that the search gives every repository."""
    ranges: list[tuple[int, int]] = []
    waiting = [FIRST_STAR_RANGE]
    while waiting:
        low, high = waiting.pop(0)
        count = count_repositories(github, star_query(low, high))
        if count <= MOST_RESULTS_PER_SEARCH or low == high:
            ranges.append((low, high))
        else:
            waiting += halves(low, high)
    return ranges


def entry_from_search(node: dict[str, Any]) -> dict[str, Any]:
    return {
        "repository": node["nameWithOwner"],
        "found_by": [f"search of {SEARCHED_ON}"],
        "stars": node["stargazerCount"],
        "uv_lock": node["uv"] is not None,
        "poetry_lock": node["poetry"] is not None,
        "pytest_named": None,
        "passes": False,
    }


def searched_entries(
    github: GitHub, ranges: list[tuple[int, int]]
) -> dict[str, dict[str, Any]]:
    entries: dict[str, dict[str, Any]] = {}
    for low, high in ranges:
        nodes = search_all(github, star_query(low, high))
        log(f"stars {low} to {high}: {len(nodes)} repositories")
        for node in nodes:
            if node:
                entries[node["nameWithOwner"].lower()] = entry_from_search(node)
    return entries


def repositories_of_first_search(path: Path) -> set[str]:
    """Every repository that the first search names, as a candidate or as one
    that it left out."""
    listed = json.loads(path.read_text(encoding="utf-8"))
    names = [entry["repository"] for entry in listed["candidates"]]
    names += listed["excluded"]
    return {name.lower() for name in names}


def repositories_of_pilots(directory: Path) -> set[str]:
    names: set[str] = set()
    for path in sorted(directory.glob("*.toml")):
        with path.open("rb") as file:
            names.add(tomllib.load(file)["repository"].lower())
    return names


def is_left_out(repository: str, already_read: set[str]) -> bool:
    owner = repository.split("/", maxsplit=1)[0]
    name = repository.lower()
    return name in SEEN or name in already_read or owner.lower() == ACCOUNT


def has_a_lock_file(entry: dict[str, Any]) -> bool:
    return bool(entry["uv_lock"]) or bool(entry["poetry_lock"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()
    arguments.out.mkdir(parents=True, exist_ok=True)
    already_read = repositories_of_first_search(FIRST_SEARCH)
    already_read |= repositories_of_pilots(PILOTS)
    github = GitHub()
    ranges = star_ranges(github)
    entries = searched_entries(github, ranges)
    found_by_search = len(entries)
    left_out = [
        key
        for key, entry in entries.items()
        if is_left_out(entry["repository"], already_read)
    ]
    excluded = sorted(entries[key]["repository"] for key in left_out)
    for key in left_out:
        del entries[key]
    for entry in entries.values():
        if has_a_lock_file(entry):
            files = files_of(github, entry["repository"])
            if files is not None:
                add_files(entry, files)
    candidates = sorted(entries.values(), key=lambda e: e["repository"].lower())
    summary = {
        "searched_on": SEARCHED_ON,
        "search": SEARCH,
        "star_ranges": ranges,
        "found_by_search": found_by_search,
        "excluded": excluded,
        "with_a_lock_file": sum(1 for e in candidates if has_a_lock_file(e)),
        "passing": sum(1 for e in candidates if e["passes"]),
        "calls": github.calls,
        "candidates": candidates,
    }
    path = arguments.out / "candidates.json"
    path.write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    log(f"{summary['passing']} candidates pass the files; {github.calls} calls")


if __name__ == "__main__":
    main()
