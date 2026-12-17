# ruff: noqa: INP001
"""Runs Slice 5's ten replays, the five samples and the five CSVs, one pull
request at a time (Slice 5's task 6).

It starts the harness once for each pull request, with `--only`, so that it can
wait for the network before each. With no network, the first command of the five
pilots' builds fails in seconds once uv's cached answer from PyPI is some
minutes old, and a harness that went on alone would write one pull request after
another as `environment at M not built`, none of which could be replayed again,
since no run is chosen once a record exists (Slice 5's non-goals). The harness
and what it does with a pull request stay as they are.

Before each, it looks at how many of the machine's cores other programs use,
since the savings are measured in the tests' times and a test has 120 s. On
2026-12-16, with twelve other suites running at the same time, clangen's
test_bulk_skip, which takes most of its suite's time, went over that limit in
the coverage at M of #4460 and #4481, the first two replayed. So, while other
programs use more than CORES_FOR_OTHERS, only the pull requests that lose their
coverage at M anyway are replayed (FIRST_WITH_NO_COVERAGE_AT_M), which are not
replayed whatever the machine does; the others wait for a quiet machine, and
then go first, in their manifests' order, the samples before the CSVs.

Started again after a stop, it goes on where it was. A pull request that its
replay's log shows done is left out, and one whose folder is there with no done
entry was interrupted: its folder goes to the work directory's `discarded/`, its
worktrees are pruned from the clone, and it is replayed from its start (note
121). When the harness ends with another exit code than 0, its replay stops
there and the next one starts.

It prints when each pull request ended, how long it took and how many cores the
whole machine used meanwhile, the suite's own included, and none of its results,
which stay in the logs, the summaries and the record files. Run from the root of
a copy of this repository that nobody changes meanwhile:

    PYTHONPATH=src /usr/bin/python3.12 notes/slice-5/replay_all.py
    --clones <folder with each pilot's clone, named after it>
    --tool <checkout of the tool> --replays <folder of the work directories>
"""

import argparse
import csv
import fcntl
import json
import os
import signal
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

# The folder of each pilot's CSV, as Slice 5's Inputs in the SPEC name it.
FOLDERS = {
    "EvoScientist": "notes/pilot-search",
    "academic-commercialization-agent": "notes/pilot-search/500-999",
    "clangen": "notes/pilot-search/250-499",
    "genai-prices": "notes/pilot-search/250-499",
    "kitaru": "notes/pilot-search/250-499",
}
# Each from the shortest replay to the longest, as estimated on 2026-12-16 from
# the times of the pilots' checks.
SAMPLES = (
    "clangen",
    "kitaru",
    "genai-prices",
    "academic-commercialization-agent",
    "EvoScientist",
)
CSVS = (
    "kitaru",
    "clangen",
    "genai-prices",
    "EvoScientist",
    "academic-commercialization-agent",
)
# From this pull request on, the pilot's Ms hold a test, of its commit d8daa31 of
# 2026-09-10, that replaces `sqlite3.connect`, which coverage.py uses too:
# `test_receipt_storage_faults_fail_before_admission[connect]`. Every later test
# errs, and the coverage at M is lost, after up to two hours. Found at #133 and
# #134, and then with git at the M of each row of both of the pilot's manifests.
FIRST_WITH_NO_COVERAGE_AT_M = {"academic-commercialization-agent": 133}
# The first command of the five pilots' builds, with a harmless uv command and
# `--refresh-package`, which makes uv ask PyPI again. Without it, the command
# succeeds with no network when uv asked the same some minutes before.
NETWORK_CHECK = (
    "uv",
    "tool",
    "run",
    "--refresh-package",
    "uv",
    "--from",
    "uv==0.13.8",
    "uv",
    "--version",
)
NETWORK_CHECK_LIMIT = 60
SECONDS_BETWEEN_CHECKS = 30
# A quarter of the machine's 16 cores.
CORES_FOR_OTHERS = 4
SECONDS_OF_A_QUICK_LOOK = 5
SECONDS_OF_A_LONG_LOOK = 60
# `nohup` and the shell's `&` leave these ignored, and every suite would start
# with them ignored too, as no CI run does, nor K20's, replayed in the foreground.
SIGNALS_RESTORED = (signal.SIGHUP, signal.SIGINT, signal.SIGQUIT)
# The builds run the code of strangers' commits outside the suites' sandbox, so
# the harness gets these variables alone, and no token that the shell holds.
VARIABLES_KEPT = ("HOME", "PATH", "LANG", "PYTHONPATH")


