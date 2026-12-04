# ruff: noqa: INP001
"""Draw Slice 4's sample: 100 pull requests of each of its four pilots.

Reads only CI metadata, each pilot's
`notes/pilot-search/<project>-pull-request-runs.json` and
`notes/pilot-search/<project>-red-runs.csv`, and writes
`notes/slice-4/<project>-sample.csv`, in the columns of the window's manifest.

A pull request is in a pilot's population when it has a finished run, one whose
conclusion is `success` or `failure`. Its run chosen is its latest finished run,
by the time GitHub created it, or, when only the pilot's CSV holds it, the CSV's
row (D-037; SPEC, Slice 4). The sample is drawn with SEED, which this file holds
and which was committed before the script first ran, so that the draw cannot be
chosen after its result is seen (D-007). Run with Python 3.12, from any folder:

    python3 notes/slice-4/draw.py
"""

import csv
import json
import random
import sys
from dataclasses import dataclass
from pathlib import Path

SEED = 20261204
SAMPLE_SIZE = 100
PILOTS = ("python-sdk", "maigret", "gdsfactory", "wemake-python-styleguide")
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
PILOT_SEARCH = HERE.parent / "pilot-search"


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


def read_runs_file(project: str) -> list[dict[str, object]]:
    path = PILOT_SEARCH / f"{project}-pull-request-runs.json"
    return json.loads(path.read_text(encoding="utf-8"))


def read_red_rows(project: str) -> list[dict[str, str]]:
    path = PILOT_SEARCH / f"{project}-red-runs.csv"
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


def population_of(project: str) -> dict[int, ChosenRun]:
    """Every pull request of the pilot with a finished run, with its run chosen."""
    red_rows = read_red_rows(project)
    red_rows_by_run = {int(row["run_id"]): row for row in red_rows}
    population: dict[int, ChosenRun] = {}
    for number, run in latest_finished_runs(read_runs_file(project)).items():
        population[number] = chosen_from_runs_file(run, red_rows_by_run)
    for row in red_rows:
        number = int(row["pull_request"])
        if number not in population:
            population[number] = chosen_from_red_row(row)
    return population


def draw(project: str, population: dict[int, ChosenRun]) -> list[ChosenRun]:
    """SAMPLE_SIZE of the population, in the order of their runs' starts."""
    # A seeded generator, so that the same seed gives the same sample: the draw
    # needs to be repeatable, not secret.
    generator = random.Random(f"slice-4:{project}:{SEED}")  # noqa: S311
    numbers = generator.sample(sorted(population), SAMPLE_SIZE)
    sample = [population[number] for number in numbers]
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
    for project in PILOTS:
        population = population_of(project)
        sample = draw(project, population)
        path = write_manifest(project, sample)
        succeeded = sum(1 for chosen in sample if chosen.job == RUN_SUCCEEDED)
        sys.stdout.write(
            f"{project}: {len(sample)} of {len(population)}, "
            f"{succeeded} at a run that succeeded, in {path.name}\n"
        )


if __name__ == "__main__":
    main()
