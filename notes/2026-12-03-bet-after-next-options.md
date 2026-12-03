# Options for the bet after the Next bet, 2026-12-03

As the user asked on 2026-12-03: what the bet that follows the Next bet could
measure, written before both outcomes, the Bet's on 2026-12-09 and the Next
bet's on 2026-12-10, and before Slice 3's 70 failed tests left out are
classified (note 111 of `TASKS.md`). It says where C6 puts the next step, what
Slices 2 and 3 leave for it, and the options, each with what it shows, needs,
costs and risks, then the agent's view, as `2026-11-20-next-bet-options.md` did
for the Next bet. Nothing is decided here: the bet is the user's to write.

Read for this note: C6 in full (`docs/C6-destilador-revisada.md`, which git
ignores); D-005, D-007, D-010, D-015 to D-017 and D-021 to D-036; the SPEC's
three bets, its non-goals, Slices 2 and 3 and the harness's `ManifestLine`;
`2026-11-20-next-bet-options.md`, `2026-11-24-next-bet-decisions.md`,
`2026-11-27-slice-3-replay.md` and `2026-12-02-share-consequences.md`; and, of
`2026-11-21-new-pilot-search.md`, its sections on shared pull request numbers
and on what it leaves for the bet. Counted on 2026-12-03, with two scripts in
the session's scratchpad that read CI metadata alone: the pull requests in
`pilot-search/<project>-red-runs.csv` and
`pilot-search/<project>-pull-request-runs.json` of the 14 finalists whose
suites run, and the numbers that the five of them left out of Slice 3 share;
with `git for-each-ref`, the `refs/window/` refs of those five clones; and
whether any of the 11 configurations in `pilots/` names a floor
configuration.
Nothing ran on any pilot, no record or work directory was read, and no figure
of the Distiller exists for those five.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## 1. Where C6 puts the next step

C6's deployment phases, §13 (FACT, translated):

1. Shadow, with no authority: the miss rate and the estimated savings, and the
   misses classified by cause.
2. Scope decision: if the share of misses from a file dependency is marginal,
   or the share of pull requests that trigger the floor today is low, file
   tracing (§6) is not built and the product stays pure coverage.
3. Regime: the model selects, shards and orders.
4. Night: the whole suite, instrumented, every night.

Where each stands on 2026-12-03 (FACT):

- The miss rate: a bound of 14.2% over 52 pull requests with a red run,
  urllib3's and poetry's (the Bet), and of 5.5% over 306, the nine pilots'
  (the Next bet). Both drafts of the outcomes say passed; the outcomes are the
  user's, on 2026-12-09 and 2026-12-10.
- The savings: measured only on Slice 1's pilot, 16.8% over 97 runs of 53 pull
  requests, below the first bet's 25%, which killed it (D-007); there the
  floor, `results*/**`, cost 44 of the 53 pull requests their savings. Slices 2
  and 3 give none (Non-goals): their reports' savings lines, 39.2% over the
  window and 46.9% over the nine, are over red pull requests alone.
- The misses by cause: the window's 14 failed tests left out are classified,
  none F (D-017, D-023); Slice 3's 70 wait for the Next bet's outcome (D-031,
  note 111).
- The scope decision: the no-column rate is not low (D-032), so the share over
  84 decides: 0 to 3 F leave tracing unbuilt, and 4 or more keep it in C6's
  design (D-036).

So, of phase 1, the savings are the one figure not yet measured beyond Slice
1's pilot, and phase 2 waits for note 111 (INFERENCE). C6 gives the savings no
threshold; the first bet's 25% was the user's (FACT).

## 2. What Slices 2 and 3 leave for it

- Unmeasured tests (note 109). The report treats 52.7% of Slice 3's tests as
  unmeasured, and the selector picks every unmeasured test, as C6 §9.2 asks:
  81.0% of zha-device-handlers', 50.4% of pydantic's, and from 1.2% to 14.2%
  of each of the other seven's (FACT). The time of such tests is never saved,
  so where they are many they hold the savings down whatever else the selector
  does (INFERENCE).
- The figures already seen. For urllib3, poetry and the nine, the miss rate,
  the savings over red pull requests, the no-column rate and the unmeasured
  share are in their reports and notes (FACT). D-007 has a pilot chosen before
  any figure of it is seen: a savings threshold set now for any of those
  eleven would be set knowing figures that bear on it, as the note of
  2026-11-20 said of urllib3 and poetry (INFERENCE).
