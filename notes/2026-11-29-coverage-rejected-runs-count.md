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

## The count

Read on 2026-11-29, after the rule's commit, 3aa6c69, by
`count_coverage_rejected_runs.py`, beside this note (FACT, unless labeled).

### The 372 evaluated records, checked first

The script found the files of all 372 evaluated records and classed each one as
its verdict gives: 306 red, the 296 `caught` and the 10 `missed`, and 66 not
red, the 66 `green`; none rejected anyway or not counted, and no difference. So
the 22 were read.

### The 22

| Pilot | Pull request | Tests | Failed | Discarded | Standing | Collection errors | Rerun file | Class |
|---|---|---|---|---|---|---|---|---|
| pydantic | #12593 | - | - | - | - | - | - | rejected anyway, no JUnit |
| pydantic | #12635 | - | - | - | - | - | - | rejected anyway, no JUnit |
| pydantic | #12660 | - | - | - | - | - | - | rejected anyway, no JUnit |
| pydantic | #12662 | - | - | - | - | - | - | rejected anyway, no JUnit |
| pydantic | #12680 | - | - | - | - | - | - | rejected anyway, no JUnit |
| pydantic | #12692 | - | - | - | - | - | - | rejected anyway, no JUnit |
| pydantic | #12693 | - | - | - | - | - | - | rejected anyway, no JUnit |
| pydantic-settings | #729 | 0 | 0 | 0 | 0 | 11 | none | rejected anyway, collection errors |
| pydantic-settings | #749 | 535 | 1 | 0 | 1 | 0 | read | red |
| pydantic-settings | #767 | 553 | 1 | 0 | 1 | 0 | read | red |
| pydantic-settings | #793 | 576 | 1 | 1 | 0 | 0 | read | not red |
| pydantic-settings | #807 | 0 | 0 | 0 | 0 | 2 | none | rejected anyway, collection errors |
| pydantic-settings | #822 | 588 | 2 | 0 | 2 | 0 | read | red |
| pydantic-settings | #852 | 617 | 1 | 0 | 1 | 0 | read | red |
| pydantic-settings | #862 | 616 | 1 | 0 | 1 | 0 | read | red |
| pydantic-settings | #882 | 626 | 1 | 0 | 1 | 0 | read | red |
| pydantic-settings | #884 | 630 | 2 | 0 | 2 | 0 | read | red |
| pydantic-settings | #893 | 0 | 0 | 0 | 0 | 1 | none | rejected anyway, collection errors |
| pydantic-settings | #906 | 0 | 0 | 0 | 0 | 1 | none | rejected anyway, collection errors |
| pydantic-settings | #924 | 700 | 28 | 0 | 28 | 0 | read | red |
| pydantic-settings | #940 | 713 | 7 | 0 | 7 | 0 | read | red |
| pydantic-settings | #953 | 732 | 1 | 0 | 1 | 0 | read | red |

| Pilot | Runs | Red | Not red | Rejected anyway | Not counted | Red beside | Failed | Discarded | Standing |
|---|---|---|---|---|---|---|---|---|---|
| pydantic | 7 | 0 | 0 | 7 | 0 | 0 | - | - | - |
| pydantic-settings | 15 | 10 | 1 | 4 | 0 | 0 | 46 | 1 | 45 |
| The 22 | 22 | 10 | 1 | 11 | 0 | 0 | 46 | 1 | 45 |

No JUnit held pytest's internal error or a test case with no `classname` or
`name`, and every rerun file that a step named was there and parsed.

Why the 11 are rejected anyway:

- pydantic-settings' #729, #807, #893 and #906: their JUnit files hold
  collection errors and no other test case, 11, 2, 1 and 1, so none is red
  beside (FACT).
