# Decisions for the fifth bet, option D, 2026-12-09

As the user asked on 2026-12-09, once the user had said that there is no
project for F, so that the fifth bet is D, a column for test code, by D-041's
map (D-042): what such a bet has to settle in its lines, the Hypothesis, the
Appetite and the Kill signal, and in its slice's non-goals, each with the
facts that bear on it and the agent's view, as
`2026-11-24-next-bet-decisions.md` and `2026-12-03-bet-after-next-decisions.md`
did. Nothing is decided here: the user takes the decisions one by one, as
D-031 and D-037 took theirs, and writes the bet. The user made ten of them on
2026-12-09, one by one, each as the agent's view, and decisions 10 and 12
follow from those: D-043 records them. As the agent planned the new search
the same day, the user also chose D-037's ceiling on the environments not
built, which decision 6 had left out, and which of the search's finalists
are pilots, which decision 4 had not said: D-043 records both. Decision 4,
the pilots, is
the one with a date: a new search reads GitHub, and the agent's `GH_TOKEN`
expires on 2026-12-29 (D-026).

Read for this note: Slice 1's Inputs, Terms and Selection in `docs/SPEC.md`,
its prose on §13.2's thresholds, Slices 2 to 4, and the harness's step 4,
Rule 8 and `Pilot`; D-023, D-024, D-041 and D-042, and what `HANDOFF.md` and
the SPEC say of D-021, D-034, D-035 and D-037; notes 34, 75, 107 to 109, 112
and 120 of `TASKS.md`; `2026-12-06-fifth-bet-options.md` and
`2026-12-03-bet-after-next-decisions.md`; the section on #12873 of
`2026-11-27-slice-3-failed-tests-left-out.md` and the C rows of its table; and
`coverage_source` in the 15 configurations of `pilots/` and in EvoScientist's
of `pilot-search/pilots/`. Counted on 2026-12-09: the bounds, with
`clopper_pearson_upper`, shown to one decimal; and, through `gh`, how many
repositories GitHub's search gives for two queries, which reads no
repository's CI. Nothing ran on any pilot, and no file of `src/` was read.

Not counted, on purpose: anything of EvoScientist's or of a candidate's that
bears on what the column would change there, such as its test code, its
Python outside its package or how many of its tests have no row. A threshold
chosen after such a count would be chosen knowing it (D-007).

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## 1. Which column

- FACT: D-021's C is "Python code that the coverage at M does not measure,
  such as a test's code in a module other than its node id's, a subprocess or
  generated code" (SPEC, prose on §13.2's thresholds). Each of the 15
  configurations in `pilots/`, and EvoScientist's, names one package as its
  `coverage_source`, and the harness records the coverage at M with
  `--cov=<source>` (SPEC, `Pilot`, step 4 and Rule 8), so a pilot's tests and
  any other Python of its repository have no column.
- FACT: the 19 C among D-032's 84 (D-023, D-042):

| C | Pull request | Through |
|---|---|---|
| 3 | urllib3's #5097 | test code: `test/contrib/test_pyopenssl.py` imports `TestSSL` from `test/test_ssl.py`, which #5097 changes, and `coverage_source = "urllib3"` leaves `test/` out |
| 13 | pydantic's #12873 | `pydantic-core/python/pydantic_core/core_schema.py`, Python of the package beside pydantic, which `coverage_source = "pydantic"` leaves out; #12873 adds a value to `CoreSchemaType`, a `Literal` at that module's top level, which runs when it is imported |
| 3 | zha-device-handlers' #4801, pydantic's #12840, mitmproxy's #8424 | a Python module that the pull request adds, which M lacks (D-034) |

- INFERENCE: with test code measured, #5097's 3 would have had
  `test/test_ssl.py` in their rows, since the methods of `TestSSL` that they
  run are written there, and `covers test/test_ssl.py` would have picked them.
  With the repository's Python measured, each of #12873's 13 would have had
  `core_schema.py` in its row only if it ran one of that file's lines while it
  ran: the change acts at import, and the tests reach their failure through
  `GenerateJsonSchema.__init__`, in `pydantic/json_schema.py`, which reads the
  `Literal` (the note of the 70, #12873). How many of the 13 that is was not
  checked; it takes running them so. No column at M reaches the three added
  modules, which M lacks.
- So a column for test code reaches 3 of the 19, in one pull request, and one
  for the repository's Python reaches those 3 and from none to all 13 of
  #12873's, in two (INFERENCE). By pull request, the 19 are in 5 of the 358
  with a red run of the window and Slice 3, and the 16 that a column could
  reach are in 2, 0.56% (FACT).
- Options:
  - (a) the pilot's test code, beside its package. `coverage_source` is one
    string, so `Pilot`, `read_pilot` and step 4 would take several, a cycle in
    the harness; pytest-cov 7.1.0 takes `--cov` more than once, by its help
    (checked on 2026-12-09).
  - (b) all of the repository's Python: `coverage_source = "."`, which gives
    `--cov=.`, as Slice 1's pilot was recorded on 2026-10-31 (note 75), with
    no change to the configuration's shape. coverage 7.16.2 leaves out
    third-party code inside `--source`, the `site-packages` of the
    environment in the worktree's `.venv` among it (`inorout.py`, lines 473
    and 474, read on 2026-12-09, not run). That the harness takes `.` as it
    is and runs each suite from the worktree's root, so that `.` is the
    worktree, is not checked [VERIFY]: a tests phase on a fixture pilot would
    pin it, as Slice 4's task 1 pinned a manifest line.
