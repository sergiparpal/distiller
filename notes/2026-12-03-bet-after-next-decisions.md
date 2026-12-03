# Decisions for the bet after the Next bet, option A, 2026-12-03

As the user asked on 2026-12-03, once the agent's view in
`2026-12-03-bet-after-next-options.md` was option A, the savings on pilots
whose figures nobody has seen: what such a bet has to settle in its lines, the
Hypothesis, the Appetite and the Kill signal, and in its slice's non-goals,
each with the facts that bear on it and the agent's view, as
`2026-11-24-next-bet-decisions.md` did for the Next bet. Nothing is decided
here: the user takes the decisions and writes the bet. The user made the
eleven decisions on 2026-12-03, one by one, each as the agent's view: D-037
records them.

Read for this note: the SPEC's three bets, Slice 1's Inputs, Terms and Report,
Slices 2 and 3, and the harness's manifest, data model and steps; D-005, D-007,
D-010, D-015, D-024 and D-031; C6 §9, §10 and §13 (`docs/C6-destilador-revisada.md`,
which git ignores); the options note, `2026-11-24-next-bet-decisions.md` and
the finalists' tables of `2026-11-21-new-pilot-search.md`. Counted on
2026-12-03, with two scripts in the session's scratchpad that read CI metadata
alone: each of the five finalists' `pilot-search/<project>-red-runs.csv` and
`pilot-search/<project>-pull-request-runs.json`, and, with
`git for-each-ref`, the refs of their clones; and, in the copies of Slice 3's
record files in `notes/`, how many green records have no rerun. The bounds are
`clopper_pearson_upper`'s. Nothing ran on any pilot, no record of the five or
work directory was read, and no figure of the Distiller exists for the five.

Not counted, on purpose: anything that bears on the five's savings, such as
how many of their pull requests change a path of the default floor, which of
them bots opened, or how many of their tests have no row. A threshold chosen
after such a count would be chosen knowing it (D-007).

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## 1. What the bet measures

- FACT: C6 §10 gives shadow mode two figures: the miss rate, over the pull
  requests in which something failed, and the savings, the duration of the
  selected subset against the full pass, on the client's repository
  (translated). §13's phase 1 asks for both. The miss rate has a bound over
  306 red pull requests of nine pilots, 5.5% (the Next bet); the savings were
  measured only on Slice 1's pilot, 16.8% over 97 runs of 53 pull requests
  (D-007).
- FACT: Slice 1's report gives the savings as 1 minus the selected time over
  the full time, both summed over every evaluated run, green and red, with
  JUnit times, which leave out start-up and collection, so the figure is an
  upper bound; it computes no bound on them (SPEC, Report).
- FACT: D-031 left the savings out of the Next bet as a bet of their own,
  which asks for a floor chosen per pilot and for green pull requests
  (Rejected, for 1). This is that bet; decision 6 takes up its floor.
- Options: (a) the savings alone; (b) the savings, with a bound on the miss
  rate over the red pull requests in the Kill signal too, as a check that the
  savings are not bought with misses; (c) the savings, with the miss rate
  shown beside them and no threshold.
- OPINION: (b). With decision 6 (a), the selector is the Next bet's, whose
  miss rate is already measured; here the miss rate is a check, with a looser
  threshold (decision 5).

## 2. Which pilots

The five finalists whose suites run and that Slice 3 left out (FACT, but where
marked):

| Pilot | PRs with a finished run | Runs | CSV rows | Expected red PRs (INFERENCE) | Not built, of 15 | Deselected | Minutes a suite run (INFERENCE) |
|---|---|---|---|---|---|---|---|
| EvoScientist | 541 of 547 | 2,525 | 53 | 37 | 0 | 2 | 8.6 |
| python-sdk | 1,364 of 1,369 | 4,138 | 295 | 30 | 0 | 1 | 0.5 |
| maigret | 392 of 393 | 535 | 25 | 18 | 1 | 9 | 2.0 |
| gdsfactory | 501 of 502 | 1,159 | 25 | 12 | 1 | 6 | 1.2 |
| wemake-python-styleguide | 270 of 272 | 488 | 36 | 4 | 0 | 12 | 1.2 |

