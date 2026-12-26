# SPEC: Distiller
<!-- The Bet is mine: written before the interview. The agent drafts the rest
after interviewing me. The non-goals, the expected values of [core] examples
and the properties are mine. The agent writes the Bet, the non-goals and those
values only when I ask, copying word for word a draft that I approved, and
changes nothing else of them (D-038).
Mark [core] the examples whose "then" cannot be undone: what gets stored and
in what form, a security decision, an action sent outside. When unsure, [core].
Properties: off. While off, write each invariant as one or two concrete
examples. -->

## Bet
- Hypothesis: on urllib3/urllib3, in its job "Ubuntu 3.12", and on python-poetry/poetry, in its job "Ubuntu (Python 3.12) / pytest" without its integration tests, over the pull requests whose job failed in a CI run that started from 2025-12-01 to 2026-11-15, each replayed offline at the head of its latest such run, in an environment rebuilt from that head's own lock file, an all-affected, file-level selector would leave out every failed test in so few of the pull requests with a red run that the one-sided 95% Clopper–Pearson upper bound of its miss rate is below 15%, over at least 30 such pull requests of the two projects together.
- Appetite: 3 weeks, from 2026-11-18.
- Kill signal: at the end of the appetite, the bound is 15% or more; or the two projects' replays together hold fewer than 30 pull requests with a red run; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests.
- Outcome: passed on 2026-12-07 (D-020), two days before the end of the appetite, since no record could change by then (Non-goals, D-007). The window's replay gave a one-sided 95% Clopper–Pearson upper bound of 14.2% on the miss rate, 3 missed pull requests out of 52 with a red run, below 15% and over more than 30; the environments of 2 of the 90 pull requests could not be built, 2.2%, below 20%. The figure keeps the records as replayed (D-017, D-019): one more miss among the 52 would make it 16.7%, and without poetry's three pull requests red from a hung test alone it would be 15.1%. #3758, whose job failed in a run of the window but which the manifest lacks, was replayed apart (D-029): the tool rejected its full run with `collection-error` and `junit`, since the 8 test modules that it adds import `hypothesis`, which the environment built from its lock file lacks. So #3758 is not red, and with it the report gives the same 3 missed pull requests out of 52 and the same bound of 14.2%, with one more rejected run. Had it been red, the bound would have been 14.0% with #3758 caught and 16.4% with it missed.

## Next bet
- Hypothesis: on nine Python projects, zigpy/zha-device-handlers, pydantic/pydantic, pallets/click, elastic/rally, mitmproxy/mitmproxy, electricitymaps/electricitymaps-contrib, PrimeIntellect-ai/verifiers, feyninc/chonkie and pydantic/pydantic-settings, each in the job that `notes/pilot-search/pilots/<project>.toml` names, over the pull requests of `notes/pilot-search/<project>-red-runs.csv`, those whose job failed in a CI run that GitHub listed on 2026-11-21, each replayed offline at the head of its latest such run, in an environment rebuilt from that head's own lock file, an all-affected, file-level selector would leave out every failed test in so few of the pull requests with a red run that the one-sided 95% Clopper–Pearson upper bound of its miss rate is below 10%, over at least 200 such pull requests of the nine together.
- Appetite: 2 weeks, from 2026-11-26.
- Kill signal: at the end of the appetite, the bound is 10% or more; or the nine projects' replays together hold fewer than 200 pull requests with a red run; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests.
- Outcome: passed on 2026-12-08 (D-033), two days before the end of the appetite, since no record could change by then (Non-goals, D-007). The nine pilots' replay gave a one-sided 95% Clopper–Pearson upper bound of 5.5% on the miss rate, 10 missed pull requests out of 306 with a red run, below 10% and over more than 200; the environments of 28 of the 506 pull requests could not be built, 5.5%, below 20%. The figure keeps the records as replayed (Non-goals, D-007): 12 more misses among the 306, 22 in all, would make it 10.1%. It is pooled, as the bet asks: 7 of the 10 misses, and 64 of the 70 failed tests left out, are pydantic's, whose own bound would be 10.6%, 7 missed out of 121. The report treats 52.7% of the tests as unmeasured, so selected whatever the diff, 81.0% of zha-device-handlers' and 50.4% of pydantic's, which hold 211 of the 306: the bound is that of the all-affected selector as Slice 1 defines it, and no selector that would leave those tests out was measured (note 109). The 106 rejected runs count in no figure, and 15 of them hold failed tests that their reruns do not discard, 10 of the 22 rejected for the coverage at M and 5 of the 64 rejected for `collection-error` (notes 108 and 112): counted, they would give 5.2% if all were caught and 10.7% if all were missed, 10% or more only with 14 of the 15 missed. The 70 failed tests left out are classified after this outcome, with the window's 14 (D-031, D-032). The report's line on savings, 46.9%, is no figure of this bet: Slice 3 replays only the pull requests whose job failed (Non-goals).

## Bet after next
- Hypothesis: on four Python projects, modelcontextprotocol/python-sdk, soxoj/maigret, gdsfactory/gdsfactory and wemake-services/wemake-python-styleguide, each in the job that `notes/pilot-search/pilots/<project>.toml` names, an all-affected, file-level selector with the default floor alone would cut at least 25% of the full suite's test time in each of the four projects, over a fixed random sample of 100 of each project's pull requests with a run that ended in success or failure, as `notes/pilot-search/<project>-pull-request-runs.json` and `notes/pilot-search/<project>-red-runs.csv` list them, each replayed offline at the head of its latest such run, in an environment rebuilt from that head's own lock file; and, over the pull requests of the four projects' `notes/pilot-search/<project>-red-runs.csv`, each replayed in the same way at the head of its latest run whose job failed, it would leave out every failed test in so few of the pull requests with a red run that the one-sided 95% Clopper–Pearson upper bound of its miss rate, with the four projects' counts added together, is below 15%.
- Appetite: 2 weeks, from 2026-12-03.
- Kill signal: at the end of the appetite, the savings of any of the four projects are below 25%; or the bound is 15% or more, or there is none; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests of the four together, a pull request whose run the tool rejects for its coverage at M counting as one not rebuilt.
- Outcome: passed on 2026-12-08 (D-039), nine days before the end of the appetite, since no record could change by then (Non-goals, D-007). The replay of the four pilots' samples gave each one's savings above 25%: python-sdk 59.6%, maigret 56.7%, gdsfactory 49.4% and wemake-python-styleguide 46.7%, each the point figure of Slice 1's report over its sample, an upper bound, since the JUnit times leave out start-up and collection. The replay of their CSVs gave a one-sided 95% Clopper–Pearson upper bound of 13.7% on the miss rate, 10 missed pull requests out of 120 with a red run, the four projects' counts added together, below 15%; and 47 of the 781 pull requests of the eight manifests could not be replayed, 45 whose environments could not be built and 2 whose heads GitHub would not give, 6.0%, below 20%, with no run rejected for its coverage at M. The figures keep the records as replayed (Non-goals, D-007). The bound is near its limit: 12 misses among the 120 would make it 15.7%. 6 of the 10 misses are maigret's, out of its 19 pull requests with a red run, and each of the 6 changed `maigret/resources/data.json`, which no row holds, since the coverage measures the package's Python alone; without maigret's, the bound would be 8.8%, 4 missed out of 101. gdsfactory's savings rest on 65 of its 100 sampled pull requests: the other 35 had no `uv.lock` at M, which gdsfactory's main lacked from 2025-03-20 to 2026-04-28 (note 120).

## Fifth bet
- Hypothesis: on five Python projects, EvoScientist/EvoScientist, shuxiachai/academic-commercialization-agent, ClanGenOfficial/clangen, pydantic/genai-prices and zenml-io/kitaru, each in the job that its `pilots/<project>.toml` under `notes/pilot-search/` names, an all-affected, file-level selector whose coverage at M measures all of the project's Python, recorded with `--cov=.`, with the default floor alone, would cut at least 25% of the full suite's test time in each of the five projects, over a fixed random sample of 100 of each project's pull requests with a run that ended in success or failure, as its `<project>-pull-request-runs.json` and `<project>-red-runs.csv` under `notes/pilot-search/` list them, less those that have no M or whose M, found with git before the draw, lacks the project's lock file or has one of the causes that D-048 names, each replayed offline at the head of its latest such run, in an environment rebuilt from that head's own lock file; and, over the pull requests of the five projects' `<project>-red-runs.csv`, each replayed in the same way at the head of its latest run whose job failed, it would leave out every failed test in so few of the pull requests with a red run that the one-sided 95% Clopper–Pearson upper bound of its miss rate, with the five projects' counts added together, is below 15%.
- Appetite: 3 weeks, from 2026-12-10.
- Kill signal: at the end of the appetite, the savings of any of the five projects are below 25%; or the bound is 15% or more, or there is none; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests of the five together, the samples' and the CSVs' together, a pull request whose coverage at M fails, or whose run the tool rejects for its coverage at M, counting as one not rebuilt.
- Outcome: killed on 2026-12-26 (D-049), five days before the end of the appetite, since no record could change by then (Non-goals, D-007). The replay of the five pilots' CSVs gave a one-sided 95% Clopper–Pearson upper bound of 43.8% on the miss rate, 36 missed pull requests out of 102 with a red run, the five projects' counts added together, not below 15%, which allowed at most 9 misses among the 102. The Kill signal's other clauses do not fire: the replay of the samples gave each project's savings above 25%, genai-prices 89.7%, academic-commercialization-agent 81.5%, clangen 77.3%, kitaru 49.5% and EvoScientist 44.8%, each the point figure of Slice 1's report over its sample, an upper bound, since the JUnit times leave out start-up and collection; and 105 of the 800 pull requests of the ten manifests could not be replayed, 92 whose coverage at M failed and 13 whose environments could not be built, 13.1%, below 20%, with no run rejected for its coverage at M. The figures keep the records as replayed (Non-goals, D-007). 34 of the 36 misses are clangen's, out of its 40 pull requests with a red run, and genai-prices', out of its 23, 19 and 15; 32 of the 34 changed files that are not Python and that no row holds, since the coverage measures Python alone. Without both projects, the bound would be 15.3%, 2 missed out of 39. In 13 of the 36, every failed test had failed at M too; without those 13, the bound would be 34.6%, 23 missed out of 89. academic-commercialization-agent gives the bound no pull request with a red run, since 49 of its CSV's 51 could not be replayed, and its savings rest on 80 of its 100 sampled pull requests. With each project's package as the column, which has no threshold (Non-goals), the bound would be 42.8%, 35 missed out of 102.

## Previous bet
- Hypothesis: on sergiparpal/adaptive-policy-compilation, an all-affected, file-level selector would cut at least 25% of the full suite's test time across its PRs.
- Appetite: 3 weeks, ended 2026-10-31; renewed once, on 2026-10-31, with no scope cut, to 2026-11-14, after the agent subscription lapsed on 2026-10-26.
- Kill signal: at the end of the appetite, the savings measured on sergiparpal/adaptive-policy-compilation are below 25%, or Slice 1 does not run end to end in its CI.
- Outcome: killed on 2026-11-14 (D-007). At the end of the appetite, the savings measured on sergiparpal/adaptive-policy-compilation were 16.8%, over 97 runs of 53 PRs, below 25%; Slice 1 ran end to end in its CI.

## Problem
Teams whose pull-request CI is dominated by the test suite. As the suite grows, every PR waits for all of it and CI time becomes the bottleneck of the feedback loop: developers wait, and the platform or DevEx team that owns CI pays for the minutes. Today they run the full suite on every PR, keep hand-written per-directory rules, or buy a predictive service that ranks tests but cannot say why a given test did not run. None of these tells a team, from its own history, how often running fewer tests would have let a real failure through, and nobody hands a selector authority without that number.

The whole product is described in `docs/C6-destilador-revisada.md` (in Spanish); the § numbers in this spec refer to it.

## Non-goals
- It never deletes, skips or deselects tests for good: a selection holds for one commit and can be undone, and it is never minimization (§1, §9.1).
- Failure history never decides which tests are left out (§9.4).
- No columns for database schemas, environment variables or calls to other services (§6).
- It never calls a selection safe: it reports a measured miss rate with its bound (§11).
- In Slice 1 it never decides which tests run, and an evaluated run's verdict never changes the CI result: the full suite runs every time, and a missed run exits like a caught one.
- It classifies no failed test left out of a selection by cause: a person does it, from the report.
- Not in Slice 1, though not ruled out: the solver, shards and order (§5); sharded runs, with several JUnit files per run or coverage at M combined from several jobs; file tracing (§6), which §13.2 decides with this slice's figures; the static envelope (§14); any runner other than pytest.
- In Slice 2 the harness changes nothing in `distiller`: no field in a record, no input, no rule.
- In Slice 2 no pull request, window, run or floor pattern is chosen once a record exists (D-007): the window's pull requests are those of `notes/2026-11-17-window-red-runs.csv`, fixed before the first record.
- Slice 2 replays two pilots and one job of each: no Windows, macOS, pypy or other Python, and none of poetry's integration tests, which need the network and a GitHub token.
- Slice 2 gives no savings figure: only the pull requests whose job failed in the CI are replayed, as the Bet says.
- Slice 2 does not explain a red run of the CI that replays green: the record holds what the replay saw.
- In Slice 2 no suite run reaches the network but the loopback: the network is for fetching and installing, before the runs.
- In Slice 3 no pull request, window, run, pilot, floor pattern or deselected test is chosen once a record exists (D-007): the bet's pull requests are those of the nine CSVs, and each pilot's deselected tests those of D-024's rule, both fixed before the first record (D-031).
- In Slice 3 the harness changes in one thing alone, the plugins installed from outside the worktree, and nothing in `distiller` changes.
- Slice 3 replays nine pilots and one job of each, on Linux with Python 3.12 alone.
- Slice 3 gives no savings figure: only the pull requests whose job failed in the CI are replayed.
- Slice 3 does not explain a red run of the CI that replays green, and no suite run reaches the network but the loopback, as in Slice 2.
- In Slice 4 no pull request, sample, run, pilot, floor pattern or deselected test is chosen once a record exists (D-007): the sample is drawn by a script committed with its seed before any replay, the red pull requests are those of the four CSVs, and each pilot's deselected tests those of D-024's rule, all fixed before the first record (D-037).
- In Slice 4 nothing in `distiller` changes, and the harness changes only if the test that pins a manifest line whose job passed in the CI fails, and then only for that.
- Slice 4 replays four pilots and one job of each, on Linux with Python 3.12 alone.
- Slice 4 gives no savings figure pooled over the pilots and no bound on the savings: each pilot's figure is the point figure of Slice 1's report over its sample alone, whose records never mix with those of the red pull requests.
- Slice 4 leaves out no pull request for who opened it, and adds no floor pattern to the default ones.
- Slice 4 does not explain a run of the CI that replays with another outcome, and no suite run reaches the network but the loopback, as in Slices 2 and 3.
- In Slice 5 no pull request, sample, run, pilot, column, floor pattern or deselected test is chosen once a record exists (D-007): the samples are drawn by a script committed with its seed before any replay, keeping out the pull requests that D-043 and D-048 name, the red pull requests are those of the five CSVs, and each pilot's deselected tests those of D-024's rule, all fixed before the first record (D-043).
- In Slice 5 nothing in `distiller` changes, and the harness changes only in D-043's fixes for notes 107, 108 and 112, and, if the test that pins a pilot whose coverage source is `.` fails, for that alone.
- Slice 5 replays five pilots and one job of each, on Linux with Python 3.12 alone.
- Slice 5 gives no savings figure pooled over the pilots and no bound on the savings: each pilot's figure is the point figure of Slice 1's report over its sample alone, whose records never mix with those of the red pull requests.
- Slice 5 sets no threshold on the selector with each pilot's package as its column: its records, from each pull request's kept inputs evaluated again with the copy of the coverage at M that keeps the package's files alone (D-047), stand beside the bet's figures.
- Slice 5 leaves out no pull request for who opened it, and adds no floor pattern to the default ones.
- Slice 5 does not explain a run of the CI that replays with another outcome, and no suite run reaches the network but the loopback, as in Slices 2 to 4.