- pydantic's 7: each record's `junit_sha256` is `null`, and each one's `full
  run` step in the pilot's log ended with exit code 139, the last line of its
  output being the list of extension modules that Python prints after `Fatal
  Python error: Segmentation fault` (FACT). Read after the count, the output of
  each one's `full run` and `coverage at M` steps shows both runs crashing at
  the same place, at 5% of the suite, in `bad_recursive` of
  `tests/pydantic_core/serializers/test_functions.py`, at lines 674 and 675
  (FACT). The harness installs no coverage at the head, only pytest-timeout,
  and the pilot's pytest options hold none (FACT, K18 in
  `2026-11-27-slice-3-replay.md` and `pilots/pydantic.toml`). So the crash does
  not need the coverage run at M, and is there at M, without the pull request's
  change, as at the head (FACT); that coverage's C tracer causes it, as note
  108 inferred, does not hold as it stands (INFERENCE). Whether the crash comes
  from the replay or from pydantic's code at those commits, and whether the
  CI's job crashed too, this count does not tell.

### The standing failed tests of the 10 runs red

Grouped by `classname`, with the number of tests in each group:

- #749, 1: `tests.test_docs` (1): `test_docs_examples[docs/index.md:193-246]`
- #767, 1: `tests.test_source_gcp_secret_manager.TestGoogleSecretManagerSettingsSource` (1): `test_secret_version_annotation_duplicate_alias_fail`
- #822, 2: `tests.test_precedence_and_merging` (1): `test_init_kwargs_override_env_with_alias_and_extra_forbid`; `tests.test_settings` (1): `test_alias_resolution_init_source`
- #852, 1: `tests.test_docs` (1): `test_docs_examples[docs/index.md:579-622]`
- #862, 1: `tests.test_source_gcp_secret_manager.TestGoogleSecretManagerSettingsSource` (1): `test_secret_manager_mapping_getitem_access_error`
- #882, 1: `tests.test_docs` (1): `test_docs_examples[docs/index.md:2823-2848]`
- #884, 2: `tests.test_docs` (2): `test_docs_examples[docs/index.md:3189-3211]`, `test_docs_examples[docs/index.md:3220-3233]`
- #924, 28: `tests.test_docs` (28): `test_docs_examples` for 28 examples of `docs/index.md`, from `docs/index.md:23-83` to `docs/index.md:3311-3343`
- #940, 7: `tests.test_settings` (7): `test_env_file_depth_finds_parent`, `test_env_file_depth_from_init_kwarg`, `test_env_file_depth_init_kwarg_overrides_config`, `test_env_file_depth_nearest_wins`, `test_env_file_depth_nested_relative_path`, `test_multiple_env_file_depth`, `test_read_dotenv_vars_with_depth`
- #953, 1: `tests.test_docs` (1): `test_docs_examples[docs/index.md:322-363]`

34 of the 45 are examples of `docs/index.md`, which `tests/test_docs.py` runs
(FACT).

## What it says of note 108

- Of the 22, 10 are red: pydantic-settings' #749, #767, #822, #852, #862,
  #882, #884, #924, #940 and #953, with 45 failed tests that stand after the
  rerun (FACT). With a coverage at M that the tool could use, they would be 10
  more pull requests with a red run; whether the selection would have held
  their failed tests, this count does not tell.
- pydantic-settings' #793 is not red: its one failed test passed in the rerun.
  The other 11 would be rejected anyway, pydantic's 7 since their full runs
  crashed and wrote no JUnit, and pydantic-settings' 4 for their collection
  errors (FACT). So a coverage run at M that worked would have added 10 pull
  requests with a red run, all pydantic-settings', and no other (INFERENCE,
  from the SPEC's rules).
- The bound, by `clopper_pearson_upper` and rounded as the report rounds it,
  with r = 10, c = 0 and p = 21 (FACT, 2026-11-29):

  | Case | Missed | Out of | Bound |
  |---|---|---|---|
  | As the report gives it | 10 | 306 | 5.5% |
  | A, the 10 red all caught | 10 | 316 | 5.3% |
  | A, the 10 red all missed | 20 | 316 | 9.1% |
  | B, with note 112's 5, all caught | 10 | 321 | 5.2% |
  | B, with note 112's 5, all missed | 25 | 321 | 10.7% |
  | C, the 21 and note 112's 5, all missed | 36 | 332 | 14.1% |

  In A, no number of the 10 missed brings the bound to 10%: with all 10 missed
  it is 9.06%. In B, it takes 14 of the 15 missed, a figure that the rule did
  not ask for. C takes the 11 rejected anyway as red and missed too, which by
  the SPEC they cannot be. Among the 306, 10 were missed (FACT).
- No record and no figure changes: the Next bet's bound stays 5.5%, 10 missed
  pull requests out of 306 with a red run. Whether a later slice runs the
  coverage at M otherwise, which would give pydantic-settings' 10 their
  records, or counts such a pull request as not replayed and says why, stays
  the user's to decide (note 108). A coverage run at M that worked would not
  give pydantic's 7 a record, since their full runs crashed too (INFERENCE).

## Where the evidence is

- `count_coverage_rejected_runs.py`, beside this note, reads only: the
  records' copies beside this note, and the pilots' logs and the runs' JUnit
  and rerun files in the replay's work directory,
  `~/code/distiller-replay/slice-3/`. Run from the repository's root as its
  docstring says, `evaluated` gives the check on the 372 and `rejected` makes
  that check again and then gives the table of the 22 and the totals (FACT, run
  on 2026-11-29). Its two outputs, from which the tables and lists were
  written, are in the session's scratchpad, which may be gone.
- The bounds come from `clopper_pearson_upper` in `src/distiller/report.py`,
  run with `PYTHONPATH=src` on the counts above. Where pydantic's 7 runs
  crashed comes from the output of their `full run` and `coverage at M` steps
  in `pydantic.log`, read after the count.