- OPINION: (b). It is the C that picked D, Python that the coverage at M does
  not measure; it is how Slice 1's pilot was recorded; and it changes no
  shape. (a) measures a gap whose only cases among the 84 are #5097's 3, the
  reason that D-041 gave against D whatever the count of C.

## 2. The tests that the column gives a row

- FACT: a test with no row is unmeasured, and the selection always picks it;
  a file whose lines all ran outside any test, at import or collection, is
  import-only and in no row, so no test's row picks it (SPEC, Terms and
  Selection). Slice 1's examples have a coverage that does not measure
  `tests/` (Selection, `own file`).
- FACT: with one package measured, 52.7% of Slice 3's tests were unmeasured,
  81.0% of zha-device-handlers' and 50.4% of pydantic's, whose pilots hold 211
  of its 306 pull requests with a red run (note 109); and 23.2%, 9.9%, 3.2%
  and 0.2% of Slice 4's four pilots' (the options note, §2). With `--cov=.`,
  every test of Slice 1's pilot but one had a row (note 75).
- INFERENCE: a test runs lines of its own module while it runs, so with test
  code measured nearly every test gets a row and is no longer unmeasured: only
  its row, its own file, a `conftest.py` or the floor then pick it. A test
  that the package reaches only through what the package builds at import, as
  note 109 infers of most of zha-device-handlers' and as D-035 made #5200's 2
  O, is picked today as unmeasured and would then be left out when the
  package changes. So the column can raise the misses as well as lower them,
  and it raises the savings; on a pilot shaped like zha-device-handlers or
  pydantic, by much (not counted).
- Options:
  - (a) Slice 1's rules as they stand: the selector as Slice 1's pilot was
    recorded, whose figures then mix what the column adds and what the
    unmeasured tests lose;
  - (b) a rule that keeps a test unmeasured while its row holds no file of
    the package, so that the column only adds to the selection: Slice 1's
    Terms change, the tool takes the package as an input, and a cycle in
    `distiller`, the first since Slice 1, and one in the harness follow;
  - (c) (a), with each pull request evaluated with the package's column too,
    decision 3 (b), so that both effects show apart.
- INFERENCE: (b)'s selection is the union of the package's column's and the
  repository's column's, so a pull request that either evaluation catches is
  one that (b) catches: (c) gives (b)'s misses with no change to the tool,
  but not its savings, since a record holds no selection (note 34).
- OPINION: (c). The tool stays Slice 1's, the bet measures the selector as
  Slice 1's pilot was recorded, and the paired records show what the column
  adds and what the unmeasured tests lose.

## 3. What the bet measures

- FACT: the three bets that passed measured the selector with one package's
  column: a bound of 14.2% over 52 pull requests with a red run, 5.5% over
  306 and 13.7% over 120, and savings of 46.7% to 59.6% on Slice 4's four
  pilots (D-020, D-033, D-039). The options note gives D as showing "whether
  test code that another test module imports, which the pilots' coverage does
  not measure, lets failures through" (§3D).
- INFERENCE: at decision 1's rate, 2 pull requests in 358, a replay of some
  40 to 100 pull requests with a red run would most likely hold none in which
  the column catches a failed test that the package's column leaves out, and
  perhaps one. So no threshold on what the column adds can be passed or
  failed with confidence; what such a replay measures is the selector with the
  column, its misses and savings, and, paired, how they differ from the
  package's column's.
- Options:
  - (a) the selector with the column alone, its bound and savings against
    thresholds, as the three bets;
  - (b) (a), with each pull request also evaluated with the package's column
    alone, from the same replay: its kept inputs evaluated again with a copy
    of the coverage at M that keeps the package's files alone, by a script
    committed before the first record, with no threshold on the second
    figures. That such a copy gives the rows that `--cov=<package>` would,
    and that the kept inputs and the clone are enough to evaluate again, is
    not checked [VERIFY];
  - (c) (b) by two replays, one with each column, at twice the hours.
