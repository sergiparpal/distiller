# An external review, checked, 2026-12-01

On 2026-12-01 the user brought a review of the project that an AI chatbot
wrote from the public repository: what the Distiller has shown, the limits it
met, how other projects deal with such limits, and which experiments it would
run next. The user asked which parts of it hold, and then that what is of use
later be written down. The agent checked it reading only: this repository, its
notes and `docs/C6-destilador-revisada.md`, which git ignores; the pages that
the review cites, through three subagents; and Ekstazi's paper. Nothing of the
Distiller or of a pilot ran. The review itself is not kept: this note keeps
what is of use later, and notes 114 to 116 of `TASKS.md` what is left to do.

## What holds

- Its figures, 23 of them, match this repository (FACT): Slice 1's 292 of
  2,460 tests (D-005), 44 of 53 pull requests with the floor matched, 97 runs
  and 16.8% (D-007); the window's 3 missed out of 52 and 14.2%, all three from
  one flaky test (D-017); Slice 3's 506 pull requests, 28 environments not
  built, 106 runs rejected, 372 evaluated, 306 red, 10 missed, 3.3%, a bound
  of 5.5%, a savings line of 46.9% that does not apply, and 52.7% of the tests
  unmeasured (`2026-11-27-slice-3-replay.md`); 64 of the 70 failed tests left
  out pydantic's, in 11 runs, 10 of which change a path under `pydantic-core/`
  that has no column (the report); 5 of the 64 runs rejected for
  `collection-error` with 167 failed tests beside their errors (note 112); and
  the 8 of #4962 and #5050 (D-023). Three of its sentences stretch them: in the
  shadow no run "triggers" the whole suite, the selection would have taken it;
  the 28 are environments not built, not pull requests that could not be
  reproduced; and tests ran beside the collection errors in more than 5 of the
  64 runs, while they failed in 5.
- Its closing advice, which the agent shares (OPINION): a rule is worth what it
  changes in risk and in time together, per project, on pull requests nobody
  has seen, as C6 §11's dial and D-007 have it.

## What does not hold (FACT)

- The cause of #5097's three failed tests left out, which it puts down to code
  that runs at import, before pytest gives it to a test. `test/test_ssl.py` has
  no column because `pilots/urllib3.toml`'s `coverage_source` is `urllib3`
  (D-023). Its remedy, following imports between test modules, is option D of
  `2026-11-20-next-bet-options.md`.
- That a rerun of the failed tests alone hid order-dependent failures among the
  8 of #4962 and #5050: all 8 failed again in the rerun
  (`2026-11-21-failed-tests-left-out.md`). Where such failures could hide is
  among the failures discarded as not reproduced, 117 in the window and 35 in
  Slice 3, as the reports' Reruns lines say.
- Pydantic's 64 as native code that Python's coverage cannot see. Their causes
  are the user's to classify (note 111), and the paths with no column of their
  runs are not Rust alone: #12873's hold
  `pydantic-core/python/pydantic_core/core_schema.py`, and several hold test
  files, since `pilots/pydantic.toml`'s `coverage_source` is `pydantic`.
- That bazel-diff "can relate different languages" when a project declares the
  relation: its README says nothing of the kind.
- Its method: it would check each new rule on the cases that suggested it,
  #5097's three, pydantic's 64 and the first pilot's `results*/`. A rule written
  from those cases catches them by construction, against D-007 and D-017, and
  option D asks for "data not yet seen". #5097 was caught, so its three change
  no miss rate; and the first pilot had no red run, so no window of it holds
  red pull requests.

## What it adds

### Directory listings

The review points out that a test that lists a directory can fail on a file
added to it, which no run at M could have opened. Among Slice 3's failed tests
left out (`2026-11-27-slice-3-failed-tests-left-out.md`, FACT):
`tests/test_exports.py::test_public_internal` globs `pydantic/*.py`, and
#12840 adds `pydantic/models.py` and `pydantic/pydantic.py`;
`test_generated_files` is parametrized over `web/gen/*.py`, globbed when its
module is collected, and #8424 adds `web/gen/status_codes.py`; and
`test_tuya_spell` takes every quirk that `zhaquirks` registers when imported,
and #4801 adds `zhaquirks/tuya/ts0726.py`; the test's module calls
`zhaquirks.setup()` when pytest collects it, which imports every module that
`pkgutil.walk_packages` lists in the package (read at #4801's head on
2026-12-02). None of them is classified here. C6 §6's
tracing is a hook on file opens, with a window per test (translated): it would
see neither a listing nor what a module reads while pytest collects it, as note
109 found for zha-device-handlers' quirks, and no trace at M can give a column
to a file that M lacks (INFERENCE). D-005's audit of the first pilot counted the
tests that list a directory holding a data file, beside those that read one.
Notes 114 and 115; on 2026-12-02 D-034 settled note 114: a file that a pull
request adds is never F.

