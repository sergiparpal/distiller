# The Bet after next's outcome, a draft, 2026-12-05

The agent's draft of the Bet after next's outcome, decided on 2026-12-17
(D-037), as the user asked on 2026-12-05, in the shape of the Next bet's draft,
an HTML comment on its Outcome line (`2026-12-02-next-bet-outcome-draft.md`).
Its words are the user's to change, and whether the bet passed or was killed
is the user's to decide. Once the user approves it word for word, the agent
writes it into `docs/SPEC.md` when the user asks (D-038). Nothing ran for it
but `clopper_pearson_upper`, on the figures of
`2026-12-05-slice-4-replay.md` and the reports in `slice-4/reports/`. On
2026-12-06 the user chose, point by point, what the draft left open, each as
the agent recommended, and the draft below holds those choices. On 2026-12-07,
as the user asked, the agent added a draft of D-039, the decision that the
draft cites, at the end of this note.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## The draft

The Bet after next's Outcome line, with the draft as an HTML comment:

```
- Outcome: pending, decided on 2026-12-17. <!-- draft: passed on 2026-12-17 (D-039). At the end of the appetite, the replay of the four pilots' samples gave each one's savings above 25%: python-sdk 59.6%, maigret 56.7%, gdsfactory 49.4% and wemake-python-styleguide 46.7%, each the point figure of Slice 1's report over its sample, an upper bound, since the JUnit times leave out start-up and collection. The replay of their CSVs gave a one-sided 95% Clopper–Pearson upper bound of 13.7% on the miss rate, 10 missed pull requests out of 120 with a red run, the four projects' counts added together, below 15%; and 47 of the 781 pull requests of the eight manifests could not be replayed, 45 whose environments could not be built and 2 whose heads GitHub would not give, 6.0%, below 20%, with no run rejected for its coverage at M. The figures keep the records as replayed (Non-goals, D-007). The bound is near its limit: 12 misses among the 120 would make it 15.7%. 6 of the 10 misses are maigret's, out of its 19 pull requests with a red run, and each of the 6 changed `maigret/resources/data.json`, which no row holds, since the coverage measures the package's Python alone; without maigret's, the bound would be 8.8%, 4 missed out of 101. gdsfactory's savings rest on 65 of its 100 sampled pull requests: the other 35 had no `uv.lock` at M, which gdsfactory's main lacked from 2025-03-20 to 2026-04-28 (note 120). -->
```

On 2026-12-08 the user approved this draft word for word, with its opening
reworded for the earlier day, and it is the Bet after next's Outcome line
(D-039): `2026-12-08-bet-after-next-outcome-check.md` gives the reworded
opening.

## Optional sentences

Each could go before the comment's `-->`. On 2026-12-06 the user chose none
of them, as the agent recommended, so the draft above holds none.

On the samples' error, which `2026-12-03-bet-after-next-decisions.md`, §3,
gives as an inference, not a measure:

```
Each pilot's savings come from a sample, whose error the decisions put at some 8 points for 100 pull requests if half of them saved some 80% and the rest nothing; the lowest figure, 46.7%, is some 22 points above 25%.
```

On the samples' own red runs, which are no figure of this bet:

```
The samples' own 23 pull requests with a red run, 4 of them missed, are no figure of this bet, whose bound is over the CSVs' red pull requests alone.
```

On the loop that stopped, which changed no figure:

```
The replay of wemake-python-styleguide's CSV stopped at #3739 when the computer's WSL stopped, and went on from there once started again (note 121).
```

## What the user chose, 2026-12-06

Each point that the draft of 2026-12-05 left to the user, with its facts, and
what the user chose on 2026-12-06, each as the agent recommended. The third
point was not in the draft of 2026-12-05: the agent found it on 2026-12-06,
when it checked the draft's figures again.

- Passed or killed. As the records stand, none of the Kill signal's three
  conditions holds: each pilot's savings are above 25%, the lowest 46.7%; the
  bound, 13.7%, is below 15%, and there is one; and 47 of the 781 pull
  requests could not be replayed, 6.0%, not more than 20% (FACT). Chosen:
  passed.
