# The Bet's outcome, checked, 2026-12-07

The agent's check of the Bet's draft outcome, decided on 2026-12-09, and a
draft of D-020, the decision that the draft cites, as the user asked on
2026-12-07. The draft outcome is the user's, an HTML comment on the Bet's
Outcome line in `docs/SPEC.md`, written on 2026-11-20 (e11f769), with #3758's
result added on 2026-11-30 (e4bba5c): the check changes none of its words, and
whether the bet passed or was killed is the user's to decide. Once the user
approves it word for word, the agent writes it into the SPEC when the user
asks (D-038). Nothing ran but the report's own functions, on the draft's
counts: the check read the notes and reports named below, #3758's work
directory, `~/code/distiller-replay/pr-3758/`, and urllib3's clone, with git
alone.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## What the check found

Every figure and fact of the draft matches its source (FACT). Two things
beside them:

- Why #3758's environment lacks `hypothesis`. The draft's words hold, and
  urllib3's clone shows why: #3758 adds `"hypothesis>=6.122.4"` to the `dev`
  group of its `pyproject.toml` and does not change `uv.lock`, whose `dev`
  group does not list `hypothesis`, although the lock holds the package; at
  the head, `uv sync --frozen` installed 59 packages, none of them
  `hypothesis` (FACT).
- One number's form. The draft writes the bound with #3758 caught as "14.0%",
  where the report would write "14%", since it drops a trailing ".0" (note
  70); the value is the same (FACT). OPINION: keep it, as it reads beside
  16.4%.

## Where each figure comes from

Each bound was computed again on 2026-12-07 with `clopper_pearson_upper` and
rounded by the report's own `_bound_percent`, and the share of environments
by its `_percent_of`, both in `src/distiller/report.py` (FACT).

- 14.2%, 3 missed out of 52 with a red run: line 1 of
  `2026-11-19-window-report.txt`, and `clopper_pearson_upper(3, 52)` (FACT).
- Over more than 30: 52 pull requests with a red run, 25 of urllib3's and 27
  of poetry's, in the harness's summaries in `2026-11-19-window-replay.md`
  (FACT).
- 2 of the 90, 2.2%: the summaries' "not replayed, environment at M not
  built: 2", urllib3's #3766 and #3770, whose M, ce16b219 of 2020-11-07,
  holds a `setup.py` and no `pyproject.toml`, in that note's "Rejected and not
  replayed"; `_percent_of(2, 90)` (FACT).
- 16.7% with one more miss among the 52: `clopper_pearson_upper(4, 52)`, as
  D-017 gives it (FACT).
- 15.1% without poetry's three pull requests red from a hung test alone:
  `clopper_pearson_upper(3, 49)`, as D-019 gives it (FACT).
- #3758 rejected with `collection-error` and `junit`: its record,
  `2026-11-25-pr-3758-records-urllib3.jsonl`, whose `junit_sha256` is the
  SHA-256 of the full run's JUnit file in the work directory,
  `urllib3/3758/junit.xml`. That file holds 8 collection errors, one for each
  of the 8 `test/test_hypothesis_*.py`, each a `No module named 'hypothesis'`.
  In urllib3's clone, `git diff --name-status` from the merge-base,
  bd37a23af455, which the run took as its base and as M, to the head,
  0904e7a8f5bd, gives the 8 as added, and each of them imports `hypothesis`
  (FACT).
- Not red, with the same 3 out of 52 and 14.2% and one more rejected run: the
  replay's summary, `red 0`; and `2026-11-25-report-with-pr-3758.txt` differs
  from `2026-11-19-window-report.txt` in one line, 4 runs rejected for
  `collection-error` with `junit` instead of 3 (FACT, by `diff`).
- 14.0% and 16.4% had #3758 been red: `clopper_pearson_upper(3, 53)` and
  `clopper_pearson_upper(4, 53)`, as D-029 gives them (FACT).
- That #3758's job failed in a run of the window, and that the manifest lacks
  it: D-029, from GitHub on 2026-11-25, not read again on GitHub (FACT).
- D-017, D-019 and D-029, which the draft cites: each says what the draft says
  of it (FACT).

## D-020, a draft

For `docs/DECISIONS.md`, between D-019 and D-021, for the outcome that the
user's draft gives, passed; another outcome takes another draft. It has the
shape of D-007, the decision on the Previous bet's outcome. Its Rejected makes
no new choice: it gathers the three that D-017, D-019 and D-029 made before
the figure was final (OPINION: that is all that an outcome read from the Kill
signal leaves to reject).