- OPINION: (b), or (c) on the CSVs' rows if the copy fails its check. The
  paired records are D's answer to its own question, and the thresholds stay
  on the selector with the column.

## 4. Which pilots

- FACT: of D-024's 14 finalists whose suites run, EvoScientist alone has no
  figure. 541 of its 547 pull requests have a finished run, its CSV holds 53
  rows, some 37 of them expected red (INFERENCE, from a sample of ten), none
  of 15 environments failed to build, D-024's rule deselected 2 tests, a
  suite run takes some 8.6 minutes, and its sample of 100 and its CSV would
  take some 48 hours at step 3's pace (INFERENCE)
  (`2026-12-03-bet-after-next-decisions.md`, §2). The heads of its runs are
  kept in its clone (section 6 of `2026-12-03-bet-after-next-options.md`).
- FACT: D-024's search, run again with its rules, gives the same candidates
  but for what GitHub has dropped since (D-024); its funnel read 962
  candidates in at least 78,000 calls, from 2026-11-21 at 16:38 UTC to
  2026-11-22 at 20:14 UTC, and passed 18. On 2026-12-09 GitHub's search gave
  4,281 repositories for D-024's query with its push date a month back from
  that day, `language:Python stars:>=1000 pushed:>=2026-11-09 archived:false`,
  and 2,583 for the band below it, `stars:500..999`, which D-024's query did
  not reach.
- INFERENCE: at D-024's shares, 22% of the candidates passing the files and
  1.9% of those passing the funnel, the 2,583 would give some 10 that pass,
  in some 46,000 calls; repositories with fewer stars may have fewer red pull
  requests, of which the funnel asks 20, so fewer may pass. D-024's checks of
  each finalist, its clone and its heads follow, all before 2026-12-29 or
  with a new token.
- INFERENCE: EvoScientist alone gives one repository's figures, over some 37
  red pull requests, where the bound stays below 15% with at most one miss
  (decision 6); D-037 took four.
- Options: (a) EvoScientist alone; (b) EvoScientist and a new search by
  D-024's criteria over new candidates, such as the band of 500 to 999 stars,
  fixed before any candidate's CI is read; (c) as (b), with criteria
  loosened, such as fewer red pull requests; (d) as (b), with a criterion,
  measured on files alone, that favours repositories whose tests run Python
  outside their package.
- OPINION: (b), started as soon as it is chosen, since it reads GitHub.
  D-024's criteria found pilots whose suites run, and a new band of candidates
  keeps them. Not (d): with decision 3 (b) the bet's figures are the
  selector's, which ordinary pilots give, and such a criterion would still
  give few of the column's cases (decision 3).

## 5. Which pull requests

- FACT: Slice 4 replayed, for each pilot, a fixed random sample of 100 of its
  pull requests with a finished run, green and red, for the savings, and,
  apart, every row of its CSV, for the miss rate (D-037).
- Options: (a) as Slice 4, with a seed committed before the draw; (b) the
  CSVs alone, a miss rate with no savings; (c) the samples alone.
- OPINION: (a), since the column moves both figures (decision 2).

## 6. The thresholds

The bound that n pull requests with a red run give with k missed (FACT, by
`clopper_pearson_upper`):

| n | k = 0 | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 | Most k below 15% |
|---|---|---|---|---|---|---|---|
| 20 | 13.9% | 21.6% | 28.3% | 34.4% | 40.1% | 45.6% | 0 |
| 30 | 9.5% | 14.9% | 19.5% | 23.9% | 28.0% | 31.9% | 1 |
| 37 | 7.8% | 12.2% | 16.1% | 19.6% | 23.1% | 26.3% | 1 |
| 40 | 7.2% | 11.3% | 14.9% | 18.3% | 21.4% | 24.5% | 2 |
| 60 | 4.9% | 7.7% | 10.1% | 12.4% | 14.6% | 16.7% | 4 |
| 100 | 3.0% | 4.7% | 6.2% | 7.6% | 8.9% | 10.2% | 8 |

- FACT: the Bet after next's thresholds were each pilot's savings at least
  25%, from its own report, and the bound, pooled by adding each pilot's
  counts, below 15% (D-037).
- INFERENCE: by decision 2, the column moves a pilot's misses by as much as
  it has tests that the package reaches only at import: little on pilots like
  Slice 4's four, perhaps much on one like zha-device-handlers.
- Options: (a) D-037's, on the selector with the column; (b) the bound alone;
  (c) a comparison, that the selector with the column misses no pull request
  that the package's column catches, which by decision 2 fails wherever a
  test is reached only at import (INFERENCE).
