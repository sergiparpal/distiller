# ruff: noqa: INP001
"""The copy of a coverage file that keeps the package's files alone (D-043,
decision 3, and notes/2026-12-10-paired-copy-check.md).

It copies a coverage file recorded at M and, with coverage's own
`CoverageData.purge_files`, deletes the lines of every measured file that does
not map to a path under the package's directory in M's tree. A recorded file
maps as the SPEC's Terms map it: to the longest path among the files of M's
tree that the recorded path equals or ends with right after a `/`. A purged
file stays listed as measured, with no line, which the Terms put in no row and
not among the import-only files; nothing else of the file changes. Run from
the repository's root:
    .venv/bin/python notes/fifth-bet/package_copy.py --coverage <file>
    --copy <file> --package <directory> --commit <M> --clone <clone>
"""

import argparse
import os
import shutil
import subprocess
import sys

from coverage import CoverageData


def files_in_tree(clone: str, commit: str) -> set[str]:
    """The paths of the files in the commit's tree, decoded as Python decodes
    the file names that coverage records."""
    listed = subprocess.run(  # noqa: S603
        ["git", "-C", clone, "ls-tree", "-r", "-z", "--name-only", commit],  # noqa: S607
        capture_output=True,
        check=True,
    )
    names = listed.stdout.split(b"\0")
    return {os.fsdecode(name) for name in names if name}


def repository_path(recorded: str, tree: set[str]) -> str | None:
    """The longest path of the tree that the recorded path equals or ends with
    right after a `/`, or None for a file outside the repository."""
    if recorded in tree:
        return recorded
    slash = recorded.find("/")
    while slash != -1:
        rest = recorded[slash + 1 :]
        if rest in tree:
            return rest
        slash = recorded.find("/", slash + 1)
    return None


def is_in_package(path: str | None, package: str) -> bool:
    return path is not None and path.startswith(package + "/")


def files_outside_package(
    data: CoverageData, tree: set[str], package: str
) -> list[str]:
    """The measured files, as coverage recorded them, that map to no path under
    the package's directory."""
    return [
        recorded
        for recorded in sorted(data.measured_files())
        if not is_in_package(repository_path(recorded, tree), package)
    ]


def make_package_copy(
    coverage_file: str, copy_file: str, package: str, tree: set[str]
) -> int:
    """Copies the coverage file and purges, in the copy, the lines of every
    file outside the package; returns how many files it purged."""
    shutil.copyfile(coverage_file, copy_file)
    data = CoverageData(basename=copy_file)
    # read() first: a CoverageData that has not read its file erases it the
    # first time it is used, as coverage 7.16.2's _start_using does.
    data.read()
    outside = files_outside_package(data, tree, package)
    if outside:
        data.purge_files(outside)
    return len(outside)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--coverage", required=True)
    parser.add_argument("--copy", required=True)
    parser.add_argument("--package", required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--clone", required=True)
    arguments = parser.parse_args()
    tree = files_in_tree(arguments.clone, arguments.commit)
    package = arguments.package.rstrip("/")
    purged = make_package_copy(arguments.coverage, arguments.copy, package, tree)
    sys.stderr.write(f"purged the lines of {purged} measured files\n")


if __name__ == "__main__":
    main()
