# Slice 3's runs rejected for their coverage at M: how many are red, 2026-11-29

Note 108 of `TASKS.md`: in Slice 3's replay, 22 runs were rejected with
`unusable-input` and `coverage`, since the coverage at M wrote no file that the
tool could use, for a cause of the replay's and not of the pull requests'
(`2026-11-27-slice-3-replay.md`): pydantic-settings' 15, whose coverage runs at
M stopped at a `CoverageWarning` raised as an error, and pydantic's 7, whose
coverage runs at M ended with a segmentation fault. The tool evaluates no
rejected run, so the Next bet's bound, 5.5%, 10 missed pull requests out of 306
with a red run, does not see them, and how many of them are red was not
counted: that note expected some 14 with a red run among pydantic-settings' 19
pull requests replayed, of which 4 were evaluated (an inference there). This
note counts it. As the user approved on 2026-11-29, the rule below was written,
and committed, before any of the 22 runs' files was read.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## The runs

The 22 records of Slice 3's nine record files, as copied in
`2026-11-27-slice-3-records-<project>.jsonl`, whose `verdict` is `rejected`,
with `"reason":"unusable-input"` and `"input":"coverage"` (FACT, counted on
2026-11-29 from the records alone: a rejected record holds only `format`,
`head`, `junit_sha256`, `pr`, `verdict`, `reason` and `input`, and no test):

| Pilot | Runs | Pull requests | `junit_sha256` |
|---|---|---|---|
| pydantic | 7 | #12593, #12635, #12660, #12662, #12680, #12692, #12693 | `null` in all 7 |
| pydantic-settings | 15 | #729, #749, #767, #793, #807, #822, #852, #862, #882, #884, #893, #906, #924, #940, #953 | a SHA-256 in all 15 |
| All | 22 | | |

None of the 22 pull requests has another record in its pilot's file, so none is
among the 372 evaluated records, 296 `caught`, 10 `missed` and 66 `green`, nor
among the 306 pull requests with a red run (FACT). The SPEC writes
`junit_sha256` as `null` "if there is no such file or it cannot be read", and
rejects with `unusable-input` and `junit` a run whose full-run JUnit is missing
or cannot be read (FACT, from the SPEC's record and rejection rules). So the
tool had no full-run JUnit that it could read for pydantic's 7. That the harness
ran their full runs all the same, as it ran pydantic-settings' 15, whose JUnit
the tool read, is an inference from the SPEC's "How a replay goes", which has no
step that stops a pull request after a coverage run at M that fails.

## The rule

Written before any of the 22 runs' JUnit files, rerun files or log entries was
read (FACT, this note's first commit).

Where each run's files are, as for note 112
(`2026-11-29-collection-error-runs-count.md`):

- They are the files that the `inputs` of its pull request's `tool` step name
  in the pilot's log, `~/code/distiller-replay/slice-3/<project>.log`:
  `junit_file`, the full run's JUnit, and `rerun_file`, the rerun file, or
  none.
- The full run's JUnit counts only if its SHA-256 is the record's
  `junit_sha256`. A record whose `junit_sha256` is `null` has no JUnit to count.
- Both files are parsed with defusedxml, as the tool parses them. Nothing is
  run: no suite and no tool. The count is made by a script that only reads,
  and the note says where it is.

What is read in a full run's JUnit, by the SPEC's definitions:

- its collection errors: the test cases with an empty `classname` and an
  `error` whose message is `collection failure`, each module once, by its
  `name`;
- pytest's internal error, `classname="pytest"` and `name="internal"`, and any
  test case that lacks a `classname` or a `name`;
- its tests: every other test case, each test once, by its pair (`classname`,
  `name`);
- its failed tests: the tests with at least one test case that has a `failure`
  or an `error`;
- of those, the ones that the rerun file discards: the tests that it holds and
  whose test cases there have no `failure`, no `error` and no `skipped`, the
  only pass that discards a failure. With no rerun file, none is discarded. The
  others stand.

Of Rule 5's checks of a test case, the script makes only these: a `time` that
Rule 5 would refuse is not looked for, since pytest writes every `time` as
`f"{duration:.3f}"` (the SPEC's "Checked").

Each run is then in one class:

- **red**: its JUnit counts, parses, and holds no collection error, no internal
  error and no test case without a `classname` or a `name`; its rerun file, if
  it has one, parses; and at least one failed test stands. With a coverage at M
  that the tool could use, the tool would have evaluated it, and it would be one
  more pull request with a red run, by the SPEC's definition of a red run.
- **not red**: as for red, but no failed test stands, none having failed or the
  rerun file discarding every one.
- **rejected anyway**: its record's `junit_sha256` is `null`; or its JUnit does
  not parse, or holds a collection error, pytest's internal error or a test
  case without a `classname` or a `name`; or its rerun file does not parse.
  With a coverage at M that the tool could use, the tool would still have
  rejected it, for its `junit`, its `rerun` or `collection-error`, so it could
  not be one of the pull requests with a red run. One with a collection error
  and failed tests beside it that stand is also **red beside**, as note 112
  counts its runs.
- **not counted**: no `tool` step of its pull request names a JUnit file with
  the record's SHA-256, or the rerun file that the step names is missing: its
  files cannot tell.

The note gives, for each of the 22, its pilot, pull request, tests, failed
tests, discarded and standing, rerun file, collection errors and class; for
each red run, its standing failed tests, grouped by `classname`, with the
number in each group; for each run rejected anyway or not counted, why, and for
a run with no JUnit, the exit code of its `full run` step in the pilot's log and
the last line of that step's output that is not empty, which tell why the tool
had no JUnit; and the totals by class, for each pilot and for the 22. Failures
inherited from M are not set apart, as they are not in evaluated runs.

With r the runs red, c the runs red beside and p the runs that are not "not
red", the bound is computed with `clopper_pearson_upper`, as Slice 1's report
computes it:

- **A.** The r runs red added to the 306: if all were caught, 10 missed out of
  306 + r; if all were missed, 10 + r out of 306 + r; and the fewest of them
  missed that would bring the bound to 10% or more, before the report rounds
  it, if any.
- **B.** Those, with the c runs red beside and note 112's 5, set apart from
  their collection errors as note 112 sets them: if all were caught, 10 out of
  311 + r + c; if all were missed, 15 + r + c out of 311 + r + c.
- **C.** The most pessimistic: each of the p runs taken as a pull request with a
  red run that was missed, and note 112's 5 missed too: 15 + p out of 311 + p.

Before it reads any of the 22 runs' files, the script classifies the 372
evaluated records by the same rule, each from its own files: each must come out
red if its verdict is `caught` or `missed`, and not red if it is `green`, and
the files of each must be found. If any differs, nothing of the 22 is read, and
the difference goes to the user.

What the count does not tell: whether the selection would have held a failed
test, since there is no coverage at M that the tool could use, and this check
runs nothing; nor whether a failure comes from the pull request's own change. It
changes no record and no figure: the Next bet's bound stays 5.5%, 10 missed pull
requests out of 306 with a red run, and whether a later slice runs the coverage
at M otherwise, or counts such a pull request as not replayed and says why,
stays the user's to decide (note 108).
