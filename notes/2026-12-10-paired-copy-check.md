# The check of the paired evaluation's copy, 2026-12-10

Decision 3 of D-043: the fifth bet measures the selector with the column of
the repository's Python, recorded at M with `--cov=.` (decision 1), and beside
it, with no threshold, the selector with the package's column, "from the same
replay: each pull request's kept inputs evaluated again with a copy of the
coverage at M that keeps the package's files alone, by a script committed
before the first record, once a check shows that such a copy gives the rows
that `--cov=<package>` would [VERIFY]; if it does not, two replays of the
CSVs' rows, one with each column". `2026-12-09-fifth-bet-decisions.md` left
unchecked too that the kept inputs and the clone are enough to evaluate again.

This note holds both checks, as the user approved their plan on 2026-12-10:
first their rules, committed with their scripts before any coverage is
recorded for them and before any kept input is evaluated again; then what they
gave. No record of a pilot of the fifth bet is written, and none of its
figures is read.

Labels: **FACT** = in the output of the scripts named, run on the day given;
**INFERENCE**; **OPINION**; **[VERIFY]** = not checked.

## The rules, fixed before any run

### The copy

- `fifth-bet/package_copy.py` makes it: it copies a coverage file and, with
  `CoverageData.purge_files` of coverage 7.16.2, the version that the harness
  records with (Rule 4), deletes the lines of every measured file that does not
  map to a path under the package's directory in M's tree. A recorded file maps
  by the SPEC's rule: to the longest path among the files of M's tree that the
  recorded path equals or ends with right after a `/`. A purged file stays
  listed as measured, with no line, and by the SPEC's Terms such a file is in
  no row and is not import-only. Nothing else of the file changes.
- Each pilot's package directory, from its configuration's `coverage_source`
  and its tree at the heads of its CSV's oldest and newest rows: EvoScientist,
  `EvoScientist`; academic-commercialization-agent, `src/academic_agent`;
  clangen, `scripts`; genai-prices, `packages/python/genai_prices`; and kitaru,
  `src/kitaru`. `fifth-bet/check_copy.py` holds them, and the bet's paired
  evaluation would take the same script and directories.

### The recordings

- The pilots: the fifth bet's five (D-043, D-044, D-046), each with its
  configuration of D-024's checks, `pilot-search/pilots/EvoScientist.toml`,
  `pilot-search/500-999/pilots/academic-commercialization-agent.toml` and
  `pilot-search/250-499/pilots/<project>.toml` for the other three, and the
  tests that D-024's rule deselected in its checks, from its
  `<project>-feasibility.json` beside its CSV, as `--deselect` options, as its
  configuration for the bet will hold them (D-043, decision 9).
- Two Ms for each: those of its CSV's oldest and newest rows whose head its
  clone holds, by the run's start, each found as the harness finds it: the
  base commit, the last commit of the base branch before the run started, and
  M, its merge-base with the tested head.
- At each M the coverage is recorded three times, in this order, each in a
  worktree and an environment of its own, built with Rule 4's plugins: A1, with
  the configuration's `coverage_source`, the package; B, with
  `coverage_source = "."`; and A2, with the package again, so that A1 and A2
  show how two identical recordings differ. `fifth-bet/check_copy.py` runs
  them with the harness's own modules, `environment.build` with
  `for_coverage=True` and `suite.record_coverage`, as `feasibility.py` runs
  its builds and suites, so that each recording is the replay's:
  `--cov=<source> --cov-context=test` and `COVERAGE_CORE=ctrace`, inside
  bubblewrap. B' is the copy of B that `package_copy.py` makes.

### The comparison

- For each of A1, A2 and B', the Terms of Slice 1 in the SPEC, computed by
  `check_copy.py` with coverage's own API and not with the tool's code: each
  test's row, the set of repository files, mapped by the rule above, with at
  least one line recorded in one of its test contexts (`<node id>|setup`,
  `|run` or `|teardown`, split at the last `|`); the columns, the files in at
  least one row; and the import-only files, those with lines, all of them
  recorded outside any test context.