## Constraints
- Stack: Python 3.12+, as a command-line tool run as a CI step; `git` is called as a local binary.
- Allowed dependencies: at run time, `coverage`, to read test contexts through its public API rather than the internal schema of `.coverage`, and `defusedxml`, because the JUnit XML is written by the code under review and is not trusted. `pytest` for the tool's own tests and, for development only, the harness's tools: `ruff`, `pyright`, `pip-audit`, `import-linter` and `pre-commit` with a secret scanner, none of which the tool imports. Anything else needs a change to this spec.
- Performance: in shadow the tool decides nothing and fails no check, but it runs in the pull request's test job, after the tests, so its time adds to that job's. Evaluating one run with 10,000 tests and 2,000 files takes under 60 s and under 1 GB of memory on a standard hosted CI runner; a report over 1,000 recorded runs takes under 10 s. Regime will set its own limit.
- Agent safety: not an agent and does not run inside one; no model reads its inputs or makes its decisions. The external-communication leg is cut anyway: Slice 1 opens no network connection. It reads local files, runs the local `git` and writes local output.
- If no leg can be cut: not applicable.
- Deployment: Slice 1 runs on one pilot repository, named in the previous bet, on GitHub Actions. The pull request's full pytest run writes its JUnit in a single pytest invocation, without `--junit-prefix`. The tool's step runs after it whatever the tests' outcome (`if: always()`) and never fails the pull request's CI (`continue-on-error: true`): a rejection shows in the step's log and in the report, never as a failed check. The checkout has the whole history (`fetch-depth: 0`). H is the commit the full run tested, the checkout's HEAD: on the `pull_request` event, the merge commit in `github.sha`, not the pull request's head. Each CI job writes its own record file and the report reads them all, so no two jobs append to the same file. The coverage at M is recorded on the base branch by a separate job, at least once a day, with `--cov-context=test` and `COVERAGE_CORE=ctrace` and with no static context, and each run is given the newest recorded M that is the merge-base or one of its ancestors. A static context such as `[run] context = ci` would be joined to every test's, as in `ci|<node id>|run`, and the node id read from it, `ci|<node id>`, matches no JUnit pair, so every test would count as unmeasured and be selected. In the first week on the pilot, the records are checked by hand against the CI's list of pull request runs. The checkout is a full clone, not a partial one: in a partial clone, git can fetch missing objects from the remote, and Slice 1 opens no network connection. The base branch is given as `origin/<branch>`, since a pull request's checkout has it only as a remote-tracking branch. Slice 1 is not packaged: the step runs `python -P -m distiller` from a checkout of this repository at a fixed commit, with `PYTHONPATH` set to that checkout's `src` directory and the same version of `coverage` installed as in the job that records M. `-P` keeps the pilot's working directory out of `sys.path`, so that no file in the pilot can stand in for the tool's modules or its dependencies. On the pilot, the step is given a floor configuration whose only pattern is `results*/**`, decided before its first record (D-005): the pilot's tests check its records under `results*/`, files that coverage cannot see.
- Stack, for Slice 2: a second package, `replay`, in this repository's `src/`, run by the user from a terminal with Python 3.12+; it runs `git`, `uv`, poetry, `bwrap` and the tool as local programs (D-011).
- Allowed dependencies, for Slice 2: in `replay`, the standard library only; as programs on the `PATH`, `git`, `uv`, poetry, through `uv tool run`, and `bwrap`, and `gh` only to find the manifest's two missing numbers, once. The harness adds coverage 7.16.2 and pytest-cov to M's environment for the coverage run alone, and pytest-timeout to poetry's environments. For `replay`'s own tests, the development tools gain pytest-cov and pytest-timeout, since the small projects whose suites those tests run take pytest and its plugins from this repository's environment (decided on 2026-11-18). Nothing that `distiller` depends on changes.
- Performance, for Slice 2: in the samples of 2026-11-17, a whole run of urllib3's suite took 50 to 118 s with no xdist, which its heads before 2026-10-15 lack, and poetry's 31 to 56 s with its own `-n logical`. With the environments, the run at M under test contexts and the rerun, some 3 to 6 minutes a pull request and some 5 to 9 hours for the 90, an estimate.
- Agent safety, for Slice 2: the harness runs code that strangers wrote, at their pull requests' commits. Each suite run goes inside bubblewrap, with no network but the loopback, the home hidden but the work directory, and a `HOME` there (D-011); fetching and installing reach GitHub and PyPI, before the runs. No model reads the harness's inputs or makes its decisions.
- Deployment, for Slice 2: the user runs the harness, or asks the agent to run it, on the user's machine, where the pilots' clones are, `~/code/distiller-pilots/urllib3` and `~/code/distiller-pilots/poetry`, each head of the window kept by a ref `refs/window/<run id>`; the agent's Bash sandbox, which reached neither them nor GitHub (D-011), is off since 2026-11-18 (D-013). The tool runs as in Slice 1, `python -P -m distiller evaluate`, from a checkout of this repository at a fixed commit, with coverage 7.16.2, which `requirements.txt` pins, and the coverage at M is recorded with that same version.
- Allowed dependencies, for Slice 3: Slice 2's, and uv 0.13.8, which the nine pilots' configurations run through `uv tool run --from uv==0.13.8`.
- Performance, for Slice 3: some 7 hours of steps for the nine, at the pace of their checks of 2026-11-22, an estimate (D-031). The replay of 2026-11-26 and 2026-11-27 took 15 h 17 min, 7 h 43 min of it pydantic's, whose coverage at M took 159 s of K18's 283 (`notes/2026-11-27-slice-3-replay.md`).
- Deployment, for Slice 3: as Slice 2's, on the user's machine, with the nine pilots' clones in `~/code/distiller-pilots/<project>`, the tool's checkout of the window, and one work directory for the nine.

## Slices
<Add each slice's criteria just before starting it.>

### Slice 1: Shadow evaluation of an all-affected selector on full pytest runs
Run as a CI step after a pull request's full pytest run, the tool works out which tests an all-affected, file-level selector would have chosen and whether that choice would have caught the run's failures; over many recorded runs, it reports a miss rate and a savings figure. It has no authority: the full suite runs either way.

- Supersedes: none.

Inputs for one run:
- the pull request's number, which is required: the tool runs only on pull requests, not on pushes to the base branch;
- the run's head commit H, in a checkout with history;
- the base branch the pull request targets, as a branch name or as a commit; B is the commit it stands for. The merge-base is the merge-base of B and H, and the diff is `merge-base..H`, the pull request's own change. Neither is computed against M: whenever M is H or one of its ancestors, the merge-base of M and H is M itself, so the check below would reject nothing, not even coverage recorded at H, and the diff would take in the base branch's changes after M;
- the per-test coverage, recorded on the base branch at a commit M as a coverage.py data file with test contexts (pytest-cov `--cov-context=test`), and M itself. M must be the merge-base or one of its ancestors. The pytest run that records the coverage must use coverage's `ctrace` core (`COVERAGE_CORE=ctrace`): the `sysmon` core, coverage's default from Python 3.14, records each line only for the first test that runs it, and the data file does not say which core recorded it, so coverage in which no line was recorded for more than one test is rejected with a reason of its own, `no-shared-lines`, rather than as an unusable input. The rows recorded at M depend on the order of the tests and, under xdist, on how it shares them out among its workers, which changes from one identical run to the next (see the edge case on the session fixture);
- the full run's JUnit XML and, optionally, the JUnit XML of re-running only the tests that failed in it (the rerun file);
- pytest's rootdir, relative to the repository root, if it is not the repository root. Node ids are relative to it, and `own file` and `conftest` resolve paths through it;
- the floor configuration, if any: a text file whose path is given on the command line, with one pattern per line. Spaces and tabs at either end of a line are dropped, but no other whitespace; then a line left empty, or starting with `#`, is ignored, and what is left of any other line is its pattern. It is read as UTF-8: a byte order mark at its start is ignored, a line may end in `\n` or `\r\n`, and the `\r` is not part of its pattern. A file that is not valid UTF-8 cannot be read;
- the record file, whose path is given on the command line.