- OPINION: (a). The column is held to the bar that the selector with the
  package's column passed, and decision 3's paired records say why its
  figures moved.

## 7. The floor

- FACT: Slices 2 to 4 had the default patterns alone (D-015, D-037); D-037
  rejected a floor chosen for each pilot, which is the user's to reopen (the
  options note). maigret's 6 misses all changed `maigret/resources/data.json`,
  which no row holds.
- INFERENCE: `--cov=.` measures Python alone, so a data file stays with no
  column.
- OPINION: the default patterns alone, as D-037.

## 8. E, the harness's silent rejections

D-041 has E fixed before the first record; how each of its notes is fixed is
open.

- Note 107, an environment whose interpreter the suite's sandbox hides. FACT:
  every configuration has named `/usr/bin/python3.12` since D-030. Options:
  (a) before the suites, the harness checks that the environment's
  `bin/python` leads to a file that the sandbox shows, and counts a pull
  request whose does not as not replayed, with that reason, among the
  environments not built; (b) the same check stops the replay. OPINION: (a):
  one environment does not stop hours of replay, and the summary says why.
- Note 108, a coverage at M that fails for a cause of the replay's. FACT:
  pydantic's 7 crashed at the head too, where the harness installs no
  coverage, and pydantic-settings' 15 stopped at a `CoverageWarning` raised
  as an error; D-037 counted such runs among the environments not built.
  Options: (a) the harness counts such a pull request as not replayed, with
  that reason in the summary, among the environments not built; (b) the
  coverage run leaves the pilot's warning filters out. OPINION: (a), as D-037
  counted them, now with the reason in the summary.
- Note 112, runs rejected for collection errors whose other tests ran. FACT:
  in Slice 3, the 5 such runs with failed tests would have given a bound of
  5.4% to 7.3%, against 5.5% (note 112). Options: (a) the tool evaluates such
  a run with its collection errors set apart: Slice 1's rule changes, a cycle
  in `distiller`; (b) the rule stays, and the harness's summary counts, for
  each pilot, the runs rejected for collection errors; (c) as now: Slice 1's
  report already shows the rejected runs by reason and input. OPINION: (b):
  the tool stays Slice 1's, and no rejection is silent in the summary.
- Note 120, sampled pull requests whose M lacks the pilot's lock file. FACT:
  35 of gdsfactory's 100 (note 120). Options: (a) the draw keeps them out
  before it draws, finding each one's M with git as Slice 2's Terms do; (b)
  as Slice 4, drawn and counted among the environments not built. OPINION:
  (a), a change to the draw's script before it first runs, with no cycle.

## 9. The tests deselected

- FACT: D-024's rule deselected 2 of EvoScientist's tests; D-031 and D-037
  wrote each pilot's into its configuration before the first record, and a
  new finalist's would come from D-024's checks.
- OPINION: as D-031 and D-037.

## 10. What the slice changes

- With the views above: `coverage_source = "."` and the deselections in each
  configuration; a tests phase that pins a pilot whose source is `.`, which
  passes as written or leads to a cycle (decision 1); a cycle for note 107
  and one for note 108 in the harness, and one for note 112's count in its
  summary; note 120's rule in the draw's script; the script that evaluates
  the kept inputs again with the package's column (decision 3); the search's
  scripts with new candidates; and the SPEC's text. `distiller` does not
  change.
- With decision 2 (b) or note 112's (a), `distiller` changes too, for the
  first time since Slice 1.

## 11. Appetite

- FACT: the Bet's appetite was 3 weeks, the Next bet's and the Bet after
  next's 2; Slice 3's replay took 15 h 17 min against 7 h estimated, and
  Slice 4's 20 h 22 min of steps against some 27.
- INFERENCE: with the views above, the search and its checks take some days,
  before 2026-12-29; then the SPEC's text, one tests phase and three cycles;
  EvoScientist's sample and CSV some 48 hours of steps at step 3's pace, and
  each new pilot's on top; the paired evaluation adds runs of the tool, not
  of the suites, if its copy holds (decision 3).
- OPINION: 3 weeks from the day the bet is written.

## 12. Before the bet is written

- Note 102: its check of 2026-12-05 holds for a bet written by 2026-12-09;
  this one is written later, so the check is taken again first (D-041).
- D-007: the pilots, the samples and their seed, the thresholds, the floor,
  the deselections, the column and E's fixes come before the first record;
  none of these decisions needs a figure of a pilot nobody has seen.
- With decision 4 (b), the bet names its pilots once the search and D-024's
  checks have named them, or names the search's rule; the search and any
  fetch of heads read GitHub, by 2026-12-29 or with a new token.
- With decision 1 (b), the bet's words say which column it measures, since
  D-041 and D-042 call D a column for test code.
