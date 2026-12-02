# What each result of §13.2's share leads to, 2026-12-02

As the user asked on 2026-12-02, before anyone classifies Slice 3's 70 failed
tests left out (note 111 of `TASKS.md`), which D-031 puts after the Next bet's
outcome of 2026-12-10: what C6 says that each result of §13.2's share leads
to, where its words stop, options for what they leave open, each with what it
costs and risks, and the agent's view. Nothing is decided here; the user
decides. On 2026-12-02 the user chose (a) for an undecided share, as the agent
recommended, and with it the readings of sections 3 and 4: D-036 records it.

The rules that turn the classification into a share are fixed: the causes
(D-021, D-022, D-034, D-035), and the count of 84 with its thresholds (D-032).
What each result leads to is written only in C6, and only for a marginal
share. Chosen once the 70 are classified, it would be chosen knowing which
result came out, as D-032 said of the count.

Read for this note: C6 §2, §6, §8 to §13 and §16; the SPEC's prose on §13.2's
thresholds; D-005, D-007, D-021, D-023 and D-031 to D-035;
`2026-11-20-next-bet-options.md` and `2026-11-24-next-bet-decisions.md`. Of
`2026-11-27-slice-3-failed-tests-left-out.md`, only its section on the share
and the two table rows above it, which hold no cause. No record, clone or work
directory was read, and the note makes no guess at how many of the 70 are F.

Labels: **FACT**; **INFERENCE**; **OPINION**, the agent's view.

## 1. What C6 says

- §13.2, the scope decision (FACT, translated): "If the share of misses from a
  file dependency is marginal, or if the share of pull requests that trigger
  the floor today is low, tracing is not built and the product stays pure
  coverage. Both numbers come from phase 1."
- §10 (FACT, translated): classifying the misses by cause tells "whether to
  build file tracing (§6) or not, instead of arguing it a priori".
- §2 lists the trace of the repository's files that each test reads as an
  input that is "optional, according to measurement", and §16's row names it
  among the product's inputs, with an integration "low in shadow, medium in
  regime (tracing agent)" (FACT, translated).
- §6 declares tracing's cost, an agent hooked to the customer's runtime, which
  moves integration from low to medium, and its risk, a column that looks
  complete and is not, which §6 and §12 call dominant; §9.3 keeps the floor
  even with tracing on (FACT).
- C6 gives "marginal" no number. D-021 gave it one, and with it a third
  result, undecided, of which C6 says nothing (FACT).

## 2. The three results

D-021's rule over D-032's 84, for k F among them, by `clopper_pearson_upper`
on 2026-12-02 (FACT):

| Result | k | k out of 84 | Bounds |
|---|---|---|---|
| Marginal | 0 to 3 | 0% to 3.6% | upper 3.5% to 9.0% |
| Undecided | 4 to 13 | 4.8% to 15.5% | upper 10.6% to 23.5%; lower 1.6% to 9.4% |
| Not marginal | 14 or more | 16.7% or more | lower 10.4% or more |

- §13.2's other figure, the no-column rate, is not low: 72.3%, 269 of 372,
  with a lower bound of 68.2% (D-032). So the share alone can leave tracing
  unbuilt (FACT).
- The undecided band holds ten counts, whose shares lie on both sides of 10%:
  4 to 8 F below it, 9 to 13 F above it (FACT).
- The 84 come in bundles, so the bounds are narrower than they warrant
  (D-021, D-032): a marginal result is, if anything, easier to reach than the
  rule means it to be (INFERENCE).

## 3. Marginal: C6's words settle it

- Tracing is not built, and the product stays pure coverage (C6 §13.2, FACT).
- Note 115, whether §6's tracing would trace directory listings, then waits
  for a slice that does not come (INFERENCE).
- To decide: only that the user confirms C6's words.

## 4. Not marginal: C6's words imply it

- C6 says when tracing is not built, not when it is. With the share not
  marginal and the no-column rate not low, neither of §13.2's conditions
  holds, and tracing stays in the design that §2, §10 and §16 describe
  (INFERENCE, from the wording).
- To decide: that the user confirms this reading. Which bet builds §6, when
  and on which pilots stays the user's, and with its slice the user decides
  note 115; the floor stays (§9.3).

## 5. Undecided: where C6's words stop

Read with D-021's definitions, an undecided share is not marginal, so C6's
words, taken literally, keep tracing, as in section 4 (INFERENCE). Nothing
written says so, though, and the one undecided share so far, the window's,
0 F out of 14, was answered with more data: "the other 15 must come from pull
requests whose figures nobody has seen" (D-023), which option B and Slice 3
then gave. At 14 no count could be marginal; at 84, 0 to 3 F are (FACT).