Terms:
- The changed paths are those that `git diff --name-only --no-renames --no-relative -z <merge-base> <H>` lists. With `--no-renames`, a renamed file is listed under both of its names, and with `-z`, no path is quoted; plain `git diff --name-only` lists only a renamed file's new name and quotes paths with non-ASCII or control characters, quotation marks or backslashes (checked with git 2.43). When H and the base branch have more than one best common ancestor, the merge-base is the one that `git merge-base B H` prints, with B first: the order of the two can change which one git prints. That choice can change with the version of git, so evaluating the same inputs twice gives byte-identical results only with the same version of git.
- A test is a pytest test case, named by its node id (`tests/test_tax.py::test_vat`).
- A test context is a coverage context of the form `<node id>|setup`, `<node id>|run` or `<node id>|teardown`, read by splitting it at its last `|`, since a node id can contain one (`tests/test_tax.py::test_odd[a|b]|run`). Any other context, such as the empty one or a static one on its own (`[run] context = ci`), is outside any test.
- A test's row is the set of repository files with at least one line recorded in one of its test contexts: during its setup, its call (`run`) or its teardown. A node id whose recorded lines all fall in files outside the repository has an empty row, and an empty row is no row: its test is unmeasured, and the node id is not among the tests with a row.
- A coverage file is a coverage data file only if coverage reads it without an error and it lists at least one measured file, so an empty file is not one, nor is an SQLite database of something else. A measured file in which no line was recorded is in no row and is not import-only.
- A file recorded in the coverage maps to the longest path among the files in M's tree that the recorded path equals or ends with right after a `/`, compared case-sensitively. A recorded file that maps to none is outside the repository and in no row. So `/runner/work/shop/src/shop/tax.py` maps to `src/shop/tax.py`.
- A column is a file in at least one row. A file whose lines were all recorded outside any test (at import, during collection) is import-only and in no row. A changed path that is neither a column nor import-only has no column.
- The JUnit XML names a test by a pair (`classname`, `name`) that pytest works out from its node id with a private function, `_pytest.junitxml.mangle_test_address`: it splits the node id at `::`, leaving the parameters, from the first `[` on, whole; `classname` is the node id's path, with each `/` turned into `.` and the final `.py` dropped, followed by any classes, all joined by `.`, and `name` is the function with its parameters. So the pair of `tests/test_tax.py::TestVat::test_rate[es-0.21]` is (`tests.test_tax.TestVat`, `test_rate[es-0.21]`).
- Each node id in the test contexts is turned into its pair by that rule and looked up in the JUnit, never the other way round: the rule loses information, and `tests/v1.2/test_x.py::test_m` and `tests/v1/2/test_x.py::test_m` have the same pair, (`tests.v1.2.test_x`, `test_m`). When two node ids have the same pair, the test with that pair counts as unmeasured. All the test cases of a JUnit file that share a pair are one test: failed if any of them has a `failure` or an `error`, with the sum of their times. That covers a `failure` in the call followed by an `error` in the teardown, repeated attempts of one test, and two node ids with the same pair, which the JUnit cannot tell apart. Every count and every list of the run's tests takes each pair once.
- An unmeasured test is a test in the run with no row: new, renamed, not measured, or whose pair is that of no node id in the test contexts, or of more than one.
- The floor is the default patterns `**/config/**`, `**/migrations/**`, `**/poetry.lock`, `**/uv.lock`, `**/Pipfile.lock`, `**/requirements*.txt`, `**/requirements/**`, `**/pyproject.toml`, `**/setup.py`, `**/setup.cfg`, `**/pytest.ini` and `**/tox.ini`, plus whatever patterns the floor configuration adds. A configuration adds patterns and never removes them (§9.3).
- Floor patterns have their own syntax, not Python's `fnmatch`, whose `*` crosses `/` and whose `**/uv.lock` does not match `uv.lock` at the root. A pattern is matched, case-sensitively and one `/`-separated segment at a time, against each changed path, relative to the repository root. A segment that is exactly `**` matches zero or more whole segments, or one or more when it ends the pattern. In any other segment, `*` matches any run of characters except `/`, an empty one included, and every other character matches itself, except `?`, `[` and `]`. A pattern with any of those three, or with a `**` inside a segment, as in `**.lock`, is not valid: whoever writes `data/?.csv` expects a wildcard, and taken literally it would match no real file. Nor is a pattern valid if a segment is empty, `.` or `..`, as in `/config/**`, `config/`, `a//b` or `./config/**`, or if it holds a NUL character, as every line of ASCII saved as UTF-16 without a byte order mark does: no changed path has such a segment or a NUL, so the pattern would silently match nothing. So `**/uv.lock` matches `uv.lock` and `services/billing/uv.lock`; `config/**` matches every file under the top-level `config/` but not a file named `config`; and `**/requirements*.txt` matches `requirements.txt` and `requirements-dev.txt` but not `requirements/dev.txt`, which is why the floor also has `**/requirements/**`.
- The selection is every test in the run that at least one rule picks, each with its reasons, written below as: `covers P` (its row has the changed path P), `floor X (P)` (the changed path P matches floor pattern X, which picks every test), `unmeasured`, `own file P` (P is the file in its node id, what comes before its first `::`) and `conftest P` (P is a `conftest.py` in the test's directory or any directory above it, up to pytest's rootdir). An unmeasured test has no node id, since a pair is never turned back into one, so `own file` and `conftest` never pick it; besides `unmeasured`, only a floor reason can. Every test carries one floor reason for each pattern and changed path that match: `config/pyproject.toml`, which matches `**/config/**` and `**/pyproject.toml`, gives every test two, and a pattern written twice, or a default one written again in the floor configuration, gives no reason twice. A renamed path counts under both of its names, a deleted one under its old name. This notation is for the examples, not an output format.
- A run is red when at least one test has a `failure` or an `error` that the rerun file does not discard; only a pass in the rerun file discards one, and the test is then marked not reproduced. A test passes in the rerun file only if none of its test cases there has a `failure`, an `error` or a `skipped`. A test whose failure the rerun file discards is not one of the run's failed tests: it neither makes the run caught nor is listed as left out. A red run is caught when the selection holds at least one of its failed tests and missed otherwise. A run that is not red is green.
- A collection error is the test case that pytest writes in the JUnit for a file it could not collect: an empty `classname` and an `error` whose message is `collection failure` (checked with pytest 9.1.1). By default pytest then runs no test, so the JUnit holds only such errors. A run whose full-run JUnit holds a collection error is rejected with `collection-error`, with the input `junit`: evaluated, it would always count as caught, since the error has no row and is selected as unmeasured, and every test with a row would count as not in the run.
- A test case cannot be used if it lacks a `classname`, a `name` or a `time` attribute, or if its `time` is not one or more ASCII digits, optionally followed by a point and one or more ASCII digits, as pytest writes it (`0.123`). pytest's internal error is the test case it writes when it fails itself: `classname="pytest"`, `name="internal"` and an `error` whose message is `internal error` (checked with pytest 9.1.1). A JUnit file, the full run's or the rerun's, that has a test case that cannot be used, or that holds pytest's internal error, is rejected with `unusable-input` and its input. Evaluated, the internal error would count as an unmeasured failed test and make the run caught, as a collection error would.
- A record is one line that the tool appends to the record file named on its command line: a JSON object in ASCII, with no spaces between tokens and a newline at the end. In its strings, quotation marks, backslashes and the control characters that have one take JSON's short escapes (`\"`, `\\`, `\b`, `\f`, `\n`, `\r`, `\t`), and every other character outside printable ASCII (from space to `~`) is written as `\u` and four lowercase hex digits, as a surrogate pair beyond U+FFFF. Every record starts with these keys, in this order: `format`, the record format version, 1; `head`, H's full commit id, or H as given if it names no commit in the checkout; `junit_sha256`, the SHA-256 of the full run's JUnit file, or `null` if there is no such file or it cannot be read; `pr`, the pull request's number; and `verdict`, which is `green`, `caught`, `missed` or `rejected`. `head` and `junit_sha256` are the run's key. `pr` is not part of it: a rejected record already there with the same key, reason and input stops the append, whatever its `pr`. An evaluated run's record goes on with `merge_base` and `coverage_commit` (M), as full commit ids; `selected_ms` and `full_ms`, the selected and full-suite durations in whole milliseconds; `tests`, how many tests the run has; `unmeasured`, how many of them are unmeasured; `tests_with_row`, how many tests have a row; `tests_with_row_not_in_run`, how many of those are not in the run; `floor_matched` and `rerun_given`, as booleans; `not_reproduced`, the failures not reproduced, as pairs; `failed_left_out`, the failed tests left out of the selection, each an object with `pair`, `node_id` and `row`, in that order; `no_column`, the changed paths with no column; and `import_only`, the import-only ones. A node id with a row is in the run when its pair is in the run's JUnit, so two node ids with one pair are both in the run, or both not, and they count as two tests with a row. A rejected run's record goes on with `reason`, one of `coverage-not-ancestor`, `missing-history`, `unsafe-xml`, `no-shared-lines`, `collection-error` and `unusable-input`, and `input`, one of `head`, `base`, `coverage`, `junit`, `rerun`, `floor` and `checkout`. A pair is a list of two strings, `classname` and `name`. Lists of pairs are sorted by `classname` and then `name`, `failed_left_out` by its pairs, and lists of paths by path, always by Unicode code point. A record holds nothing that changes between two evaluations of the same inputs, such as the time.
- A run is rejected for one of these reasons, each recorded with its input. `unusable-input`, with the input that cannot be used: `checkout` for a directory that is not a git checkout, `head` for an H that names no commit, `base` for a base branch that names no commit, or whose commit shares no history with H, so that they have no merge-base, `coverage` for a coverage file that is missing, cannot be read or is not a coverage data file, or for an M that names no commit, `junit` for a full-run JUnit file that is missing, cannot be read or is not well-formed XML, that has a test case that cannot be used, or that holds pytest's internal error, `rerun` for such a rerun file, and `floor` for a floor configuration that cannot be read or has an invalid pattern. `coverage-not-ancestor`, with `coverage`, when M is neither the merge-base nor one of its ancestors. `missing-history`, with `checkout`, when the checkout is shallow, as `git rev-parse --is-shallow-repository` reports: a shallow clone usually lacks M and the merge-base, so git cannot tell whether M is an ancestor. `unsafe-xml`, with `junit` or `rerun`, for a JUnit or rerun file that declares an entity, even one it never uses: no entity is ever resolved or expanded, so no file or URL that an entity names is ever read. `no-shared-lines`, with `coverage`, for coverage in which no line was recorded for more than one test. `collection-error`, with `junit`, for a full-run JUnit file that holds a collection error.
- An input file that exists but is not a regular file, such as a directory, or that the tool is not allowed to read, cannot be read, and counts like a missing one: `unusable-input`, with that input. The record file is not one of these inputs: if it exists but cannot be read, that is any other failure.
- When a run has more than one problem, the first in this order decides its record: the checkout (not a git checkout, then shallow); H; the base branch; the coverage (unusable, then `coverage-not-ancestor`, then `no-shared-lines`); the full run's JUnit (missing or cannot be read, then `unsafe-xml` or not well-formed, whichever the parser meets first, then a test case that cannot be used or pytest's internal error, then `collection-error`); the rerun file (missing or cannot be read, then `unsafe-xml` or not well-formed, whichever comes first, then a test case that cannot be used or pytest's internal error); the floor configuration.
- Warnings and error messages go to stderr. They name inputs by their path, and commits as given, and never quote what a file holds. A rejection's message names its input, or M when M is what failed: for `coverage-not-ancestor` and for an M that names no commit; the one for `no-shared-lines` also says that the coverage at M must be recorded with `--cov-context=test` and `COVERAGE_CORE=ctrace`, or that the suite's tests share no code. The message for an invalid floor pattern names the configuration file and the line number of its first invalid pattern, in the file's order. The warning for a run that is already recorded says so and names its key as the record holds it. Any other failure, that is, one that is not a rejection, a line that is not a record, a record file that the report finds missing or cannot read or a usage error, prints one line that names only the class of the error, never its text or a traceback, and exits with 1: a library's error can quote what a file holds.
- Before evaluating a run, the tool reads the record file; if it does not exist, the tool treats it as empty and creates it when it appends, with the permissions that `open` gives any new file: 0o666 less the process's umask. If the file holds a line that is not a record, the tool appends nothing, names the file and the line number of the first such line in its error message, without quoting the line, and exits with 1. If an evaluated run's record has the run's key, nothing is appended, and the tool warns and exits with 0. Otherwise it evaluates the run, appends its record and exits with 0, whatever the verdict. If it rejects the run instead, it appends its record unless one with the same key, reason and input is already there, and exits with 3. If the append cannot open the record file, because its directory does not exist or the file cannot be written, that is any other failure: nothing is appended and the tool exits with 1, also for a rejected run, since its record is appended before its message is printed. A usage error exits with 2, and any other failure with 1.
- Apart from appending to the record file, the tool never writes to its inputs: it runs only git commands that read, and it leaves the coverage file, the JUnit files and the floor configuration byte for byte as they were, whatever the outcome.
- A line of a record file is a record only if it is byte for byte what the tool would write for a record with those keys and values: a record as defined above, of format 1, ending in a newline. Anything else is not a record, such as an empty line, a line that ends in a carriage return or lacks its newline, or a record of another format. That is checked on the line's shape: its keys and their order, the type and the allowed values of each field, and its bytes. Its allowed values: `format` is 1; `junit_sha256` is 64 lowercase hex digits, as `hashlib` writes a SHA-256, or `null`; `merge_base` and `coverage_commit` are 40 or 64 lowercase hex digits, as git writes a full commit id with SHA-1 or SHA-256; `pr` is 1 or more, and the durations and counts 0 or more; `verdict` is `green`, `caught` or `missed` in an evaluated run's record and `rejected` in a rejected run's; `reason` and `input` are each one of their own list; and an entry of `failed_left_out` has a node id, not `null`, and a row that is not empty. Any string may be empty, `head` included, and two entries of `failed_left_out` with one pair are a repeat, whatever their node ids. Whether the fields agree with each other is not checked: a `missed` record with an empty `failed_left_out` is still a record, and so is a rejected run's record whose reason never comes with its input, such as `missing-history` with `junit`.
- The miss rate counts pull requests and looks only at evaluated runs, never at rejected ones: n is the number of PRs with at least one red run, k the number of those with at least one missed run.
- Savings are 1 − Σ selected duration / Σ full-suite duration, summed over every evaluated run, green and red, but never over a rejected one, using the JUnit times.
- Each test case's JUnit time is rounded to the nearest whole millisecond, halves up, before any sum. `full_ms` is the sum over every test case of the full run's JUnit and `selected_ms` over those of the selected tests; neither uses a `testsuite` element's `time`.
- The floor rate counts pull requests, as §13.2 does, and looks only at evaluated runs, never at rejected ones: the share of evaluated PRs, those with at least one evaluated run, in which at least one run had a changed path that matched the floor. It measures how often the floor costs a run its savings. Unlike in §13.2, it does not decide whether to build file tracing: §9.3 keeps the floor when tracing is on, so tracing would not change it.
- The no-column rate counts pull requests: the share of evaluated PRs with at least one run in which a changed path had no column and no changed path matched the floor. Only in such runs could file tracing (§6) change the selection, so the rate is a ceiling on what tracing can change: it also counts paths that tracing would not turn into columns, such as new files or documentation. It is one of the two figures for §13.2. The other is the share of failed tests left out of a selection that are due to a file dependency, which a person classifies from the report, whether or not their run was caught.
- §13.2's thresholds (D-021). A person classifies by its cause each failed test left out that the share counts (D-032): F, a file of the repository that the pull request changed and that the test reads while it runs, such as configuration, fixtures, golden files or test data, which §6's tracing would give a column; C, Python code that the coverage at M does not measure, such as a test's code in a module other than its node id's, a subprocess or generated code; N, a cause other than the change, such as a flaky, racy, order or environment failure; or O, any other cause, or none found. Slice 4's failed tests left out are not classified (D-040). Only F is a file dependency, and each failed test left out of each record counts once. A failure that the change causes through what another test leaves behind, such as a thread, a file or a global state, is O, and a failure that the change reaches by more than one path is F when one of them is F (D-022). A file that the pull request adds, which M lacks, is never F, however the test finds it, by listing a directory, by a glob or through a registry filled at import, since no trace at M can give it a column: through such a file a failure is C when the file is Python code and O otherwise (D-034). Through native code that the environment's build compiles from sources of the repository that are not Python, or through Python code that the coverage at M measures, in other tests' rows or as import-only, and that reaches the test only through what it built when it was imported, during collection, a failure is O, not C, since C is Python code that the coverage at M does not measure (D-035). For k file dependencies among n classified failed tests left out, the share is marginal when the one-sided 95% Clopper–Pearson upper bound of k out of n is below 10%, not marginal when 1 minus the upper bound of n - k out of n is above 10%, and undecided otherwise. The no-column rate is low, not low or undecided by the same rule and the same 10%, judged only on pull requests whose no-column rate nobody had seen on 2026-11-21, which leaves out the window's. File tracing (§6) is left unbuilt, as C6 §13.2 says, when the share is marginal or the no-column rate low, and otherwise stays in C6's design, an undecided share included; which bet builds it, and when, is the user's (D-036). The report computes none of these bounds.
- The report reads one or more record files. If one of them holds a line that is not a record, the report produces nothing, names the first such file, in the order given, and the line number of its first such line in its error message, without quoting the line, and exits with 1, as the evaluation does. Every record file given to the report must exist and be readable: if one does not exist or cannot be read, the report writes nothing to stdout, names that file in its error message and exits with 1. Unlike the evaluation, it never takes a missing record file as empty, since a mistyped path would drop its runs without a warning. Every figure in it counts each key once, even when the key appears in several record files. If two evaluated runs' records have the same key but differ, the key is left out of every figure, and the report lists it as a conflict, with the record files it appears in: choosing one of the records would make the report depend on the order of the files. The report shows the rejected runs by reason and input, counting only the keys that no evaluated run's record has. A key whose rejected records give several pairs of reason and input counts once under each pair, so the counts can add up to more than the number of keys rejected. The report covers one repository and is never given record files from several. A figure whose denominator is zero is never shown as a percentage: with no pull request with a red run, the miss rate is 0 out of 0, with no bound, and with no evaluated run, or a total full-suite time of zero, there is no savings figure. The report says that its figures belong to the all-affected selector, which picks every test that any rule picks over these rows; a selector that picks only some of them, such as a set cover over the same rows, misses at least as often. The report writes every pair, node id and path as a JSON string, the way the records hold it, so a control character in a test's name or in a path never reaches the terminal or a log unescaped.
- The report writes every percentage with at most one decimal, rounded half up, and with no trailing `.0`: 25% and 37.5%. Its bound is written the same way: with 0 missed PRs out of 30, the bound is 9.503%, shown as 9.5%. The report's layout is not fixed: it must hold each figure, list and sentence that the examples show. For each failed test left out of a selection, it shows the test's row and says that the row has none of the diff's paths and that no other rule picked the test, which holds for every test left out, next to its run's paths with no column and import-only ones: a record does not hold the diff's paths.
- The report depends on neither the order of the record files nor that of their lines. Its lists are sorted first by the run's key, `head` and then `junit_sha256`, with `null` first, and within each run, tests by their pair and paths by path, a conflict's record files among them; the counts of rejected runs are sorted by reason and then input. Every comparison is by Unicode code point, as in records.

All examples use this fixture unless they say otherwise. The run belongs to pull request 7, and `<H>`, `<merge-base>` and `<M>` stand for its commit ids and `<sha>` for the SHA-256 of its JUnit file. Coverage measured `src/` only, M is an ancestor of the merge-base, pytest's rootdir is the repository root, and there is no floor configuration. The full suite takes 12.0 s:

| Test | JUnit time | Row |
|---|---|---|
| `tests/test_pricing.py::test_total` | 2.0 s | `src/shop/pricing.py`, `src/shop/tax.py`, `src/shop/db.py` (run by a session fixture set up during this test's setup) |
| `tests/test_tax.py::test_vat` | 1.0 s | `src/shop/tax.py` |
| `tests/test_report.py::test_render` | 5.0 s | `src/shop/report.py`, `src/shop/pricing.py` |
| `tests/api/test_orders.py::test_create` | 4.0 s | `src/shop/orders.py` |

`src/shop/constants.py` was recorded only outside any test. `templates/invoice.html`, `tests/conftest.py` and `tests/api/conftest.py` were not measured. Below, tests go by their function name. The record file is empty unless an example says otherwise. At least one line of `src/shop/tax.py` was recorded for both test_total and test_vat, so the coverage is not rejected as `no-shared-lines`.

#### Selection
- Given a diff that modifies `src/shop/tax.py`, when the run is evaluated, then the selection is test_total and test_vat, each with `covers src/shop/tax.py`, and test_render and test_create are left out.
- Given a diff that modifies `src/shop/pricing.py` and `src/shop/report.py`, when the run is evaluated, then the selection is test_total and test_render, and test_render has two reasons: `covers src/shop/pricing.py` and `covers src/shop/report.py`.
- Given a diff that modifies `src/shop/db.py`, when the run is evaluated, then the selection is test_total alone, with `covers src/shop/db.py`: what runs during a test's setup and teardown counts as that test's, like its body.
- Given a diff that modifies `uv.lock`, when the run is evaluated, then the selection is all four tests, each with `floor **/uv.lock (uv.lock)`.
- Given a floor configuration that adds `data/**` and a diff that modifies `data/rates.csv`, when the run is evaluated, then the selection is all four tests, each with `floor data/** (data/rates.csv)`.
- Given that same configuration and a diff that modifies `migrations/0002_vat.py`, when the run is evaluated, then the selection is all four tests: the configuration added a pattern and removed none.
- Given a run that also has `tests/test_tax.py::test_rounding`, which has no row, and a diff that modifies `src/shop/report.py`, when the run is evaluated, then the selection is test_render and test_rounding, the latter with `unmeasured`.
- Given a diff that modifies only `tests/test_report.py`, when the run is evaluated, then the selection is test_render, with `own file tests/test_report.py`, although coverage did not measure `tests/`.
- Given a diff that modifies only `tests/test_tax.py`, adding test_rounding, which has no row, when the run is evaluated, then the selection is test_vat, with `own file tests/test_tax.py`, and test_rounding, with only `unmeasured`: it has no node id, so `own file` cannot pick it.
- Given a diff that modifies `tests/api/conftest.py`, when the run is evaluated, then the selection is test_create, with `conftest tests/api/conftest.py`.
- Given a diff that modifies `tests/conftest.py`, when the run is evaluated, then the selection is all four tests, each with `conftest tests/conftest.py`; a `conftest.py` at pytest's rootdir would pick the whole suite.
- Given a diff that deletes `src/shop/report.py`, when the run is evaluated, then the selection is test_render, with `covers src/shop/report.py`.
- Given a diff that renames `src/shop/tax.py` to `src/shop/taxes.py`, when the run is evaluated, then the selection is test_total and test_vat, through the old path, and `src/shop/taxes.py` is listed as a path with no column.
- Given a diff that modifies only `templates/invoice.html`, when the run is evaluated, then the selection is empty and `templates/invoice.html` is listed as a path with no column.
- Given a diff that modifies only `src/shop/constants.py`, when the run is evaluated, then the selection is empty and `src/shop/constants.py` is listed as import-only, separately from the paths with no column.
- Given commits on the base branch after M, all before the merge-base, that modify `src/shop/report.py`, and a pull request whose own change modifies only `src/shop/tax.py`, when the run is evaluated, then the selection is test_total and test_vat: the diff starts at the merge-base of B and H, so the base branch's change to `src/shop/report.py` is not in it.

#### Verdict
- Given a diff that modifies `src/shop/tax.py` and a full run in which test_vat failed, when the run is evaluated, then it is caught.
- Given a diff that modifies only `templates/invoice.html` and a full run in which test_render failed, when the run is evaluated, then it is missed, and test_render is listed as failed and not selected.
- Given a diff that modifies `src/shop/tax.py` and a full run in which test_vat and test_render failed, when the run is evaluated, then it is caught, and test_render is still listed as failed and not selected.
- Given a full run with no `failure` and no `error`, when the run is evaluated, then it is green.
- Given a full run in which only test_render failed and a rerun file in which it passed, when the run is evaluated, then test_render is marked not reproduced and the run is green.

#### Report
- Given recorded runs r1 (green) and r2 (caught) of PR 1, r3 (missed) and r4 (caught) of PR 2, r5 (green) of PR 3 and r6 (caught) of PR 4, when the report is produced, then it shows 1 missed PR out of 3 PRs with a red run, a one-sided 95% Clopper–Pearson upper bound of 86.5%, and 4 red runs.
- Given 30 PRs with a red run and none missed, when the report is produced, then it shows 0 out of 30 and an upper bound of 9.5%.
- Given recorded runs that are all green, when the report is produced, then it shows the miss rate as 0 out of 0 PRs with a red run, with no bound.
- Given two recorded runs of the 12.0 s suite, one that selected 3.0 s and one where the floor selected all 12.0 s, when the report is produced, then it shows savings of 37.5% and says this is an upper bound, because fixed per-run costs such as start-up and collection are not in the JUnit times.
- Given recorded runs of 4 PRs, where all 3 runs of PR 1 matched the floor and the single runs of PRs 2, 3 and 4 did not, when the report is produced, then it shows a floor rate of 25%: 1 PR out of 4, not 3 runs out of 6.
- Given recorded runs of 4 PRs, where the run of PR 1 changed only `templates/invoice.html`, the run of PR 2 changed `templates/invoice.html` and `uv.lock`, and the runs of PRs 3 and 4 changed only `src/shop/tax.py`, when the report is produced, then it shows a no-column rate of 25%: 1 PR out of 4, since PR 2's paths with no column, `templates/invoice.html` and `uv.lock`, came with a floor match.
- Given two recorded runs of four tests each, one of which had one unmeasured test, when the report is produced, then it shows 12.5% of tests treated as unmeasured.
- Given two recorded runs, each evaluated against coverage in which four tests have a row, where one of those four is not in the second run, when the report is produced, then it shows that 12.5% of the tests with a row were not in their run. That share is what gives away a broken matching; the unmeasured share cannot, because it also takes in new tests, skipped tests and tests that run no measured code.
- Given a recorded missed run whose diff modifies only `templates/invoice.html` and in which test_render failed, when the report is produced, then it lists test_render with the reason it was left out (its row, `src/shop/pricing.py` and `src/shop/report.py`, has none of the diff's paths, and no other rule picked it), next to the diff's paths with no column (`templates/invoice.html`) and the import-only ones (none).
- Given a recorded caught run in which test_render also failed without being selected, when the report is produced, then test_render is listed the same way: every failed test left out of a selection is, whether or not its run was caught.
- Given 5 recorded red runs, 2 of them without a rerun file, when the report is produced, then it says that the failures of 2 red runs were not confirmed by a rerun.
- Given recorded runs in which 3 failed tests passed in their rerun files, when the report is produced, then it says that 3 failures were discarded as not reproduced: order-dependent failures (§7) can hide in that count.
- Given a record file in which r1 of PR 1 was first rejected with `"reason":"unusable-input"` and `"input":"coverage"`, because its coverage file was missing, and then evaluated as caught, when the report is produced, then it shows no rejected run and 0 missed PRs out of 1 PR with a red run: a key that an evaluated run's record has is never counted as rejected.
- Given a record file with r1, which selected 3.0 s of the 12.0 s suite, and r2, where the floor selected all 12.0 s, and a second record file with the same record of r1, when the report is produced from both files, then it shows savings of 37.5%, not the 50% that counting r1 twice would give.
- Given a record file with r1 (caught) of PR 1 and r2 (missed) of PR 2, and a second record file where r2, with the same key, is caught, because it was evaluated against coverage from another commit, when the report is produced from both files, then it lists r2's key as a conflict, naming both files, and shows 0 missed PRs out of 1 PR with a red run: r2 counts in no figure.
- Given a recorded run in which a changed path with no column has a newline and an escape character in its name, when the report is produced, then both are written escaped, as `\n` and `\u001b`.
- Given two record files, one of which does not exist, when the report is produced, then it writes no report, its error message names the missing file, and it exits with code 1.

#### Invariants
- Given the same inputs, when the run is evaluated twice, each time with an empty record file, then the two record files end up byte-identical; given the same recorded runs, in any order of the record files and of the lines in them, when the report is produced twice, then both reports are byte-identical.
- Given two runs with the same coverage, diff, tests and floor configuration that differ only in which tests failed and how long tests took, when both are evaluated, then their selections and reasons are identical.
- Given a diff that modifies `src/shop/tax.py`, and then the same diff plus `src/shop/report.py`, when both are evaluated, then the selection grows from test_total and test_vat to test_total, test_vat and test_render, and loses no test.
- Given a diff that modifies `src/shop/tax.py` and a run that also has the unmeasured test_rounding, when the run is evaluated, then every selected test has at least one reason, and every path a reason names is in the diff.

#### Records, rejections and CI signal
- [core] Given a diff that modifies only `templates/invoice.html` and a full run of pull request 7 in which test_render failed, with no rerun file, when its evaluation is recorded, then exactly this line is appended to the record file, where `<H>`, `<merge-base>` and `<M>` stand for the fixture's commit ids and `<sha>` for the SHA-256 of its JUnit file:
  ```json
  {"format":1,"head":"<H>","junit_sha256":"<sha>","pr":7,"verdict":"missed","merge_base":"<merge-base>","coverage_commit":"<M>","selected_ms":0,"full_ms":12000,"tests":4,"unmeasured":0,"tests_with_row":4,"tests_with_row_not_in_run":0,"floor_matched":false,"rerun_given":false,"not_reproduced":[],"failed_left_out":[{"pair":["tests.test_report","test_render"],"node_id":"tests/test_report.py::test_render","row":["src/shop/pricing.py","src/shop/report.py"]}],"no_column":["templates/invoice.html"],"import_only":[]}
  ```
- [core] Given a full run in which test_render failed and a rerun file in which it passed, when the evaluation is recorded, then its record has `"verdict":"green"`, `"rerun_given":true`, `"not_reproduced":[["tests.test_report","test_render"]]` and `"failed_left_out":[]`.
- [core] Given a run whose evaluation is already recorded, when the same inputs are evaluated again, then the record file is left byte for byte as it was, the tool warns on stderr that the run is already recorded, naming its key, and it exits with code 0.
- [core] Given coverage recorded at a commit that is neither the merge-base nor one of its ancestors, such as the evaluated run's own coverage at H, when the run is evaluated, then nothing is evaluated, exactly this line is appended: `{"format":1,"head":"<H>","junit_sha256":"<sha>","pr":7,"verdict":"rejected","reason":"coverage-not-ancestor","input":"coverage"}`, the error message names M, and the tool exits with code 3.
- [core] Given a shallow checkout, such as a clone made with `--depth 1`, when the run is evaluated, then nothing is evaluated, a record with `"reason":"missing-history"` and `"input":"checkout"` is appended, the error message names the checkout, and the tool exits with code 3.
- [core] Given a JUnit file that declares an external entity or nests entity expansions ("billion laughs"), when the run is evaluated, then no entity is resolved or expanded, so no file or URL that an entity names is ever read; nothing is evaluated, a record with `"reason":"unsafe-xml"` and `"input":"junit"`, or `"input":"rerun"` for the rerun file, is appended, the error message names the file and quotes nothing from it, and the tool exits with code 3.
- [core] Given a run with valid inputs, whether green, caught or missed, when its evaluation finishes as a CI step, then it exits with code 0 whatever the verdict: a missed run never turns the step red.
- [core] Given an input the evaluation cannot use, such as a missing coverage file or a JUnit file that is not well-formed XML, when the run is evaluated, then nothing is evaluated, a record with `"reason":"unusable-input"` and the input that failed is appended, the error message names that input, and the tool exits with code 3. The input is `"checkout"` for a directory that is not a git checkout, `"head"` for an H that names no commit, `"base"` for a base branch that names no commit or shares no history with H, `"coverage"` for a coverage file that is missing, cannot be read or is not a coverage data file, or for an M that names no commit, `"junit"` for a full-run JUnit file that is missing, cannot be read or is not well-formed XML, that has a test case that cannot be used, or that holds pytest's internal error, `"rerun"` for such a rerun file, and `"floor"` for a floor configuration that cannot be read or has an invalid pattern.
- [core] Given a full run whose JUnit holds only a collection error, for `tests/test_report.py`, when the run is evaluated, then nothing is evaluated, a record with `"reason":"collection-error"` and `"input":"junit"` is appended, the error message names the JUnit file, and the tool exits with code 3.
- [core] Given a run rejected because its coverage file was missing, when it is evaluated again with the same inputs, then the record file is left byte for byte as it was, the error message names the coverage file again, and the tool exits with code 3.
- [core] Given that same rejected run, when it is evaluated again with its coverage file, then it is evaluated, its record is appended after the rejected one, and the tool exits with code 0.
- [core] Given coverage in which no line was recorded for more than one test, as the `sysmon` core leaves it, when the run is evaluated, then nothing is evaluated, a record with `"reason":"no-shared-lines"` and `"input":"coverage"` is appended, the error message says that the coverage at M must be recorded with `--cov-context=test` and `COVERAGE_CORE=ctrace`, or that the suite's tests share no code, and the tool exits with code 3.
- [core] Given the missed run of the first [core] example and no file at the record file's path, when the run is evaluated, then the record file is created and holds that example's line and nothing else, the coverage file and the JUnit file are left byte for byte as they were, and the tool exits with code 0.
- [core] Given a coverage file that is empty, 0 bytes long, when the run is evaluated, then nothing is evaluated, a record with `"reason":"unusable-input"` and `"input":"coverage"` is appended, the error message names the coverage file, the coverage file is still 0 bytes long, and the tool exits with code 3.
- [core] Given a record file whose first line is a record and whose second line is not one and holds the text `canary`, when a run is evaluated, then nothing is appended, the record file is left byte for byte as it was, the error message names the record file and line 2, nothing the tool prints contains `canary`, and the tool exits with code 1.

#### Edge cases
- Edge case: test_vat also uses the session fixture whose setup runs `src/shop/db.py` during test_total's setup -> a session fixture's setup counts only in the row of the first test that requests it, and its teardown in the row of the session's last test, even if that test does not use it. A module fixture goes the same way, with its teardown in the row of the last test of its module, and so do `setUpClass` and `tearDownClass`, in the rows of the first and the last test of their class. Here the fixture's teardown runs no line of `src/shop/db.py`, so a diff that modifies only that file selects test_total and not test_vat; if it ran one, that diff would also select the session's last test.
- Edge case: test_create also runs `src/shop/report.py` in a subprocess -> a limitation: what a test runs in a subprocess is not in its row, since pytest-cov 7 no longer measures subprocesses. A diff that modifies only `src/shop/report.py` selects test_render and not test_create, and a run in which only test_create failed is missed.
- Edge case: pytest's rootdir is `backend/`, so a node id reads `tests/test_tax.py::test_vat` while the file is `backend/tests/test_tax.py` -> a diff that modifies `backend/tests/test_tax.py` selects test_vat with `own file`, and the conftest rule resolves paths the same way.
- Edge case: coverage recorded absolute paths under another checkout root (`/runner/work/shop/src/shop/tax.py`) -> matched to `src/shop/tax.py`; a recorded file outside the repository is not a column.
- Edge case: a changed path with spaces or non-ASCII characters (`src/shop/tarifa año.py`) -> matched to its column like any other path, and never listed as having no column because of how `git` quotes it.
- Edge case: test_vat overrides its `classname` with `record_xml_attribute` -> the JUnit names it by a pair that its node id does not turn into, so it is unmeasured: selected with `unmeasured`, counted in the unmeasured share, and counted among the tests with a row that are not in the run.
- Edge case: a test that has a row but is not in the run, because it was deleted or renamed at H -> not selected, and counted only among the tests with a row that are not in the run.
- Edge case: a changed file under `src/` that M never saw, because the PR added it or the base branch did after M -> listed as a path with no column; it picks no test.
- Edge case: a diff that modifies a file that the coverage lists as measured, but with no line recorded -> listed as a path with no column; it picks no test.
- Edge case: a changed path that is a column and also matches the floor (`src/shop/config/loader.py`) -> the whole suite; the tests that cover it carry `covers` as well as the floor reason.
- Edge case: a diff that modifies `services/billing/uv.lock` -> the whole suite: the default patterns match at any depth.
- Edge case: a diff that modifies `requirements/base.txt` -> the whole suite, through `**/requirements/**`.
- Edge case: a diff with no paths -> only the unmeasured tests are selected (none in the fixture).
- Edge case: a test with an `error` in setup or teardown and no `failure` -> it counts as failed, like a `failure`.
- Edge case: a run whose only non-passing results are skips -> green.
- Edge case: a failed test that is missing from the rerun file -> still failed: only a pass in the rerun file discards a failure.
- Edge case: a failed test that the rerun file shows as skipped -> still failed: a skip is not a pass.
- Edge case: a test in the rerun file that did not fail in the full run -> its result is ignored, but the file is still rejected if it has a test case that cannot be used or holds pytest's internal error.
- Edge case: a failure that only happens after certain other tests have run (order dependence, §7) -> it passes in the rerun file and is marked not reproduced, like a flaky one; Slice 1 cannot tell the two apart, and the report shows it only in its count of discarded failures.
- Edge case: a diff that renames `settings/app.yaml` to `config/app.yaml` -> the whole suite: the new name matches `**/config/**`.
- Edge case: a floor configuration with the pattern `**.lock` or `data/?.csv` -> not a valid pattern: an input the evaluation cannot use, as in the [core] example on unusable inputs.
- Edge case: a floor configuration saved with a byte order mark and `\r\n` line endings -> read like the same file without them: its patterns match as usual.
- Property (only while properties are on): for every <input>, <invariant that must hold>.

### Slice 2: Replaying the pilots' red pull requests offline
A harness, `replay`, apart from the tool, replays the pull requests of two pilots whose CI the Distiller cannot join, urllib3 and poetry, each in one job. For each pull request of the Bet's window, it rebuilds the environment of its commits from their own lock files, records the coverage at the merge-base, runs the full suite at the head of the run chosen for it, runs the tests that failed once more, and runs Slice 1's `evaluate` on what it made, as the CI step did. The tool does not change: Slice 1's report over the replay's record files gives the miss rate that Slice 1's pilot could not.

- Supersedes: nothing of Slice 1, which keeps its tool, its records and its report; the harness's Deployment stands in for Slice 1's on these two pilots only.

Inputs for one replay:
- a pilot's configuration, a TOML file in this repository for each pilot, `pilots/<project>.toml`, that names the repository, its base branch, the job, the Python, the commands that build an environment (for urllib3, `uv sync --frozen` with its nox session's arguments; for poetry, `poetry env use` and `poetry install --with github-actions`, with the environment in the work tree), the pytest options of the job's run with no network, which for poetry deselect three tests that fail there whatever the pull request changes (D-016), the time limit per test, the package that the coverage measures and the floor configuration, which neither pilot has: the default patterns alone (D-015). Its keys are the field names of `Pilot`, in the harness's data model, each one required but `floor_config`, which may be left out and is then `None`. Each value has its field's type in TOML, with no conversion: a string for each field of type `str`, `floor_config` included, an integer for `seconds_per_test`, not a float or a boolean, `true` or `false` for `adds_timeout_plugin`, an array of strings for `pytest`, and for `environment` an array of commands, each an array of strings. A path with no file, a file that is not TOML, and one that lacks a key, has a key that `Pilot` has not or holds a value of another type are refused: `read_pilot` raises, with no fixed type or message, and the replay stops with exit 1, as for any other failure (decided on 2026-11-18);
- the manifest: the window's CSV, `notes/2026-11-17-window-red-runs.csv`, one row per pull request with its project, number, run id, run start, head and the CI job's outcome; its two rows with no number get theirs, once, through `gh`, before the first record. `read_manifest` gives every row, in the file's order, and leaves aside the columns that no field of `ManifestLine` holds, such as `failed_steps`. A path with no file, a file that lacks one of the six columns it needs, a run id or a number that is not a whole number, and a run start with no time zone or that is no date are refused: `read_manifest` raises, with no fixed type, and the replay stops with exit 1, as for any other failure. A run start with no time zone would be read as local time, and give another base commit unseen (decided on 2026-11-18);
- the pilot's clone, a full clone in which each row's head is kept by a ref of its own, `refs/window/<run id>`;
- a checkout of this repository at a fixed commit, whose environment runs the tool;
- a work directory, for the worktrees, the environments, the inputs made for the tool and the log; one for both pilots, which holds each pilot's log, `<work>/<project>.log`, the summary of every log in it, `<work>/summary.txt`, and each pull request's worktrees and kept inputs, under `<work>/<project>/<number>/` (decided on 2026-11-19);
- the record file, as in Slice 1, one for each pilot.

Terms:
- The window is the span of dates in which a run must have started to count: 2025-12-01 to 2026-11-15, as the Bet says.
- The run chosen for a pull request is its latest run in the window whose job failed, in any step; the manifest names it.
- The tested head is the commit that the chosen run tested. It is H for the tool, not a merge of it into the base (D-011).
- The base commit is the last commit of the pilot's base branch before the chosen run started, standing in for the one that the run saw (D-011): along the branch's first parents, the commits that were its tip one after another, the last whose committer date is before the run's start, the two compared as instants, whatever their time zones. A commit that reached the branch after the run started is not the base commit, even when it was written before, on a pull request's branch merged later or with an earlier author date (decided on 2026-11-18).
- M is the merge-base of the base commit and the tested head.
- The environment of a commit is what the pilot's configuration builds from that commit's own lock file: `uv.lock` for urllib3, `poetry.lock` for poetry.
- A failure is inherited when a test that failed at the tested head also failed at M, in the run that recorded the coverage.
- A pull request is not replayed when its head is not in the clone or one of its environments cannot be built: the log says which, no record is appended for it, and it counts toward the Bet's 20% of environments. Nor is it when no commit of the base branch came before its run, or when its head shares no history with the base commit, so that there is no M (decided on 2026-11-19).
- A pull request is red when the record that the tool appended for it says `caught` or `missed` (decided on 2026-11-19).

#### Manifest
- Given a row of the manifest, when it is read, then its tested head is the row's head, and the clone holds it at `refs/window/<run id>`.
- Given a row with no pull request number, when the manifest is read, then the replay does not start, and says that the number must be found first.
- Given a number that both pilots' rows hold, when the manifest is read, then the replay does not start, and names it: Slice 1's report, over both pilots' record files, counts pull requests by number alone (D-011).
- Given a row whose head is not in the clone, when the manifest is read, then that pull request is listed as not replayed before any run starts.

#### Replaying a pull request
- [core] Given urllib3's #5375 at its tested head, b66457156bf7, when it is replayed, then the full run's JUnit holds 5 failed tests, all in `test/test_response.py`, the rerun file holds those 5 run again, and one record is appended to urllib3's record file.
- [core] Given a full run that ends in pytest's internal error, as poetry's #11226 did, when it is evaluated, then the run is rejected with `unusable-input` and `junit`, as Slice 1 rejects such a JUnit file.
- Given poetry's #10980 at its tested head, 7b38c77a1ef2, when it is replayed, then the full run fails the two tests that the pull request adds, the rerun fails them again, and one record is appended to poetry's record file.
- Given a tested head whose lock file differs from its M's, when it is replayed, then each environment is built from its own commit's lock file, and the log names the SHA-256 of each.
- Given a test that waits for input, as poetry's #10956's did at its head of 2026-06-16 when replayed on 2026-11-17, when the full run is replayed, then that test fails at the pilot's time limit, the full run ends, and the next pull request is replayed.
- Given a test that leaves a thread blocked, as urllib3's flaky HTTP/2 probe test did on 2026-11-16, when its run ends, then the pytest process ends with it.
- Given a test that fails at the tested head and at M, when the pull request is replayed, then the log marks its failure as inherited.
- Given a replay stopped after some pull requests, when it is started again with the same manifest, then it starts at the first pull request that the log does not show as done.

#### Invariants
- Given the inputs that a replay kept, when they are evaluated again, then the two record files are byte-identical, as Slice 1's Invariants say. Two replays of one pull request are not: the tests' times differ.
- Given any suite run, when it runs, then it opens no network connection but the loopback.
- Given a pull request replayed, whatever its outcome, when the replay goes on, then the clone's checked-out commit and work tree are as they were: the commits are checked out in worktrees of the work directory.
- Given a record file that holds a replay's records, when the harness is started over it with a manifest whose SHA-256 differs from that replay's, then it replays nothing and says so.

#### Summary
- The report is Slice 1's, over both pilots' record files together, as the Bet counts its 30 pull requests over the two projects.
- Given a replay done, when its summary is written, then it shows, apart from the report, for each pilot and for both: how many pull requests were replayed, how many were not and why, how many were red, and how many failures were inherited.

### Slice 3: Replaying nine new pilots' red pull requests offline
Slice 2's harness replays the red pull requests of nine new pilots, whose figures nobody had seen when the Next bet was written, each in one job, over the pull requests of its CSV (D-031). One change goes into the harness first: the plugins of Rule 4 are installed from outside the worktree, so that a commit's own `required-version` cannot refuse the uv that installs them, as pydantic's and electricitymaps-contrib's refused the user's uv 0.11.23 in 6 of their 30 builds of 2026-11-22. The tool does not change: Slice 1's report over the nine record files gives the Next bet's figure.

- Supersedes: nothing of Slice 1 or Slice 2. The harness keeps every rule of Slice 2 but where Rule 4 runs the plugins' install.

Inputs for one pilot's replay, as in Slice 2, with:
- a pilot's configuration, `pilots/<project>.toml`, for each of the nine: zha-device-handlers, pydantic, click, rally, mitmproxy, electricitymaps-contrib, verifiers, chonkie and pydantic-settings. Each is written from `notes/pilot-search/pilots/<project>.toml`, which `notes/pilot-search/feasibility.py` read with `read_pilot`, and takes as `--deselect` options of its pytest the tests that D-024's rule deselected, kept in `notes/pilot-search/<project>-feasibility.json`, 148 in all, before the first record (D-031). Each one's commands build its environment with uv 0.13.8, through `uv tool run`, and name `/usr/bin/python3.12` (D-030);
- the manifest: the pilot's CSV, `notes/pilot-search/<project>-red-runs.csv`, as it is, in the columns of the window's manifest: one manifest for each pilot, since no pull request number is in two of the nine (checked on 2026-11-26, D-031);
- the pilot's clone, `~/code/distiller-pilots/<project>`, in which each row's head is kept at `refs/window/<run id>`: all 506 were there on 2026-11-26;
- the checkout of this repository that runs the tool, `~/code/distiller-tool`, at 6763be8, as for the window: `src/distiller` has not changed since;
- one work directory for the nine, `~/code/distiller-replay/slice-3/`, with each pilot's log and the summary of every log in it, and each pilot's record file in its `records/`.

Terms: Slice 2's, but for the window: each pilot's window is what its CSV holds, every red pull request that GitHub listed on 2026-11-21 (D-031).

#### Installing the plugins
- [core] Given pydantic's #14290 at its tested head, fe5c2e511f1d, whose `pyproject.toml` asks for `required-version = '>=0.13.0'`, when it is replayed with a uv older than 0.13.0 on the `PATH`, then both of its environments are built, the plugins' install among their steps, and one record is appended to pydantic's record file.
- Given a worktree whose `pyproject.toml` asks for a `required-version` that the uv on the `PATH` does not meet, when its environment is built, then that uv installs the plugins from the folder that holds the worktree, `<work>/<project>/<number>/`, and the environment is built.

#### Summary
- The report is Slice 1's, over the nine pilots' record files together, as the Next bet counts its 200 pull requests over the nine.

### Slice 4: Replaying a sample of four new pilots' pull requests offline, for the savings
Slice 2's harness replays four new pilots, whose figures nobody had seen when the Bet after next was written, each in one job: a fixed random sample of 100 of each pilot's pull requests, green and red, for the savings, and, apart, the red pull requests of its CSV, for the miss rate (D-037). The tool does not change, and the harness changes only if the test that pins a manifest line whose job passed in the CI fails: Slice 1's report over each pilot's record file of its sample gives that pilot's savings, and the counts of its report over each pilot's record file of its CSV, added over the four, give the bound.

- Supersedes: nothing of Slices 1 to 3. The harness keeps every rule of Slices 2 and 3.

Inputs for one pilot's replay, as in Slice 3, with:
- a pilot's configuration, `pilots/<project>.toml`, for each of the four: python-sdk, maigret, gdsfactory and wemake-python-styleguide. Each is written from `notes/pilot-search/pilots/<project>.toml`, which `notes/pilot-search/feasibility.py` read with `read_pilot`, and takes as `--deselect` options of its pytest the tests that D-024's rule deselected, kept in `notes/pilot-search/<project>-feasibility.json`, 28 in all, before the first record (D-037). Each one's commands build its environment through `uv tool run`, with uv 0.13.8 for python-sdk and gdsfactory and poetry 2.5.1 for maigret and wemake-python-styleguide, and name `/usr/bin/python3.12` (D-030). None has a floor configuration: the floor is the default patterns alone (D-037);
- two manifests for each pilot, each replayed into a record file of its own, since a record file holds one manifest's replay: its sample's, `notes/slice-4/<project>-sample.csv`, which the draw writes in the columns of the window's manifest, and its CSV, `notes/pilot-search/<project>-red-runs.csv`, as it is;
- the pilot's clone, `~/code/distiller-pilots/<project>`, in which the head of each run that the pilot's runs file names is kept at `refs/runs/<run id>`, but 59 of python-sdk's that GitHub would not give, none of them a pull request's latest finished run, and each CSV row's head at `refs/window/<run id>`, but for two of those 59;
- the checkout of this repository that runs the tool, `~/code/distiller-tool`, at 6763be8, as for Slices 2 and 3: `src/distiller` has not changed since;
- two work directories for the four, `~/code/distiller-replay/slice-4-sample/` for the samples and `~/code/distiller-replay/slice-4-red/` for the CSVs, each with each pilot's log and the summary of every log in it, and each pilot's record file in its `records/`.

Terms: Slice 3's, with:
- The sample of a pilot is 100 of its pull requests with a finished run, one whose conclusion is `success` or `failure`, as `notes/pilot-search/<project>-pull-request-runs.json` and `notes/pilot-search/<project>-red-runs.csv` list them: 1,364 of python-sdk's, 392 of maigret's, 501 of gdsfactory's and 270 of wemake-python-styleguide's. `notes/slice-4/draw.py` draws them, the bots' pull requests included, with a seed that it holds, committed before it first runs and before any record (D-037).
- The run chosen for a pull request of the sample is its latest finished run, by the time GitHub created it, or, for each of maigret's 16 that only its CSV holds, the CSV's row. For a pull request of a CSV, the run chosen is Slice 2's, its latest run whose job failed.
- Each pilot's window is what its runs file and its CSV hold.

#### Replaying the sample
- [core] Given the first line of python-sdk's sample manifest whose run ended in success, at its tested head, when it is replayed, then both of its environments are built, its full run writes its JUnit, and one record is appended to python-sdk's record file of the sample.
- Given a manifest line whose job passed in the CI, when the manifest is read, then the line is kept, and `problems` finds no problem in it.
- Given `notes/slice-4/draw.py` at the commit that holds its seed, when it runs again, then it writes the four sample manifests byte for byte as it did.

#### Summary
- Each pilot's savings are Slice 1's report over its record file of the sample alone, as the Bet after next counts them in each of the four.
- The bound is `clopper_pearson_upper` of the k and n that Slice 1's report gives over each pilot's record file of its CSV, added over the four, as the Bet after next counts them together; with no pull request with a red run, there is no bound.
- The environments not built are counted over both replays of the four together, a pull request whose run the tool rejected with the input `coverage` among them (D-037).

### Slice 5: Replaying a sample of five more pilots' pull requests offline, with all of each one's Python as the column
Slice 2's harness replays five pilots that no slice has replayed, EvoScientist, academic-commercialization-agent, clangen, genai-prices and kitaru, each in one job, with the coverage at M recorded over all of the repository's Python, `--cov=.`, and not over its package alone (D-043): a fixed random sample of 100 of each pilot's pull requests, green and red, for the savings, and, apart, the red pull requests of its CSV, for the miss rate, as in Slice 4. Three changes go into the harness first, so that it rejects no pull request in silence (D-043, decision 8): it checks that each environment's interpreter runs inside the suites' sandbox (note 107), it counts a pull request whose coverage at M fails as not replayed, with its reason (note 108), and its summary counts the runs that the tool rejects for collection errors (note 112). The tool does not change: Slice 1's report over each pilot's record file of its sample gives that pilot's savings, and the counts of its report over each pilot's record file of its CSV, added over the five, give the bound. Beside them, with no threshold, each pull request's kept inputs are evaluated again with the copy of its coverage at M that keeps its pilot's package alone (D-047).

- Supersedes: of Slice 2, the Term of a pull request not replayed, which gains two causes, an environment whose interpreter is hidden and a coverage at M that fails, and the log's `done` entry and the summary, which gain those causes and the runs that the tool rejected for collection errors. The harness keeps every other rule of Slices 2 to 4.

Inputs for one pilot's replay, as in Slice 4, with `<folder>` standing for `notes/pilot-search` for EvoScientist, `notes/pilot-search/500-999` for academic-commercialization-agent, and `notes/pilot-search/250-499` for clangen, genai-prices and kitaru:
- a pilot's configuration, `pilots/<project>.toml`, for each of the five. Each is written from `<folder>/pilots/<project>.toml`, with `coverage_source = "."` in place of its package (D-043), and takes as `--deselect` options of its pytest the tests that D-024's rule deselected, kept in `<folder>/<project>-feasibility.json`, 76 in all: 2 of EvoScientist's, 68 of academic-commercialization-agent's, 4 of clangen's, none of genai-prices' and 2 of kitaru's, before the first record (D-043, D-046). Each one's commands build its environment through `uv tool run`, with uv 0.13.8, and name `/usr/bin/python3.12` (D-030); academic-commercialization-agent's, genai-prices' and kitaru's copy this machine's Node into it (D-045, D-046). None has a floor configuration: the floor is the default patterns alone (D-043);
- two manifests for each pilot, each replayed into a record file of its own: its sample's, `notes/slice-5/<project>-sample.csv`, which the draw writes in the columns of the window's manifest, and its CSV, `<folder>/<project>-red-runs.csv`, as it is: 53 rows of EvoScientist's, 51 of academic-commercialization-agent's, 118 of clangen's, 48 of genai-prices' and 30 of kitaru's, 300 in all;
- the pilot's clone, `~/code/distiller-pilots/<project>`, in which the head of each run that `<folder>/<project>-pull-request-runs.json` names is kept at `refs/runs/<run id>`, and each CSV row's head at `refs/window/<run id>`;
- the checkout of this repository that runs the tool, `~/code/distiller-tool`, at 6763be8, as for Slices 2 to 4: `src/distiller` has not changed since;
- two work directories for the five, `~/code/distiller-replay/slice-5-sample/` for the samples and `~/code/distiller-replay/slice-5-red/` for the CSVs, each with each pilot's log and the summary of every log in it, each pilot's record file in its `records/`, and each pilot's record file of the package's column in its `records-package/`.

Terms: Slice 4's, with:
- The sample of a pilot is 100 of its pull requests with a finished run, as its runs file and its CSV list them, less those that the draw keeps out before it draws, found with git as `notes/fifth-bet/count_causes.py` finds them: those that have no M, and those whose M lacks `uv.lock`, or whose `pyproject.toml` at M does not define, in `[project.optional-dependencies]`, an extra that the pilot's configuration asks `uv sync` for with `--extra`, or has `include` in its `[tool.coverage.run]` and "error" among its `[tool.pytest.ini_options]`'s `filterwarnings`, or whose `tests/` at M hold "SQLite outside fresh pytest root" (D-043, decision 8; D-048). That leaves 520 of EvoScientist's 541, 168 of academic-commercialization-agent's 667, the 1,223 of clangen's, 349 of genai-prices' 571 and 781 of kitaru's 1,248 (`notes/fifth-bet/causes-at-m.json`). `notes/slice-5/draw.py` draws from them, the bots' pull requests included, with a seed that it holds, committed before it first runs and before any record (D-043, decision 5).
- The run chosen for a pull request of the sample is its latest finished run, by the time GitHub created it: no pull request of the five is in its CSV alone. For a pull request of a CSV, the run chosen is Slice 2's, its latest run whose job failed.
- Each pilot's window is what its runs file and its CSV hold.
- An environment's interpreter is hidden when `<worktree>/.venv/bin/python -c pass`, run inside the suites' sandbox, does not exit with 0, as with uv's own Python under the home at urllib3's #3758 (note 107). A pull request with such an environment, at M or at the head, is not replayed, and counts among the environments not built (D-043, decision 8).
- The coverage at M fails when its run ends past its time limit, or with an exit code other than 0 and 1, or leaves no coverage file. A pull request whose coverage at M fails is not replayed, whatever the cause, the replay's or the pilot's, and counts among the environments not built (D-043, decision 8; D-048).
- The package's column of a pull request is the copy of its coverage at M that `notes/fifth-bet/package_copy.py` makes, cut to its pilot's package directory as `notes/fifth-bet/check_copy.py` holds them: `EvoScientist`, `src/academic_agent`, `scripts` for clangen, `packages/python/genai_prices` and `src/kitaru` (D-047).

#### Replaying with the repository's Python as the column
- [core] Given the first line of EvoScientist's sample manifest whose run ended in success, at its tested head, when it is replayed with the coverage source `.`, then the coverage at M measures files of M's worktree outside the `EvoScientist` package, and one record is appended to EvoScientist's record file of the sample.
- Given a pilot whose `coverage_source` is `.`, when the coverage at M is recorded, then its suite runs from the root of M's worktree, so that `--cov=.` measures that worktree's Python and no other's.
- Given a pilot whose `[tool.coverage.run]` sets `source` to its package, as genai-prices' and kitaru's do, when the coverage at M is recorded with `--cov=.`, then its tests' files are measured too.

#### Rejecting no pull request in silence
- [core] Given a pull request whose coverage at M fails, as pydantic-settings' 15 did in Slice 3, leaving no coverage file, when it is replayed, then no step of its tested head runs, no record is appended, and the summary counts it as not replayed, `coverage at M not recorded`.
- Given a coverage run at M that ends past its time limit, or with an exit code other than 0 and 1, as the three at academic-commercialization-agent's #906 did with exit 3 in the check of the paired evaluation's copy, when the pull request is replayed, then it is not replayed, `coverage at M not recorded`, whether or not the run left a coverage file.
- Given a coverage run at M that ends with exit 1, as one does when a test fails at M, and leaves a coverage file, when the pull request is replayed, then the replay goes on to its tested head, as in Slices 2 to 4.
- Given an environment whose interpreter is hidden, at M or at the head, when the pull request is replayed, then no step after the interpreter's check runs, no record is appended, and the summary counts it as not replayed, `interpreter at M hidden by the sandbox` or `interpreter at the head hidden by the sandbox`.
- Given a run that the tool rejects with `collection-error`, when the summary is written, then its pilot's lines and the lines for all count it, `<name>: rejected, collection-error: <n>`; a pilot with no such run has no such line.
- Given a log written before Slice 5, whose `done` entries hold no `reason`, when the summary is written, then each of those entries counts as one with none.

#### The draw and the paired evaluation
- Given `notes/slice-5/draw.py` at the commit that holds its seed, when it runs again, then it writes the five sample manifests byte for byte as it did.
- Given a pull request that the draw keeps out, as one of kitaru's whose M does not define an extra that its configuration asks `uv sync` for, when the draw runs, then no sample holds it.
- Given a pull request's inputs that the replay kept, when `notes/slice-5/evaluate_package.py` runs, then the tool, from the same checkout, evaluates them again with the package's column in place of the coverage at M, and appends one record to its pilot's record file of the package's column.
- Given the paired evaluation done, when it runs again into empty record files, then they are byte-identical to the first.

#### Summary
- Each pilot's savings are Slice 1's report over its record file of the sample alone, as the Fifth bet counts them in each of the five.
- The bound is `clopper_pearson_upper` of the k and n that Slice 1's report gives over each pilot's record file of its CSV, added over the five, as the Fifth bet counts them together; with no pull request with a red run, there is no bound.
- The environments not built are counted over both replays of the five together, as in Slice 4, a pull request whose run the tool rejected with the input `coverage` among them, and those not replayed for a hidden interpreter or a coverage at M that fails too (D-043, D-048).
- The runs that the tool rejected for collection errors are counted for each pilot, and count in no figure, as Slice 1's rule has it (note 112).
- Slice 1's report over each pilot's record files of the package's column, of its sample and of its CSV, stands beside the Fifth bet's figures, with no threshold (D-043, decision 3).

## Technical sheet
A module that produces the "then" of a [core] example is core. A module with an irreversible effect that no [core] example observes means a missing example.

Option A of `notes/2026-10-10-architecture-options.md`, with D-001 and D-002 of `docs/DECISIONS.md` applied: eleven modules in one package, `distiller`, and no layers.

### [core] examples
| # | Given, in short |
|---|---|
| K1 | a diff that modifies only `templates/invoice.html`; test_render failed; no rerun file |
| K2 | test_render failed in the full run and passed in the rerun file |
| K3 | a run whose evaluation is already recorded, evaluated again with the same inputs |
| K4 | coverage recorded at a commit that is neither the merge-base nor one of its ancestors |
| K5 | a shallow checkout |
| K6 | a JUnit file that declares an external entity or nests entity expansions |
| K7 | valid inputs, and a run that is green, caught or missed |
| K8 | an input the evaluation cannot use, such as a missing coverage file or a malformed JUnit file |
| K9 | a full-run JUnit that holds only a collection error |
| K10 | a run rejected for its missing coverage file, evaluated again with the same inputs |
| K11 | that run, evaluated again with its coverage file |
| K12 | coverage in which no line was recorded for more than one test |
| K13 | K1's missed run, with no file at the record file's path |
| K14 | a coverage file that is empty, 0 bytes long |
| K15 | a record file whose first line is a record and whose second, holding `canary`, is not |
| K16 | Slice 2: urllib3's #5375 at its tested head, replayed |
| K17 | Slice 2: a full run that ends in pytest's internal error, as poetry's #11226's did, evaluated |
| K18 | Slice 3: pydantic's #14290 at its tested head, whose `required-version` the uv on the `PATH` does not meet, replayed |
| K19 | Slice 4: the first line of python-sdk's sample whose run passed in the CI, replayed |
| K20 | Slice 5: the first line of EvoScientist's sample whose run passed in the CI, replayed with the coverage source `.` |
| K21 | Slice 5: a pull request whose coverage at M fails, replayed |

### Modules
| Module | Does | Tier | [core] "then"s |
|---|---|---|---|
| `__main__` | `raise SystemExit(cli.main())`: the only place where a return value becomes the exit code the CI step sees, so one test runs `python -m distiller` | core | K3–K15 |
| `cli` | argparse (`allow_abbrev=False`) into `RunArgs`; runs `evaluate.run` or `report.run`; turns an unexpected exception into `messages.unexpected_failure` and 1. Nothing else | core | K1–K15 |
| `evaluate` | `RunArgs`, and the evaluate command as `run`: record file, key, evaluated check, problem order, record, append, message, exit code | core | K1–K15 |
| `selection` | pure, no I/O: `pair_of`, `match_tests`, `select`, `judge`, `no_column`, `import_only_paths`, `row_counts`, `durations` | core | K1, K2, K11, K13 |
| `messages` | `Rejected`, and one function per text written to stderr | core | K3–K6, K8–K10, K12, K14, K15 |
| `git` | the seven git queries | core | K1–K6, K8–K14 |
| `coverage_at_m` | reads the coverage at M as D-002 says; maps it to M's tree with the pure `build_matrix` | core | K1, K8, K10–K14 |
| `junit` | reads both JUnit files, `None` when missing or unreadable, and parses them, with the test-case rules and pytest's internal error | core | K1–K6, K8–K14 |
| `floor` | reads the floor configuration; the patterns and their matching | core | K1, K8, K11, K13 |
| `records` | encode, decode, read the record file, append | core | K1–K6, K8–K15 |
| `report` | the report command: dedupe, figures, bound, text, with the sentence that its figures belong to the all-affected selector | medium | none |

`git` and `junit` give the run's key, so they are in every row whose record or warning shows it. `report` is medium: records are kept, so a wrong figure is fixed by running a corrected report again.

### Interfaces
```python
# cli.py
def main(argv: list[str] | None = None) -> int: ...

# evaluate.py
def run(args: RunArgs) -> int: ...                       # prints its message; returns the exit code

# report.py
def run(paths: list[str]) -> int: ...                    # the report on stdout
def clopper_pearson_upper(k: int, n: int) -> float | None: ...  # a proportion from 0 to 1; None when n is 0

# messages.py
class Rejected(Exception):
    def __init__(self, reason: str, input_name: str, subject: str,
                 line_number: int | None = None) -> None: ...
def rejection(error: Rejected) -> str: ...
def already_recorded(head: str, junit_sha256: str | None) -> str: ...
def not_a_record(path: str, line_number: int) -> str: ...
def unreadable_record_file(path: str) -> str: ...        # the report's: it does not exist or cannot be read
def unexpected_failure(error_type: type[BaseException]) -> str: ...  # the class, never the instance

# selection.py
def pair_of(node_id: NodeId) -> Pair: ...
def match_tests(results: dict[Pair, Result], rows: dict[NodeId, frozenset[RepoPath]]) -> list[Test]: ...
def select(tests: list[Test], changed: list[RepoPath],
           hits: list[tuple[str, RepoPath]], rootdir: str) -> Selection: ...  # rootdir as RunArgs holds it, "" for the repository root
def judge(full: JUnit, rerun: JUnit | None, tests: list[Test], selection: Selection) -> Judgement: ...  # failed_left_out sorted by its pairs
def no_column(changed: list[RepoPath], matrix: Matrix) -> list[RepoPath]: ...         # sorted
def import_only_paths(changed: list[RepoPath], matrix: Matrix) -> list[RepoPath]: ...  # sorted
def row_counts(rows: dict[NodeId, frozenset[RepoPath]],
               results: dict[Pair, Result]) -> tuple[int, int]: ...  # tests_with_row, not in the run
def durations(full: JUnit, selection: Selection) -> tuple[int, int]: ...  # selected_ms, full_ms

# git.py: each runs `git -C checkout ...`
def is_checkout(checkout: str) -> bool: ...
def is_shallow(checkout: str) -> bool: ...
def resolve_commit(checkout: str, name: str) -> Commit | None: ...
def merge_base(checkout: str, a: Commit, b: Commit) -> Commit | None: ...  # None: no common history
def is_ancestor(checkout: str, ancestor: Commit, descendant: Commit) -> bool: ...
def changed_paths(checkout: str, old: Commit, new: Commit) -> list[RepoPath]: ...
def tree_files(checkout: str, commit: Commit) -> frozenset[RepoPath]: ...

# coverage_at_m.py
def read_coverage(path: str) -> RawCoverage: ...         # raises Rejected
def node_id_of(context: str) -> NodeId | None: ...       # None: not a test context
def build_matrix(raw: RawCoverage, tree: frozenset[RepoPath]) -> Matrix: ...

# junit.py
def read_junit(path: str) -> bytes | None: ...           # None: missing or cannot be read
def parse_junit(data: bytes, input_name: str, path: str) -> JUnit: ...  # raises Rejected

# floor.py
DEFAULT_PATTERNS: tuple[str, ...]
def read_floor(path: str | None) -> tuple[str, ...]: ... # the defaults, then the file's; raises Rejected
def matches(pattern: str, path: RepoPath) -> bool: ...
def floor_hits(patterns: tuple[str, ...], changed: list[RepoPath]) -> list[tuple[str, RepoPath]]: ...  # every (pattern, path) pair that matches

# records.py
class NotARecord(Exception):
    def __init__(self, path: str, line_number: int) -> None: ...
def encode(record: Record) -> bytes: ...
def decode(line: bytes) -> Record | None: ...            # None: not a record
def read_record_file(path: str) -> list[Record] | None: ...  # None: no file; raises NotARecord,
                                                             # or OSError if it exists but cannot be read
def has_evaluated(records: list[Record], key: RunKey) -> bool: ...
def has_rejected(records: list[Record], key: RunKey, reason: str, input_name: str) -> bool: ...
def append_record(path: str, record: Record) -> None: ...  # raises OSError if it cannot append
```

A `Rejected`'s `subject` is the path or name, as given on the command line, that its message names; `line_number` is set only for an invalid floor pattern. A `NotARecord` keeps the record file's `path`, as given on the command line, and the `line_number` of the line that is not a record, counting from 1.

### Data model
Frozen dataclasses, the only decorator in the code: no metaclasses, registries, `getattr` dispatch or dynamic imports. Each type lives in the module that creates it, and there is no `model.py`. Python names say `input_name` where the record says `input`.

```python
# git.py
Commit = str                     # a full commit id
RepoPath = str                   # "/"-separated, from the repository root

# junit.py
Pair = tuple[str, str]           # (classname, name)
@dataclass(frozen=True)
class Result:                    # one pair in one JUnit file, its test cases merged
    failed: bool                 # a case has a failure or an error
    passed: bool                 # no case has a failure, an error or a skipped
    time_ms: int                 # the cases' times, each rounded half up, summed
@dataclass(frozen=True)
class JUnit:
    results: dict[Pair, Result]
    has_collection_error: bool

# coverage_at_m.py
NodeId = str                     # relative to pytest's rootdir
@dataclass(frozen=True)
class RawCoverage:               # as coverage's API gives it
    nodes_by_file: dict[str, frozenset[NodeId]]  # recorded path -> node ids with a line in it
    import_only_files: frozenset[str]            # recorded paths with lines, none in a test context
    has_shared_line: bool                        # a line recorded for two node ids or more
@dataclass(frozen=True)
class Matrix:                    # mapped to M's tree
    rows: dict[NodeId, frozenset[RepoPath]]      # every node id in a test context, empty rows too
    import_only: frozenset[RepoPath]

# selection.py
@dataclass(frozen=True)
class Test:                      # a test of the run, after matching
    pair: Pair
    node_id: NodeId | None       # None when unmeasured
    row: frozenset[RepoPath] | None  # None when unmeasured
@dataclass(frozen=True)
class Reason:
    rule: str                    # "covers", "floor", "unmeasured", "own file" or "conftest"
    path: RepoPath | None        # None only for "unmeasured"
    pattern: str | None = None   # only for "floor"
Selection = dict[Pair, frozenset[Reason]]        # selected tests only, never an empty set
@dataclass(frozen=True)
class Judgement:
    verdict: str                 # "green", "caught" or "missed"
    not_reproduced: frozenset[Pair]
    failed_left_out: tuple[Test, ...]            # all measured, so node_id and row are set

# records.py
@dataclass(frozen=True)
class RunKey:
    head: str                    # H's full commit id, or H as given
    junit_sha256: str | None
@dataclass(frozen=True)
class RejectedRecord:
    key: RunKey
    pr: int
    reason: str
    input_name: str
Record = EvaluatedRecord | RejectedRecord
```

`EvaluatedRecord` (`records.py`) has the record's fields in the SPEC's order, with `key: RunKey` in place of `head` and `junit_sha256`, and no `format`: `pr`, the durations and the counts are `int`, `verdict` is `str`, `merge_base` and `coverage_commit` are `Commit`, `floor_matched` and `rerun_given` `bool`, `not_reproduced` a `tuple[Pair, ...]`, `failed_left_out` a `tuple[Test, ...]`, and `no_column` and `import_only` `tuple[RepoPath, ...]`. `RunArgs` (`evaluate.py`) has one field per option: `pr: int`, `rerun` and `floor_config` `str | None`, `rootdir` `""` for the repository root, and the rest `str`. Each field holds its option as given, except `rootdir`, which is normalized by the rules under "Command line".

`Matrix.rows` keeps empty rows because a node id with an empty row still counts among the node ids of its pair; for everything else an empty row is no row.

### Command line
```
python -m distiller evaluate --pr N --head REV --base REV --coverage PATH
    --coverage-commit REV --junit PATH [--rerun PATH] [--rootdir DIR]
    [--floor-config PATH] --records PATH [--checkout DIR]
python -m distiller report RECORD_FILE [RECORD_FILE ...]
```

Each option is one of the inputs in the prose, `--coverage-commit` being M. On `pull_request`, `--head` is `$GITHUB_SHA` and `--base` is `origin/<branch>`. `--rootdir` defaults to the repository root and `--checkout` to `.`. Choosing M stays outside the tool.

Usage errors exit with 2 and append nothing: a missing or unknown option, never abbreviated, so `--rec` is not `--records`; a `--pr` that is not ASCII digits above 0; a `--rootdir` that is absolute or has a `..` segment. A path that does not exist is never a usage error: for `evaluate` it is a rejection, or an empty record file for `--records`, and for `report` an error that names it.

A `--rootdir` that is not a usage error is normalized by `cli`, which drops its empty and `.` segments: `.` and an empty value are the repository root, `""` in `RunArgs`, and `./backend` and `backend/` are `backend`.

| Exit | `evaluate` | `report` |
|---|---|---|
| 0 | evaluated, whatever the verdict, or already recorded | the report, on stdout |
| 1 | a line that is not a record, or any other failure | a record file that does not exist or cannot be read, a line that is not a record, or any other failure |
| 2 | a usage error | a usage error |
| 3 | rejected | never |

### How a run goes
1. `cli.main` parses the arguments and calls `evaluate.run`.
2. `run` reads the record file, `None` being an empty one (`NotARecord`: `messages.not_a_record`, exit 1), then reads the full run's JUnit bytes and resolves H, which give the key. If an evaluated record has the key: `messages.already_recorded`, exit 0, nothing appended.
3. It walks the problem order, one call per check, each returning a value or raising `Rejected`. For the coverage: M, then the file, read in full, then the ancestry, then the shared lines.
4. With no problem: the diff, M's tree, `build_matrix`, `match_tests`, `floor_hits`, `select` and `judge` give the record, which is appended, with nothing printed; exit 0.
5. On `Rejected`: the rejected record is appended unless `has_rejected` finds it, and `messages.rejection` is printed; exit 3.
6. Any other exception reaches `cli.main`: `messages.unexpected_failure`, exit 1.

The report reads its record files in the order given, all of them before it writes anything to stdout, and the first problem stops it with exit 1: `messages.unreadable_record_file` when `read_record_file` gives `None` or raises `OSError`, and `messages.not_a_record` when it raises `NotARecord`.

### Rules
1. **Dependencies.** The standard library, `coverage` and `defusedxml`, each of the two imported by one module (Imports). git runs only through `subprocess.run` with an argument list, never a shell.
2. **Git names.** H, the base and M are each resolved once, with `git rev-parse --verify --quiet --end-of-options NAME^{commit}`; every other git command gets full commit ids only, so nothing from the command line reaches git as an option. Paths come from `-z` output, decoded with `os.fsdecode`. git's stdout and stderr are always captured, so nothing git prints reaches the tool's stderr. Only the commands under "Checked" run.
3. **Inputs are only read.** The coverage, JUnit, floor and record file paths are checked with `os.stat` to be regular files before they are opened, and the record file's again before the append opens it, if something is there: opening a FIFO blocks. A path swapped for a FIFO between that check and the open still blocks: a known limit, kept as it is. `os.stat` follows symbolic links: a link to a regular file is that file, and the append writes to it; a link that leads to no file counts as a missing file, so for the record file the append creates the file that the link names; a path that `os.stat` cannot look at, such as a loop of links, is a file that cannot be read. The JUnit files, the floor configuration and the record file, when it is read, are opened for reading only. The coverage file is copied as D-002 says, with no SQLite header check, and `read()` runs on the copy before any query; a `coverage.CoverageException`, an `sqlite3.Error`, or a copy that lists no measured file, is `unusable-input`: coverage lets `sqlite3.OperationalError` through when the copy already holds a table named like one of its own, such as `meta`. Known limits, kept as they are: a file with coverage's tables and values that coverage does not expect makes it raise other errors, such as `ValueError` or `AssertionError` from `read()` and `TypeError` from `contexts_by_lineno`; none of them is a rejection, so each ends as an unexpected failure, exit 1 with no record.
4. **Rows from the public API.** One `contexts_by_lineno(f)` per measured file; a line recorded for two node ids or more sets `has_shared_line`. The reader keeps nothing per line: of each file, only the node ids with a line in it, and of all files, only whether some line was recorded for two node ids or more. If reading the rows misses the time or memory limit, only `read_coverage` changes.
5. **JUnit.** Each file is read once into bytes; the full run's give `junit_sha256` and are parsed, and hashing parses nothing. `defusedxml.ElementTree.fromstring` runs at its defaults, with entities and external references forbidden and DTDs allowed: `EntitiesForbidden` and `ExternalReferenceForbidden` are `unsafe-xml`, `ParseError` is `unusable-input`. A `time` must fullmatch `[0-9]+(\.[0-9]+)?`, since `\d` and `Decimal` also take other scripts' digits, and goes through `Decimal(text).quantize(Decimal("0.001"), ROUND_HALF_UP)`, never through a float. Known limits, kept as they are: every `testcase` element is a test case, at any depth and under any root, so a well-formed file with none, such as one that is not a JUnit file, gives no test cases and is not rejected, like a full run in which pytest collected nothing. A `time` that rounds to 10^25 s or more makes `quantize` raise `decimal.InvalidOperation`, since the default context keeps 28 digits; an XML declaration naming an encoding that Python lacks makes the parser raise `LookupError`, and one naming a multi-byte encoding that expat lacks, such as `shift_jis`, `ValueError`; none of them is a rejection, so each ends as an unexpected failure, exit 1 with no record. Without `standalone="yes"`, expat skips every entity declaration that follows a reference to an undeclared parameter entity, as in `<!DOCTYPE testsuites [%pe;<!ENTITY e "x">]>`, and defusedxml never sees it: such a declaration does not make the file `unsafe-xml`, nothing is resolved or expanded, a reference to the entity in content is `ParseError`, and one in an attribute reads as empty.
6. **Messages.** Every text on stderr comes from a function of `messages` (D-001), except argparse's usage error, which holds only the command line. `cli` catches any other `Exception`, prints `messages.unexpected_failure` and returns 1.
7. **Records.** `encode` builds a dict in the SPEC's key order, sorting every list as the prose on records says, whatever order the record holds it in, and writes `json.dumps(obj, separators=(",", ":"))` and `\n`; the default `ensure_ascii` gives the SPEC's escapes, also for the lone surrogate that `os.fsdecode` gives for a byte of a path that is not UTF-8. `decode` checks that the line is ASCII, parses it, giving `None` whatever `json.loads` raises, checks its keys and their order, exact types (`type(x) is int`, so `true` is not `1`), allowed values, and lists sorted with no repeats, rebuilds the record and requires `encode(record) == line`. Neither `encode` nor `decode` checks agreement between fields. The report checks none either: it computes each figure from the records' fields as they are, so records that the evaluation did not write can give values that no evaluation gives, written as any other: savings below zero, with a minus sign, a share above 100%, or a share whose denominator sums to zero shown with its numerator, as in `1 out of 0`; savings of -10^27% or lower make `quantize` raise `decimal.InvalidOperation`, an unexpected failure. `read_record_file` cuts the file's bytes after each `\n` only, each line keeping its newline: the empty piece after a last newline is no line, so an empty file gives `[]`, and what follows the last newline, if anything, is a line that lacks its newline. It gives one record per line, in the file's order, twice for a line held twice. `report` writes pairs, node ids and paths with the same `json.dumps`.
8. **Determinism.** Every list that reaches a record or the report is sorted where it is built, by code point, which is Python's `str` order. No set order, clock or environment value reaches an output. The append is one write of the whole line to a file opened for appending, created if missing, after whatever the file holds, which it does not read.
9. **Floor configuration.** Its lines are split on `\n` only, and one `\r` at the end of a line is dropped: `str.splitlines()` also splits on `\r` alone, `\v`, `\f`, `\x1c` to `\x1e`, `\x85`, `\u2028` and `\u2029`. Then spaces and tabs are dropped from both ends with `strip(" \t")`: `str.strip()` also drops `\v`, `\f`, `\x1c` to `\x1f`, `\x85`, `\xa0` and other Unicode spaces.
10. **Percentages.** Each one is computed with `Decimal` from the integers it divides, never through a float, and rounded with `quantize(Decimal("0.1"), ROUND_HALF_UP)`, as Rule 5 rounds JUnit times; then a trailing `.0` is dropped. The bound, a float from `clopper_pearson_upper`, is turned into `Decimal` exactly, multiplied by 100 and rounded the same way. A float formatted with `f"{x:.1f}"` takes a tie to the even digit, so 6.25 would give `6.2` (checked with Python 3.12.3, 2026-10-30).

### Imports
`lint-imports`, from import-linter, checks these:
- only `coverage_at_m` imports `coverage`, only `junit` imports `defusedxml`, and only `git` imports `subprocess`;
- no module of `distiller` imports the standard library's network modules that `pyproject.toml` names, since Slice 1 opens no network connection (Constraints);
- `messages` imports no other module of the package;
- only `__main__` imports `cli`, and only `cli` imports `evaluate` and `report`.

### Irreversible effects
| Effect | Module | Observed by |
|---|---|---|
| Appending a record line | `records`, as `evaluate` decides | K1, K2, K4–K6, K8, K9, K11–K14; nothing appended: K3, K10, K15 |
| Creating the record file | `records` | K13 |
| Writing to the coverage file | `coverage_at_m`, through coverage | K13, K14 |
| Writing to the JUnit file | `junit`, which opens it for reading only | K13 |
| Reading a file or URL that an XML entity names | `junit`, through defusedxml | K6 |
| Text on stderr, kept in the CI log | `messages`, printed by `evaluate`, `report` and `cli` | what it names: K3–K6, K8–K10, K12, K14, K15; that it quotes nothing: K6, K15. The unexpected-failure line: a test that makes a reader raise an error whose text holds a canary |
| The report's text, in a terminal or a log | `report` | no [core], since `report` is medium; its escaping, the Report example on a path with a newline and an escape character |
| A torn append, from a killed runner or a full disk | `records` | none; the line it leaves is not a record, which K15 covers |
| A network connection opened by git | `git` | none: the Deployment rules out a partial clone |
| The private copy, left in the temporary directory | `coverage_at_m` | none: only a killed process leaves it (D-002) |

### Checked and [VERIFY]
*read*: in the installed source of coverage 7.16.2, pytest 9.1.1 and defusedxml 0.7.1. *run*: executed on 2026-10-10, git with git 2.43.0 and coverage on Python 3.13.

- coverage 7.16.2. *read*: `CoverageData(basename=path)`, whose `read()` does nothing when the file is missing; `measured_files() -> set[str]`, which may list a file with no line; `measured_contexts() -> set[str]`; `contexts_by_lineno(filename) -> dict[int, list[str]]`, `{}` for an unknown file, built from arcs under branch coverage, both also used on pytest-cov data in the spike; `set_query_contexts()`, whose regexes are matched with `re.search`; `SCHEMA_VERSION = 7`, another version raising `DataError`; `set_context()` and `add_lines()` for test fixtures, with `write()` a no-op without a suffix. *run*: a file queried before `read()` loses its contexts for good; `read()` modifies an SQLite database without coverage's tables, and an empty file grows to 53,248 bytes; through a private copy the original is unchanged in all three cases, and the copy of an empty file, or of a foreign SQLite database, lists no measured file, unless that database already holds a table named like one of coverage's, such as `meta`, when `read()` raises `sqlite3.OperationalError` (run on 2026-10-19); a text file raises `DataError`, a subclass of `coverage.CoverageException`, which coverage exports at the top level; a data file recorded without contexts lists its files and only the empty context.
- pytest 9.1.1. *read*: `_pytest.junitxml.mangle_test_address(address: str) -> list[str]`; `classname` is `".".join(names[:-1])`, after `--junit-prefix`, and `name` is `bin_xml_escape(names[-1])`; a collection error is `<error message="collection failure">`, also seen in the spike; the fixtures `tmp_path`, `capsys`, `capfd` and `monkeypatch`. *run*: `pytest_internalerror` writes a test case with `classname="pytest"`, `name="internal"` and an `error` with the message `internal error`, whose text is the traceback; every test case's `time` is written as `f"{duration:.3f}"`.
- git 2.43. *run*: `rev-parse --is-inside-work-tree` prints `true`, and exits with 128 outside a repository, also at a path that does not exist or that is a file (run on 2026-10-28); `rev-parse --is-shallow-repository` prints `false` in a full clone and `true` in one made with `--depth 1`; `rev-parse --verify --quiet --end-of-options NAME^{commit}` prints the full id, and exits with 1 for an unknown name, a tree or an option-like name such as `--all`, and with 128 for some other names that name no commit, such as `HEAD@{99}` with a shorter reflog (run on 2026-10-28); `merge-base A B` prints one commit, and with no common history exits with 1 and prints nothing; `merge-base --is-ancestor A B` exits with 0 when A is B or an ancestor of it, 1 when not, 128 for an unknown name; `diff --name-only --no-renames --no-relative -z A B` prints NUL-terminated paths from the root, also from a subdirectory with `diff.relative=true`, prints no colour codes with `color.ui=always` and leaves `.git/index` unchanged; `ls-tree -r --name-only -z --full-tree C` lists every path from the root, while without `--full-tree`, from a subdirectory, it lists only that subdirectory; in a clone made with `--filter=blob:none`, `diff --name-only`, `ls-tree -r --name-only --full-tree` and `merge-base` work with the remote unreachable, while with `--filter=tree:0` `diff` and `ls-tree` need it; a partial clone has `remote.<name>.promisor=true`; `git --no-lazy-fetch` is an unknown option. From *man gitrevisions*: a bare branch name resolves only through `refs/heads/`, `refs/remotes/<name>` and `refs/remotes/<name>/HEAD`.
- defusedxml 0.7.1. *read*: `defusedxml.ElementTree.fromstring(text, forbid_dtd=False, forbid_entities=True, forbid_external=True)`; an entity declaration raises `EntitiesForbidden`, an external reference `ExternalReferenceForbidden`, and malformed XML `xml.etree.ElementTree.ParseError`; the exceptions' `str()` holds the entity's name and system id. *run*: a malformed byte before an entity declaration raises `ParseError`; an entity declaration followed by a malformed body raises `EntitiesForbidden`; a DOCTYPE whose external subset does not exist parses, so the subset is not read.
- Standard library. *run*: `json.dumps` escapes as the SPEC says, with DEL as `\u007f`, lowercase hex and surrogate pairs; a Clopper–Pearson upper bound by bisection gives 86.5% for 1 of 3, 9.5% for 0 of 30, 63.2% for 0 of 3 and 9.8% for 0 of 29, and since `math.comb(n, i) * p**i` overflows from about n = 1,030, the report works with `math.lgamma`.

[VERIFY]:
- The time and memory of reading the rows, one `contexts_by_lineno()` per file, at 10,000 tests and 2,000 files. *run* on the pilot's M (1,456 tests, 198 measured files, a 638,976-byte file), on a laptop, not a CI runner: copying the file takes under 1 ms, and reading the rows about 55 ms and about 2 MB beyond the interpreter (`notes/2026-10-12-weight-of-m.md`). At 10,000 tests and 2,000 files it has been measured only as part of a whole run: in task 19 (`TASKS.md`, 2026-11-02), on a made-up run of 10,000 tests whose M has 2,001 files, `evaluate` took 1.25 to 1.33 s and at most 53 MB on a hosted runner, which bounds reading the rows from above and is under the 60 s and 1 GB of Constraints. Batching with `set_query_contexts()` would bound memory but not time, and its speed is unknown.
- `mangle_test_address` is private: check its behaviour again on each pytest upgrade.
- Whether `coverage.exceptions` is documented as public; catching `coverage.CoverageException` sidesteps it.
- A repository owned by another user ("dubious ownership") makes every git command fail, which the tool would report as not a git checkout.
- defusedxml 0.7.1 on Python 3.13 and 3.14.
- Which coverage versions write schema 7: not needed while the Deployment installs the same `coverage` in both jobs.

### Slice 2: the harness `replay`
The package `replay`, in `src/` beside `distiller`, as D-011 chose; the user runs it. It runs the tool as a process, as a CI step does, and imports nothing of it.

#### Modules
| Module | Does | Tier | [core] "then"s |
|---|---|---|---|
| `__main__` | `raise SystemExit(cli.main())` | core | K16, K17, K18, K19, K20, K21 |
| `cli` | argparse (`allow_abbrev=False`) into the command `run`; reads the pilot and runs `harness.replay` with each other path made absolute; prints the summary of a replay that returns 0, and turns an unexpected exception into one line and 1. Nothing else | core | K16, K17, K18, K19, K20, K21 |
| `pilot` | reads a pilot's configuration, with `tomllib` | core | K16, K17, K18, K19, K20, K21 |
| `manifest` | reads the window's CSV and checks its rows: numbers, numbers that two rows hold; lists the rows whose head is not in the clone | core | K16, K17, K18, K19, K20, K21 |
| `checkout` | whether a commit is in the clone, the base commit and M; adds and removes worktrees | core | K16, K17, K18, K19, K20, K21 |
| `steps` | `StepResult` and `ToolInputs`, which `environment`, `suite`, `tool` and `harness` share, and `text_of` and `step_result`, with which `environment`, `suite` and `tool` turn what a step printed into its `StepResult`; imports no other module of the package | core | K16, K17, K18, K19, K20, K21 |
| `environment` | builds a commit's environment, as the pilot's configuration says, with the plugins of Rule 4 | core | K16, K17, K18, K19, K20, K21 |
| `suite` | runs pytest inside bubblewrap, in the wrapper of Rule 6: the coverage at M, the full run and the rerun; and, from Slice 5, checks an environment's interpreter there | core | K16, K17, K18, K19, K20, K21 |
| `tool` | runs the tool's `evaluate` as a process, from the checkout at a fixed commit | core | K16, K17, K18, K19, K20 |
| `harness` | one pull request's steps, the log, the summary and starting again | core | K16, K17, K18, K19, K20, K21 |

Every module is on the path from a manifest row to what K16 to K20 observe, and every one but `tool` to what K21 observes, since a coverage at M that fails ends the pull request before the tool runs. The summary is medium, as Slice 1's report is: the log and the records are kept, so a wrong count is fixed by writing it again.

#### Interfaces
```python
# pilot.py
def read_pilot(path: str) -> Pilot: ...  # raises, with no fixed type, for a file it refuses

# manifest.py
def read_manifest(path: str) -> list[ManifestLine]: ...  # every row, in the file's order
def problems(lines: list[ManifestLine], others: list[ManifestLine]) -> list[str]: ...  # empty when the replay can start
def missing_heads(lines: list[ManifestLine], clone: str) -> list[ManifestLine]: ...  # listed as not replayed

# checkout.py
def has_commit(clone: str, commit: str) -> bool: ...
def base_commit(clone: str, branch: str, started: str) -> str | None: ...  # the last commit before the run started
def merge_base(clone: str, a: str, b: str) -> str | None: ...
def add_worktree(clone: str, commit: str, folder: str) -> None: ...
def remove_worktree(clone: str, folder: str) -> None: ...

# steps.py
def text_of(output: bytes | None) -> str: ...  # UTF-8 with errors="replace"; "" for None
def step_result(exit_code: int | None, started: float, printed: list[str],
                failed: tuple[str, ...] = ()) -> StepResult: ...  # seconds since started, a time.monotonic()

# environment.py
def build(pilot: Pilot, worktree: str, *, for_coverage: bool) -> StepResult: ...

# suite.py
def record_coverage(pilot: Pilot, worktree: str, work: str, coverage_file: str, junit_file: str) -> StepResult: ...
def full_run(pilot: Pilot, worktree: str, work: str, junit_file: str) -> StepResult: ...
def rerun(pilot: Pilot, worktree: str, work: str, failed: tuple[str, ...], junit_file: str) -> StepResult: ...
def check_interpreter(pilot: Pilot, worktree: str, work: str) -> StepResult: ...  # Slice 5: bin/python -c pass, in the sandbox

# tool.py
def evaluate(tool: str, inputs: ToolInputs) -> StepResult: ...

# harness.py
def replay(pilot: Pilot, *, manifest: str, clone: str, work: str, records: str, tool: str,
           only: list[int] | None) -> int: ...  # the exit code
```

Of the lines that `read_manifest` gives, `replay` keeps its pilot's, and passes the other pilot's to `problems` as `others`. Each problem is one message: a line with no number names its run, and a number that two lines hold, of one pilot or of both, is named; two lines with no number are two problems, not a number that they share (decided on 2026-11-18).

`checkout` raises when git fails, as Slice 1's `git` does (`TASKS.md`, note 7), so that no failure reads as an answer: `has_commit` is false only for a commit that the clone lacks, `base_commit` gives `None` only when the branch has no commit before the run started, and `merge_base` only for two commits with no common history (decided on 2026-11-18).

`check_interpreter`, from Slice 5, runs `<worktree>/.venv/bin/python -c pass` inside the sandbox of Rule 5, with a time limit of its own, and gives its `StepResult`: exit 0 when the environment's interpreter runs there, and any other exit, or none, when the sandbox hides it (note 107).

#### Data model
```python
# pilot.py
@dataclass(frozen=True)
class Pilot:
    project: str
    repository: str
    base_branch: str
    job: str
    python: str
    environment: tuple[tuple[str, ...], ...]   # the commands that build it, in order
    pytest: tuple[str, ...]
    coverage_source: str
    seconds_per_test: int
    adds_timeout_plugin: bool                   # poetry's environments lack pytest-timeout
    floor_config: str | None

# manifest.py
@dataclass(frozen=True)
class ManifestLine:
    project: str
    pull_request: int | None   # None: to be found before the first record
    run: int
    run_started: str           # ISO 8601, UTC
    tested_head: str
    ci_job: str                # the job's outcome, as GitHub gave it on 2026-11-16

# steps.py
@dataclass(frozen=True)
class StepResult:
    exit_code: int | None      # None: stopped at its time limit
    seconds: float
    failed: tuple[str, ...]    # node ids, as the wrapper wrote them
    output: str                # each command that the step ran, and what it printed

@dataclass(frozen=True)
class ToolInputs:
    pull_request: int
    head: str
    base: str
    m: str
    coverage_file: str
    junit_file: str
    rerun_file: str | None
    floor_config: str | None
    records: str
    checkout: str
```

#### Command line
```
python -m replay run --pilot PATH --manifest PATH --clone DIR --work DIR
    --records PATH --tool DIR [--only N ...]
```

`--tool` is a checkout of this repository at a fixed commit, with an environment that runs `python -P -m distiller`; `--only` replays those pull requests alone. That environment is the checkout's `.venv`, as `make install` builds it: `tool.evaluate` runs its `.venv/bin/python -P -m distiller evaluate` with the checkout's `src/` as `PYTHONPATH`, as this repository's own tests run the tool, with a time limit of its own; a checkout with no `.venv` makes it raise (2026-11-19).

Usage errors exit with 2 and start no replay: a missing or unknown command or option, never abbreviated, so `--pil` is not `--pilot`, and an `--only` with no number or with a value that `int()` cannot read. `cli` gives `replay` each path made absolute, from the working directory, since the replay runs git and the tool in other directories. A replay that returns 0 prints its summary, `<work>/summary.txt`, on stdout; one that does not start prints nothing there, and says why on stderr. Any other failure, a pilot or a manifest that is refused included, is one line on stderr, `replay: <class>: <message>`, the exception's class name and its `str()`, with no traceback, and exit 1 (decided on 2026-11-19).

| Exit | `run` |
|---|---|
| 0 | every pull request of the manifest done: replayed, or listed as not replayed |
| 1 | the replay did not start, for a problem of the manifest or a record file of another manifest, or any other failure |
| 2 | a usage error |

#### How a replay goes
1. `cli.main` parses the arguments, reads the pilot with `read_pilot`, and calls `harness.replay` with it and the other paths made absolute.
2. `replay` reads the manifest, keeps its pilot's lines, and stops with exit 1 when `manifest.problems`, given the other pilot's lines too, finds any, or when the log names another manifest's SHA-256; the pull requests that `manifest.missing_heads` gives are written in the log as not replayed.
3. For each manifest line of the pilot, in order, unless the log shows it done: the base commit is the last commit of the base branch before the run started, and M its merge-base with the tested head.
4. A worktree of M is added in the work directory, M's environment built there with the plugins of Rule 4, and the coverage at M recorded with `--cov=<source> --cov-context=test` and `COVERAGE_CORE=ctrace`, its JUnit kept for the failures at M. From Slice 5, `suite.check_interpreter` checks the environment's interpreter before the coverage run, and an interpreter hidden, or a coverage at M that fails, ends the pull request there, not replayed.
5. A worktree of the tested head is added, its environment built, and the full run writes its JUnit; the tests that failed run once more into the rerun file. From Slice 5, `suite.check_interpreter` checks the environment's interpreter before the full run, and an interpreter hidden ends the pull request there, not replayed.
6. `tool.evaluate` runs `python -P -m distiller evaluate --pr N --head <tested head> --base <base commit> --coverage <file> --coverage-commit <M> --junit <file> [--rerun <file>] [--floor-config <file>] --records <file> --checkout <clone>`.
7. The log gets each step's command, exit code and time, the lock files' SHA-256, the failures at the head and at M, and those inherited, and, from Slice 5, the reason of a record that rejects the run; both worktrees are removed, whatever happened.
8. Once every line is done, the summary is written, and `replay` returns 0; `cli` prints the summary on stdout.

#### The log and the summary
Each pilot's log, `<work>/<project>.log`, holds one JSON object a line (decided on 2026-11-19):
- Each run first appends `{"event": "start", "manifest_sha256": ..., "pilot": ...}`, so the log's first line names its first run's manifest. A replay does not start, and says why on stderr, when that SHA-256 is another manifest's, or when the record file holds records and the work directory no log of the pilot, which could tell their manifest; nor when `--only` names a number that the pilot's lines lack.
- Each step appends `{"event": "step", "pull_request", "step", "exit_code", "seconds", "output"}`, the step one of `environment at M`, `interpreter at M`, `coverage at M`, `environment at the head`, `interpreter at the head`, `full run`, `rerun` and `tool`, the two interpreter steps from Slice 5, the output with its colour codes taken out. An environment's step adds `lock_files`, the SHA-256 of each of `uv.lock` and `poetry.lock` at the worktree's root; the tool's adds `inputs`, its `ToolInputs`, whose files stay in the work directory. A tool that exits with neither 0 nor 3 appended no record, and stops the replay.
- Each pull request ends with one `{"event": "done", "pull_request", "replayed", "why", "verdict", "reason", "inherited"}`: `why` is `head not in the clone`, `no base commit before the run`, `no common history with the base`, `environment at M not built`, `interpreter at M hidden by the sandbox`, `coverage at M not recorded`, `environment at the head not built` or `interpreter at the head hidden by the sandbox`, the fifth, sixth and eighth from Slice 5, and none for a pull request replayed; `verdict` is its record's; `reason`, from Slice 5, is its record's reason when the tool rejected the run, and none otherwise, as for an entry written before Slice 5, which holds no `reason`; `inherited` lists the node ids that failed in the full run and in the coverage run at M. A run starts at the first pull request with no `done` entry, and lists the heads not in the clone before any step.

The summary, `<work>/summary.txt`, is written again at the end of each run, from every log in the work directory: for each pilot, in the order of their names, then for both, a line `<name>: replayed <n>, not replayed <n>, red <n>, inherited failures <n>`, then one line `<name>: not replayed, <why>: <n>` for each reason, in the order of the reasons, and, from Slice 5, one line `<name>: rejected, collection-error: <n>` when the tool rejected any of its runs with `collection-error` (note 112).

#### Rules
1. **Dependencies.** The standard library only; `git`, `uv`, poetry, `bwrap` and the tool run through `subprocess.run` with an argument list, never a shell.
2. **The manifest is fixed.** Its SHA-256 goes into the log's first line, and a run with another manifest over the same record file replays nothing.
3. **Time limits.** Every process has one, and every test of a suite run the pilot's, 120 s.
4. **Plugins added.** For the coverage run, M's environment gets coverage 7.16.2 and pytest-cov; poetry's environments get pytest-timeout; the log names each. `build` runs the pilot's commands in the worktree, in order, with `POETRY_VIRTUALENVS_IN_PROJECT=true`, so that both pilots' environments are `<worktree>/.venv`, and without the harness's `PYTHONPATH` and `VIRTUAL_ENV`, which would make them import or install from elsewhere: a harness started with `PYTHONPATH=src` made poetry import its worktree's own `src/` (note 95, decided on 2026-11-19); then installs the plugins with `uv pip install --python <worktree>/.venv/bin/python`, run from the folder that holds the worktree, `<work>/<project>/<number>/`, and not from the worktree, so that no `required-version` of the commit's own `pyproject.toml` refuses the uv that installs them (Slice 3, D-031); pytest-cov is 7.1.0 and pytest-timeout 2.4.0, the versions of the pilots' latest lock files, fixed on 2026-11-19 before the window's first record; pytest-cov 7.1.0 recorded the coverage at M with every pytest of the window, as Checked says. It stops at the first command that fails, with its exit code, or with no exit code past its time limit, and nothing after it runs; a program that cannot start makes it raise, so that a missing uv or poetry stops the replay rather than leave every pull request not replayed (decided on 2026-11-18).
5. **Suite runs.** Each takes the pilot's pytest options and runs inside bubblewrap, with no network but the loopback, the home hidden but the work directory, its `HOME` there, and the environment's `bin` first on its `PATH`. Besides, as the Stop hook's sandbox does, `/tmp`, `/run` and `/mnt` are empty, stdin is empty, and none of the harness's variables reaches a run but `HOME`, `PATH`, `LANG` and, for the coverage at M, coverage's: the code that runs is strangers' (decided on 2026-11-18). Each test gets the pilot's time limit through pytest-timeout's `--timeout`, and each run a limit of its own, past which it gives no exit code; a missing `bwrap` raises, so that it stops the replay rather than fail every run. From Slice 5, `check_interpreter` runs in the same sandbox, so that an interpreter that it hides is found before any suite runs (note 107).
6. **The wrapper.** pytest runs in a wrapper that writes the node id of each test that failed or erred, as a plugin hears of it, and ends the process with `os._exit` once pytest returns, since a thread that a test left blocked kept one alive for 37 minutes on 2026-11-16.
7. **One rerun.** The tests that failed in the full run run once more, in one rerun, as Slice 1's rerun file has them.
8. **Coverage at M.** Recorded by coverage 7.16.2, under `ctrace`, with test contexts and no static context, as Slice 1's Deployment asks: pytest-cov's `--cov=<source> --cov-context=test`, `COVERAGE_CORE=ctrace`, and `COVERAGE_FILE` naming the coverage file.
9. **Logs.** Every step's output is kept, with its colour codes taken out. A step gives it in its `StepResult`: each command that it ran and what that printed, stdout and stderr together, which `harness` writes to the log; for `build`, the plugins' install command among them, which names each (decided on 2026-11-18).

#### Imports
`lint-imports` checks these:
- `distiller` imports nothing of `replay`, and `replay` nothing of `distiller`;
- only `checkout`, `environment`, `suite` and `tool` import `subprocess`;
- `steps` imports no other module of `replay`;
- only `__main__` imports `cli`, and only `cli` imports `harness`.

#### Irreversible effects
| Effect | Module | Observed by |
|---|---|---|
| Installing from PyPI and, for urllib3's hypercorn, from GitHub | `environment` | K16, K18 |
| Running the code of commits that strangers wrote, inside bubblewrap | `suite` | K16, K17; the Invariant on the network |
| Appending to a pilot's record file | the tool, as `tool` runs it | K16, K17 |
| Adding and removing worktrees in the clone's `.git` | `checkout` | the Invariant on the clone |
| Writing the work directory and its log | `harness` | the example on starting again |

#### Checked and [VERIFY]
Checked on 2026-11-16 and 2026-11-17 (`notes/2026-11-16-bet-window-checks.md`): all 90 heads of the window are in the pilots' clones, 53 fetched with `pull/<n>/head` and 37 by their commit ids; the 21 environments of the two samples, of heads from 2026-03-17 to 2026-10-12, were all built from their own lock files, urllib3's with `uv sync --frozen` and poetry's with `poetry install`; the wrapper with `os._exit` ended a run whose test left a thread blocked; at a merge-base, the tests that had failed at a head ran with the head's environment and `PYTHONPATH` set to the merge-base's `src/`, once urllib3's generated `_version.py` was there; GitHub no longer gave the logs of March's runs, nor the steps of jobs older than about 180 days, while it gave the jobs' conclusions. Checked on 2026-11-19: for K16's run, the base commit that `checkout.base_commit` gives, 01f386e3fa31, is the one that the run's checkout merged the tested head into, as its job's log shows, `Merge b66457156bf7... into 01f386e3fa31...`; and `bwrap` runs on the user's machine with no network but the loopback and the home hidden, as `tests/replay/test_suite.py` checks there, where the agent's shell runs since D-013. Checked by the window's replay, 2026-11-19 (`notes/2026-11-19-window-replay.md`): pytest-cov 7.1.0 recorded the coverage at M with every pytest of the window, urllib3's 8.4.2 to 9.2.0 and poetry's 9.0.2 to 9.2.0, under xdist for poetry, and no run was rejected for its coverage; the coverage run at M took a median of 68 s for urllib3 and 55 s for poetry. Checked on 2026-11-20 (`notes/2026-11-20-base-commit-check.md`): the manifest's run start is when GitHub created the run; for each of the window's 90 runs, the base commit that `checkout.base_commit` gives was the base branch's tip at that instant, by the pushes to the branch that GitHub's repository activity lists, with no gap over the year; and in each of the 31 runs whose job's log GitHub still gave, from 2026-09-04 to 2026-11-14, the checkout merged the tested head into that commit. GitHub no longer gave the logs of the other 59, of runs from 2025-12-03 to 2026-08-17; that those runs too merged into the tip at their creation is an inference from the 31. Checked on 2026-11-20 (`notes/2026-11-20-plugins-check.md`), on the window's replay: of the plugins that Rule 4 adds, pytest-timeout changed the outcome of five of poetry's tests at four pull requests, all in `tests/console/commands/test_init.py`, each in a loop that it failed at 120 s, in the full run and in the rerun, where without it the run would have gone on to its own limit; besides the tests that pytest-timeout stopped, no test of either pilot took more than 10.4 s, and none of poetry's commits that the replay ran uses `SIGALRM` or an interval timer. With coverage 7.16.2 and pytest-cov 7.1.0, no test failed at poetry's 42 Ms, and at urllib3's only the HTTP/2 probe test, which fails at the heads without them too. Checked on 2026-11-26, for Slice 3 (D-031): with uv 0.11.23, `uv pip install --python <environment>` run inside a project whose `pyproject.toml` asks for `required-version = ">=99"` stops with `Required uv version >=99 does not match the running version 0.11.23`, and run from the project's parent folder, or inside it with `--no-config`, checks no `required-version`; neither `~/code` nor the home holds a `pyproject.toml` or a `uv.toml` that uv would read there instead. In the nine pilots' checks of 2026-11-22, `required-version` refused the plugins' install with uv 0.11.23 in 3 of pydantic's 15 builds and 3 of electricitymaps-contrib's, pydantic's #14290 among them.

Checked by Slice 3's replay, 2026-11-26 and 2026-11-27 (`notes/2026-11-27-slice-3-replay.md`): K18 holds, pydantic's #14290 building both of its environments with uv 0.11.23 on the `PATH`; and the summary's line for both pilots sums every pilot's log of the work directory, the nine of them.

Checked by Slice 4's task 1, 2026-12-04 (6dcf213): a manifest line whose job passed in the CI is read, kept and replayed as any other, with its head kept by a `refs/runs/` ref alone, as K19's shape shows; and the four sample manifests have no problem.

Checked on 2026-12-10, for Slice 5: no commit has changed `src/distiller` since 6763be8; each of the five pilots' clones keeps every run of its runs file at `refs/runs/<run id>`, 2,525 of EvoScientist's, 1,071 of academic-commercialization-agent's, 4,209 of clangen's, 2,330 of genai-prices' and 4,577 of kitaru's, and every row of its CSV at `refs/window/<run id>`, 300 in all, and no pull request of the five is in its CSV alone. In Slice 3's replay, the 22 runs that the tool rejected for the coverage at M left no coverage file, pydantic-settings' 15 with exit 1 and pydantic's 7 with exit 139, so that the exit code alone would not have told pydantic-settings' (note 108); in the check of the paired evaluation's copy, the recordings at genai-prices' #307, with exit 1, and at academic-commercialization-agent's #906, with exit 3, left no coverage data file (`notes/2026-12-10-paired-copy-check.md`). At the tip of each pilot's base branch, no `[tool.coverage.run]` omits the pilot's tests: EvoScientist's, academic-commercialization-agent's and clangen's `pyproject.toml` have none, and genai-prices' and kitaru's set `source` to their packages; with coverage 7.16.2 and pytest-cov 7.1.0, the versions of Rule 4, `--cov=.` run from a fixture project's root measured its tests' file too, with its test's context, though the project's `[tool.coverage.run]` set `source` to its package.

Checked by Slice 5's task 1, 2026-12-11 (f5c2cf2): the coverage at M runs its suite from the root of M's worktree, so that a `coverage_source` of `.` measures that worktree's Python, the package and the tests, and no other's, as K20 needs and its shape shows; and `--cov=.` measures the tests' files also where the project's `[tool.coverage.run]` sets `source` to its package.

## Open questions
- Failures inherited from the base branch. If the base branch was already red at the merge-base, the PR's run fails for reasons outside its diff and counts against the selector, and the rerun file reproduces them. Should a later slice read the base's results to set them apart? The same goes for a red run whose diff is empty: it is missed unless one of its failed tests is unmeasured.
- Matrix age. Slice 1 sets no limit on how far M lags behind the merge-base, while regime assumes a matrix at most 24 h old (§8). Should the report show the lag?
- `sysmon` under xdist. Each worker records a line once, so a line can be shared by as many tests as there are workers, and `no-shared-lines` may not fire although the rows are partial. An untested inference; one spike scenario (`COVERAGE_CORE=sysmon`, `-n 4`) settles it.
