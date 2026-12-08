# The Next bet's outcome, checked, 2026-12-07

The agent's check of the Next bet's draft outcome, decided on 2026-12-10, and
a draft of D-033, the decision that the draft cites, as the user asked on
2026-12-07, as `2026-12-07-bet-outcome-check.md` did for the Bet's. The draft
outcome is the agent's of 2026-12-01, kept in
`2026-12-02-next-bet-outcome-draft.md` with the choices that the user made on
2026-12-02: the check changes none of its words, and whether the bet passed or
was killed is the user's to decide. Once the user approves it word for word,
the agent writes it into `docs/SPEC.md` when the user asks (D-038). Nothing
ran but the report's own functions, on the draft's counts, and a count over
the nine record files' copies; the check read the notes and the report named
below.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## What the check found

Every figure and fact of the draft matches its source (FACT). One thing beside
them:

- The 15 rejected runs that hold failed tests, the draft says, would make the
  bound "10% or more only with 14 of the 15 missed". On the exact bound that
  holds: 13 missed give 9.9986% and 14 give 10.35%, as the draft's own "Where
  each figure comes from" says (FACT). The report, though, rounds to one
  decimal, half up, so with 13 it would print "10%" (FACT). OPINION: keep the
  sentence, since it speaks of a count that is in no figure and its sources
  give the exact bound.

## Where each figure comes from

Each bound was computed again on 2026-12-07 with `clopper_pearson_upper` and
rounded by the report's own `_bound_percent`, and each share by its
`_percent_of`, both in `src/distiller/report.py` (FACT).

- 5.5%, 10 missed out of 306 with a red run: line 1 of
  `2026-11-27-slice-3-report.txt`, and `clopper_pearson_upper(10, 306)`; the
  nine record files' copies, `2026-11-27-slice-3-records-<project>.jsonl`,
  hold 296 caught and 10 missed (FACT).
- Over more than 200: the 306 red pull requests of the harness's summaries in
  `2026-11-27-slice-3-replay.md` (FACT).
- 28 of the 506, 5.5%: the summaries, 478 replayed and 28 not, 8 for an
  environment at M not built and 20 for one at the head;
  `_percent_of(28, 506)`, and 5.9% over the 478 (FACT).
- 22 missed out of 306, 10.1%: `clopper_pearson_upper(22, 306)`; 21 give 9.7%
  (FACT).
- pydantic's 7 of the 10 misses and 64 of the 70 failed tests left out: the
  copies hold the 70 in 15 records, pydantic's 64 in 11 of them; its own
  bound, 10.6%, `clopper_pearson_upper(7, 121)`, over its 121 red pull
  requests in the summaries (FACT).
- 52.7%, 81.0% and 50.4% of the tests unmeasured: line 5 of the report and
  the table of `2026-11-27-slice-3-replay.md`; 211 of the 306,
  zha-device-handlers' 90 red pull requests and pydantic's 121 (FACT).
- The 106 rejected runs, 64 for `collection-error` with `junit`, 22 for
  `unusable-input` with `coverage` and 20 for `unusable-input` with `junit`:
  the report's last lines (FACT).
- 10 of the 22 and 5 of the 64 with failed tests that their reruns do not
  discard: "Of the 22, 10 are red" in
  `2026-11-29-coverage-rejected-runs-count.md`, and "5 of the 64 runs rejected
  for `collection-error` are red beside" in
  `2026-11-29-collection-error-runs-count.md`, notes 108 and 112 of
  `TASKS.md` (FACT).
- 5.2% and 10.7%: `clopper_pearson_upper(10, 321)` and
  `clopper_pearson_upper(25, 321)`; 13 of the 15 missed, 23 of 321, 9.9986%,
  and 14, 24 of 321, 10.35% (FACT).
- The savings line, 46.9%: line 2 of the report; Slice 3's non-goal "Slice 3
  gives no savings figure: only the pull requests whose job failed in the CI
  are replayed" (FACT).
- "(Non-goals, D-007)": Slice 3's non-goals that no pull request, window, run,
  pilot, floor pattern or deselected test is chosen once a record exists
  (D-007), and that the harness changes in one thing alone, the plugins
  installed from outside the worktree (FACT).
- The 70 classified after this outcome, with the window's 14: D-031's first
  choice and D-032 (FACT).

## D-033, a draft