@dataclass(frozen=True)
class Replay:
    """One pilot's manifest, replayed into one work directory."""

    project: str
    manifest: str
    work: Path


@dataclass(frozen=True)
class Turn:
    """One pull request to replay."""

    replay: Replay
    number: int


@dataclass(frozen=True)
class Places:
    """What every replay takes besides its own manifest and work directory."""

    clones: Path
    tool: Path
    lock: int  # the lock file's descriptor, which each harness holds too


def say(message: str) -> None:
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    sys.stdout.write(f"{now} {message}\n")
    sys.stdout.flush()


def name_of(replay: Replay) -> str:
    return f"{replay.work.name} {replay.project}"


def replays_into(folder: Path) -> list[Replay]:
    """The ten replays, in the order in which they run."""
    samples = [
        Replay(
            project, f"notes/slice-5/{project}-sample.csv", folder / "slice-5-sample"
        )
        for project in SAMPLES
    ]
    csvs = [
        Replay(
            project,
            f"{FOLDERS[project]}/{project}-red-runs.csv",
            folder / "slice-5-red",
        )
        for project in CSVS
    ]
    return samples + csvs


def pull_requests_in(manifest: str) -> list[int]:
    with Path(manifest).open(encoding="utf-8", newline="") as file:
        return [int(row["pull_request"]) for row in csv.DictReader(file)]


def done_in(replay: Replay) -> set[int]:
    """The pull requests that its log shows done, replayed or not."""
    log_file = replay.work / f"{replay.project}.log"
    if not log_file.is_file():
        return set()
    done: set[int] = set()
    with log_file.open(encoding="utf-8") as file:
        for line in file:
            entry = json.loads(line)
            if entry["event"] == "done":
                done.add(entry["pull_request"])
    return done


def pending_of(replay: Replay) -> list[Turn]:
    numbers = pull_requests_in(replay.manifest)
    done = done_in(replay)
    pending = [Turn(replay, number) for number in numbers if number not in done]
    say(f"=== {name_of(replay)}: {len(pending)} of {len(numbers)} to replay")
    return pending


def set_aside_interrupted(turn: Turn, clone: Path) -> None:
    """Moves the folder of a pull request that was interrupted, if there is
    one, out of the way of its new replay, and prunes its worktrees."""
    replay, number = turn.replay, turn.number
    folder = replay.work / replay.project / str(number)
    if not folder.exists():
        return
    discarded = replay.work / "discarded"
    discarded.mkdir(exist_ok=True)
    moved = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    folder.rename(discarded / f"{replay.project}-{number}-{moved}")
    subprocess.run(  # noqa: S603
        ["git", "-C", str(clone), "worktree", "prune"],  # noqa: S607
        check=True,
    )
    say(f"#{number} was interrupted: its folder is in {discarded}")


def network_answers() -> bool:
    try:
        ran = subprocess.run(  # noqa: S603
            NETWORK_CHECK, capture_output=True, check=False, timeout=NETWORK_CHECK_LIMIT
        )
    except subprocess.TimeoutExpired:
        return False
    return ran.returncode == 0


def wait_for_network() -> None:
    if network_answers():
        return
    say("no network: waiting for it")
    while not network_answers():
        time.sleep(SECONDS_BETWEEN_CHECKS)
    say("the network is back")


def seconds_used_by_all() -> float:
    """The CPU time of every program since the machine started, but for those
    of Windows, which WSL does not see."""
    with Path("/proc/stat").open(encoding="utf-8") as file:
        counts = [int(count) for count in file.readline().split()[1:8]]
    user, nice, system, _idle, _waiting, interrupts, soft_interrupts = counts
    used = user + nice + system + interrupts + soft_interrupts
    return used / os.sysconf("SC_CLK_TCK")


def cores_in_use(seconds: float) -> float:
    before = seconds_used_by_all()
    time.sleep(seconds)
    return (seconds_used_by_all() - before) / seconds


