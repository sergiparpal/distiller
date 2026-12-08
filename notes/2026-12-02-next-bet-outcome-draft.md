# The Next bet's outcome, a draft, 2026-12-01

The agent's draft of the Next bet's outcome, which the user writes in
`docs/SPEC.md`, decided on 2026-12-10 (D-031). Drafted in the session of
2026-12-01, as the user asked, in the shape of the Bet's draft, an HTML comment
on its Outcome line (e11f769, e4bba5c); kept here on 2026-12-02, as the user
asked, so that it outlives the session. Its words are the user's to change, and
whether the bet passed or was killed is the user's to decide. Nothing ran for
it but `clopper_pearson_upper`, on the figures of the notes below. On
2026-12-02 the user chose, point by point, what the draft left open, each as
the agent recommended, and the draft below holds those choices, for the user to
write on 2026-12-10.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## The draft

The Next bet's Outcome line, with the draft as an HTML comment:

```
- Outcome: pending, decided on 2026-12-10. <!-- draft: passed on 2026-12-10 (D-033). At the end of the appetite, the nine pilots' replay gave a one-sided 95% Clopper–Pearson upper bound of 5.5% on the miss rate, 10 missed pull requests out of 306 with a red run, below 10% and over more than 200; the environments of 28 of the 506 pull requests could not be built, 5.5%, below 20%. The figure keeps the records as replayed (Non-goals, D-007): 12 more misses among the 306, 22 in all, would make it 10.1%. It is pooled, as the bet asks: 7 of the 10 misses, and 64 of the 70 failed tests left out, are pydantic's, whose own bound would be 10.6%, 7 missed out of 121. The report treats 52.7% of the tests as unmeasured, so selected whatever the diff, 81.0% of zha-device-handlers' and 50.4% of pydantic's, which hold 211 of the 306: the bound is that of the all-affected selector as Slice 1 defines it, and no selector that would leave those tests out was measured (note 109). The 106 rejected runs count in no figure, and 15 of them hold failed tests that their reruns do not discard, 10 of the 22 rejected for the coverage at M and 5 of the 64 rejected for `collection-error` (notes 108 and 112): counted, they would give 5.2% if all were caught and 10.7% if all were missed, 10% or more only with 14 of the 15 missed. The 70 failed tests left out are classified after this outcome, with the window's 14 (D-031, D-032). The report's line on savings, 46.9%, is no figure of this bet: Slice 3 replays only the pull requests whose job failed (Non-goals). -->
```

On 2026-12-08 the user approved this draft word for word, with its opening
reworded for the earlier day, and it is the Next bet's Outcome line (D-033):
`2026-12-07-next-bet-outcome-check.md` gives the reworded opening.

## Two optional sentences

The agent drafted two sentences to go before the comment's `-->`. On
2026-12-02 the user chose the one on savings, which the draft above now ends
with, and left out the one on #8515, whose facts stay in the section
"Inherited failures, 2026-12-01" of `2026-11-27-slice-3-replay.md`:

```
electricitymaps-contrib's #8515 is red from inherited failures alone, its three failed tests having failed at M too, and is caught by one of them; without it the bound is the same, 5.5%, 10 missed out of 305.
```

## What the user chose, 2026-12-02

Each point that the draft of 2026-12-01 left to the user, with its facts, and
what the user chose on 2026-12-02, each as the agent recommended.

- Passed or killed. At the figures of 2026-11-27, none of the Kill signal's
  three conditions holds: the bound, 5.5%, is below 10%; the nine projects'
  replays hold 306 pull requests with a red run, at least 200; and the harness
  could not build the environment of 28 pull requests, not more than 20% (FACT).
  Chosen: passed.
- The share of environments not built. The Kill signal counts it over "the
  replayed pull requests", while the replay's summary counts as replayed only
  the 478 whose environments were built: over the 506 of the nine CSVs, as
  `2026-11-27-slice-3-replay.md` and the Bet's draft count, the 28 are 5.5%,
  and over the 478, 5.9%, both below 20% (FACT). Chosen: over the 506, 5.5%,
  as the draft has it, since the 28 are among the 506 whose replay was tried
  and not among the 478.
- The decision's number. D-033 is kept free for this outcome, as D-020 was
  kept for the Bet's: note 114's decision, recorded on 2026-12-02 before the
  outcome, took D-034 (FACT). Chosen: D-033.
- D-007, which the draft cited alone for the records kept as replayed, as
  Slice 3's non-goals and note 108 cite it: no decision says so for Slice 3's
  records alone, as D-017 does for the window's (FACT). Chosen: the draft cites
  Slice 3's non-goals with it, "(Non-goals, D-007)": no run is chosen once a
  record exists, and neither `distiller` nor the harness changes but for the
  plugins, so the 15 runs of notes 108 and 112 stay rejected, as the replay
  wrote them. No decision of its own records it.
- The sentence on unmeasured tests said what `2026-11-27-slice-3-replay.md`
  labels an OPINION, that the bound "says less" of a selector that would leave
  those tests out (FACT). Chosen: reworded to what was measured, that the bound
  is that of the all-affected selector as Slice 1 defines it, and that no
  selector that would leave those tests out was measured.

## Where each figure comes from

Each bound below was computed again on 2026-12-01 with `clopper_pearson_upper`,
as the report computes it, and matches the notes it comes from (FACT).

- The bound, 5.5%, 10 missed out of 306, and the 28 of 506 environments not
  built: `2026-11-27-slice-3-report.txt` and `2026-11-27-slice-3-replay.md`.
- 22 missed out of 306 give 10.1%, and 21 give 9.7%:
  `2026-11-27-slice-3-replay.md`, under its report.
- pydantic's 7 of the 10 misses and 64 of the 70 failed tests left out, and its
  own bound, 10.6%, 7 of 121: `2026-11-27-slice-3-replay.md`.
- 52.7% of the tests unmeasured, 81.0% of zha-device-handlers' and 50.4% of
  pydantic's, which hold 211 of the 306: the report and
  `2026-11-27-slice-3-replay.md`; note 109 of `TASKS.md`.
- The 106 rejected runs, 64 for `collection-error`, 22 for the coverage at M
  and 20 for `unusable-input` with `junit`: the report.
- 10 of the 22 and 5 of the 64 with failed tests that their reruns do not
  discard, and the bounds of 5.2% and 10.7%: notes 108 and 112 of `TASKS.md`,
  from `2026-11-29-coverage-rejected-runs-count.md` and
  `2026-11-29-collection-error-runs-count.md`. With 13 of the 15 missed the
  bound would be 9.9986%, and with 14, 10.35%, so 10% or more takes 14.
- #8515, and the bound of 5.5% over 305: the section "Inherited failures,
  2026-12-01" of `2026-11-27-slice-3-replay.md`.
- The savings line, 46.9%: the report; Slice 3's non-goals give no savings
  figure.
- The 70 failed tests left out, classified after the outcome with the window's
  14: D-031, D-032 and note 111 of `TASKS.md`.