- A recording fails when its environment is not built, when pytest ends with
  an exit code other than 0 or 1, or when it leaves no coverage data file as
  the SPEC's Terms define one, which coverage reads without an error and which
  lists at least one measured file. The references are A1 and A2, those of
  them that did not fail.
- The copy holds at an M when no test has a row in B' that differs from its
  row in every reference, a test with no row in one of them counting as a row
  that differs; when no file is a column in B' and in no reference, or a
  column in every reference and not in B'; and the same for the import-only
  files. With A1 and A2 alike, that is B' alike them; where they differ, from
  one recording to the next, B' may side with either.
- Beside the Terms, the tool's own reading: `evaluate` of
  `~/code/distiller-tool` at 6763be8, as the replays ran it, given the row's
  pull request, tested head and base commit, M, and the JUnit at M of the
  first reference, once with each reference and once with B' as its
  coverage, each into a record file of its own. Where the references' records
  are one line, the copy holds at that M only if its record with B' is that
  line too.
- If B fails, the copy does not hold at that M, since the bet's replay records
  B, unless both A1 and A2 failed too. With no reference, the M is not
  checked, and the note says why.
- The copy holds for the bet when it holds at all ten Ms. If it does, by
  D-043 the bet's paired evaluation takes the copy; if it does not, two
  replays of the CSVs' rows, one with each column. An M not checked leaves
  that choice to the user.

### Evaluating kept inputs again

- `fifth-bet/evaluate_again.py` takes, for each of Slice 4's four pilots, the
  replay of its CSV in `~/code/distiller-replay/slice-4-red/`, and evaluates
  again every tool step of its log that ended with exit 0 or 3, in the log's
  order, with the step's own inputs, the clone among them, into a new record
  file, by `tool.evaluate` and the same checkout of the tool, at 6763be8, with
  git 2.43.0.
- The kept inputs and the clone are enough to evaluate again when each new
  record file is, byte for byte, the record file that the replay wrote, as
  Slice 2's Invariant says.

### Where

The recordings, the copies and the tool's record files go in
`~/.cache/distiller-pilot-search/work/copy-check/<project>/<run id>/`, and the
new record files of Slice 4's pilots in
`~/.cache/distiller-pilot-search/work/copy-check/again/`. The outputs are
`fifth-bet/<project>-copy-check.json` and `fifth-bet/evaluated-again.json`. No
step calls GitHub.

### The scripts, tried before the commit

FACT, 2026-12-10: before this commit, the copy and the Terms were tried on a
scratch copy of one of Slice 4's kept coverage files, python-sdk's at #3129's
M, 3a6f2996cdd8, recorded with `--cov=mcp`, and no tool ran. Cut to `src/mcp`,
the copy purged no file and gave the original's Terms: 4062 tests with a row,
85 columns and 28 import-only files. Cut to `src/mcp/server` and to
`src/mcp/client`, it purged 55 and 93 of the 115 measured files, and its
Terms were the original's cut to that directory: each row, the columns and
the import-only files, with the tests whose row was left empty taken out. The
kept file was the same bytes after. For each pilot, its two rows' base commits
and Ms were found in its clone, with the package's directory present at both.

## What the checks gave

### Evaluating kept inputs again

FACT, 2026-12-10, `fifth-bet/evaluated-again.json`: in Slice 4's four logs,
every tool step ended with exit 0 or 3, 370 in all: gdsfactory's 24,
maigret's 23, python-sdk's 290 and wemake-python-styleguide's 33. Evaluated
again, each ended with the exit code that its log gives, and each pilot's new
record file is, byte for byte, the record file that the replay wrote. So the
kept inputs and the clone are enough to evaluate again, with the tool at
6763be8 and git 2.43.0, as Slice 2's Invariant says.

### The copy

FACT, 2026-12-10, `fifth-bet/<project>-copy-check.json`. Each recording's
seconds are its pytest run's; each environment took 1 to 3 s to build, from
uv's cache. The Terms' counts are those of A1, A2 and B', in that order:

