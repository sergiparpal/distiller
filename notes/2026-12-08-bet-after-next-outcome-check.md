# The Bet after next's outcome, checked, 2026-12-08

The agent's check of the Bet after next's draft outcome, decided on 2026-12-17,
and of D-039's draft, the decision that it cites, as the user asked on
2026-12-08, once the agent had recommended deciding the outcome that day, nine
days before the end of the appetite, as `2026-12-07-bet-outcome-check.md` and
`2026-12-07-next-bet-outcome-check.md` did for the Bet's and the Next bet's.
The draft outcome is the agent's of 2026-12-05, kept in
`2026-12-05-bet-after-next-outcome-draft.md` with the choices that the user
made on 2026-12-06, and D-039's draft of 2026-12-07 is at that note's end. The
check changes none of their figures, and whether the bet passed or was killed
is the user's to decide. Below are the Outcome line and D-039 reworded for the
earlier day, for the user to approve word for word; once approved, the agent
writes the Outcome line into `docs/SPEC.md` when the user asks (D-038).
Nothing ran but the report's own functions, on the draft's counts, a count
over the eight record files' copies, and `git log` and `git show` in
gdsfactory's clone; the check read the notes and the reports named below.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## What the check found

Every figure and fact of the draft and of D-039's draft matches its source
(FACT). Beside them:

- No figure can change by 2026-12-17. Slice 4's replays ended on 2026-12-05
  (`slice-4/run.out`), and Slice 4's non-goals choose no pull request, sample,
  run, pilot, floor pattern or deselected test once a record exists (D-007),
  change nothing in `distiller`, and change the harness only if the test that
  pins a manifest line whose job passed in the CI fails (FACT).
- gdsfactory's 06ff87ff2, which the draft dates 2026-04-28, has an author
  date of 2026-04-27 23:02 at -0700 and a committer date of 2026-04-28 09:02
  at +0300, the same instant, 2026-04-28 06:02 UTC; `git log --date=short`
  prints the author's 2026-04-27 (FACT). OPINION: keep 2026-04-28, its date
  in UTC.
- Since D-039's draft of 2026-12-07, D-042 recorded the share over the 84,
  marginal, which picked the fifth bet: F, the shadow on a project's own CI,
  if the user finds such a project, otherwise D, a column for test code (note
  125). The draft's last sentence, "the bet after it is fixed by §13.2's share
  (D-041)", still holds; the version below names what the share picked
  (OPINION).

## Where each figure comes from

Each bound was computed again on 2026-12-08 with `clopper_pearson_upper` and
rounded by the report's own `_bound_percent`, and each share by its
`_percent_of`, both in `src/distiller/report.py` (FACT).

- The savings, 59.6%, 56.7%, 49.4% and 46.7%, over 100, 99, 65 and 100
  evaluated pull requests: line 2 of `slice-4/reports/sample-<project>.txt`
  for python-sdk, maigret, gdsfactory and wemake-python-styleguide, and as
  many records in each sample's record file's copy in `slice-4/records/`
  (FACT).
- 13.7%, 10 missed out of 120 with a red run: line 1 of the four
  `slice-4/reports/red-<project>.txt`, 4 of 80, 6 of 19, 0 of 17 and 0 of 4,
  added, and `clopper_pearson_upper(10, 120)`; the copies of the four CSVs'
  record files hold 110 caught and 10 missed, beside 229 green and
  21 rejected (FACT).
- 11 misses give 14.7% and 12 give 15.7%; without maigret's, 4 out of 101,
  8.8%; maigret's alone, 6 out of 19, 53%, as its report gives (FACT).
- 47 of the 781 pull requests not replayed: the last summaries of each
  replay in `slice-4/run.out`, 36 of the samples' 400, 35 of gdsfactory's for
  an environment at M not built and one of maigret's for one at the head, and
  11 of the CSVs' 381, 9 for an environment at the head and 2 heads not in
  python-sdk's clone. `_percent_of(47, 781)` gives "6%", which the draft
  writes "6.0%"; the 45 environments not built alone give 5.8%, and the 47
  over the 734 replayed 6.4% (FACT).
