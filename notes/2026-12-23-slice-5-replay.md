# Slice 5's five pilots replayed, 2026-12-16 to 2026-12-23

Task 6 of Slice 5: K20, the first line of EvoScientist's sample whose run
ended in success, #36, replayed alone with `--only 36` as the slice's
acceptance; then the five samples, `slice-5/<project>-sample.csv`, 500 pull
requests, and the five CSVs, `<folder>/<project>-red-runs.csv`, 300, replayed
by the harness `replay` into a record file of their own for each pilot and
manifest; Slice 1's report over each record file, which gives the Fifth bet's
figures; and the paired evaluation, `slice-5/evaluate_package.py`, which
evaluated each replayed run again with its pilot's package's column (D-047).

The records are copied in `slice-5/records/`: `sample-<project>.jsonl` and
`red-<project>.jsonl` from the work directories' `records/`, and
`package-sample-<project>.jsonl` and `package-red-<project>.jsonl` from their
`records-package/`. The reports over those copies are in `slice-5/reports/`,
under the same names, the same, byte for byte, as the reports over the work
directories' own record files. `slice-5/summary-sample.txt` and
`slice-5/summary-red.txt` are the harness's summaries of the two work
directories, and `slice-5/run.out` is the loop's output: each pull request's
end, the waits and the starts.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## How it ran

- The harness: `~/code/distiller-replay/slice-5-harness`, a clone of this
  repository, started by `notes/slice-5/replay_all.py` from a loop detached
  from the agent's session with `setsid nohup`, one pull request at a time.
  The loop started on 2026-12-16 at 11:28:29Z from 5689de1; again at
  13:31:47Z from db56036, which waits before each pull request while the
  machine is busy; and on 2026-12-17 at 10:39:46Z from 5c405c4, as the user
  chose, which replays first, while the machine is busy, the pull requests
  whose M holds academic-commercialization-agent's receipts test (FACT, from
  `run.out`).
- The tool: `~/code/distiller-tool` at 6763be8, as for Slices 2 to 4;
  `src/distiller` has not changed since (FACT, `git diff 6763be8 HEAD --
  src/distiller` is empty).
- The pilots: task 0's five configurations, `pilots/<project>.toml`, with
  `coverage_source = "."`, D-024's 76 deselections and no floor
  configuration (FACT).
- The time: from 2026-12-16 at 11:28:29Z to 2026-12-23 at 17:28:51Z, when
  the loop wrote "every pull request is done" and ended. The steps took some
  98 hours in all: EvoScientist 16.8, academic-commercialization-agent 66.1,
  clangen 4.3, genai-prices 8.5 and kitaru 2.3. 22 coverage runs at M ended
  at the harness's two-hour limit, 21 of academic-commercialization-agent's
  and clangen's #4481, some 44 of those hours. The loop began 13 waits for a
  busy machine and one for the network, and the waits that ended took 4.3
  hours in all (FACT, from `~/code/distiller-replay/tools/status.py`, which
  reads the logs and `run.out`).
- The stops: the loop ran inside WSL, and stopped each time WSL stopped
  (FACT):
  - On 2026-12-17 at 16:59:18Z Windows was restarted from its Start menu;
    the agent started the loop again by hand on 2026-12-18 at 09:35:24Z.
  - On 2026-12-18 at about 16:45Z the computer went down without a clean
    shutdown, with no bugcheck in Windows' log. From that day, a `@reboot`
    line in the user's crontab, added at the user's request, ran
    `~/code/distiller-replay/slice-5-relaunch.sh` 60 s after each start of
    WSL, which started the loop unless it was running: on 2026-12-18 at
    23:54:25Z, 2026-12-20 at 10:06:01Z, 2026-12-21 at 14:07:37Z, 14:19:47Z
    and 18:17:53Z, and 2026-12-22 at 10:06:32Z. Why WSL stopped after
    2026-12-19 was not looked into. The agent removed that line on
    2026-12-23, once the loop had ended.
  - Each stop cut a pull request in the middle, always one of
    academic-commercialization-agent's sample whose coverage at M runs to its
    two-hour limit: #145, #150, #155, #166 three times and #173. The loop set
    each one's folder aside in `slice-5-sample/discarded/` when its turn came
    again, and replayed it from its start.
  - On 2026-12-23, each of the ten record files holds exactly the pull
    requests that its log has as replayed, each once, and each log one done
    entry for each line of its manifest (FACT, checked by the agent over the
    logs and the record files).

## K20

K20 held (FACT): on 2026-12-16, EvoScientist's #36, replayed alone into its
sample's record file, had a coverage at M of 165 files of M's worktree, 44 of
them outside the `EvoScientist` package, all under `tests/`; and one record,
#36's, is the first line of EvoScientist's record file of the sample. The
loop then replayed the rest of that sample after it.