| Pilot | Pull request | M | A1 | B | A2 | Tests with a row | Columns | Import-only | Tests whose rows differ, A1 and A2 | Set B' apart from both: tests, columns, import-only | Tool's records | At that M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EvoScientist | #271 | 8bb1d6c0e3a1 | exit 0, 59 s | exit 0, 58 s | exit 0, 53 s | 2244 / 2244 / 2244 | 132 / 132 / 132 | 41 / 41 / 41 | 0 | 0, 0, 0 | one line, green | holds |
| EvoScientist | #872 | 7ae773e70389 | exit 0, 524 s | exit 0, 489 s | exit 0, 458 s | 11170 / 11170 / 11170 | 269 / 269 / 269 | 43 / 43 / 43 | 15 | 4, 0, 0 | one line, green | does not hold |
| academic-commercialization-agent | #30 | 425d4b35ed29 | exit 0, 30 s | exit 0, 28 s | exit 0, 27 s | 861 / 861 / 861 | 17 / 17 / 17 | 2 / 2 / 2 | 0 | 0, 0, 0 | one line, green | holds |
| academic-commercialization-agent | #906 | 8219fa59a9f8 | exit 3, 1735 s, no data | exit 3, 1686 s, no data | exit 3, 1578 s, no data | | | | | | | not checked |
| clangen | #4793 | 1a3824301912 | exit 1, 20 s | exit 0, 43 s | exit 0, 46 s | 126 / 126 / 126 | 63 / 65 / 65 | 31 / 29 / 29 | 4 | 0, 0, 0 | one line, caught | holds |
| clangen | #6473 | 60f0e78ad5fa | exit 0, 20 s | exit 0, 19 s | exit 0, 19 s | 173 / 173 / 173 | 76 / 76 / 76 | 48 / 48 / 48 | 5 | 2, 0, 0 | one line, green | does not hold |
| genai-prices | #307 | 51a5b277dd05 | exit 1, 1 s, no data | exit 1, 1 s, no data | exit 1, 1 s, no data | | | | | | | not checked |
| genai-prices | #1036 | 1f837bcd5a6b | exit 0, 312 s | exit 1, 317 s | exit 0, 263 s | 2773 / 2773 / 2773 | 9 / 9 / 9 | 2 / 2 / 2 | 0 | 0, 0, 0 | one line, green | holds |
| kitaru | #611 | 6d1c9bec3a1f | not built | not built | not built | | | | | | | not checked |
| kitaru | #1534 | 1501489c92b4 | exit 0, 79 s | exit 0, 77 s | exit 0, 71 s | 850 / 850 / 850 | 96 / 96 / 96 | 410 / 410 / 410 | 0 | 0, 0, 0 | one line, green | holds |

- Where A1 and A2 gave the same Terms, at EvoScientist's #271,
  academic-commercialization-agent's #30, genai-prices' #1036 and kitaru's
  #1534, B' gave them too: every test's row, from 850 to 2,773 tests with a
  row, the columns and the import-only files. B' purged 86 to 138 measured
  files there, all outside the package.
- At clangen's #4793, A1 and A2 differed in 4 tests' rows, 2 columns and 2
  import-only files; B' differed from A1 in 2 tests' rows, 2 columns and 2
  import-only files, from A2 in 2 tests' rows alone, and from both in none.
  The copy holds there. A1 ended with exit 1, one test failed, so the JUnit
  given to the tool had a failure, and its three records were `caught`.