- No run rejected for its coverage at M: the reports' lines on rejected runs
  name `collection-error` and `unusable-input` with `junit` alone (FACT).
- maigret's 6 missed pull requests, #2836, #2894, #2902, #2958, #3033 and
  #3467, each with `maigret/resources/data.json` in its record's
  `no_column`: the copy of `red-maigret.jsonl` (FACT).
- gdsfactory's `uv.lock`, removed in 99694e658 on 2025-03-20 and added back in
  06ff87ff2: `git log --diff-filter=AD -- uv.lock` and `git show` in
  `~/code/distiller-pilots/gdsfactory` (FACT).
- "(Non-goals, D-007)": Slice 4's non-goals, as above (FACT).

## For the earlier day

The Outcome line, the draft with its opening reworded, "passed on 2026-12-08
(D-039), nine days before the end of the appetite, since no record could
change by then (Non-goals, D-007). The replay", where it said "passed on
2026-12-17 (D-039). At the end of the appetite, the replay"; the rest is the
draft's, word for word:

```
- Outcome: passed on 2026-12-08 (D-039), nine days before the end of the appetite, since no record could change by then (Non-goals, D-007). The replay of the four pilots' samples gave each one's savings above 25%: python-sdk 59.6%, maigret 56.7%, gdsfactory 49.4% and wemake-python-styleguide 46.7%, each the point figure of Slice 1's report over its sample, an upper bound, since the JUnit times leave out start-up and collection. The replay of their CSVs gave a one-sided 95% Clopper–Pearson upper bound of 13.7% on the miss rate, 10 missed pull requests out of 120 with a red run, the four projects' counts added together, below 15%; and 47 of the 781 pull requests of the eight manifests could not be replayed, 45 whose environments could not be built and 2 whose heads GitHub would not give, 6.0%, below 20%, with no run rejected for its coverage at M. The figures keep the records as replayed (Non-goals, D-007). The bound is near its limit: 12 misses among the 120 would make it 15.7%. 6 of the 10 misses are maigret's, out of its 19 pull requests with a red run, and each of the 6 changed `maigret/resources/data.json`, which no row holds, since the coverage measures the package's Python alone; without maigret's, the bound would be 8.8%, 4 missed out of 101. gdsfactory's savings rest on 65 of its 100 sampled pull requests: the other 35 had no `uv.lock` at M, which gdsfactory's main lacked from 2025-03-20 to 2026-04-28 (note 120).
```

D-039, for `docs/DECISIONS.md`, between D-038 and D-040. It differs from the
draft in its title; the first sentence of its Context, its sentence on the
checks and a new last one; its Chosen; a new first sentence of its Rejected;
and the last sentence of its Consequences:

