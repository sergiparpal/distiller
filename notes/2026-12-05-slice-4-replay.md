# Slice 4's four pilots replayed, 2026-12-04 and 2026-12-05

Task 2 of Slice 4: K19, the first line of python-sdk's sample whose run
succeeded, #1882, replayed as the slice's acceptance; then the four samples,
`slice-4/<project>-sample.csv`, 400 pull requests, and the four CSVs,
`pilot-search/<project>-red-runs.csv`, 381, replayed by the harness `replay`
into a record file of their own for each pilot and manifest; and Slice 1's
report over each record file, which gives the Bet after next's figures
(D-037). The records are copied in `slice-4/records/`, `sample-<project>.jsonl`
and `red-<project>.jsonl`, and the reports over those copies in
`slice-4/reports/`, the same, byte for byte, as the reports over the work
directories' own record files. `slice-4/run.out` is the loop's output: when
each replay started and ended, and each one's summary.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## How it ran

- The harness: this repository at abe890a, `main` with task 1's tests,
  started as `PYTHONPATH=src .venv/bin/python -m replay run ...` by the agent,
  as the user asked: K19 alone first, with `--only 1882`; then the eight
  replays one after another, from a loop detached from the agent's session
  with `setsid nohup`, the four samples into `~/code/distiller-replay/slice-4-sample/`
  and then the four CSVs into `~/code/distiller-replay/slice-4-red/`;
  python-sdk's sample went on after #1882 (FACT).
- The tool: `~/code/distiller-tool` at 6763be8, as for Slices 2 and 3 (FACT).
- The pilots: task 0's four configurations, with D-024's 28 deselections and
  no floor configuration, whose builds run uv 0.13.8 or poetry 2.5.1 through
  the user's uv 0.11.23, with `/usr/bin/python3.12` (FACT).
- The time: the samples from 2026-12-04 at 09:04:53Z to 20:09:26Z; the CSVs
  from 20:09:26Z to 2026-12-05 at 10:48:20Z, of which the loop was stopped
  from about 04:52Z to 10:12:45Z; some 20 h 22 min of steps in all, against
  the some 27 hours that the decisions estimated at step 3's pace (FACT, from
  `run.out` and the logs' times of change).
- The stop: on 2026-12-05 the loop stopped in the middle of
  wemake-python-styleguide's #3739, its CSV's 24th row, with no error in its
  log, whose last change was at 04:51:43Z; WSL had started again at 10:04:13Z,
  and a process inside it stops when it stops (FACT); that the computer slept
  is an inference. #3739's unfinished folder was moved to
  `slice-4-red/discarded/`, its worktree pruned from the clone, and the replay
  started again at 10:12:45Z, from a script of its own that appended to the
  same `run.out`; the harness began at #3739, the first pull request with no
  done entry, as Slice 2's example says, so that #3739's log holds the first
  attempt's step beside the second's. The app was then asked to keep the
  computer awake while the session had a background task (FACT; note 121).

## K19

K19 held (FACT): #1882's two environments were built, each step with exit 0;
its full run wrote its JUnit, with 1,193 test cases; and one record was
appended to python-sdk's record file of the sample, `green`. The coverage run
at M ended with exit 1, and the tool evaluated the run all the same.

## The summaries

| Replay | Replayed | Not replayed, and why | Red | Inherited failures |
|---|---|---|---|---|
| python-sdk's sample | 100 | 0 | 6 | 0 |
| maigret's sample | 99 | 1, environment at the head not built | 3 | 0 |
| gdsfactory's sample | 65 | 35, environment at M not built | 14 | 28 |
| wemake-python-styleguide's sample | 100 | 0 | 0 | 0 |
| python-sdk's CSV | 290 | 5: 3 environments at the head not built, 2 heads not in the clone | 80 | 0 |
| maigret's CSV | 23 | 2, environments at the head not built | 19 | 0 |
| gdsfactory's CSV | 24 | 1, environment at the head not built | 17 | 0 |
| wemake-python-styleguide's CSV | 33 | 3, environments at the head not built | 4 | 0 |

FACT, from the summaries in `run.out`. Red: a record that says `caught` or
`missed`, as Slice 2's Terms define it.