- At EvoScientist's #872 and clangen's #6473, the copy does not hold: A1 and
  A2 differed in 15 and 5 tests' rows, and B' differed from both in 4 and 2,
  with the same columns and import-only files as both. The tool's three
  records were one line at each. At #872, 19 tests' rows varied among the
  three recordings, each by one of four files under `EvoScientist/`:
  `middleware/code_interpreter.py` in 13 of them, `cli/async_notifier.py` in
  3, `shell_syntax.py` in 2 and `langgraph_dev/server_home.py` in 1;
  `code_interpreter.py` was in 3 of those tests' rows in A1, 9 in A2 and 4 in
  B'. B' set apart 2 tests by having `code_interpreter.py`, which neither A1
  nor A2 had in their rows, 1 by lacking it where both had it, and 1 by
  lacking `async_notifier.py` where both had it. At #6473, 7 tests' rows
  varied, by one to four files,
  `scripts/cat/conditions/gain_conditions.py` in 4 of them. B' set apart
  `tests/test_patrols.py::TestInvolvedCats::test_new_cat_found` by having
  `gain_conditions.py`, and
  `tests/test_relation_events.py::CanHaveKits::test_cat_not_working_pregnancy`
  by having `scripts/clan_package/get_clan_cats.py` in place of
  `scripts/cat/conditions/temporary_condition.py`, which A1 and A2 had.
- INFERENCE: at those two Ms, what sets B' apart varies from one recording to
  the next, as between A1 and A2, and not with the copy. `code_interpreter.py`
  has a `__del__`, which runs when the garbage collector frees its object,
  inside whichever test runs then, and `async_notifier.py` runs threads;
  clangen's tests seed no random generator, and `gain_conditions.py` and
  `get_clan_cats.py` draw from `random`. The rule could not tell that apart:
  "B' may side with either" holds where a test's row can take two values, and
  lines that land in whichever test runs, or random draws, let a third
  recording give a third row. The agent wrote that rule; the mistake is its.
- genai-prices' #307 was not checked: all three recordings stopped as
  pytest-cov started coverage, which warned "--include is ignored because
  --source is set (include-ignored)", since the commit's
  `[tool.coverage.run]` has `include`; its `filterwarnings = ["error"]` made
  the warning an error, and pytest ended with exit 1 in about a second, with
  no coverage data file.
- kitaru's #611 was not checked: `uv sync` stopped at the configuration's
  `--extra server`, "Extra `server` is not defined in the
  `optional-dependencies` table for `kitaru`", as at the same commit, its
  oldest base commit, in D-024's check.
- academic-commercialization-agent's #906 was not checked: all three
  recordings ended with exit 3, after 1,735 s, 1,686 s and 1,578 s, and with
  no coverage data file. A test of the commit's, in
  `tests/test_offline_volume_restore.py`, asserts that every SQLite connection
  that opens while it runs is under its temporary directory, "SQLite outside
  fresh pytest root", and coverage's own data file is not: coverage 7.16.2
  writes it at each change of test context, opening a connection each time,
  by its `Collector.switch_context` and `SqliteDb`. pytest stopped with an
  INTERNALERROR, then 14,963 errors followed, and the wrapper wrote 7,482
  node ids that failed or erred, in each of the three. In this pilot's
  output, the user's name in pytest's temporary directory is written as
  `/tmp/pytest-of-<user>/`, by hand, as `tail_of` meant to do with every
  local path.

## What the rules give, and the user's choice

- By the rules fixed above, the copy holds at 5 of the ten Ms, does not hold
  at 2 and was not checked at 3, so it does not hold for the bet, and D-043's
  decision 3 would take two replays of the CSVs' rows, one with each column.
- OPINION, the agent's, given to the user: the copy. Where the recordings were
  alike, at 4 Ms of four pilots, it gave each test's row exactly. Where they
  vary, two replays would mix the column with the variation between two
  recordings, which the copy, taking both columns from one recording, does
  not; and it takes no second replay.
- On 2026-12-10 the user chose the copy (D-047).
- Beside the copy: the check recorded the coverage at M of the five pilots for
  the first time, since D-024's checks run each suite without coverage, and 3
  of its 10 Ms stopped before any Terms, for causes of the pilots' own. By git
  alone, on 2026-12-10, 79 of the five CSVs' 300 rows have an M with the same
  settings, test or missing extras: 22 of genai-prices' 48, from 2026-03-10 to
  2026-08-18, 46 of academic-commercialization-agent's 51, from 2026-09-30 to
  2026-12-09, and 11 of kitaru's 30, which share #611's M. That each of them
  stops as the one recorded did is an inference. Note 127 of `TASKS.md` logs
  them for the user.
