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