A finished run is one whose conclusion is `success` or `failure`; the runs
file gives the conclusion of the workflow's run, not of the job (FACT,
`funnel.py`). Runs: all those of the runs file, whatever their conclusion,
from each one's oldest, of 2025-12-12 to 2026-02-05, to its newest, of
2026-11-19 to 2026-11-21. maigret's runs file lacks 16 of its CSV's 25 runs,
all from June to September 2026, why was not checked; those 16 pull requests
count here by their CSV's row. Expected red pull requests, not built and
deselected: step 3 of D-024's checks, from samples of ten, so the expected
counts are rough, python-sdk's 30 from 1 red in 10 and
wemake-python-styleguide's 4 from 1. Minutes a suite run: the replay hours of
`2026-11-24-next-bet-decisions.md` over its expected red pull requests, at two
and a half suite runs each, builds included, as the options note took them.

- FACT: every pull request's latest finished run has its head kept in its
  clone, by `refs/runs/<run id>` or `refs/window/<run id>`, and so has every
  CSV row's but two of python-sdk's, whose heads GitHub would not give (the
  options note, §6).
- FACT: python-sdk shares 253 numbers with maigret and 145 with
  wemake-python-styleguide, and no other pair of the five shares any (the
  options note). A manifest whose lines hold a number twice stops the harness
  (SPEC, Slice 2's `problems`), and Slice 1's report counts pull requests by
  number for the miss rate, the floor rate and the no-column rate, while it
  sums the savings over runs, each key once (SPEC, Report). So a report for
  each pilot, which decision 4 (a) gives, leaves the shared numbers nowhere
  to matter, and a pooled miss rate can add each pilot's counts (decision 5)
  (INFERENCE).
- INFERENCE: a run of EvoScientist's suite takes some 4 to 18 times one of the
  others'. Its sample of 100 and its CSV's rows would take some 48 hours at
  step 3's pace (decisions 3 and 5), against some 27 for the other four
  together.
- Options: (a) all five; (b) the four without EvoScientist; (c) a set that
  shares no number, as the options note's view had it: EvoScientist,
  gdsfactory and python-sdk, or EvoScientist, gdsfactory, maigret and
  wemake-python-styleguide; (d) a new search by D-024's scripts, for pilots
  that pass it today: the funnel read 962 candidates in at least 78,000 calls
  (`2026-11-21-new-pilot-search.md`), and the agent's `GH_TOKEN` expires on
  2026-12-29.
- OPINION: (b). With a report for each pilot, shared numbers no longer narrow
  the set, which the options note's view did not yet weigh: four repositories
  for a figure that C6 gives for each repository, in some 27 hours of steps.
  EvoScientist would add a fifth repository and some 37 red pull requests for
  some 48 hours more. For the Next bet, D-031 rejected the set of 8 with
  EvoScientist, some 333 red pull requests in some 18 hours, for the nine's
  some 326 in some 7.

## 3. Which pull requests, and which run of each

- FACT: the harness replays one run for each pull request: a manifest that
  holds a number twice does not start (SPEC, Slice 2's `problems`). Slice 1's
  figure was over every run of each pull request, 97 runs of 53 (D-007).
- FACT: D-010 rejected replaying every pull request of the window, some 830,
  as "days of compute for a figure that the bet does not ask for". Option A's
  bet asks for that figure; the days remain.
- INFERENCE: a run in which nothing fails takes some two suite runs, the
  coverage at M and the full run, since nothing runs again: 59 of Slice 3's 66
  green records have `rerun_given` false (FACT). Every pull request with a
  finished run would then take some 22 hours for
  python-sdk, 20 for gdsfactory, 26 for maigret, 11 for
  wemake-python-styleguide and 156 for EvoScientist; a sample of 100 of each,
  some 1.6, 4, 6.7, 4 and 29. Slice 3 took 15 h 17 min against an estimate of
  7 h (FACT), about twice.
- INFERENCE: a sample's figure has a sampling error. If half of a pilot's pull
  requests saved some 80% and the other half nothing, a sample of n would put
  its savings within some 8 points of the pilot's at n = 100, 5.5 at 200 and
  4.5 at 300, 95% of the time (a binomial approximation), and within less
  where the sample is a large part of the pilot's pull requests. The real
  spread is not known before a figure exists.
- FACT: the runs files and the CSVs keep no author, so leaving out the pull requests that bots
  opened takes their authors from GitHub again, before 2026-12-29; and a bot
  that bumps a lock file matches the default floor, so that choice bears on
  the savings (INFERENCE).
- Options for which pull requests: (a) every one with a finished run; (b) a
  fixed random sample of the same size from each pilot, drawn by a script
  committed before the draw, with its seed, before any replay; (c) every one
  for the pilots whose runs are short, a sample for the others; and, in each,
  with or without the bots' pull requests.
- Options for which run: (i) each pull request's latest finished run, as its
  runs file gives it, or its CSV's row for maigret's 16 that only the CSV
  holds; (ii) one of its finished runs drawn at random; (iii) every finished
  run, which takes a change to the harness and its manifest.
- OPINION: (b), 100 of each, some 16 hours for the four, with the bots' pull
  requests in, as the CI runs them, and (i), the run with which the pull
  request ended: one rule, which takes no change to the harness.

## 4. The savings: for each pilot or pooled, and the threshold

- FACT: C6 §10 measures the savings on the client's repository, and Slice 1's
  report covers one repository and is never given record files from several
  (SPEC, Report), though Slices 2 and 3 gave it several pilots' record files
  together, none sharing a number. C6 gives the savings no threshold; the
  first bet's 25% was the user's (the options note).
- INFERENCE: a report over several pilots sums their full times, so the pilot
  whose suite runs longest weighs most: EvoScientist's would outweigh the four
  others' together, by the minutes in decision 2.
- Options for the figure: (a) each pilot's savings, from a report of its own,
  each at least the threshold; (b) most pilots', such as three of four;
  (c) one pooled figure. For the statistic: (i) the point figure, as the
  report gives it and as the first bet took it; (ii) a one-sided 95% lower
  bound, by a bootstrap over each pilot's sampled pull requests, which the
  report does not compute, so a rule and a script written before the first
  record. For the threshold: 25%, as the first bet, or another.
- OPINION: (a), (i) and 25%. Each pilot's savings is the figure that C6 gives
  a client; a bet that one pilot can kill is one that a bad selector fails;
  and 25% keeps the bet comparable with the one that D-007 killed. With the
  sampling error of decision 3, a pilot whose figure lands within some 8
  points of 25% is decided by the draw as much as by the selector: if that is
  too loose, (ii) or a larger sample.

## 5. The miss rate beside them

The bound that n pull requests with a red run give with k missed (FACT, by
`clopper_pearson_upper`), and the most misses that leave it below 15% and
below 10%:

| n | k = 0 | k = 2 | k = 3 | k = 5 | k = 6 | Most k below 15% | Most k below 10% |
|---|---|---|---|---|---|---|---|
| 50 | 5.8% | 12.1% | 14.8% | 19.9% | 22.3% | 3 | 1 |
| 70 | 4.2% | 8.7% | 10.7% | 14.4% | 16.2% | 5 | 2 |
| 100 | 3.0% | 6.2% | 7.6% | 10.2% | 11.5% | 8 | 4 |

With no miss, the bound is below 15% from 19 pull requests on, 14.6%, and
15.3% at 18 (FACT).

- FACT: the CSVs of the four without EvoScientist hold 381 rows, and some 64
  red pull requests are expected among them; with EvoScientist's, 434 and
  some 101 (INFERENCE, decision 2's rough counts). Slice 3's 10 misses out of
  306 are 3.3% (the Next bet).
- FACT: of each CSV's pull requests, those whose latest finished run is the
  CSV's row, its red run, are 4 of EvoScientist's 53, 146 of python-sdk's 295,
  18 of maigret's 25, 5 of gdsfactory's 25 and 8 of
  wemake-python-styleguide's 36; the others ended at a later run. So a sample
  of 100 of each, at decision 3's run (i), holds a handful of pull requests
  that the replay finds red, some 5 for the four at decision 2's shares
  (INFERENCE).
- Options for which red pull requests: (a) every row of the pilots' CSVs,
  replayed as in Slice 3, in manifests and record files of their own, apart
  from the sample's, since a record file holds one manifest's replay (SPEC,
  Slice 2's Invariants): some 11 hours for the four's 381 rows at step 3's
  pace, and some 19 for EvoScientist's 53 (INFERENCE); (b) the red pull
  requests that the sample holds, a handful; (c) none. Pooled: each pilot's
  report gives its k and n, which add up, since no pull request is in two
  pilots, and `clopper_pearson_upper` gives the bound of the sums
  (INFERENCE). For the threshold: below 15%, as the Bet, which D-031 rejected
  for the Next bet, since over some 300 red pull requests a selector that
  misses one in nine passes it; or below 10%, as the Next bet.
- INFERENCE, by a binomial count over 64 red pull requests: a selector that
  misses as Slice 3's did, 3.3%, fails 10% one time in three (3 misses or
  more, 35%) and 15% one time in seventeen (5 or more, 6%); one that misses
  one in nine fails 15% 85% of the time and 10% 98%.
- OPINION: (a), pooled by adding the counts, below 15%, with no least number
  of red pull requests: the bound itself takes 19 with no miss. D-031's reason
  against 15% holds over some 300 red pull requests, not over some 64, where
  15% still fails a selector that misses one in nine, and 10% would kill one
  as good as Slice 3's one time in three.

## 6. The floor

- FACT: the floor is the default patterns, `**/pyproject.toml` and the lock
  files among them, with whatever a pilot's floor configuration adds; a
  changed path that matches selects every test, so its run saves nothing
  (SPEC, Terms). C6 §9.3 keeps rules by directory as a floor even with file
  tracing on, at a cost that grows with how often they fire. In Slice 1, D-005
  added `results*/**` from an audit of the files that the pilot's tests read,
  choosing among floors by their savings, and that floor cost 44 of 53 pull
  requests their savings (D-007). Slices 2 and 3 had the default patterns
  alone (D-015), where a floor only lowers the miss rate, so the Next bet's
  5.5% is that selector's. D-015 rejected a floor for each pilot because no
  figure of Slice 2 showed its cost, which the savings here show; and D-031
  took the savings to ask for a floor chosen per pilot (Rejected, for 1).
- Options: (a) the default patterns alone, as in Slices 2 and 3; (b) a floor
  for each pilot from an audit of the files its tests read, one run of its
  suite with an audit hook as D-005 did, chosen by a rule written before the
  audit and without computing any savings (D-007); (c) as (b), chosen by
  judgment after the audit, still without savings.
- INFERENCE: with (a), a test left out that reads a changed file shows only
  when it fails, in the miss rate; in a green run nothing shows. With (b) or
  (c), each pattern is chosen blind to what it costs, and each pilot takes an
  audited run before the first record.
- OPINION: (a), against D-031's premise. It measures the savings of the
  selector whose miss rate the Next bet measured, decision 5 checks again
  what leaving such tests out costs, and note 111's classification will say
  how many of Slice 3's misses came from a file. A floor fitted to each pilot
  would measure a selector that no miss rate has measured.

## 7. Environments not built, and runs rejected for the replay's causes

- FACT: both bets count the pull requests whose environments were not built
  against 20% of those replayed, the Next bet pooled; Slice 3's were 28 of
  506, 5.5%. A rejected run counts in no figure: the savings are summed over
  evaluated runs alone (SPEC, Report). Slice 3 rejected 22 runs for their
  coverage at M, which the harness records at a commit of the base branch,
  15 of them of the 19 pydantic-settings pull requests replayed, and the
  harness's summary said nothing of why; the report shows rejected runs by
  reason and input (note 108; SPEC, Report).
- INFERENCE: a pilot whose coverage at M failed in most runs would keep a
  savings figure over its few other runs.
- Options for the builds: (a) 20%, pooled, as the Next bet; (b) 20% for each
  pilot, which D-031 rejected for the Next bet, since one pilot with few red
  pull requests could fail it for all nine; with decision 4 (a), one pilot can
  already kill this bet by its savings. For the rejected runs: (i) as before; (ii) a pull request whose run
  is rejected with the input `coverage` counted with the environments not
  built, against the same 20%; (iii) the harness changed as notes 107, 108 and
  112 ask, a cycle each (option E of the options note).
- OPINION: (a), as D-031 chose, and (ii). The coverage at M is recorded at M,
  which the pull request's change is not in, so its failure, like a build's,
  is the replay's. A pooled 20% does not stop one pilot's figure from resting
  on few runs, but each pilot's report says how many runs its figure is over.
  Note 107's interpreter is already named in each configuration (D-030), and
  note 112's runs failed, where note 110's check could read the CI's log, in
  their pull requests' own code.

## 8. The tests deselected

- FACT: D-024's rule deselected 2 of EvoScientist's tests, 1 of python-sdk's,
  9 of maigret's, 6 of gdsfactory's and 12 of wemake-python-styleguide's, kept
  in `pilot-search/<project>-feasibility.json`; Slice 3 wrote the nine's into
  their configurations before the first record (D-031).
- INFERENCE: a deselected test runs in no full run, so it is in neither the
  full time nor the selected one.
- OPINION: as D-031: D-024's deselections, written into each configuration
  before the first record.

## 9. What the slice changes

- FACT: Slice 2's Terms choose for a pull request its latest run whose job
  failed, and the manifest names that run. Nothing in the harness's steps
  reads the job's outcome that a manifest line holds, and `problems` refuses
  only a line with no number and a number held twice (SPEC, Slice 2's
  technical sheet). Of Slice 3's records, 66 are green, 59 of them with
  `rerun_given` false, so the harness already evaluates full runs in which
  nothing failed, with no rerun file (INFERENCE). No test pins a line whose
  job passed: `tests/replay/` names only failed jobs.
- INFERENCE: a line whose run passed in the CI is replayed as any other, with
  no change to the harness [VERIFY]. A tests phase from the SPEC's new Term
  would check it: its test passes as written, as note 90's did, or a cycle
  follows.
- Besides: the SPEC's Terms for the sample and the run chosen; the reports
  for each pilot and the pooled counts of decision 5; the four
  configurations; the script of the draw and the manifests, outside the cycle,
  as Slice 3's task 0. Nothing in `distiller` changes.
- OPINION: no change to the harness, unless that test fails.

## 10. Appetite

- FACT: the Next bet's appetite was 2 weeks, and its slice was done in two
  days, with 15 h 17 min of replay; the Bet's was 3 weeks.
- INFERENCE: with decisions 2 (b), 3 (b) and 5 (a): the SPEC's text, the four
  configurations, the draw, one tests phase, and some 27 hours of steps at
  step 3's pace, some 60 if as slow as Slice 3; EvoScientist would add some 48,
  some 105 at that pace.
- OPINION: 2 weeks without EvoScientist, 3 with it.

## 11. Before the bet is written

- Note 102: checked on 2026-12-02, and good for a bet written by 2026-12-09; a
  bet written later takes it again.
- D-007: the pilots, the sample and its seed, the run of each pull request,
  the thresholds, the floors and the deselections are fixed before the first
  record, and none of these decisions needs a figure of the five.
- Nothing here waits for note 111 or for the two outcomes (the options note,
  §4).
- The heads that decisions 3 and 5 need are in the clones, but for python-sdk's
  two CSV rows, which would count as not replayed. The agent's `GH_TOKEN`,
  which expires on 2026-12-29, is needed only for what reads GitHub again: a
  new search, decision 2 (d), or the authors of decision 3.
