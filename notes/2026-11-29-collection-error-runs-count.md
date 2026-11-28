# Slice 3's runs rejected for collection errors: the failed tests beside them, 2026-11-29

Note 112 of `TASKS.md`: under pytest-xdist, a full run with collection errors
runs the tests that it could collect too, and the tool rejects such a run with
`collection-error` whatever else its JUnit holds, so a failed test there counts
in no figure. Of the 64 runs that Slice 3's replay rejected for
`collection-error`, `2026-11-28-rejected-junit-check.md` read the full-run JUnit
of 15, and found failed tests beside the collection errors in one of them,
zha-device-handlers' #5685, 10 of them. How many of the other 49 hold failed
tests beside their collection errors was not counted; this note counts it. As
the user approved on 2026-11-29, the rule below was written, and committed,
before any of those 49 runs' files was read.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## The runs

The 64 records of Slice 3's nine record files, as copied in
`2026-11-27-slice-3-records-<project>.jsonl`, whose `verdict` is `rejected`,
with `"reason":"collection-error"` and `"input":"junit"` (FACT, counted on
2026-11-29 from the records alone, which hold no test):

| Pilot | Runs | Of them, read by `2026-11-28-rejected-junit-check.md` |
|---|---|---|
| chonkie | 4 | 0 |
| click | 5 | 0 |
| electricitymaps-contrib | 2 | 1, #8897 |
| pydantic | 8 | 1, #14189 |
| rally | 1 | 0 |
| zha-device-handlers | 44 | 13 |
| All | 64 | 15 |

mitmproxy, pydantic-settings and verifiers have none. So the other 49 are
chonkie's 4, click's 5, electricitymaps-contrib's 1, pydantic's 7, rally's 1
and zha-device-handlers' 31.

## The rule

Written before any of the 49 runs' JUnit files, rerun files or log entries was
read (FACT, this note's first commit).

Where each run's files are:

- They are the files that the `inputs` of its pull request's `tool` step name
  in the pilot's log, `~/code/distiller-replay/slice-3/<project>.log`:
  `junit_file`, the full run's JUnit, and `rerun_file`, the rerun file, or
  none. Of the log, only those `inputs` are used.
- The full run's JUnit counts only if its SHA-256 is the record's
  `junit_sha256`. A run whose files are missing, or whose JUnit differs, is
  listed as not counted, with why.
- Both files are parsed with defusedxml, as the tool parses them. Nothing is
  run: no suite and no tool. The count is made by a script that only reads,
  and the note says where it is.

What is counted in each run, by the SPEC's definitions:

- Its collection errors: the test cases with an empty `classname` and an
  `error` whose message is `collection failure`, each module once, by its
  `name`, since a run under pytest-xdist may give one more than once.
- pytest's internal error, `classname="pytest"` and `name="internal"`, is not a
  test: it is listed if a file holds it. So is a test case that lacks a
  `classname` or a `name`, which is not counted.
- Its tests beside the collection errors: every other test case, each test
  once, by its pair (`classname`, `name`).
- Its failed tests beside them: the tests with at least one test case that has
  a `failure` or an `error`.
- Of those, the ones that the rerun file discards: the tests that it holds and
  whose test cases there have no `failure`, no `error` and no `skipped`, the
  only pass that discards a failure. With no rerun file, or with one that
  defusedxml cannot parse, which is listed, none is discarded. The others
  stand.

Each run is then in one class:

- **no failure beside**: no failed test beside its collection errors;
- **all discarded**: failed tests beside them, and the rerun file discards
  every one;
- **red beside**: at least one failed test beside them stands. With its
  collection errors set apart, such a run would be red by the SPEC's
  definition.

The note gives, for each run, its pilot, pull request, collection errors, tests
beside them, failed tests, discarded and standing, and its class; for each run
red beside, its standing failed tests by pair, grouped by `classname`; and the
totals for each pilot and for the 49, each failed test counted once for each
record, as D-021 counts the failed tests left out. Failures inherited from M
are not set apart, as they are not in evaluated runs.

The script runs first on the 15 runs that `2026-11-28-rejected-junit-check.md`
read, and its results there must be that note's: 759 collection errors, in each
run as many as that note's table gives modules; at #5685, 10 failed tests beside
them, all in `tests/test_tuya_spm01v2.py`, so with a `classname` that is
`tests.test_tuya_spm01v2` or starts with `tests.test_tuya_spm01v2.`; and no
failed test beside them in the other 14. If they are not, nothing of the 49 is
read, and the difference goes to the user.

What the count does not tell: whether the selection would have held a failed
test, since the tool evaluates no rejected run and this check runs none; and
whether a failure comes from the pull request's own change. It changes no
record and no figure: the Next bet's bound stays 5.5%, 10 missed pull requests
out of 306 with a red run, and whether a later slice evaluates such runs stays
the user's to decide (note 112).