## The Bet after next's figures

The savings, from each pilot's report over its sample's record file (FACT):

| Pilot | Evaluated PRs | Floor rate | Tests unmeasured | No-column rate | Savings |
|---|---|---|---|---|---|
| python-sdk | 100 | 13% | 23.2% | 75% | 59.6% |
| maigret | 99 | 36.4% | 9.9% | 61.6% | 56.7% |
| gdsfactory | 65 | 27.7% | 3.2% | 64.6% | 49.4% |
| wemake-python-styleguide | 100 | 51% | 0.2% | 43% | 46.7% |

The miss rate, from each pilot's report over its CSV's record file, and the
bound of the counts added, by `clopper_pearson_upper` (FACT):

| Pilot | Missed | PRs with a red run | Its own bound |
|---|---|---|---|
| python-sdk | 4 | 80 | 11.1% |
| maigret | 6 | 19 | 53% |
| gdsfactory | 0 | 17 | 16.2% |
| wemake-python-styleguide | 0 | 4 | 52.7% |
| The four | 10 | 120 | 13.7% |

- One more miss would make the bound 14.7%, and two more 15.7%; without
  maigret's, it would be 4 out of 101, 8.8% (FACT, by `clopper_pearson_upper`).
- The environments not built: 47 of the 781 pull requests of the eight
  manifests, 6.0%: 36 of the samples', 35 of them gdsfactory's at M and one
  maigret's at the head, and 11 of the CSVs', 9 at the head and the two
  python-sdk heads that GitHub would not give. No run was rejected with the
  input `coverage`, so none counts among them. The tool rejected 21 runs, all
  with the input `junit`: python-sdk's CSV 14 for `collection-error` and 2
  for `unusable-input`, wemake-python-styleguide's 4 and 1; they count in no
  figure (FACT).
- So, as the records stand, no clause of the Bet after next's Kill signal
  fires: each pilot's savings are at least 25%, the lowest 46.7%; the bound,
  13.7%, is below 15%; and 6.0% of the environments were not built, below 20%
  (FACT, by the Kill signal's words). The outcome, on 2026-12-17, is the
  user's.

## What the replay found

- gdsfactory's sample: all 35 of its pull requests not replayed stopped at
  `uv sync --frozen`, which found no `uv.lock` at M (FACT, from each failed
  step's last line). gdsfactory removed `uv.lock` from its `main` on
  2025-03-20, in 99694e658, and added it back on 2026-04-28, in 06ff87ff2
  (FACT, `git log` of the clone), so a pull request whose base commit falls
  between has none at M. The draw kept such pull requests, since its
  population was every pull request with a finished run, and D-024's checks
  had looked at the lock file on the CSV's rows alone, which for gdsfactory
  start on 2026-07-20 (FACT). So gdsfactory's savings rest on 65 pull requests
  rather than 100 (note 120).
- maigret's CSV: 6 of its 19 red pull requests were missed, and every one of
  them changed `maigret/resources/data.json`, which no row holds, since the
  coverage measures the package's Python alone; three of them also changed
  `maigret/resources/db_meta.json` or `sites.md` (FACT, the records'
  `no_column`). Its sample's one missed pull request, #2894, changed the same
  file. Whether those failures are file dependencies is for a person to say
  (Non-goals); none has been classified.
- python-sdk's CSV: 80 red pull requests against the some 30 expected, an
  estimate made from 1 red pull request in a sample of 10 (FACT). Three of its
  4 missed pull requests list paths with no column, all under `tests/`, as
  `tests/shared/test_auth.py` at #2019 and #3259, and #2161 lists none (FACT).
- Failed tests left out, by record file, none classified (FACT): the CSVs'
  107, in 18 runs, 14 of them in missed runs (python-sdk 77, maigret 9,
  gdsfactory 19, wemake-python-styleguide 2); the samples' 20, in 6 runs,
  12 of them in missed runs (gdsfactory 19, maigret 1).
- gdsfactory's sample: 28 failures inherited, failed at the tested head and at
  M; its 3 missed pull requests list failed tests of `test_gds[...]` left out,
  the family whose 6 cases D-024's rule deselected (FACT).