def machine_is_quiet() -> bool:
    """Whether other programs leave enough cores. Nothing of the replay runs
    meanwhile, so every core in use is theirs. A quick look is enough to say
    yes, and a long one confirms a no."""
    return (
        cores_in_use(SECONDS_OF_A_QUICK_LOOK) <= CORES_FOR_OTHERS
        or cores_in_use(SECONDS_OF_A_LONG_LOOK) <= CORES_FOR_OTHERS
    )


def loses_its_coverage(turn: Turn) -> bool:
    first = FIRST_WITH_NO_COVERAGE_AT_M.get(turn.replay.project)
    return first is not None and turn.number >= first


def next_turn(pending: list[Turn]) -> Turn:
    """The pull request to replay now: the first that needs a quiet machine if
    it is quiet, and otherwise the first that does not. When only the former are
    left, it waits for a quiet machine."""
    need_quiet = [turn for turn in pending if not loses_its_coverage(turn)]
    need_nothing = [turn for turn in pending if loses_its_coverage(turn)]
    if not need_quiet:
        return need_nothing[0]
    if machine_is_quiet():
        return need_quiet[0]
    if need_nothing:
        return need_nothing[0]
    say("other programs use too many cores: waiting for them")
    while not machine_is_quiet():
        continue
    say("the machine is quiet: going on")
    return need_quiet[0]


def run_harness(turn: Turn, places: Places) -> int:
    """The harness's exit code for that pull request alone. Its summary is not
    printed: the work directory keeps it."""
    replay = turn.replay
    records = replay.work / "records" / f"{replay.project}.jsonl"
    command = [
        sys.executable,
        "-m",
        "replay",
        "run",
        "--pilot",
        f"pilots/{replay.project}.toml",
        "--manifest",
        replay.manifest,
        "--clone",
        str(places.clones / replay.project),
        "--work",
        str(replay.work),
        "--records",
        str(records),
        "--tool",
        str(places.tool),
        "--only",
        str(turn.number),
    ]
    variables = {name: os.environ[name] for name in VARIABLES_KEPT}
    ran = subprocess.run(  # noqa: S603
        command,
        stdout=subprocess.DEVNULL,
        env=variables,
        pass_fds=(places.lock,),
        check=False,
    )
    return ran.returncode


def replay_one(turn: Turn, places: Places) -> bool:
    """Replays that pull request; returns whether the harness exited with 0."""
    set_aside_interrupted(turn, places.clones / turn.replay.project)
    wait_for_network()
    started, used = time.monotonic(), seconds_used_by_all()
    exit_code = run_harness(turn, places)
    seconds = time.monotonic() - started
    cores = (seconds_used_by_all() - used) / seconds
    say(
        f"{name_of(turn.replay)} #{turn.number}: exit {exit_code}, "
        f"{seconds:.0f} s, the machine used {cores:.1f} cores"
    )
    return exit_code == 0


def run_replays(replays: list[Replay], places: Places) -> bool:
    """Replays each pull request that the logs do not show done; returns whether
    they show them all done at the end."""
    for replay in replays:
        (replay.work / "records").mkdir(parents=True, exist_ok=True)
    pending = [turn for replay in replays for turn in pending_of(replay)]
    while pending:
        turn = next_turn(pending)
        if replay_one(turn, places):
            pending.remove(turn)
        else:
            say(f"=== {name_of(turn.replay)}: STOPPED at #{turn.number}")
            pending = [other for other in pending if other.replay != turn.replay]
    say("=== at the end:")
    left = [turn for replay in replays for turn in pending_of(replay)]
    return not left


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--clones", type=Path, required=True)
    parser.add_argument("--tool", type=Path, required=True)
    parser.add_argument("--replays", type=Path, required=True)
    arguments = parser.parse_args()
    folder = arguments.replays.resolve()
    for restored in SIGNALS_RESTORED:
        signal.signal(restored, signal.SIG_DFL)
    with (folder / "slice-5-replay.lock").open("w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.error("it is running already, or a harness that it started is")
        places = Places(
            arguments.clones.resolve(), arguments.tool.resolve(), lock.fileno()
        )
        all_done = run_replays(replays_into(folder), places)
    say("=== every pull request is done" if all_done else "=== some are NOT done")
    return 0 if all_done else 1


if __name__ == "__main__":
    sys.exit(main())