For `docs/DECISIONS.md`, between D-032 and D-034, for the outcome that the
draft gives, passed; another outcome takes another draft. It has the shape of
D-020's draft, in `2026-12-07-bet-outcome-check.md`. Its Rejected makes no new
choice: it gives the one that Slice 3's non-goals made before the first
record (OPINION: that is all that an outcome read from the Kill signal leaves
to reject).

```
## D-033 The Next bet passes at the end of its appetite, 2026-12-10
- Context: The appetite, 2 weeks from 2026-11-26, ended on 2026-12-10. The Kill signal fires when, at the end of the appetite, the bound is 10% or more; or the nine projects' replays together hold fewer than 200 pull requests with a red run; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests. Slice 1's report over the nine record files gives 10 missed pull requests out of 306 with a red run and a one-sided 95% Clopper–Pearson upper bound of 5.5% (`notes/2026-11-27-slice-3-replay.md`). The harness replayed 478 of the nine CSVs' 506 pull requests and could not build the environments of the other 28, 8 at M and 20 at the head: 5.5% of the 506, the base that the user chose on 2026-12-02. The figure keeps the records as replayed (Slice 3's non-goals, D-007): 22 missed out of 306 would make the bound 10.1%. It is pooled, as the bet asks: 7 of the 10 misses and 64 of the 70 failed tests left out are pydantic's, whose own bound would be 10.6%, 7 missed out of 121. The report treats 52.7% of the tests as unmeasured, so selected whatever the diff, 81.0% of zha-device-handlers' and 50.4% of pydantic's, which hold 211 of the 306 (note 109). The 106 rejected runs count in no figure; 15 of them hold failed tests that their reruns do not discard, 10 of the 22 rejected for the coverage at M and 5 of the 64 rejected for `collection-error` (notes 108 and 112), and counted they would give 5.2% if all were caught and 10.7% if all were missed. On 2026-12-07 the agent checked these figures again, reading only: the bounds with `clopper_pearson_upper`, rounded as the report rounds, the shares as the report divides, the report and the replay's summaries, and the misses and failed tests left out counted again from the nine record files' copies (`notes/2026-12-07-next-bet-outcome-check.md`).
- Chosen: on 2026-12-10 the user decided the outcome, passed, since no clause of the Kill signal fires: the bound is below 10%, over more than 200 pull requests with a red run, and 5.5% of the environments could not be built, below 20%. The Outcome line is the draft of `notes/2026-12-02-next-bet-outcome-draft.md`, with the choices that the user made on 2026-12-02, written word for word (D-038).
- Rejected: counting the 15 rejected runs that hold failed tests, whose bounds stand beside the figure instead: Slice 3's non-goals choose no run once a record exists (D-007) and change the harness in nothing but the plugins, so those runs stay rejected as the replay wrote them.
- Consequences: over the nine CSVs, the all-affected selector's miss rate on red pull requests has a one-sided 95% upper bound below 10%, by 4.5 percentage points, pooled: pydantic's own bound, 10.6%, would be above 10%. Nothing is built because of the outcome. The user now classifies the 70 failed tests left out (D-031, note 111), with the window's 14 (D-032), and the share picks the fifth bet (D-041).
```

## On the day of the outcome

What the outcome's pull request changes, once the user has decided (OPINION):

- the Next bet's Outcome line in `docs/SPEC.md`, the draft word for word,
  written by the agent when the user asks; `make protected` then fails, and
  its diff shows that line alone (D-038);
- D-033 in `docs/DECISIONS.md`, between D-032 and D-034;
- note 103 of `TASKS.md`, whose last item but note 111 is this outcome, to
  Resolved, and `HANDOFF.md`;
- `README.md`'s Status line on the bets that wait, as for the Bet's outcome:
  the user's to choose. On 2026-12-07 the user chose, for each outcome's pull
  request, that line and the item of "What is left" that names the outcomes,
  and nothing else of the README.

Then note 111 starts: the user classifies the 70 (D-031).

On 2026-12-08 the user chose to decide the outcome that day, two days before
the end of the appetite, as the agent recommended, since no figure could
change by 2026-12-10 and note 111 waits on it. The Outcome line is the draft
with its opening reworded for the earlier day, "passed on 2026-12-08 (D-033),
two days before the end of the appetite, since no record could change by then
(Non-goals, D-007)", which the user approved word for word. D-033, as
`docs/DECISIONS.md` holds it, differs from the draft above in its title, the
first sentence of its Context and a new last one, its Chosen and a new first
sentence of its Rejected, which the user approved that day; its Consequences
are the draft's.
