# Options for the fifth bet, after the Bet after next, 2026-12-06

As the user asked on 2026-12-06: what the bet that follows the Bet after next
could measure, with what each option shows, needs, costs and risks, which
options each result of §13.2's share leaves, and the agent's view. It is
written before the three outcomes, the Bet's on 2026-12-09, the Next bet's on
2026-12-10 and the Bet after next's on 2026-12-17, and before Slice 3's 70
failed tests left out are classified (note 111 of `TASKS.md`), so that the
user can fix which bet follows each result before the result is known, as
D-032 fixed the count and D-036 what each result leads to. It goes on from
`2026-12-03-bet-after-next-options.md`, whose option A became the Bet after
next (D-037), and does not repeat what that note says. The fifth bet counts
the Previous bet (Slice 1, killed on 2026-11-14, D-007), the Bet (Slice 2),
the Next bet (Slice 3) and the Bet after next (Slice 4); its slice would be
Slice 5. Nothing is decided here: the bet is the user's to write.

Read for this note: C6 in full (`docs/C6-destilador-revisada.md`, which git
ignores); D-005, D-007, D-015, D-021 to D-024, D-031, D-032 and D-034 to
D-037; the SPEC's non-goals and its bets' outcome lines; `## Open` and Slice
1's task 19 in `TASKS.md`; `HANDOFF.md`; the funnel's section of
`2026-11-21-new-pilot-search.md`; `2026-12-02-share-consequences.md`,
`2026-12-03-bet-after-next-options.md`, the floor's section of
`2026-12-03-bet-after-next-decisions.md` and `2026-12-05-slice-4-replay.md`;
and the run starts in `pilot-search/python-sdk-red-runs.csv`. Nothing of the
Distiller or of a pilot ran, and no record, work directory or clone was read.
Each figure here is one that those documents give, but for the paces in §3F,
worked out from that CSV.

On 2026-12-07, as the user asked, the agent corrected the reason that §3F
gives for F's first need, a project other than the user's own: it read as if
D-024 had left the user's repositories out of the search for being the
user's, while D-024 leaves them out since their figures have been seen. For
that correction the agent also read note 80 of `TASKS.md` and
`2026-11-16-pilot-candidates.md`.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## 1. Where C6's phases stand

C6 §13's four phases are in §1 of `2026-12-03-bet-after-next-options.md`.
Where each stands on 2026-12-06 (FACT):

- Phase 1, shadow, for which the replays stand in. The miss rate's bound:
  14.2% over 52 pull requests with a red run (the Bet), 5.5% over 306 (the
  Next bet) and 13.7% over 120 (the Bet after next). The savings: 16.8% on
  Slice 1's pilot, which killed the first bet (D-007), and, over Slice 4's
  samples, 59.6% for python-sdk, 56.7% for maigret, 49.4% for gdsfactory over
  65 pull requests and 46.7% for wemake-python-styleguide. The three drafts
  of the outcomes say passed; the outcomes are the user's.
- Phase 1's misses by cause: the window's 14 failed tests left out are
  classified, none F (D-017, D-023); Slice 3's 70 wait for the Next bet's
  outcome (D-031, note 111); Slice 4's 127 are classified by nobody, and no
  rule says whether they will be (§2, note 123).
- Phase 2, the scope decision: the share over the 84 decides (D-032): 0 to
  3 F leave file tracing unbuilt and the product pure coverage, and 4 or more
  keep tracing in C6's design, where which bet builds it, when and on which
  pilots is the user's (D-036).
- Phase 3, regime: "the model selects, shards and orders", with the floor on,
  the unmeasured tests in and the tests that depend on order dragging their
  prefix (C6 §13, translated). §5's model picks the tests, puts them in
  shards and orders them, to bring the first red result as early as
  possible, by MaxSAT and CP-SAT. The SPEC leaves the solver, shards and
  order out of Slice 1, though it does not rule them out (Non-goals): its
  selector picks every test that one of its rules picks, and orders none.
