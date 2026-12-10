# ruff: noqa: INP001
"""Draw Slice 5's sample: 100 pull requests of each of its five pilots.

Reads each pilot's `<folder>/<project>-pull-request-runs.json` and
`<folder>/<project>-red-runs.csv`, with `<folder>` as Slice 5's Inputs in the
SPEC name it, its configuration in `pilots/` and its clone, and writes
`notes/slice-5/<project>-sample.csv`, in the columns of the window's manifest.

A pull request is in a pilot's population when it has a finished run, one whose
conclusion is `success` or `failure`. Its run chosen is its latest finished run,
by the time GitHub created it, or, when only the pilot's CSV holds it, the CSV's
row, as `notes/slice-4/draw.py` chose them. Before it draws, the draw keeps out
the pull requests whose run chosen has no M, or an M that lacks `uv.lock`, or
that does not define an extra that the pilot's configuration asks `uv sync` for,
or that has `include` in its coverage settings and "error" among pytest's
warning filters, or whose tests hold "SQLite outside fresh pytest root", found
with git by `notes/fifth-bet/count_causes.py` (D-043, decision 8; D-048). The
sample is drawn with SEED, which this file holds and which was committed before
the script first ran, so that the draw cannot be chosen after its result is
seen (D-007). Run from the repository's root:

    PYTHONPATH=src:notes/fifth-bet .venv/bin/python notes/slice-5/draw.py
    --clones <folder with each pilot's clone, named after it>
"""

import argparse
import csv
import json
import random
import sys
from dataclasses import dataclass
from pathlib import Path

from check_copy import PILOTS
from count_causes import KEPT_OUT, PilotClone, asked_extras, cause_of

from replay.pilot import read_pilot

SEED = 20261210
SAMPLE_SIZE = 100
FINISHED = ("success", "failure")
RUN_SUCCEEDED = "run succeeded"
RUN_FAILED = "run failed, its job's outcome not read"
COLUMNS = (
    "project",
    "pull_request",
    "run_id",
    "run_started",
    "head",
    "job",
    "failed_steps",
)

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class ChosenRun:
    """One manifest line: the run chosen for a pull request."""

    pull_request: int
    run_id: int
    run_started: str
    created_at: str
    head: str
    job: str
    failed_steps: str


def read_runs_file(folder: str, project: str) -> list[dict[str, object]]:
    path = Path(f"{folder}/{project}-pull-request-runs.json")
    return json.loads(path.read_text(encoding="utf-8"))


def read_red_rows(folder: str, project: str) -> list[dict[str, str]]:
    path = Path(f"{folder}/{project}-red-runs.csv")
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def job_of_finished_run(conclusion: str) -> str:
    """What a sample line says of a run that only the runs file holds."""
    if conclusion == "success":
        return RUN_SUCCEEDED
    return RUN_FAILED


def is_later(run: dict[str, object], known: dict[str, object]) -> bool:
    """Whether GitHub created `run` after `known`; the run id breaks a tie."""
    run_key = (str(run["created_at"]), int(str(run["run_id"])))
    known_key = (str(known["created_at"]), int(str(known["run_id"])))
    return run_key > known_key


def latest_finished_runs(
    runs: list[dict[str, object]],
) -> dict[int, dict[str, object]]:
    """Each pull request's latest run that ended in success or failure."""
    latest: dict[int, dict[str, object]] = {}
    for run in runs:
        number = run["pull_request"]
        if not isinstance(number, int) or run["conclusion"] not in FINISHED:
            continue
        known = latest.get(number)
        if known is None or is_later(run, known):
            latest[number] = run
    return latest