### (a) As not marginal: tracing stays in the design

- What it is: C6's words with D-021's definition, one rule applied once.
- Costs: nothing now; later, the slice that builds §6, with the cost and the
  risk that C6 §6 and §12 declare.
- Risks: tracing built while the share is in truth below 10%; a count of 4 to
  8 F has a point share below 10% (FACT).

### (b) As marginal: the product stays pure coverage

- What it is: C6's default turned around, so that tracing takes 14 F to be
  built, where under (a) it takes 3 F or fewer to be dropped.
- Costs: nothing now. Integration stays low in regime (C6 §16), and the
  component that C6 calls its dominant risk is not built. The floor (§9.3)
  and the published miss rate (§11) stay, and in regime the night pass keeps
  refuting the selector (§8), so misses from a file dependency would show in
  the measured rate (INFERENCE).
- Risks: tracing left out while the share is in truth above 10%; a count of
  9 to 13 F has a point share above 10% (FACT). On bundled data, it adds to
  the optimism of a bound that is already narrow (INFERENCE).

### (c) More classified failed tests first, then the result again

- What it is: a rule fixed now, before the 70 are classified: which pull
  requests are replayed next, and what an undecided result after them leads
  to, (a) or (b). It takes a count wider than D-032's, which left the failed
  tests left out of later replays out of its choice (FACT).
- At hand, with figures nobody has seen: the five of D-024's finalists whose
  suites run and that Slice 3 left out, EvoScientist, python-sdk, maigret,
  gdsfactory and wemake-python-styleguide, with their CSVs and configurations
  in `pilot-search/` and their clones in `~/code/distiller-pilots/`, none of
  them replayed (FACT, 2026-12-02).
- Costs: some 101 pull requests with a red run in some 16 hours of steps, by
  the estimates of 2026-11-24, which Slice 3's replay took twice over, 7 hours
  estimated and 15 h 17 min taken (INFERENCE); five pilot configurations with
  D-024's deselections; and the classification of what they give.
- What it can settle: with no new F, 4 F become marginal with 5 more
  classified failed tests left out, 5 F with 19 more, 6 F with 32, 8 F with
  58 and 13 F with 119 (FACT, by `clopper_pearson_upper`). Slice 3 gave 70
  over 306 pull requests with a red run, 64 of them pydantic's, so 6 over the
  other eight's 185, and the window 14 over 52 (FACT); at those rates, 101
  pull requests with a red run would give some 3 to 27 (INFERENCE). So it can
  settle 4 or 5 F, and likely not 6 or more.
- Risks: a second look at the same 95% bound makes a wrong "marginal" more
  likely than one look does (INFERENCE); and GitHub drops the five's oldest
  runs day by day, though a replay needs only the CSVs, the heads and the
  clones (`2026-11-24-next-bet-decisions.md`, section 3).

Not offered: deciding by the point share, k out of 84 against 10%, since
D-021 judged both of §13.2's figures by their bounds and rejected comparing
the no-column rate's figure, rather than its bound, with 10%; and choosing
after the classification, which D-032 set aside for the count.

## 6. What else depends on it

- Note 115, whether §6's tracing traces directory listings: open while
  tracing stays in the design, moot once it is out (INFERENCE).
- Notes 107, 108 and 112, on the harness: they do not depend on the share,
  and matter for any later bet that replays pull requests, (c) among them
  (INFERENCE).
- Note 109, the tests that the coverage at M leaves unmeasured: it does not
  depend on the share, since §6's tracing, with a window per test, would not
  see what runs at collection either (note 115) (INFERENCE).
- Note 116, `README.md`: it would say which way the scope went.

## 7. The agent's view (OPINION)

- Marginal and not marginal: confirm C6's words as sections 3 and 4 read
  them.
- Undecided: (a). It applies C6 as written, with D-021's definition, and needs
  no new rule and no second look: one rule, fixed before the figures, as the
  user chose for the count (D-032), and not "a second rule after the first",
  which D-031 rejected for flaky tests. (c) costs about a bet's work and
  settles only 4 or 5 F. (b) turns the burden of proof around, which is a
  change to C6's design, better made on its own grounds than as the reading
  of a band.
- What speaks for (b) is real: integration stays low in regime, and the miss
  rate was measured without tracing, a bound of 5.5% over 306 pull requests
  with a red run. If the user wants it, it is a change to C6's §13.2, to be
  written as such before the 70 are classified.
- Whichever it is goes into a decision, D-036, and into the SPEC's prose on
  §13.2's thresholds, before any of the 70 is classified, as D-034 and D-035
  did.
