# Distiller

Distiller measures what a test selector would have done on a project's pull requests, without ever deciding which tests run. It runs in CI after a pull request's full pytest run. From the per-test coverage recorded at a commit M of the base branch, the pull request's diff and the run's JUnit, it picks the tests that an all-affected, file-level selector would have chosen, judges whether that choice would have caught the run's failures, and appends one record. `distiller report` turns the records into a miss rate, with its bound, and the share of the suite's test time that the selection would have saved.

The repository holds two programs. `distiller` is that tool, Slice 1 of a larger design. `replay` is a harness, Slices 2 to 5, that replays other projects' pull requests on a workstation, each at the head of a run that had already ended in their own CI and in an environment rebuilt from that head's own lock file: the pull requests whose run failed, so that the miss rate can be measured where pull requests fail before they merge, and, since Slice 4, a fixed sample of those whose run ended either way, for the savings. `docs/SPEC.md` specifies both. Neither has authority over any suite: the full suite runs either way.

## Status

The Bet behind Slice 1 was killed on 2026-11-14, at the end of its appetite (D-007). Its hypothesis was that, on sergiparpal/adaptive-policy-compilation, an all-affected, file-level selector would cut at least 25% of the full suite's test time across its pull requests. It cut 16.8%. The code stays here as what that Bet left.

The Bet behind Slice 2 passed on 2026-12-07 (D-020), and the one behind Slice 3 on 2026-12-08 (D-033), each two days before the end of its appetite. The one behind Slice 4 passed on 2026-12-08 too (D-039), nine days before the end of its appetite. `docs/SPEC.md` holds them.

The fifth bet, behind Slice 5, was written on 2026-12-10 and waits for its outcome on 2026-12-31 (D-038, D-043). Its hypothesis is that, on five new projects, a selector whose coverage at M measures all of each project's Python, recorded with `--cov=.`, would cut at least 25% of each project's test time, with the bound of its miss rate below 15%. Slice 5's changes to the harness are done, and its five pilots were replayed by 2026-12-23 (`notes/2026-12-23-slice-5-replay.md`).

## What was measured

In shadow on the first pilot's pull requests, from 2026-10-31 to 2026-11-14, with Slice 1 running in its CI:

- 97 runs of 53 pull requests count toward the Bet that was killed; D-006 leaves out the four opened for the tool itself. None of the records was rejected.
- Savings: 16.8% of the full suite's test time. It is an upper bound, since fixed per-run costs such as start-up and collection are not in the JUnit times. The floor matched in 44 of the 53 pull requests: the pilot's tests read its result records under `results*/`, which coverage cannot see, so a change to a record runs the whole suite (D-005).
- Miss rate: 0 missed out of 0 pull requests with a red run, with no bound. Apart from a smoke test that failed on purpose, no pull request of that pilot had a failing test.
- Cost: `evaluate` took 0.3 to 1.1 s per run, with at most 38 MB of memory. On a made-up run with 10,000 tests and 2,000 files it took 1.3 s and 53 MB, and the report over 1,000 records took 0.2 s.

Offline afterwards, by the harness, on projects whose pull requests do fail before they merge. Each suite ran inside bubblewrap with no network, and the tool was run over what it produced:

- Slice 2, on urllib3 and poetry, 88 of a window's 90 pull requests, replayed on 2026-11-19: 3 missed out of 52 with a red run, a one-sided 95% Clopper-Pearson upper bound of 14.2%. All three misses come from urllib3's flaky HTTP/2 probe test, which the user classified so and left in the records (D-017). See `notes/2026-11-19-window-replay.md`.
- Slice 3, on nine projects, replayed by 2026-11-27: 10 missed out of 306 with a red run, a bound of 5.5%. The harness could not build the environment of 28 of the 506 pull requests. See `notes/2026-11-27-slice-3-replay.md`.
- Slice 4, on four projects, replayed by 2026-12-05: the savings over a fixed sample of 100 of each project's pull requests with a finished run, drawn by a script committed with its seed before any replay, and the miss rate over every row of their red-run manifests, 381, replayed apart. Each project's savings were at least 46.7%; the miss rate was 10 missed out of 120 with a red run, a bound of 13.7%; and 47 of the 781 pull requests could not be replayed, 45 whose environments could not be built and 2 whose heads GitHub would not give. See `notes/2026-12-05-slice-4-replay.md`.
- Slice 5, on five more projects, replayed by 2026-12-23 as Slice 4 was, but with the coverage at M measuring all of each project's Python, `--cov=.`: a fixed sample of 100 of each project's pull requests with a finished run, and every row of their red-run manifests, 300. Each project's savings were at least 44.8%; the miss rate was 36 missed out of 102 with a red run, 34 of them clangen's and genai-prices', a bound of 43.8%; and 105 of the 800 pull requests could not be replayed, 92 whose coverage at M failed and 13 whose environments could not be built. Evaluated again with each project's package alone as the coverage, the bound was 42.8%. See `notes/2026-12-23-slice-5-replay.md`.