### Precedents read (FACT)

Read through subagents, whose fetch tool passes a page through a model; the
quotes come from what they report as read word for word.

- CircleCI: `full-test-run-paths` and `test-selection-rules`, in
  `2026-11-21-native-selection-check.md`'s "Found later".
- Ekstazi (Gligoric, Eloussi and Marinov, ISSTA 2015,
  https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf):
  for each test entity, "a test method or a test class", it saves "the names
  and checksums of the files that the entity uses during execution", which "can
  be either executable code (e.g., .class files in Java) or external resources
  (e.g., configuration files)". C6 §15 names it. Read by the agent from a text
  that a script extracted from the PDF, which lost the spaces between words;
  the quotes put them back.
- prunepytest (https://github.com/prunepytest/prunepytest): "an accurate
  module-level import graph", from which it picks "a _safe_ set of test files";
  it checks that the imports it parses are "a _superset_" of those seen when
  the code is imported, and over the whole suite with `--prune-no-select`; "it
  will not catch more complicated test dependencies, such as dependencies on
  config files, or data-driven test cases". It is not open source: "So it's
  not actually Open Source? No." A precedent for option D.
- bazel-diff (https://github.com/Tinder/bazel-diff): `explain`, over the edges
  that `generate-hashes --depEdgesFile` writes, shows "the dependency path the
  change travelled along".
- pytest-reportlog (https://github.com/pytest-dev/pytest-reportlog):
  `--report-log=FILE` writes a JSON line for each event "as the test session
  executes", a `CollectReport` for collection and a `TestReport` for each phase
  of a test, flushed after each line: an input that tells collection errors
  from results, should note 112 have such runs evaluated.
- pytest-random-order (https://github.com/pytest-dev/pytest-random-order):
  `--random-order`, `--random-order-bucket` and `--random-order-seed`, the seed
  reported in each run; "From v1.0.0 onwards, this plugin no longer randomises
  tests by default". C6 §7 asks for a randomized order.
- Develocity (https://docs.develocity.ai/predictive-test-selection/): its
  simulator reports "% Task/Goal failures predicted" and "% Test failures
  predicted", one figure by task or goal and one by test.

### For a later bet (OPINION)

- Savings, option C: between the floor and §6's tracing stands a rule that the
  team declares, from a path to the tests that read it, as CircleCI's
  `test-selection-rules`. It costs a map to keep, C6 §15's axis of integration,
  and an incomplete map passes for a complete one, as C6 §6 says of partial
  tracing. A savings bet could compare the floor, such a map and tracing, on
  pilots chosen before any figure of theirs is seen, over a window of green and
  red pull requests.
- In such a bet, running the selected subset for real on a sample would measure
  what JUnit's times cannot: the job's minutes, start-up and collection
  included, and whether a test's outcome changes when the tests that ran before
  it do not, which every figure of the shadow assumes it does not (C6 §7).
- pydantic-core, once note 111 is classified, if its failures are C: a declared
  relation from `pydantic-core/` to the tests that use it would likely take
  almost the whole suite, since pydantic's models run through `pydantic_core`
  (INFERENCE), as a floor pattern would; the other way is to measure the Rust
  code per test [VERIFY: whether LLVM's source-based coverage can be split by
  test].
- A figure by failed test beside the miss rate by pull request, as Develocity
  gives both: a change to the SPEC's report, the user's.

## For a next external review (OPINION)

The review proposed again much that C6 holds: tracing the files that a test
reads (§6), a randomized order (§7), a static envelope (§14), and Bazel,
Ekstazi and Launchable among its precedents (§15). It could not read C6: git
ignores it, while the SPEC cites its sections, among them §13.2, which decides
whether tracing is built. The README describes Slice 1 alone (note 116), so the
review rebuilt the rest from the notes, where it mixed up the causes above. A
next review would do better with C6's cited sections, or a summary of them, and
asked to say, for each proposal, on which pull requests nobody has seen it
would be measured. Whether to share C6 is the user's.
