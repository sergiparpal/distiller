# ruff: noqa: INP001
"""The candidates of the two searches that follow the band of 500 to 999 stars
(D-044): D-024's query as it stands, stars:>=1000, and the band of 250 to 499
stars, each with its push date a month before the day the search runs.

Left out, so that every candidate is new: every repository that an earlier
search names, in the first search's candidates.json or in that of the band of
500 to 999 stars; every repository that a configuration in pilots/ names; and,
as D-024 left them out, urllib3, poetry and the account's repositories.

The listing asks GitHub's search for names alone: on 2026-12-09 a page that
also asked for each repository's lock files answered HTTP 502 five times
running. The files of every repository left are then read one by one with the
queries of candidates.py, and the files criterion is D-024's, as add_files
measures it.

The names that a search leaves out go to excluded.txt, one per line, and
candidates.json keeps their count: in a JSON list, on 2026-12-09, gitleaks's
generic-api-key rule read a public repository name holding "api", followed by
the next name in the list, as a key and its value. Each of those names is in
an earlier search's file already, so a later search that leaves out these
searches' repositories needs only their candidates.

Run from the repository's root, once for each search:
    .venv/bin/python notes/pilot-search/candidates_more.py --stars-from 1000
    --out notes/pilot-search/1000-new
    .venv/bin/python notes/pilot-search/candidates_more.py --stars-from 250
    --stars-to 499 --out notes/pilot-search/250-499
"""

import argparse
import json
from pathlib import Path
from typing import Any

from candidates import add_files, count_repositories, files_of, split_range
from candidates_500_999 import (
    has_a_lock_file,
    is_left_out,
    repositories_of_first_search,
    repositories_of_pilots,
)
from github import GitHub, log

SEARCHED_ON = "2026-12-09"
SEARCH = "language:Python pushed:>=2026-11-09 archived:false"
MOST_RESULTS_PER_SEARCH = 1000
EARLIER_SEARCHES = (
    Path("notes/pilot-search/candidates.json"),
    Path("notes/pilot-search/500-999/candidates.json"),
)
PILOTS = Path("pilots")

LIST_QUERY = """
query($text: String!, $cursor: String) {
  search(type: REPOSITORY, query: $text, first: 100, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes { ... on Repository { nameWithOwner stargazerCount } }
  }
}
"""


def star_query(low: int, high: int | None) -> str:
    if high is None:
        return f"{SEARCH} stars:>={low}"
    return f"{SEARCH} stars:{low}..{high}"


def star_ranges(
    github: GitHub, first: tuple[int, int | None]
) -> list[tuple[int, int | None]]:
    """Ranges of stars small enough that the search gives every repository."""
    ranges: list[tuple[int, int | None]] = []
    waiting = [first]
    while waiting:
        low, high = waiting.pop(0)
        count = count_repositories(github, star_query(low, high))
        if count <= MOST_RESULTS_PER_SEARCH or low == high:
            ranges.append((low, high))
        else:
            waiting += split_range(low, high)
    return ranges


def list_all(github: GitHub, query: str) -> list[dict[str, Any]]:
    nodes: list[dict[str, Any]] = []
    variables = {"text": query}
    while True:
        search = github.graphql(LIST_QUERY, variables)["search"]
        nodes.extend(node for node in search["nodes"] if node)
        if not search["pageInfo"]["hasNextPage"]:
            return nodes
        variables = {"text": query, "cursor": search["pageInfo"]["endCursor"]}


def listed_repositories(
    github: GitHub, ranges: list[tuple[int, int | None]]
) -> dict[str, dict[str, Any]]:
    found: dict[str, dict[str, Any]] = {}
    for low, high in ranges:
        nodes = list_all(github, star_query(low, high))
        log(f"stars {low} to {high}: {len(nodes)} repositories")
        for node in nodes:
            found[node["nameWithOwner"].lower()] = node
    return found


def entry_from_listing(node: dict[str, Any]) -> dict[str, Any]:
    return {
        "repository": node["nameWithOwner"],
        "found_by": [f"search of {SEARCHED_ON}"],
        "stars": node["stargazerCount"],
        "uv_lock": None,
        "poetry_lock": None,
        "pytest_named": None,
        "passes": False,
    }


def already_read_repositories() -> set[str]:
    names = repositories_of_pilots(PILOTS)
    for path in EARLIER_SEARCHES:
        names |= repositories_of_first_search(path)
    return names


def write_results(out: Path, summary: dict[str, Any], excluded: list[str]) -> None:
    names = "".join(f"{name}\n" for name in excluded)
    (out / "excluded.txt").write_text(names, encoding="utf-8")
    text = json.dumps(summary, indent=1) + "\n"
    (out / "candidates.json").write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stars-from", type=int, required=True)
    parser.add_argument("--stars-to", type=int, default=None)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()
    arguments.out.mkdir(parents=True, exist_ok=True)
    already_read = already_read_repositories()
    github = GitHub()
    ranges = star_ranges(github, (arguments.stars_from, arguments.stars_to))
    found = listed_repositories(github, ranges)
    excluded: list[str] = []
    candidates: list[dict[str, Any]] = []
    for key in sorted(found):
        node = found[key]
        if is_left_out(node["nameWithOwner"], already_read):
            excluded.append(node["nameWithOwner"])
            continue
        entry = entry_from_listing(node)
        files = files_of(github, node["nameWithOwner"])
        if files is not None:
            add_files(entry, files)
        candidates.append(entry)
    summary = {
        "searched_on": SEARCHED_ON,
        "search": star_query(arguments.stars_from, arguments.stars_to),
        "star_ranges": ranges,
        "found_by_search": len(found),
        "excluded": len(excluded),
        "with_a_lock_file": sum(1 for e in candidates if has_a_lock_file(e)),
        "passing": sum(1 for e in candidates if e["passes"]),
        "calls": github.calls,
        "candidates": candidates,
    }
    write_results(arguments.out, summary, sorted(excluded))
    log(f"{summary['passing']} candidates pass the files; {github.calls} calls")


if __name__ == "__main__":
    main()