```
## D-039 The Bet after next passes before the end of its appetite, 2026-12-08
- Context: The appetite, 2 weeks from 2026-12-03, ends on 2026-12-17, the day on which the Outcome line said that the outcome would be decided. The Kill signal fires when, at the end of the appetite, the savings of any of the four projects are below 25%; or the bound is 15% or more, or there is none; or the harness cannot rebuild the environment of more than 20% of the replayed pull requests of the four together, a pull request whose run the tool rejects for its coverage at M counting as one not rebuilt. Slice 1's report over each pilot's sample gives its savings as the point figure: python-sdk 59.6%, maigret 56.7%, gdsfactory 49.4% and wemake-python-styleguide 46.7%, each an upper bound, since the JUnit times leave out start-up and collection (`notes/2026-12-05-slice-4-replay.md`). Its reports over the four CSVs give 10 missed pull requests out of 120 with a red run, the four projects' counts added together, and a one-sided 95% Clopper–Pearson upper bound of 13.7%. 47 of the 781 pull requests of the eight manifests could not be replayed, 45 whose environments could not be built and 2 whose heads GitHub would not give: 6.0%, over the base that the user chose on 2026-12-06, with no run rejected for its coverage at M. The figures keep the records as replayed (Slice 4's non-goals, D-007): 12 misses among the 120 would make the bound 15.7%. 6 of the 10 misses are maigret's, out of its 19 pull requests with a red run, and each of the 6 changed `maigret/resources/data.json`, which no row holds, since the coverage measures the package's Python alone; without maigret's, the bound would be 8.8%, 4 missed out of 101. gdsfactory's savings rest on 65 of its 100 sampled pull requests: the other 35 had no `uv.lock` at M (note 120). The agent checked these figures again on 2026-12-06 and on 2026-12-08, reading only (`notes/2026-12-05-bet-after-next-outcome-draft.md`, `notes/2026-12-08-bet-after-next-outcome-check.md`). No record could change by then: the sample is drawn by a script committed with its seed before any replay, the red pull requests are those of the four CSVs, and each pilot's deselected tests those of D-024's rule, all fixed before the first record, and nothing is chosen once a record exists (Slice 4's non-goals, D-007).
- Chosen: on 2026-12-08 the user decided the outcome, passed, nine days before the end of the appetite, since no clause of the Kill signal fires as the records stand and none could fire by 2026-12-17: each pilot's savings are above 25%, the lowest 46.7%; the bound, 13.7%, is below 15%, and there is one; and 6.0% of the pull requests could not be replayed, below 20%. The Outcome line is the draft of `notes/2026-12-05-bet-after-next-outcome-draft.md`, with the choices that the user made on 2026-12-06 and its opening reworded on 2026-12-08 for the earlier day, which the user approved word for word and the agent copied in, as the user asked (D-038).
- Rejected: waiting until 2026-12-17, the day that the Outcome line gave: the nine days could change no figure, and deciding now, as the agent recommended, closes the last outcome that waits before the fifth bet is written (note 125). Moving the figures at the outcome, which Slice 4's non-goals rule out once a record exists (D-007). A floor pattern for `maigret/resources/data.json`, which would have selected every test of maigret's 6 missed pull requests, is the floor chosen per pilot that D-037 rejected before the first record (decision 6); and gdsfactory's 35 sampled pull requests with no `uv.lock` at M stay in its sample, not drawn again. None of the 10 misses is called a file dependency, since Slice 4's failed tests left out are not classified (D-040).
- Consequences: on the four pilots, the all-affected selector with the default floor alone saves, by each sample's point figure, at least 46.7% of each one's full suite time, an upper bound, the first savings that a bet measured beyond Slice 1's pilot; and on their CSVs its miss rate has a one-sided 95% upper bound below 15%, by 1.3 percentage points, pooled: maigret's 6 misses out of 19 alone give a bound of 53%. Nothing is built because of the outcome, and no bet waits for one now: the bet after it is fixed by §13.2's share (D-041), F, the shadow on a project's own CI, if the user finds such a project, otherwise D, a column for test code (D-042, note 125).
```

## On the day of the outcome

What the outcome's pull request changes, once the user has decided (OPINION):

- the Bet after next's Outcome line in `docs/SPEC.md`, the text above word
  for word, written by the agent when the user asks; `make protected` then
  fails, and its diff shows that line alone (D-038);
- D-039 in `docs/DECISIONS.md`, between D-038 and D-040;
- note 119 of `TASKS.md`, whose last item is this outcome, to Resolved,
  between notes 118 and 123, and `HANDOFF.md`;
- `README.md`'s Status line on the bets that wait and the item of "What is
  left" that names the outcome, as the user chose on 2026-12-07 for each
  outcome's pull request, and nothing else of the README:

```
The Bet behind Slice 2 passed on 2026-12-07 (D-020), and the one behind Slice 3 on 2026-12-08 (D-033), each two days before the end of its appetite. The one behind Slice 4 passed on 2026-12-08 too (D-039), nine days before the end of its appetite. `docs/SPEC.md` holds them.
```

```
- The inputs that `TASKS.md` lists under `## Open`: five of them are handling that the SPEC does not settle, found by the replays and left for whoever decides them.
```

On 2026-12-08 the user chose to decide the outcome that day, nine days before
the end of the appetite, as the agent recommended, since no figure could
change by 2026-12-17, and approved word for word the texts above, which the
agent then wrote: the Outcome line into `docs/SPEC.md`, generated from the
draft and checked against the text above; D-039 into `docs/DECISIONS.md`,
between D-038 and D-040; and the two lines of `README.md`.