- The share of environments not built. The Kill signal counts it over "the
  replayed pull requests of the four together": over the 781 pull requests of
  the eight manifests, whose replay was tried, the 47 are 6.0%, and over the
  734 that were replayed, 6.4%, both below 20% (FACT). Chosen: over the 781,
  as the user chose for the Next bet's 506 on 2026-12-02.
- The two heads not in the clone. 2 of the 47 are pull requests of
  python-sdk's CSV whose heads GitHub would not give, `head not in the clone`
  in the summary, so the harness built no environment for them, while the
  draft of 2026-12-05 said that "the environments of 47" could not be built;
  the other 45 are environments that the harness could not build, 35 at M and
  10 at the head (FACT, `slice-4/run.out`). The 45 alone would be 5.8% of the
  781 (FACT). Chosen: the 47 count, since without its head the harness cannot
  rebuild a pull request's environment, which is what the Kill signal counts,
  and that count is the more cautious one; the draft now says which 45 and
  which 2.
- The decision's number. D-039 is the next free one; D-020 and D-033 stay free
  for the Bet's and the Next bet's outcomes (FACT). Chosen: D-039, kept free
  until 2026-12-17.
- maigret's misses. The draft says what each missed pull request changed and
  that no row holds that file, from the records' `no_column`, and calls no
  failure a file dependency, since a person classifies them (Non-goals)
  (FACT). Chosen: the sentence stays, since it says why the bound is near its
  limit without classifying anything.
- gdsfactory's 65. Its savings figure is over the pull requests whose
  environments were built, as the report sums them; the draft says why 35 are
  missing (FACT). Chosen: the sentence stays, since it bears on that pilot's
  figure.
- The optional sentences. The first is an inference, and it gives the error
  for 100 pull requests, while gdsfactory's savings rest on 65; on 2026-12-02
  the user reworded the Next bet's draft to what was measured; the second and
  the third change no figure (FACT). Chosen: none of them.

## Where each figure comes from

Each bound below was computed again on 2026-12-05 with `clopper_pearson_upper`,
as the report computes it, and matches the note it comes from (FACT). On
2026-12-06 the agent checked each figure again, the bounds with
`clopper_pearson_upper` and the shares by exact division, the savings and the
counts against the reports and `slice-4/run.out`, maigret's 6 against their
records' `no_column` and gdsfactory's two commits against its clone's
`git log`, and each matched (FACT).

- The savings, 59.6%, 56.7%, 49.4% and 46.7%, and each sample's evaluated pull
  requests, 100, 99, 65 and 100: `slice-4/reports/sample-<project>.txt` and
  `2026-12-05-slice-4-replay.md`.
- The bound, 13.7%, 10 missed out of 120: the four
  `slice-4/reports/red-<project>.txt`, 4 of 80, 6 of 19, 0 of 17 and 0 of 4,
  added; 11 misses give 14.7% and 12 give 15.7%; without maigret's, 4 of 101,
  8.8%: `2026-12-05-slice-4-replay.md`.
- The 47 pull requests not replayed of 781, 6.0%: 35 of gdsfactory's sample
  whose environment at M was not built, one of maigret's sample and 9 of the
  CSVs whose environment at the head was not built, and two heads not in
  python-sdk's clone; the 45 environments not built alone, 5.8% of the 781;
  the 47 over the 734 replayed, 6.4%; and no run rejected with the input
  `coverage`: the summaries in `slice-4/run.out`, the reports and
  `2026-12-05-slice-4-replay.md`.
- maigret's 6 missed pull requests and `maigret/resources/data.json`: the
  records' `no_column` in `slice-4/records/red-maigret.jsonl`.
- gdsfactory's `uv.lock`, removed on 2025-03-20 (99694e658) and added back on
  2026-04-28 (06ff87ff2): note 120 of `TASKS.md`.
- The samples' 23 pull requests with a red run, 4 missed: the four
  `slice-4/reports/sample-<project>.txt`, 0 of 6, 1 of 3, 3 of 14 and 0 of 0.

## D-039, a draft, 2026-12-07