```
## D-020 The Bet passes at the end of its appetite, 2026-12-09
- Context: The appetite, 3 weeks from 2026-11-18, ended on 2026-12-09. The Kill signal fires when, at the end of the appetite, the bound is 15% or more; or the two projects' replays together hold fewer than 30 pull requests with a red run; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests. Slice 1's report over the window's two record files gives 3 missed pull requests out of 52 with a red run, 25 of urllib3's and 27 of poetry's, and a one-sided 95% Clopper–Pearson upper bound of 14.2% (`notes/2026-11-19-window-replay.md`). The harness replayed 88 of the manifest's 90 pull requests; the environments of the other 2, urllib3's #3766 and #3770, could not be built, since their M, ce16b219 of 2020-11-07, holds a `setup.py` and no `pyproject.toml`: 2.2%. The figure keeps the records as replayed: the 3 misses come from urllib3's flaky test (D-017), and 3 of poetry's red pull requests are red from a hung test alone (D-019); one more miss among the 52 would make the bound 16.7%, and without those 3 it would be 15.1%. #3758, whose job failed in a run of the window and which the manifest lacks, was replayed apart (D-029): it adds `hypothesis` to the `dev` group of its `pyproject.toml` and leaves `uv.lock` as it was, so the environment built from the lock lacks it, its 8 new test modules fail at collection, and the tool rejected the full run with `collection-error` and `junit`. So #3758 is not red, and the report with it gives the same 3 out of 52 and 14.2%, with one more rejected run; had it been red, the bound would have been 14.0% with #3758 caught and 16.4% with it missed. On 2026-12-07 the agent checked these figures again, reading only: the bounds with `clopper_pearson_upper`, rounded as the report rounds, the share of environments as the report divides, the two reports against each other, and #3758's record, JUnit file and head in urllib3's clone (`notes/2026-12-07-bet-outcome-check.md`).
- Chosen: on 2026-12-09 the user wrote the outcome, passed, since no clause of the Kill signal fires: the bound is below 15%, over more than 30 pull requests with a red run, and 2.2% of the environments could not be built, below 20%. The Outcome line is the user's draft of 2026-11-20 (e11f769), with #3758's result added on 2026-11-30 (e4bba5c).
- Rejected: moving the figure at the outcome. D-017, D-019 and D-029 each rejected one way of doing so before the figure was final: leaving out the flaky test's 3 misses, leaving out the 3 pull requests red from a hung test alone, or counting #3758. Each would choose which pull requests count after seeing the figure (D-007).
- Consequences: over the window's manifest, the all-affected selector's miss rate on urllib3's and poetry's red pull requests has a one-sided 95% upper bound below 15%, by 0.8 percentage points, a margin that rests on D-017 and D-019. Nothing is built because of the outcome: the Next bet and the Bet after next were written before it, and the bet after them is fixed by §13.2's share (D-041).
```

## On the day of the outcome

What the outcome's pull request changes, once the user has decided (OPINION):

- the Bet's Outcome line in `docs/SPEC.md`, the user's draft word for word,
  written by the user or by the agent when the user asks; `make protected`
  then fails, and its diff shows that line alone (D-038);
- D-020 in `docs/DECISIONS.md`, between D-019 and D-021;
- `TASKS.md` and `HANDOFF.md`, with the outcome;
- `README.md`'s Status, whose "Three bets wait for their outcomes, decided on
  2026-12-09, 2026-12-10 and 2026-12-17" stops holding that day: whether that
  pull request changes it is the user's to choose. OPINION: change that line
  alone, to the two bets left, and leave the rest of the README until after
  2026-12-17. That missed the item of "What is left" that begins "The three
  outcomes above", which stops holding with that line. On 2026-12-07 the user
  chose, as the agent recommended, that each outcome's pull request changes
  both, and nothing else of the README.

On 2026-12-07 the user chose to decide the outcome that day, two days before
the end of the appetite, rather than on 2026-12-09, as the agent had
recommended. The Outcome line is the user's draft with its opening reworded
for the earlier day, "passed on 2026-12-07 (D-020), two days before the end
of the appetite, since no record could change by then (Non-goals, D-007)",
which the user approved word for word. D-020, as `docs/DECISIONS.md` holds
it, differs from the draft above in its title, the first sentence of its
Context and a new last one, its Chosen and a new first sentence of its
Rejected, which the user approved that day; its Consequences are the
draft's.