## The summaries

| Replay | Replayed | Not replayed, and why | Red | Inherited failures | Rejected, collection-error |
|---|---|---|---|---|---|
| EvoScientist's sample | 100 | 0 | 2 | 0 | 0 |
| academic-commercialization-agent's sample | 80 | 20, coverage at M not recorded | 0 | 0 | 0 |
| clangen's sample | 99 | 1, coverage at M not recorded | 10 | 59 | 0 |
| genai-prices' sample | 100 | 0 | 0 | 0 | 0 |
| kitaru's sample | 99 | 1, environment at the head not built | 5 | 5 | 0 |
| EvoScientist's CSV | 53 | 0 | 26 | 0 | 2 |
| academic-commercialization-agent's CSV | 2 | 49, coverage at M not recorded | 0 | 0 | 0 |
| clangen's CSV | 118 | 0 | 40 | 17 | 14 |
| genai-prices' CSV | 26 | 22, coverage at M not recorded | 23 | 3 | 0 |
| kitaru's CSV | 18 | 12: 11 environments at M not built, 1 at the head | 13 | 0 | 0 |

FACT, from `summary-sample.txt` and `summary-red.txt`. Red: a record that
says `caught` or `missed`, as Slice 2's Terms define it. No pull request was
left out for an interpreter hidden by the sandbox.

## The Fifth bet's figures

The savings, from each pilot's report over its sample's record file (FACT):

| Pilot | Evaluated PRs | Floor rate | Tests unmeasured | No-column rate | Savings |
|---|---|---|---|---|---|
| EvoScientist | 100 | 37% | 0.8% | 28% | 44.8% |
| academic-commercialization-agent | 80 | 7.5% | 0.7% | 92.5% | 81.5% |
| clangen | 99 | 0% | 0% | 89.9% | 77.3% |
| genai-prices | 100 | 1% | 0.8% | 94% | 89.7% |
| kitaru | 99 | 49.5% | 1.4% | 50.5% | 49.5% |

The miss rate, from each pilot's report over its CSV's record file, and the
bound of the counts added, by `clopper_pearson_upper` (FACT):

| Pilot | Missed | PRs with a red run | Its own bound |
|---|---|---|---|
| EvoScientist | 0 | 26 | 10.9% |
| academic-commercialization-agent | 0 | 0 | none |
| clangen | 19 | 40 | 61.5% |
| genai-prices | 15 | 23 | 81.4% |
| kitaru | 2 | 13 | 41% |
| The five | 36 | 102 | 43.8% |

- The environments not built: 105 of the 800 pull requests of the ten
  manifests, 13.1%: 92 whose coverage at M was not recorded, 21 of the
  samples' and 71 of the CSVs'; 11 environments at M not built, all of
  kitaru's CSV; and 2 at the head, kitaru's #1271, which is in its sample and
  in its CSV. No run was rejected with the input `coverage`, and no
  interpreter was hidden, so none counts among them. The tool rejected 16
  runs, all for `collection-error` with the input `junit`: 2 of
  EvoScientist's CSV and 14 of clangen's; they count in no figure (FACT). On
  2026-12-17, `slice-5-findings.md` forecast 104 pull requests not replayed,
  against the 79 that D-048 had counted (FACT).