For `docs/DECISIONS.md`, between D-038 and D-040, for the outcome that the
draft gives, passed; another outcome takes another draft. It has the shape of
D-020's and D-033's drafts, in `2026-12-07-bet-outcome-check.md` and
`2026-12-07-next-bet-outcome-check.md`. Written on 2026-12-07, as the user
asked, from this note, the reports and the decisions it cites, with no check
of the figures beyond the one of 2026-12-06: the bounds and shares were
computed again only to copy them, with `clopper_pearson_upper` and the
report's own rounding, and gave the same (FACT). The draft writes "6.0%",
where the report would write "6%", as the Bet's draft writes "14.0%"; the
value is the same (FACT). Its Rejected makes no new choice: it gives what
D-037 and Slice 4's non-goals fixed before the first record (OPINION: that is
all that an outcome read from the Kill signal leaves to reject).

```
## D-039 The Bet after next passes at the end of its appetite, 2026-12-17
- Context: The appetite, 2 weeks from 2026-12-03, ended on 2026-12-17. The Kill signal fires when, at the end of the appetite, the savings of any of the four projects are below 25%; or the bound is 15% or more, or there is none; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests of the four together, a pull request whose run the tool rejects for its coverage at M counting as one not rebuilt. Slice 1's report over each pilot's sample gives its savings as the point figure: python-sdk 59.6%, maigret 56.7%, gdsfactory 49.4% and wemake-python-styleguide 46.7%, each an upper bound, since the JUnit times leave out start-up and collection (`notes/2026-12-05-slice-4-replay.md`). Its reports over the four CSVs give 10 missed pull requests out of 120 with a red run, the four projects' counts added together, and a one-sided 95% Clopper–Pearson upper bound of 13.7%. 47 of the 781 pull requests of the eight manifests could not be replayed, 45 whose environments could not be built and 2 whose heads GitHub would not give: 6.0%, over the base that the user chose on 2026-12-06, with no run rejected for its coverage at M. The figures keep the records as replayed (Slice 4's non-goals, D-007): 12 misses among the 120 would make the bound 15.7%. 6 of the 10 misses are maigret's, out of its 19 pull requests with a red run, and each of the 6 changed `maigret/resources/data.json`, which no row holds, since the coverage measures the package's Python alone; without maigret's, the bound would be 8.8%, 4 missed out of 101. gdsfactory's savings rest on 65 of its 100 sampled pull requests: the other 35 had no `uv.lock` at M (note 120). The agent checked these figures again on 2026-12-06, reading only (`notes/2026-12-05-bet-after-next-outcome-draft.md`).
- Chosen: on 2026-12-17 the user decided the outcome, passed, since no clause of the Kill signal fires: each pilot's savings are above 25%, the lowest 46.7%; the bound, 13.7%, is below 15%, and there is one; and 6.0% of the pull requests could not be replayed, below 20%. The Outcome line is the draft of `notes/2026-12-05-bet-after-next-outcome-draft.md`, with the choices that the user made on 2026-12-06, written word for word (D-038).
- Rejected: moving the figures at the outcome, which Slice 4's non-goals rule out once a record exists (D-007). A floor pattern for `maigret/resources/data.json`, which would have selected every test of maigret's 6 missed pull requests, is the floor chosen per pilot that D-037 rejected before the first record (decision 6); and gdsfactory's 35 sampled pull requests with no `uv.lock` at M stay in its sample, not drawn again. None of the 10 misses is called a file dependency, since Slice 4's failed tests left out are not classified (D-040).
- Consequences: on the four pilots, the all-affected selector with the default floor alone saves, by each sample's point figure, at least 46.7% of each one's full suite time, an upper bound, the first savings that a bet measured beyond Slice 1's pilot; and on their CSVs its miss rate has a one-sided 95% upper bound below 15%, by 1.3 percentage points, pooled: maigret's 6 misses out of 19 alone give a bound of 53%. Nothing is built because of the outcome: the bet after it is fixed by §13.2's share (D-041).
```

On 2026-12-08 D-039 went into `docs/DECISIONS.md` as
`2026-12-08-bet-after-next-outcome-check.md` gives it, which the user
approved word for word that day. It differs from the draft above in its
title, the first sentence of its Context, its sentence on the checks and a
new last one, its Chosen and a new first sentence of its Rejected, for the
earlier day, and in the last sentence of its Consequences, which names what
D-042 picked.