Slices 2 and 3 give no savings figure: only the pull requests whose job had failed were replayed, and their suite times are not what a project's ordinary run costs (Non-goals).

## What is not proven

- A selector with authority. Every figure is what the selector would have done; nothing here ever ran fewer tests, and no figure says what a project would lose by trusting one.
- Savings beyond these projects. Ten projects have a savings figure, each measured on its own pull requests and its own data files; another project would give another figure.
- The miss rate where the tool measures nothing. In Slice 3's replay the report treated 52.7% of the tests as unmeasured, so selected whatever the diff: a test with no row in the coverage at M is never ruled out, which Slice 1 does on purpose, so a bound over such a suite says less about a selector that would leave those tests out (note 109).
- The runs that count in no figure. The tool rejects a run whose inputs it cannot use, and some rejections come from the replay rather than from the pull request: of Slice 3's, 22 whose coverage at M failed, 10 of them red, and 64 whose JUnit held a collection error, 5 of them with failed tests that their rerun did not discard (notes 108 and 112). A failure that a selection would have let through there was never seen.
- Why each failed test was left out, beyond the 84. The share of failed tests left out that are file dependencies counts 84, the window's 14 and Slice 3's 70, which a person classified by cause (D-023, D-042): none is a file dependency, a one-sided 95% upper bound of 3.5%, though the 84 come in bundles, such as one test's parametrizations, so the bound is narrower than they warrant. Slice 4's selections left out 127 more, which are not classified: the share was fixed at the 84 before any of Slice 3's was classified, so they would decide nothing (D-032, D-040). Slice 5's selections left out 152 more, in 48 runs, none classified either, and D-032 keeps them out of the share's count too.

## What is left

- The fifth bet's outcome, which the user writes on 2026-12-31. Its replay and its paired evaluation are done (`notes/2026-12-23-slice-5-replay.md`): each project's savings were at least 44.8%, and 105 of the 800 pull requests could not be replayed, 13.1%, below the 20% of its Kill signal; but 36 of the 102 pull requests with a red run were missed, 34 of them clangen's and genai-prices', a bound of 43.8%, so, as the records stand, its Kill signal's clause on the bound fires. File tracing, which records the files each test reads and which the SPEC leaves out of Slice 1, stays unbuilt: the share of failed tests left out that are file dependencies is marginal, 0 of 84 (D-036, D-042), and where tests read files that coverage cannot see, the floor decides the figure instead.
- The inputs that `TASKS.md` lists under `## Open`: those under To decide are handling that the SPEC does not settle, found by the replays and left for whoever decides them.

## Running it

Neither program is packaged. Both need Python 3.12 and the pinned requirements: `requirements.txt` is what the tool needs at run time, `requirements-dev.txt` everything else. `make install` builds `.venv` and the commit hook, `make check` runs the whole suite, and `make verify` runs it without the dependency audit, the one step that needs the network.

The tool runs in GitHub Actions. The first pilot's `.github/workflows/distiller.yml` and `.github/distiller/` are a working setup. One job records the coverage at M on every push to the base branch, with pytest-cov's `--cov-context=test` and `COVERAGE_CORE=ctrace`. The other runs the whole suite with `--junitxml` on every pull request, chooses M, and runs, with `PYTHONPATH=src`:

    python -m distiller evaluate --pr N --head REV --base REV --coverage PATH
        --coverage-commit REV --junit PATH [--rerun PATH] [--rootdir DIR]
        [--floor-config PATH] --records PATH [--checkout DIR]
    python -m distiller report RECORD_FILE [RECORD_FILE ...]

The harness runs on a workstation, not in CI. It needs bubblewrap, a clone of the project holding the heads it will replay, a pilot configuration as those in `pilots/`, a manifest of the pull requests to replay, and a checkout of this repository whose `.venv` runs the tool:

    python -m replay run --pilot PATH --manifest PATH --clone DIR --work DIR
        --records PATH --tool DIR [--only N ...]

`docs/SPEC.md` says what each input must be.

## Documents

- `docs/SPEC.md`: the specification of the tool and the harness, with the five bets and the slices.
- `docs/DECISIONS.md`: the decisions, D-001 to D-048.
- `TASKS.md`: the tasks, what is still open, and the notes from the pilots and the replays.
- `notes/`: what each check and each replay found, with its figures and its sources.
- `HANDOFF.md`: where the last session left things.

## License

MIT; see `LICENSE`.