- So, as the records stand: each pilot's savings are at least 25%, the
  lowest EvoScientist's 44.8%; the bound, 43.8%, is 15% or more, so that
  clause of the Fifth bet's Kill signal fires; and 13.1% of the environments
  were not built, below 20% (FACT, by the Kill signal's words). The outcome,
  on 2026-12-31, is the user's.
- 34 of the 36 missed pull requests are clangen's and genai-prices'
  (FACT).

## The package's column, beside the figures

The paired evaluation ran on 2026-12-23, from 19:18:31Z, in some five
minutes, `notes/slice-5/evaluate_package.py` from this repository at 5c405c4
with the tool at 6763be8, once for each pilot of each work directory. Each of
its 695 tool steps, the samples' 478 and the CSVs' 217, ended with the
replay's own exit code; each copy of the coverage at M purged at least one
measured file; and each record file of the package's column holds the
replay's runs, line by line, which the script checks before it writes one
(FACT, from its output).

Slice 1's report over each record file of the package's column, beside the
replay's own, with no threshold (D-043, decision 3; FACT):

| Pilot | Savings, all its Python | Savings, its package | Tests unmeasured, all / package | No-column rate, all / package | Missed of red, all / package |
|---|---|---|---|---|---|
| EvoScientist | 44.8% | 44.9% | 0.8% / 2.6% | 28% / 59% | 0 of 26 / 0 of 26 |
| academic-commercialization-agent | 81.5% | 63.1% | 0.7% / 31.8% | 92.5% / 92.5% | 0 of 0 / 0 of 0 |
| clangen | 77.3% | 77.3% | 0% / 3% | 89.9% / 90.9% | 19 of 40 / 19 of 40 |
| genai-prices | 89.7% | 82.4% | 0.8% / 3.1% | 94% / 99% | 15 of 23 / 16 of 23 |
| kitaru | 49.5% | 23.2% | 1.4% / 26.1% | 50.5% / 50.5% | 2 of 13 / 0 of 13 |

The savings and the rates come from the samples' reports, the misses from
the CSVs'. With the package's column, the five CSVs' counts added give 35
missed pull requests out of 102 with a red run, a bound of 42.8%, against
the replay's 36 and 43.8% (FACT, by `clopper_pearson_upper`).

## What the replay found

- academic-commercialization-agent: 20 of its sample's pull requests and 49
  of its CSV's are not replayed, each for a coverage at M that failed: 21 of
  them at the harness's two-hour limit, and 48 with exit 3, such as #187's
  "1 failed, 1546 passed, 1 skipped, 63 deselected, 11601 errors" (FACT, from
  the logs). `tests/test_server_receipts.py::`
  `test_receipt_storage_faults_fail_before_admission[connect]` replaces
  `sqlite3.connect`, which coverage.py uses too, and every later test errs.
  The test came with d8daa31 (2026-09-10), and D-048's rule, which looked for
  another text, left it in the draw: by git, 20 of the sample's 100 Ms hold
  it, #133 to #174, and 49 of the CSV's 51 rows (FACT, from
  `slice-5-receipt-faults.py`, on 2026-12-17). Why it always loses the
  coverage, read in coverage 7.16.2 and pytest-cov and not run apart: with a
  context for each test, coverage opens its data file with `sqlite3.connect`
  at each change of context; the test's `monkeypatch` is undone in its
  teardown, which starts with such a change, so it fails there, and
  `sqlite3.connect` stays replaced for the rest of the session (INFERENCE).
  So that pilot's savings rest on 80 pull requests, and its CSV gives the
  bound none.
- genai-prices' CSV: its 22 pull requests not replayed each ended their
  coverage at M with exit 1 in under a second, with no coverage file, the
  last line of each output "coverage.exceptions.CoverageWarning: --include
  is ignored because --source is set (include-ignored)" (FACT). That is one
  of the causes that D-048 names, `include` in `[tool.coverage.run]` with
  "error" among the `filterwarnings`, which the draw kept out of the sample
  and the CSV holds as it is (INFERENCE, from the Terms).
- kitaru's CSV: its 11 environments at M not built each ended "error: Extra
  `server` is not defined in the `optional-dependencies` table for `kitaru`"
  (FACT), the other cause that the draw kept out of the sample. #1271's head,
  in both of kitaru's manifests, fails to build with "Readme file does not
  exist: README.md" (FACT, from its log).
- clangen's #4481: its coverage at M waited until the two-hour limit after
  `test_bulk_skip` went over its 120 s, with twelve other suites running on
  the machine (note 132).
- The missed pull requests, none classified (FACT, from the reports and the
  logs' done entries):
  - clangen's sample: 9 of its 10 red pull requests are missed, with 51
    failed tests left out, 48 of them in `tests/test_interactions.py`; all 51
    are inherited, failed at M too.
  - clangen's CSV: 19 of 40 missed; 63 failed tests left out, in 20 runs, 12
    of them inherited. The paths with no column in those runs are most often
    under `resources/lang/`, in 10 of the 20, then `sprites/` and
    `resources/dicts/`.
  - genai-prices' CSV: 15 of 23 missed; 33 failed tests left out, in 15 runs,
    3 of them inherited. Their paths with no column are under
    `prices/providers/` and `prices/new_data/` in 13 runs each, `packages/js/`
    and `packages/go/` in 12, and `README.md` in 10.
  - kitaru: 2 of its CSV's 13 missed, 3 failed tests left out, under
    `tests/scripts/`, with paths with no column under `packages/` and
    `docker/`, among others; and 2 of its sample's 5, each with one failed test left out,
    `tests/scripts/test_ci_offline_wheels.py::test_uv_temporary_lock_files_stay_out_of_changes`,
    inherited.
  - Whether those failures are file dependencies is for a person to say
    (Non-goals).
- The machine's load moves the savings: python-sdk's #1882, in scratch
  replays during this one, gave 86.7% in Slice 4, 87.6% on a quiet machine,
  85.3% with some 9 to 12 cores in use and 81.8% with all 16 (FACT, from
  `slice-5-findings.md`). `run.out` gives, for each pull request, the cores
  that the machine used while it ran.