def chosen_from_runs_file(
    run: dict[str, object], red_rows_by_run: dict[int, dict[str, str]]
) -> ChosenRun:
    run_id = int(str(run["run_id"]))
    red_row = red_rows_by_run.get(run_id)
    if red_row is not None:
        job = red_row["job"]
        failed_steps = red_row["failed_steps"]
    else:
        job = job_of_finished_run(str(run["conclusion"]))
        failed_steps = ""
    return ChosenRun(
        pull_request=int(str(run["pull_request"])),
        run_id=run_id,
        run_started=str(run["run_started"]),
        created_at=str(run["created_at"]),
        head=str(run["head"]),
        job=job,
        failed_steps=failed_steps,
    )


def chosen_from_red_row(row: dict[str, str]) -> ChosenRun:
    return ChosenRun(
        pull_request=int(row["pull_request"]),
        run_id=int(row["run_id"]),
        run_started=row["run_started"],
        created_at=row["run_started"],
        head=row["head"],
        job=row["job"],
        failed_steps=row["failed_steps"],
    )


def population_of(folder: str, project: str) -> dict[int, ChosenRun]:
    """Every pull request of the pilot with a finished run, with its run chosen."""
    red_rows = read_red_rows(folder, project)
    red_rows_by_run = {int(row["run_id"]): row for row in red_rows}
    population: dict[int, ChosenRun] = {}
    runs = read_runs_file(folder, project)
    for number, run in latest_finished_runs(runs).items():
        population[number] = chosen_from_runs_file(run, red_rows_by_run)
    for row in red_rows:
        number = int(row["pull_request"])
        if number not in population:
            population[number] = chosen_from_red_row(row)
    return population


def clone_of(project: str, clones: Path) -> PilotClone:
    """What finding a cause takes for the pilot: its clone, its base branch and
    the extras that its configuration asks `uv sync` for."""
    pilot = read_pilot(f"pilots/{project}.toml")
    return PilotClone(
        path=str((clones / project).resolve()),
        branch=pilot.base_branch,
        extras=asked_extras(pilot),
    )


def is_kept_out(clone: PilotClone, chosen: ChosenRun) -> bool:
    run = {"run_started": chosen.run_started, "head": chosen.head}
    return cause_of(clone, run) in KEPT_OUT


def left_to_draw(
    clone: PilotClone, population: dict[int, ChosenRun]
) -> dict[int, ChosenRun]:
    """The population less the pull requests that the draw keeps out."""
    return {
        number: chosen
        for number, chosen in population.items()
        if not is_kept_out(clone, chosen)
    }


def draw(project: str, left: dict[int, ChosenRun]) -> list[ChosenRun]:
    """SAMPLE_SIZE of the pull requests left, in the order of their runs' starts."""
    # A seeded generator, so that the same seed gives the same sample: the draw
    # needs to be repeatable, not secret.
    generator = random.Random(f"slice-5:{project}:{SEED}")  # noqa: S311
    numbers = generator.sample(sorted(left), SAMPLE_SIZE)
    sample = [left[number] for number in numbers]
    return sorted(sample, key=lambda chosen: (chosen.run_started, chosen.run_id))


def write_manifest(project: str, sample: list[ChosenRun]) -> Path:
    path = HERE / f"{project}-sample.csv"
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(COLUMNS)
        for chosen in sample:
            writer.writerow(
                (
                    project,
                    chosen.pull_request,
                    chosen.run_id,
                    chosen.run_started,
                    chosen.head,
                    chosen.job,
                    chosen.failed_steps,
                )
            )
    return path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--clones", type=Path, required=True)
    arguments = parser.parse_args()
    for project, (folder, _package) in PILOTS.items():
        population = population_of(folder, project)
        left = left_to_draw(clone_of(project, arguments.clones), population)
        sample = draw(project, left)
        path = write_manifest(project, sample)
        succeeded = sum(1 for chosen in sample if chosen.job == RUN_SUCCEEDED)
        sys.stdout.write(
            f"{project}: {len(sample)} of the {len(left)} left of "
            f"{len(population)}, {succeeded} at a run that succeeded, "
            f"in {path.name}\n"
        )


if __name__ == "__main__":
    main()