- Pilots with no figure. Five of D-024's finalists whose suites run were left
  out of Slice 3, and none has been replayed (FACT):

  | Finalist | Pull requests | Red, expected | Not built at step 3 | Replay hours, red alone |
  |---|---|---|---|---|
  | EvoScientist | 547 | 37 | 0 of 15 | 13.3 |
  | python-sdk | 1,369 | 30 | 0 of 15 | 0.6 |
  | maigret | 393 | 18 | 1 of 15 | 1.5 |
  | gdsfactory | 502 | 12 | 1 of 15 | 0.6 |
  | wemake-python-styleguide | 272 | 4 | 0 of 15 | 0.2 |

  Pull requests: the numbers in each one's CSV and file of other pull request
  runs, which D-024 kept in case the savings rode along, from its oldest run
  that GitHub listed on 2026-11-21, of December 2025 to February 2026, to that
  day (FACT, counted on 2026-12-03). The other columns are those of
  `2026-11-24-next-bet-decisions.md`: the expected red pull requests and the
  hours are rough (INFERENCE).
- Shared numbers. Over all their pull requests, python-sdk shares 253 numbers
  with maigret and 145 with wemake-python-styleguide, and no other pair of the
  five shares any (FACT, counted on 2026-12-03). The harness does not start
  when two pilots' manifests hold one number, and Slice 1's report counts pull
  requests by number alone (D-011, Slice 2's Manifest). So one report holds
  python-sdk with neither of those two, or takes a change that keys a pull
  request on its project and its number.
- The heads. Each of the five clones keeps a ref only for its CSV's rows,
  `refs/window/<run id>`: all of EvoScientist's 53, maigret's 25,
  gdsfactory's 25 and wemake-python-styleguide's 36, and 293 of python-sdk's
  295 (FACT, 2026-12-03). The files of other runs hold each run's id, start,
  head and conclusion (FACT), so each green pull request's head is known, to
  be fetched as the window's heads were, by `pull/<n>/head` or by its id
  (INFERENCE, that GitHub still gives them); GitHub drops the oldest runs
  about a day a day (D-024). Later that day, as the user asked, every run's
  head in those files was fetched into its clone and kept by a ref
  `refs/runs/<run id>`, but for 59 of python-sdk's, which GitHub would not
  give (§6).
- The harness. Its Terms choose for a pull request its latest run whose job
  failed, and its manifests hold red pull requests (FACT, Slice 2). A green
  pull request needs a rule for which of its runs is replayed; whether the
  harness replays a row whose job passed as it is was not checked [VERIFY]. A
  green run has no rerun, so it costs about two of its suite's runs, the
  coverage at M and the full run, where a red one costs some two and a half
  (INFERENCE).
- The floor. Slices 2 and 3 have the default patterns alone, since there a
  floor only lowers the miss rate (D-015): none of the 11 configurations in
  `pilots/` names a floor configuration (FACT, 2026-12-03). In Slice 1 the
  floor decided the savings (D-005, D-007).
- Silent rejections (notes 107, 108 and 112). Slice 3 rejected 22 runs for
  their coverage at M, 15 of them pydantic-settings', of its 19 replayed, and
  64 for collection errors, 5 of which hold 167 failed tests that count in no
  figure; and at #3758, an interpreter that the sandbox hides had the run
  rejected, with `red 0` in the summary and no word of why (FACT). The savings
  are summed over evaluated runs and never over rejected ones (SPEC, Report),
  so a pilot whose coverage at M fails as pydantic-settings' did would drop
  out of the figure with nothing in the summary to say why (INFERENCE).
- Time. Slice 3 took 15 h 17 min of steps for its 506 pull requests, against
  the 7 h that it estimated (FACT).
- Note 102 was checked on 2026-12-02 and holds for a bet written by
  2026-12-09; a bet written later takes it again (FACT).
- The agent's `GH_TOKEN` expires on 2026-12-29 (D-026): fetching heads or
  reading runs after that day waits for a new one (FACT).

## 3. Options

### A. The savings, on pilots whose figures nobody has seen

- Shows: phase 1's other figure, the savings that C6 §10 asks for, over all of
  a pilot's pull requests, green ones too, on projects other than Slice 1's
  pilot; and, over the red ones among them, a miss rate beside it, so that
  savings bought with misses would show.
- Needs:
  - pilots chosen before any figure of them (D-007): a set of the five that
    shares no number, or a new search by D-024's scripts;
  - which pull requests: every one of a window, or a fixed random sample drawn
    before any replay; D-010 rejected replaying all of a window's, some 830,
    as days of compute for a figure that its bet did not ask for;
  - for each green pull request, the run it is replayed at, its head fetched,
    and the harness's rule for such rows, with a cycle if it needs one
    [VERIFY];
  - each pilot's floor, written into its configuration before the first
    record: from an audit of the files its tests read, as D-005 did, but
    without the savings that D-005 computed for each candidate floor, which
    would choose the floor knowing the figure (INFERENCE, D-007);
  - the threshold, the user's: C6 gives none.
- Costs: some 16 hours of steps for 100 pull requests of each of python-sdk,
  maigret, gdsfactory and wemake-python-styleguide at step 3's pace, and some
  twice that if they run as Slice 3 did against its estimate; EvoScientist's
  suite, some 8 minutes a run, would add some 29 hours for 100 (INFERENCE,
  from the hours above). Then the floors' audits and the harness's rule.
- Risks:
  - a pilot whose tests run their code at import, as zha-device-handlers' do,
    has most of its suite always selected, and so low savings for that reason
    alone; the five's unmeasured shares are not known, and cannot be before a
    figure exists (INFERENCE, note 109);
  - the floor decided Slice 1's figure (D-007), and a floor chosen without its
    savings is chosen blind to its cost (INFERENCE);
  - the figure is an upper bound: JUnit times leave out start-up and
    collection (SPEC, Report);
  - python-sdk goes in one report with neither maigret nor
    wemake-python-styleguide.

### B. A row for the tests that the coverage at M leaves unmeasured (note 109)

- Shows: whether the tests whose code runs at import or at collection can be
  measured, so that the selector picks them for what changed rather than
  always, and what that does to the miss rate and the savings.
- Needs: a rule in the SPEC for such a test's row, such as the lines that its
  module's import runs, which no test context holds; cycles that change
  `distiller`, which Slices 2 and 3 left as it was, and the harness's run that
  records M; and a replay of
  pilots whose figures nobody has seen, since a rule checked on the replays
  that suggested it is checked on the cases that suggested it (D-007,
  `2026-12-01-external-review.md`).
- Costs: a slice of its own, then a replay as in A (OPINION).
- Risks: C6 §9.2 runs every unmeasured test so that the system fails loudly;
  a row that misses part of what its test depends on is the incomplete column
  that C6 §6 and §12 call the dominant risk (INFERENCE). What it would win
  depends on each pilot's unmeasured share, which A measures first, on pilots
  that nobody chose for it.

### C. File tracing (§6), if the share is not marginal

- Shows: whether tests get columns for the repository's files that they read,
  so that a change with no column today selects them, and the floor's matches
  cost fewer tests, with no more misses.
- Needs: note 111's share with 4 F or more (D-036); note 115, decided with its
  slice; a hook on file opens with a window per test, in the run that records
  M (C6 §6).
- Costs: the largest here: C6 §6 says that it moves integration from low to
  medium; several cycles (OPINION).
- Risks: the incomplete column, C6's dominant risk (§6, §12); and with 3 F or
  fewer it is not built at all (D-036).

### D. A column for test code (option D of 2026-11-20)

- Shows: whether test code that another test module imports, as at #5097
  (D-023), lets failures through.
- Needs: the 70's classification first, which says how many are C; then a
  change to what the pilots' coverage measures or to Slice 1's rules.
- Costs: a cycle or two (OPINION).
- Risks: the window's 3 C were in a caught run (D-023); the 70 say whether it
  matters.

### E. The harness's silent rejections, with whichever bet replays

- Not a bet of its own: changes to the harness, a cycle each, so that a run
  rejected for a cause of the replay's is counted as not replayed, with its
  reason, or evaluated: note 108's coverage at M, note 107's interpreter and
  note 112's collection errors, set apart.
- Each changes which pull requests count, so it is fixed before the first
  record (D-007) (INFERENCE).

### Not offered

- More red pull requests for a tighter bound: the Next bet's 5.5% is already
  below its 10%, and D-036 answers an undecided share without more failed
  tests left out (OPINION).
- Phase 3, regime: it needs phase 2 decided, and a project that gives the
  selector authority (OPINION).

## 4. What depends on what

- A, B and E can be chosen before the share is known; C and D wait for note
  111 (INFERENCE, from D-036).
- A and B rest on pilots that nobody has measured, the five or a new search:
  the five's oldest runs go day by day, and no ref in their clones keeps their
  green pull requests' heads (FACT); since later that day, `refs/runs/` keeps
  every run's head but 59 of python-sdk's (§6).
- Note 102 holds for a bet written by 2026-12-09.

## 5. The agent's view (OPINION)

A first. It measures the one figure of phase 1 still missing beyond Slice 1's
pilot, the one that killed the first bet; it does not wait for the share; and
its pilots have no figure seen. On a set of the five that shares no number:
EvoScientist, gdsfactory and python-sdk, or EvoScientist, gdsfactory, maigret
and wemake-python-styleguide, with EvoScientist only if its 29 hours or so for
100 pull requests are worth it; a sample of pull requests drawn before any
replay; and each pilot's floor fixed before its first record. The miss rate
over its red pull requests rides along, as a check that the savings are not
bought with misses.

B comes after A if A's savings are held down by unmeasured tests, which A
shows on pilots that nobody chose for that. C and D wait for note 111. E goes
with A wherever it changes which pull requests count, decided before the first
record.

## 6. The heads kept, 2026-12-03

Later on 2026-12-03, as the user asked: the heads that the five files of
other pull request runs name are now in their clones, each run's under a ref
of its own, `refs/runs/<run id>`, but for 59 of python-sdk's, which GitHub
would not give (FACT). So A or B can replay any other of those runs, whatever
GitHub drops later (INFERENCE).

A script in the session's scratchpad read each
`pilot-search/<project>-pull-request-runs.json` and asked its clone, with
`git cat-file --batch-check`, which heads it lacked, then fetched them from
`origin` by commit id, in one call of `git fetch --stdin`. GitHub refused that
call for python-sdk alone: there the script fetched `refs/pull/<n>/head` of
the 1,146 pull requests whose heads were missing, and then the 1,000 heads
still missing by commit id, splitting each refused call in halves down to one
commit. It then created a ref for each run whose head the clone had, with
`git update-ref --stdin`, and checked that each points at its run's head.
`git fsck --connectivity-only` passed in all five clones. No tag or branch was
fetched, no `refs/window/` ref changed, and nothing ran on any pilot (FACT).

| Finalist | Runs | Heads | Missing before | Not given | Refs | `.git` before, after |
|---|---|---|---|---|---|---|
| EvoScientist | 2,525 | 2,354 | 2,097 | 0 | 2,525 | 57M, 101M |
| python-sdk | 4,138 | 4,107 | 3,180 | 59 | 4,079 | 53M, 159M |
| maigret | 535 | 534 | 505 | 0 | 535 | 36M, 59M |
| gdsfactory | 1,159 | 1,149 | 559 | 0 | 1,159 | 60M, 75M |
| wemake-python-styleguide | 488 | 485 | 417 | 0 | 488 | 19M, 24M |

Heads: the distinct heads of the file's runs; missing before: those that the
clone lacked; refs: those created under `refs/runs/`, one for each run whose
head the clone has; sizes as `du -sh` gave them. Of the 6,758 heads missing,
6,699 were fetched, and the 8,786 refs keep the heads of the 8,845 runs but
59 (FACT).

The 59 that GitHub would not give, each refused alone with `fatal: remote
error: upload-pack: not our ref <id>`, are the heads of 59 of python-sdk's
runs, started from 2026-01-16 to 2026-01-29: 44 successful, 14 failed and 1
cancelled, in 14 pull requests (FACT). None is the head of its pull request's
latest run, and each of the 14 keeps the heads of its other runs (FACT). Two
are those of the CSV's rows that have no `refs/window/` ref, #1870's run
21068951903 and #1892's run 21069462837 (FACT). That no ref of the repository
reaches them any more, as after a force push, is likely (INFERENCE).

On 2026-12-03 GitHub answered HTTP 404 for the oldest run in the files of
gdsfactory, wemake-python-styleguide and maigret, 20167634561 of 2025-12-12,
20289076543 of 2025-12-17 and 20539563912 of 2025-12-27, while its REST API
still gave each one's head commit, now in its clone (FACT). maigret's run was
gone 341 days after it started, fewer than the 345 to 350 days that
`2026-11-21-new-pilot-search.md` inferred from urllib3's and poetry's runs
(FACT).

For the bet: a rule that replays each pull request at its latest run finds
every head in the clones; one that draws among runs could draw one of
python-sdk's 59, which it would count as not replayed, or leave out, by a rule
fixed before any replay (INFERENCE).