- Phase 4, night: the whole suite every night, instrumented, its order
  shuffled now and then (C6 §8, §13). On Slice 1's pilot the coverage at M
  was recorded on every push to its `main` and daily (Slice 1's task 19), the
  nearest thing built; nothing shuffles the order.

So phase 1 is measured on replays and phase 2 waits for note 111; phase 3
needs a project that gives the selector authority, as the note of 2026-12-03
said under "Not offered" (INFERENCE).

## 2. What Slice 4 leaves for the options

- Pilots with no figure. Of D-024's 14 finalists whose suites run, Slice 3
  replayed nine and Slice 4 four, so EvoScientist alone has no figure
  (FACT): 547 pull requests (FACT), and some 37 red ones expected, some 8
  minutes a suite run and some 29 hours of steps for 100 of its pull
  requests (INFERENCE, §2 and §3A of the note of 2026-12-03). pr-agent was
  built nowhere and manim's suite needs a display (note 103). Beyond
  EvoScientist, a bet that measures on pilots nobody has seen takes a new
  search (INFERENCE). Run again with its rules as they are, D-024's search
  gives the same candidates but for what GitHub has dropped since (D-024):
  its funnel ran from 2026-11-21 at 16:38 UTC to 2026-11-22 at 20:14 UTC, in
  at least 78,000 calls, read the 962 candidates that passed the files and
  passed 18 (FACT, `2026-11-21-new-pilot-search.md`). So a search that finds
  more than a few new finalists takes new candidates or new criteria, fixed
  before any candidate's CI is read, as D-024 fixed its own (INFERENCE).
  D-037 rejected a new search for the Bet after next, when five finalists
  still had no figure (FACT).
- Unmeasured tests. Slice 4's reports treat as unmeasured 23.2% of
  python-sdk's tests, 9.9% of maigret's, 3.2% of gdsfactory's and 0.2% of
  wemake-python-styleguide's, and python-sdk, with the most, saves the most,
  59.6% (FACT). The note of 2026-12-03 put option B after A "if A's savings
  are held down by unmeasured tests"; on these four they are not
  (INFERENCE, from four pilots). Slice 3's 52.7%, 81.0% of
  zha-device-handlers' tests and 50.4% of pydantic's, stands on pilots whose
  savings no bet measured (FACT, note 109).
- Slice 4's failed tests left out: 107 in 18 runs of the four CSVs' record
  files and 20 in 6 runs of the samples', none classified (FACT). D-032
  fixed the share at the 84 and says that failed tests left out of later
  replays are not part of that choice, and D-036 rejected more classified
  failed tests from the five finalists that Slice 3 left out, four of which
  are Slice 4's pilots, for a second look at the same bound (FACT). So, as
  the rules stand, they decide nothing about tracing; whether they are
  classified, and what for, is the user's (note 123). Their records show,
  with no cause (FACT, `2026-12-05-slice-4-replay.md`):
  - maigret's 6 missed red pull requests all changed
    `maigret/resources/data.json`, which no row holds, since the coverage
    measures the package's Python alone, and one of them, #2894, was missed
    in its sample too, at the same head (corrected on 2026-12-06);
  - three of python-sdk's 4 missed list paths with no column, all under
    `tests/`, as `tests/shared/test_auth.py` at #2019 and #3259;
  - the 3 missed of gdsfactory's sample list failed tests of `test_gds[...]`
    left out, the family whose 6 cases D-024's rule deselected.
- The floor. Slice 4 had the default patterns alone (D-037, decision 6), so
  that a test left out that reads a changed file shows only when it fails
  (INFERENCE, §6 of `2026-12-03-bet-after-next-decisions.md`). A floor chosen
  for each pilot was rejected for Slices 2 and 4 (FACT: D-015; D-037,
  decision 6).
- Silent rejections. In Slice 4 no run was rejected with the input
  `coverage`, and the tool rejected 21 with the input `junit`: of
  python-sdk's CSV, 14 for `collection-error` and 2 for `unusable-input`, and
  of wemake-python-styleguide's, 4 and 1 (FACT). Whether any of those 18
  rejected for `collection-error` ran tests beside their errors, as note 112
  found under pytest-xdist, was not checked. D-037 rejected changing the
  harness for notes 107, 108 and 112 in Slice 4 (decision 7), and they stay
  open (FACT).
- The lock file at M. 35 of gdsfactory's 100 sampled pull requests had no
  `uv.lock` at M, since D-024's checks looked at the lock file on the CSV's
  rows alone (FACT, note 120).
- Time. Slice 4 took some 20 h 22 min of steps against the some 27 hours
  estimated, and Slice 3 15 h 17 min against 7 h (FACT).
- Dates. Note 102's check of 2026-12-05 holds for a bet written by
  2026-12-09, and a bet written later takes it again; the agent's `GH_TOKEN`
  expires on 2026-12-29 (D-026), so a search, or a fetch of heads, after that
  day waits for a new one (FACT).

## 3. Options

B, C, D and E are those of the note of 2026-12-03, with what Slice 4 changes
in each; F is new. A, the savings, is done (D-037, §1).

### B. A row for the tests that the coverage at M leaves unmeasured (note 109)

- Shows, needs, costs and risks: as on 2026-12-03: a rule for such a test's
  row, cycles in `distiller` and in the harness's run at M, and a replay of
  pilots nobody has seen.
- What Slice 4 changes: B's case rested on unmeasured tests holding the
  savings down, and on Slice 4's four they do not (§2, INFERENCE). It would
  still matter for a pilot shaped like zha-device-handlers, 81.0% unmeasured,
  whose savings nobody measured (FACT, note 109).
- The share: B does not depend on it (`2026-12-02-share-consequences.md`,
  §6).

### C. File tracing (§6), if the share is not marginal

- Shows: whether tests get columns for the repository's files that they read
  while they run, so that a change to such a file, which has no column today,
  selects them, and what that does to the misses and the savings beside the
  floor, which stays (C6 §9.3).
- Needs:
  - 4 F or more among the 84 (D-036);
  - a hook on file opens with a window per test, in the run that records M
    (C6 §6), which changes the harness and the tool's matrix (INFERENCE);
  - note 115, decided with its slice;
  - a measurement in shadow before tracing decides anything (D-036, C6 §10);
  - pilots nobody has seen, since a rule checked on the replays that
    suggested it is checked on the cases that suggested it (D-007):
    EvoScientist, or a new search (§2).
- Costs: the largest here: several cycles in the tool and the harness
  (OPINION), a new search (§2) and the replay; C6 §6 says that tracing moves
  integration from low to medium.
- Risks: the incomplete column, C6's dominant risk (§6, §12); a file that a
  test reads at import or at collection, before its window opens, gets no
  column (note 115); and with 3 F or fewer it is not built at all (D-036).
- What Slice 4 changes: maigret's misses came with a changed data file that
  no row holds (§2). Whether they are F, and so what a hook on opens would
  have caught, takes a person and D-021's rules (note 123); D-036 does not
  count them.

### D. A column for test code

- Shows: whether test code that another test module imports, which the
  pilots' coverage does not measure, lets failures through, as at #5097,
  whose 3 failed tests left out are C (D-023).
- Needs: the count of C among the 84, which note 111 gives; a change to what
  the pilots' coverage measures, or to Slice 1's rules; and pilots nobody has
  seen.
- Costs: a cycle or two (OPINION, as on 2026-12-03).
- What Slice 4 changes: three of python-sdk's 4 misses list paths with no
  column under `tests/` (§2), with no cause given.
- The share: D does not depend on whether it is marginal, only on how many C
  the classification gives (INFERENCE).

### E. The harness's silent rejections, with whichever bet replays

- Not a bet of its own: notes 107, 108 and 112, a cycle each, so that a run
  rejected for a cause of the replay's is counted as not replayed, with its
  reason, or evaluated; and note 120, which pull requests a sample keeps out
  before it is drawn. Each changes which pull requests count, so it is fixed
  before the first record (D-007) (INFERENCE).
- What Slice 4 changes: no run rejected for its coverage at M, 18 rejected
  for collection errors and not checked as note 112 checked Slice 3's, and
  35 of gdsfactory's sample with no lock file at M (§2).

### F. The shadow on a project's own CI

- Shows: C6 §10 as C6 means it, the selector beside a project's own CI, on
  its pull requests as they come and with no authority: the savings and, in
  time, the miss rate, on the project's own data, which C6 puts before any
  authority ("the client has its own figures before granting authority",
  §10, translated); the first step toward regime (§1).
- Needs:
  - a project other than the user's own that runs the step in its CI, which
    only the user can ask for: the user's own repositories give almost no red
    pull requests (note 80, `2026-11-16-pilot-candidates.md`), and when the
    first bet ran this shadow on one of them, Slice 1's pilot, no run was
    red, so its miss rate was 0 out of 0, with no bound (D-007); and D-024
    left them out of the search since their figures have been seen;
  - the tool packaged for such a project: Slice 1 runs from a checkout of
    this repository at a fixed commit, with `PYTHONPATH` set to its `src`
    (SPEC, Deployment);
  - the coverage at M recorded on the project's base branch by its own CI,
    as Slice 1's task 19 set up on the pilot;
  - a project whose figures nobody has seen, or a threshold set without
    them (D-007).
- Costs: a slice for the packaging and the deployment, as task 19 was for
  Slice 1, and the user's time to find the project (OPINION).
- Risks:
  - a bound takes time: python-sdk's CSV, the largest of Slice 4's, holds 295
    pull requests whose job failed in the CI, in runs from 2026-01-16 to
    2026-11-21, and its replay kept 80 of them red (FACT); at those paces 2
    weeks give some 4 to 13 (INFERENCE), fewer than the 19 with no miss that
    a bound below 15% takes (D-037). So in one appetite F gives the savings
    and whether the step runs end to end, as the first bet did (D-007), and
    the miss rate takes months (INFERENCE); C6 §10 warns of the same;
  - the project's maintainers can stop it at any time (INFERENCE).
- The share: either result leaves F open; with 4 F or more, tracing would
  join it later (INFERENCE).

### Not offered

- A floor chosen for each pilot: rejected for Slices 2 and 4 (D-015; D-037,
  decision 6), although maigret's records show what the default floor leaves
  (§2). It is the user's to reopen.
- More classified failed tests for the share: D-036 rejected them; Slice 4's
  are note 123's.
- §5's model, its order and its shards, measured on replays as the time to
  the first red: nothing of it exists (Non-goals); C6 §11 says that the
  solver gives optimality over an approximate model, and no safety; and the
  time to the first red depends on the CI's parallelism, which a replay on
  one machine does not reproduce (INFERENCE). It belongs to regime.
- Regime itself: it needs phase 2 decided and a project that gives the
  selector authority, which F would start toward.

## 4. What depends on what

- On the share (note 111): C needs 4 F or more (D-036), and D the count of
  C; B, E and F depend on neither (INFERENCE).
- On pilots: B, C and D replay pilots nobody has seen, so each starts with
  EvoScientist or a new search (§2); F needs a project instead.
- E goes with whichever bet replays and note 120 with whichever bet samples,
  each fixed before its first record; note 115 goes with C.
- Note 123 is best decided before any of Slice 3's 70 is classified, so that
  it is not decided knowing the share, as D-032 fixed the count (OPINION).
- A bet written after 2026-12-09 takes note 102's check again, and work that
  reads GitHub after 2026-12-29 waits for a new token (FACT).

## 5. The agent's view (OPINION)

Fix now, before any of the 70 is classified, which bet follows each result,
as D-036 fixed what each result leads to: the classification then picks the
bet, and nothing is chosen knowing it.

- 4 F or more: C. D-036 keeps tracing in C6's design, and of the options here
  C alone builds it, measured in shadow before it decides anything. Its first
  step is its pilots: EvoScientist, and a new search whose candidates and
  criteria come before any candidate's CI is read. E rides along, fixed
  before its first record, and note 115 is decided with its slice.
- 3 F or fewer: F. Phase 2 is then decided and the product is pure coverage
  with its floor; C6's next phase, regime, needs a project of its own, whose
  figures C6 wants seen in shadow before any authority, and no replay gives
  that. If the user does not want to look for a project: D, if the 70 add C
  to #5097's 3, since python-sdk's misses point at test code too; otherwise
  the replays have little left to ask of the selector before regime, B's
  case being weaker after Slice 4 (§2), and waiting for a project is better
  than a fifth bet on replays.
- Either way, note 123 first: if Slice 4's 127 are to tell the next bet
  anything, such as whether maigret's misses were F, that is decided before
  the share is known.

## 6. What the user decides

- Note 123: whether Slice 4's failed tests left out are classified, and what
  for.
- Which bet follows each result of the share, now or after the
  classification.
- For F, whether to look for a project, which only the user can do.
- Then the chosen bet's decisions, one by one, as D-031 and D-037 took them.
