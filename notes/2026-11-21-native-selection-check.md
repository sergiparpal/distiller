# Native test selection, checked, 2026-11-21

C6 §12 lists one risk as unverified, the only row of its ledger still
unchecked: "Los CI nativos regalan selección afectada", that native CIs give
affected-test selection away. Its mitigation names a wedge if it happens: the
segment that needs an audit of why a test did not run, which a free "run what
is affected" does not give, and which has no incentive to publish its own
failure rate (translated). As the user asked on 2026-11-20, option E of
`2026-11-20-next-bet-options.md`, the agent checked it on 2026-11-20 and
2026-11-21, reading only: the documentation, pricing pages, changelogs and
repositories of twelve CI platforms and of the main test-selection services
and tools, through two research agents, and then the pages that decide the
answer, fetched again on their own. "Not found" below means that the pages
read did not say it, not that it does not exist.

## Native CIs

| Platform | Selects tests from the change | Python with pytest |
|---|---|---|
| CircleCI | Yes: Smarter Testing, generally available since 2026-10-13 | Yes |
| Harness CI | Yes: Test Intelligence | Yes, pytest 8.0 to 9.0.2 |
| Azure Pipelines | Yes: Test Impact Analysis, for managed code only | No |
| GitLab | Runs the RSpec specs related to the change first, then the whole suite | No |
| TeamCity | By module, for Maven and Gradle | No |
| Buildkite | A preview, "under development" | n/a |
| GitHub Actions, Bitbucket Pipelines, Jenkins' core, Semaphore, Google Cloud Build, AWS CodeBuild | Not found: their filters skip whole workflows, jobs, blocks or builds | n/a |

- CircleCI (FACT): "Smarter Testing is now generally available for all Cloud
  customers" (changelog, 2026-10-13). "CircleCI tracks which tests exercise
  which source files, then uses that analysis to skip tests that cover
  unchanged source files"; on a feature branch it also runs a test that is
  new, that failed on the branch's previous run, or whose covered file was
  removed; and it names pytest among its frameworks (set-up guide, last
  updated 2026-10-13). "A test atom is the smallest unit of work your test
  runner can execute on its own, usually a test file." Its pricing page lists
  "Intelligent test selection" on Free, Performance and Scale: "Each plan
  includes a free monthly threshold: 1,000 test atoms on Free, 10,000 on
  Performance, and 100,000 on Scale"; usage above it "is billed at 3,000
  credits per 100,000 test atoms evaluated, rounded up" (changelog).
- Harness CI (FACT): Test Intelligence uses "a list of added/modified files
  with the call graph to identify which tests to run", and lists Python 3.8+
  and pytest 8.0+ up to 9.0.2. Which plans include it: unconfirmed.
- Azure Pipelines (FACT): Test Impact Analysis, in the VSTest task, "is
  currently scoped to only managed code", and .NET Core is among what it does
  not support.
- GitLab (FACT): Fail fast testing, in Premium and Ultimate, "runs the test
  specs most relevant to your merge request changes before the rest of the
  suite runs", for a Ruby on Rails project that uses RSpec.

So the risk has happened on CircleCI, for pytest too and with a free monthly
allowance. On GitHub Actions, the CI of both Slice 2 pilots and of Slice 1's
pilot, nothing of the kind was found.

## The wedge

- Why a test did not run. No native CI found gives a reason for each test
  that it skips. CircleCI's job output gives "the reason for selection" of the
  tests it runs and shows the skipped ones in its "Test" tab, with no reason
  on the page; Harness shows the call graph behind each selected test and,
  for the others, a count, "Skipped by TI"; Azure marks a skipped test
  `NotImpacted`. Develocity's Predictive Test Selection gives one: "The Build
  Scan indicates which tests were selected and which weren't along with the
  reason why", for JVM tests run through JUnit Platform only (FACT).
- A measured miss rate. No native CI publishes one. CircleCI's blog says
  that its selection "is safe to rely on", while its set-up guide says that
  "Code coverage cannot detect every relationship between source files and
  test atoms"; Harness's page shows "0 false positives" with no method
  (FACT). Two paid services compute a figure for the customer (FACT):
  - CloudBees Smart Tests, Launchable until its general availability of
    2026-04-02: "Confidence is the probability that the subset will catch a
    failing session", "aggregated across all the evaluation test sessions".
    Its observation mode runs every test and records the subset's results
    apart, to measure "Whether the subset would have caught a failing
    session" and "How much time could have been saved by running only the
    subset of tests". Its unit is a failing session, not a failed test, and
    it ranks tests by the similarity between source code and test code and by
    their failure history: "PTS currently does not depend on code coverage
    information." That the evaluation sessions are the customer's own is an
    inference: the page ties them to the sessions "used to train your model".
  - Develocity: "The simulator works by comparing actual test results from
    Build Scan data to what would have happened if the build used Predictive
    Test Selection", with "% Test failures predicted", and "The system is
    calibrated to catch over 99% of non-flaky test task/goal failures for
    many different types of projects and changesets": a target of the
    vendor's, for the JVM.
- Datadog's Test Impact Analysis publishes no such figure, and says that it
  "might skip impacted tests with the out-of-the-box configuration", after
  changes in library dependencies, compiler options, external services or
  data files (FACT). pytest-testmon measures none either, and its service
  advises running every test on the main branches "so that the occasional
  miss is not a problem" (FACT).
- None of the pages read gives a one-sided bound on a miss rate over pull
  requests with a red run, as Slice 1's report does (INFERENCE, from the
  pages read).

## What it means (OPINION)

- C6 §12's row is checked: the risk has happened, on CircleCI, and its rule,
  which skips the tests whose coverage holds no changed file, is close to the
  all-affected, file-level selector that the Distiller measures. A selector
  alone is no longer something to offer a team on CircleCI.
- The wedge holds, narrower than C6 put it: the free selection gives no reason
  for what it skips and no measured miss rate. A reason for each skipped test
  and a shadow measurement exist, but in paid services: Develocity's for the
  JVM, and CloudBees' for failing sessions, from a model. What none of the
  pages shows is what Slice 1's report gives: a miss rate with its bound, over
  a team's own pull requests with a red run, for a coverage-based selection of
  pytest tests. C6 §11 already puts the product there: not a promise but a
  dial, each of its levels with a measured and published error rate (FACT).
- An option that `2026-11-20-next-bet-options.md` lacks: measuring the miss
  rate of a selection that another tool made, such as CircleCI's on a project
  that uses it, from that project's own history. It needs such a project with
  red runs, and the test atoms that the selection ran in a form a tool can
  read [VERIFY: whether CircleCI's job output or API gives them].
- Whether C6's row changes is the user's to say.

## Also found

- coverage.py's `sysmon` core is "Only available in Python 3.12+, and the
  default in Python 3.14+", and "does not yet support plugins, dynamic
  contexts, or some concurrency libraries" (FACT). The coverage at M needs
  per-test contexts, which pytest-cov records as dynamic contexts: Slice 1's
  Deployment sets `COVERAGE_CORE=ctrace`, and Slice 2's pilots run Python
  3.12, where `sysmon` is not the default. On Python 3.14, a run at M that
  does not set the core would lose its contexts (INFERENCE).
- Codecov's Automated Test Selection: the pull request "Hide and mark
  ATS-related commands as deprecated" was merged into its CLI on 2025-03-18
  (FACT), while its documentation still calls it an open beta.

## Limits

- The research agents and the second fetches read the pages through a tool
  that passes them through a model, which can shorten long sentences. The
  quotes from CircleCI's changelog, pricing page and set-up guide, Harness's
  test page, CloudBees' two pages on subsets, Develocity's page, Datadog's
  page, coverage.py's configuration page and Codecov's pull request were
  fetched a second time, on their own, and said the same; the others come
  from the research agents' reading alone.
- Prices and plans are those that the pages showed on 2026-11-20 and
  2026-11-21. Harness's plans for Test Intelligence and CloudBees' prices
  were not found.
- Not looked at: Appsurify and Trunk.

## Sources

- CircleCI: https://circleci.com/changelog/smarter-testing-is-now-generally-available/,
  https://circleci.com/pricing/,
  https://circleci.com/docs/guides/test/set-up-test-impact-analysis/ and
  https://circleci.com/blog/smarter-testing-stop-running-tests-that-dont-matter/
- Harness: https://developer.harness.io/docs/continuous-integration/use-ci/run-tests/ti-overview
  and https://developer.harness.io/docs/continuous-integration/use-ci/run-tests/tests-v2
- Azure Pipelines: https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops
- GitLab: https://docs.gitlab.com/ci/testing/fail_fast_testing/
- GitHub Actions: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Buildkite: https://github.com/buildkite/test-engine-client
- CloudBees Smart Tests: https://docs.cloudbees.com/docs/cloudbees-smart-tests/latest/send-data-to-smart-tests/subset/choose-a-subset-optimization-target,
  https://docs.cloudbees.com/docs/cloudbees-smart-tests/latest/send-data-to-smart-tests/subset/observe-subset-behavior,
  https://docs.cloudbees.com/docs/cloudbees-smart-tests/latest/features/predictive-test-selection/how-we-select-tests
  and https://www.cloudbees.com/newsroom/cloudbees-smart-tests-brings-control-to-ai-generated-code
- Develocity: https://docs.develocity.ai/predictive-test-selection
- Datadog: https://docs.datadoghq.com/tests/test_impact_analysis/
- pytest-testmon: https://testmon.net/
- coverage.py: https://coverage.readthedocs.io/en/latest/config.html
- Codecov: https://github.com/codecov/codecov-cli/pull/662

## Checked again, 2026-11-22

As note 102 of `TASKS.md` asks before the next bet is written, the agent read
again what GitHub and GitLab had published, through a web search and two
fetches of the pages that decide it (FACT, 2026-11-22):

- GitHub: the changelog's archive for November 2026, all five pages, 70 entries
  from 2026-11-02 to 2026-11-20 and none after: no title or excerpt announces,
  previews or mentions Actions, GitHub or Copilot selecting, skipping or
  ordering tests by what a pull request changed. The nearest, "Copilot code
  review: Adaptive effort, secret detection, and more" (2026-11-17), matches
  "review depth to each pull request", which is code review, not tests. Only the
  index's excerpts were read, not each entry's whole text.
- GitLab: the release notes of 19.5, of 2026-10-15, and 19.6, of 2026-11-19, the
  two of October and November, hold no feature that selects, skips or orders
  tests by a merge request's change; the nearest, in 19.5, lets a child
  pipeline's job wait on a parent job that may not run. Fail fast testing is
  unchanged: "A Ruby on Rails project that uses RSpec", in Premium and Ultimate.
  The last fifth of each release page reached the agent through a model's
  summary, not verbatim.
- The search found open-source GitHub Actions that select pytest tests by a
  change: one that the search called DiffCI Core, whose repositories describe it
  as "Open-source test-impact analysis for faster CI, with conservative
  fallbacks and reproducible evidence", and blastradius, which keeps its map in
  the Actions cache. They are tools that a team adds, not selection that the CI
  gives away [VERIFY: what each measures, and which repository is DiffCI's own].

So nothing changed since 2026-11-21: on GitHub Actions and GitLab, neither gives
affected-test selection away, and C6's fatal objection 1 does not hold.

Sources: https://github.blog/changelog/month/11-2026/ and its pages 2 to 5;
https://docs.gitlab.com/releases/19/gitlab-19-5-released/;
https://docs.gitlab.com/releases/19/gitlab-19-6-released/;
https://docs.gitlab.com/ci/testing/fail_fast_testing/;
https://github.com/sarankumar1325/core.

## Found later, 2026-12-01

Checking an external review (`2026-12-01-external-review.md`), a subagent read
CircleCI's reference for a test suite's configuration, whose metadata says it
was last updated on 2026-11-25 (FACT, read as the Limits above say). Beside the
selection by coverage, Smarter Testing takes two rules from that configuration:

- `options` > `full-test-run-paths`: "When test selection is enabled, changes
  to these file paths cause all test atoms to be selected and run", a floor as
  the SPEC's is.
- `options` > `test-selection-rules`, each a `test-atom` with an `include` of up
  to 100 paths or globs: "Use test selection rules to extend the test selection
  mechanism to cover non-source files"; with `include: true`, "the test atom is
  always selected". A changed data file so selects the test atoms that a rule
  names, rather than the whole suite.

The page gives no date for either rule and names pytest only in an example of
`--template=pytest` [VERIFY: whether these rules work with pytest, and since
when]. It was read for these two rules alone: whether anything else above
changed since 2026-11-21 was not checked. What it means (OPINION): beside
coverage, CircleCI's selection has a floor, as the SPEC's selector does, and a
declared map from paths to tests, which the SPEC's selector has not; the wedge
above is a reason for each skipped test and a measured miss rate, which this
page does not touch.

Source: https://circleci.com/docs/reference/testsuite-configuration-reference/.

## Checked again, 2026-12-02

As note 102 of `TASKS.md` asks before the next bet is written and by
2026-12-09, the agent read again what GitHub and GitLab had published, through
two web searches and six fetches of its own, with `curl` and a script that
prints a page's visible text (FACT, 2026-12-02). Nothing of the Distiller or of
a pilot ran. The two searches found no announcement of either platform: one
returned third-party guides and Marketplace actions that skip whole jobs, the
other GitLab pages that say nothing of tests.

- GitHub, the changelog: `github.blog/changelog/month/11-2026/`, the URL that
  the check of 2026-11-22 read, now answers 301 and redirects to
  `blog.github.com/changelog/2026/`, one index for the whole year, with no
  month pages and no excerpts: it gives each entry's title, date and category
  labels alone. That index holds 20 entries dated from 2026-11-20 to
  2026-12-02, and none of its titles or labels, for any month of 2026, matches
  "test selection", "affected test", "test impact", "test intelligence",
  "smarter test", "which tests", or "skip" or "select" within twelve
  characters of "test".
- GitHub, the entries' own text: the changelog's feed,
  `blog.github.com/changelog/feed/`, holds the 10 most recent entries whole, in
  `content:encoded`, from 2026-11-24 to 2026-12-01, 3,383 words: no entry
  announces, previews or mentions Actions, GitHub or Copilot selecting,
  skipping or ordering tests by what a pull request changes. The only "select"
  of the ten is "select Member", on how Copilot code review is billed.
- The nearest entry of the window, "Code coverage uploads now flag invalid
  report formats" (2026-11-23), was read whole: GitHub Code Quality's
  `upload-code-coverage` action now fails an upload whose report is not
  Cobertura XML, and processes a valid one more forgivingly. So GitHub reads a
  coverage report per pull request and selects no test from it (FACT). The
  other four entries of 2026-11-23, and the one of 2026-12-02,
  "pull_request_target enforcement begins December 2", which the feed lacks,
  were read as titles and labels alone; the five of 2026-11-20 the check of
  2026-11-22 had read with their excerpts.
- GitLab: `docs.gitlab.com/releases/19/` still gives 19.6, of 2026-11-19, as
  the latest release, which the check of 2026-11-22 read, and 19.7 as upcoming.
  19.7's page holds five features, more context in MCP tool responses,
  Kubernetes 1.37, the Package Metadata Database moved to Cloudflare R2, richer
  merge request reads with MCP, and reading wiki pages with MCP, and no match
  of "test selection", "affected", "impact", "fail fast", "RSpec" or "changed
  files".
- GitLab, Fail fast testing: unchanged in substance, "Tier : Premium,
  Ultimate", it "runs the test specs most relevant to your merge request
  changes before the rest of the suite runs", for "Ruby on Rails projects that
  use RSpec", which its prerequisites ask for. It names, as the reading of
  2026-11-21 did not quote, the `Verify/FailFast` CI/CD template, which "uses
  the test_file_finder ( tff ) gem , which maps changed files to their related
  spec files", runs in the `.pre` stage by default, and asks for merged results
  pipelines. The page carries no date, so whether those lines are new is
  unknown [VERIFY].

So nothing changed since 2026-11-22: on GitHub Actions and GitLab, neither
gives affected-test selection away, and C6's fatal objection 1 does not hold. A
bet written by 2026-12-09 can stand on this check, from pages read on
2026-12-02.

Sources: https://blog.github.com/changelog/2026/;
https://blog.github.com/changelog/feed/;
https://github.blog/changelog/2026-11-23-code-coverage-uploads-now-flag-invalid-report-formats/;
https://docs.gitlab.com/releases/19/;
https://docs.gitlab.com/releases/19/gitlab-19-7-released/;
https://docs.gitlab.com/ci/testing/fail_fast_testing/.

## Checked again, 2026-12-05

As note 102 of `TASKS.md` asks before the next bet is written and by
2026-12-09, the agent read again what GitHub and GitLab had published, through
two web searches and ten fetches of its own, with `curl` and a script that
prints a page's visible text, as the check of 2026-12-02 did (FACT,
2026-12-05). Nothing of the Distiller or of a pilot ran. The two searches found
no announcement of either platform: one returned third-party repositories,
issues and actions that select tests by a change, the other GitLab's own
documentation on fail fast testing and on the pipelines of the GitLab project.

- GitHub, the changelog: `github.blog/changelog/month/12-2026/` answers 200 at
  `blog.github.com/changelog/2026/`, the one index per year that the check of
  2026-12-02 found in place of the month pages. That index holds 19 entries of
  December, 3 of 2026-12-01, 4 of 2026-12-02, 4 of 2026-12-03 and 8 of
  2026-12-04; the 12 of the last two days are new since that check, and of the
  4 of 2026-12-02 it named one. Over every month of 2026, none of its titles or
  category labels matches "test selection", "affected test", "test impact",
  "test intelligence", "smarter test", "which tests", or "skip" or "select"
  within twelve characters of "test". The only title of 2026 that names tests
  at all is "Changes to test merge commit generation for pull requests"
  (2026-02-19), on the merge commit that a pull request gets.
- GitHub, the entries' own text: the changelog's feed,
  `blog.github.com/changelog/feed/`, holds the 10 most recent entries whole, in
  `content:encoded`, from 2026-12-03 20:26Z to 2026-12-04 23:13Z, 3,561 words:
  no entry announces, previews or mentions Actions, GitHub or Copilot
  selecting, skipping or ordering tests by what a pull request changes. Every
  "select" of the ten tells the reader to click something, as "select
  Troubleshoot", and only two name tests: the VS Code release, "preview and
  test applications", and the coverage view below.
- The nearest entry, "Repository code coverage view is now in public preview"
  (2026-12-04), was read whole: GitHub Code Quality gains a Code coverage view
  per repository, from the Cobertura XML reports uploaded from the default
  branch, with the current line coverage, a history of the last 30 days that
  updates once a day, and a target that admins and maintainers set, "for
  display only" and which "doesn't block merges"; it is in public preview on
  Enterprise Cloud and Team, not on Enterprise Server. So GitHub reads a
  repository's coverage and shows it over time, and selects no test from it
  (FACT). With the entry of 2026-11-23 that the check of 2026-12-02 read,
  GitHub's coverage work of these two weeks is reading reports and showing
  them.
- Two entries of December that the feed does not hold were read whole for what
  their names promise. "Connect Azure DevOps, Trello, Cypress, and more to
  Copilot" (2026-12-03) adds 17 GitHub-verified MCP connectors, of which
  Cypress, "Inspect Cypress Cloud test results and failures", and BrowserStack,
  "Access your test information", read what a suite already did, and none runs
  or picks a test. "pull_request_target enforcement begins December 2"
  (2026-12-02), the only entry of December labelled Actions, blocks that
  trigger by default in affected public repositories unless a policy allows it,
  and names no test; its "affected" are repositories, not tests.
- Read as titles and category labels alone, as the check of 2026-12-02 read its
  own gap: "SHA-256 Git repositories are now in public preview" of 2026-12-03,
  and the three of 2026-12-02 on billing and usage reports.
- GitLab: `docs.gitlab.com/releases/19/` still gives 19.6, of 2026-11-19, as
  the latest release and 19.7 as upcoming, as it did on 2026-12-02. 19.7's page
  now holds seven features, two more than the five of that check: "Fallback
  values for CI/CD inputs", an interpolation that replaces an empty input with
  another value, and "Search test results across pipeline jobs", which searches
  a pipeline's test results "by part of a test name or class" from the Tests
  tab, over every job or within one suite. The second names tests and searches
  what a pipeline already ran; neither picks a test to run. None of the seven
  matches "test selection", "affected", "impact", "fail fast", "RSpec",
  "changed files" or "predictive".
- GitLab, Fail fast testing: unchanged in substance from the reading of
  2026-12-02, and word for word in the lines that it quoted: "Tier : Premium,
  Ultimate", the specs "most relevant to your merge request changes" before the
  rest of the suite, "For Ruby on Rails projects that use RSpec", the
  `Verify/FailFast` template and the `test_file_finder` (tff) gem that "maps
  changed files to their related spec files", the `.pre` stage by default, and
  merged results pipelines among its prerequisites. The page still carries no
  date [VERIFY].
- GitLab, its own pipelines, found by the second search and read for this
  question alone: `docs.gitlab.com/development/pipelines/`, "Pipelines for the
  GitLab project", describes coverage-driven and heuristic test selection that
  `gitlab-org/gitlab` runs on its own merge requests (FACT). A `detect-tests`
  job in the prepare stage writes the backend and frontend tests to run "based
  on the files that changed in the given MR", and "only those tests will be
  executed"; the mapping comes from the `test_file_finder` gem with dynamic
  strategies from the Crystalball gem, a static mapping kept in `tests.yml`,
  and advanced mappings such as one that adds the Ruby files including a
  changed feature flag. The page says, of the data it collects: "We collect
  code coverage data from our test suites to power test selection, coverage
  analytics, and flaky test analysis." A GitLab Duo system test selection, on
  that project's tier-2 pipelines alone, merges an LLM's predicted system specs
  with detect-tests' set, and when Duo "is not confident or fails" the full
  system suite runs in a child pipeline. The page names test selection gaps to
  report to a team, with a runbook for them, and says of some frontend assets
  that "Predictive selection cannot trace these files". It carries no date, so
  whether any of this is new is unknown [VERIFY].

What that last bullet means (OPINION): it is how GitLab develops GitLab, in a
development handbook, not a feature that GitLab's users get, which is Fail fast
testing above; so by note 102's question, whether the platform gives
affected-test selection away, this is not GitLab giving it away. It does show a
large Rails monorepo running coverage-based selection in GitLab CI today, built
by hand from open-source gems, scripts and labels, naming both a set of files
that selection cannot trace and a channel for selection gaps, and publishing no
miss rate: the wedge above, a reason for each skipped test and a measured rate,
is untouched. Whether a project's own pipeline counts for C6's objection, which
names the platforms, is the user's to say.

So nothing changed since 2026-12-02 in what either platform gives its users: on
GitHub Actions and GitLab, neither gives affected-test selection away, and C6's
fatal objection 1 does not hold. A bet written by 2026-12-09 can stand on this
check, from pages read on 2026-12-05.

Sources: https://blog.github.com/changelog/2026/;
https://blog.github.com/changelog/feed/;
https://github.blog/changelog/2026-12-04-repository-code-coverage-view-is-now-in-public-preview/;
https://github.blog/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/;
https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/;
https://docs.gitlab.com/releases/19/;
https://docs.gitlab.com/releases/19/gitlab-19-7-released/;
https://docs.gitlab.com/ci/testing/fail_fast_testing/;
https://docs.gitlab.com/development/pipelines/.

## Checked again, 2026-12-10

As note 102 of `TASKS.md` asks before the next bet is written, and D-043 before
the fifth, written after 2026-12-09, the agent read again what GitHub and
GitLab had published, through two web searches and eight fetches of its own,
with `curl` and a script that prints a page's visible text, as the checks of
2026-12-02 and 2026-12-05 did (FACT, 2026-12-10). Nothing of the Distiller or
of a pilot ran. The two searches found no announcement of either platform: one
returned third-party actions that run the tests of changed files, guides, and
the documentation of Datadog, CircleCI and MathWorks; the other, GitLab's
documentation of its own pipelines, its handbook's page on test intelligence,
and an epic of its quality engineering group whose title, "Enable selective E2E
tests on GitLab merge requests", names GitLab's own merge requests, not opened.

- GitHub, the changelog: `github.blog/changelog/month/12-2026/` still answers
  200 at `blog.github.com/changelog/2026/`, the one index per year. It holds
  925 entries of 2026, 27 of them of December: 3 of 2026-12-01, 4 of
  2026-12-02, 6 of 2026-12-03, 6 of 2026-12-04, 1 of 2026-12-07, 5 of
  2026-12-08 and 2 of 2026-12-09. The 8 of 2026-12-07 to 2026-12-09 are new
  since the check of 2026-12-05. The 19 of the first four days are as many as
  that check counted, though it split those of 2026-12-03 and 2026-12-04 as 4
  and 8, where the index's dates and the entries' addresses now give 6 and 6;
  why was not checked. Over every month of 2026, none of the index's titles or
  category labels matches "test selection", "affected test", "test impact",
  "test intelligence", "smarter test", "which tests", or "skip" or "select"
  within twelve characters of "test", and the only title that names tests is
  still "Changes to test merge commit generation for pull requests"
  (2026-02-19).
- GitHub, the entries' own text: the changelog's feed,
  `blog.github.com/changelog/feed/`, holds the 10 most recent entries whole, in
  `content:encoded`, from 2026-12-04 22:59Z to 2026-12-10 06:51Z, 2,455 words:
  the 8 new ones, and 2 of 2026-12-04 that the feed held on 2026-12-05 too. No
  entry announces, previews or mentions Actions, GitHub or Copilot selecting,
  skipping or ordering tests by what a pull request changes, and none names
  tests at all. Each "select" of the ten tells the reader to click something or
  names the repositories that a dry run scans, and its two "skips" are Copilot
  code review leaving out low-severity comments and Dependabot leaving out some
  enterprises' repositories when it pauses alerts.
- The only new entry that names Actions, "Secret scanning for GitHub Actions
  workflow logs is generally available" (2026-12-08), read whole in the feed,
  has secret scanning check a completed workflow run's logs for supported
  providers' secrets and open alerts, beside the masking that Actions already
  applies; it names no test (FACT).
- GitLab: `docs.gitlab.com/releases/19/` still gives 19.6 as the latest release
  and 19.7 as upcoming, as on 2026-12-05. 19.7's page now holds ten features,
  three more than the seven of that check, all three on GitLab Duo: images
  attached in Agentic Chat, websites blocked from its web search, and a guided
  setup for groups. The only feature that names tests is still "Search test
  results across pipeline jobs", which searches what a pipeline already ran;
  none of the ten picks a test to run, and none matches "test selection",
  "affected", "impact", "fail fast", "RSpec", "changed files" or "predictive".
- GitLab, Fail fast testing: unchanged in substance, in the lines that the
  checks of 2026-12-02 and 2026-12-05 quoted: "Tier: Premium, Ultimate", the
  specs "most relevant to your merge request changes", "Ruby on Rails projects
  that use RSpec", the `Verify/FailFast` template and the `test_file_finder`
  gem that "maps changed files to their related spec files", the `.pre` stage,
  and merged results pipelines among its prerequisites. The page still carries
  no date [VERIFY].
- GitLab, its own pipelines: `docs.gitlab.com/development/pipelines/` still
  holds the lines that the check of 2026-12-05 quoted, from the `detect-tests`
  job that picks the tests to run "based on the files that changed in the given
  MR" to "Predictive selection cannot trace these files", and still no date.
  The handbook's "Test Intelligence" page, found by the second search and read
  for this question alone, describes what the Engineering Productivity team,
  "the owner of pipeline configuration for the GitLab project", runs on that
  project's merge requests: predictive RSpec and Jest jobs by test mapping, a
  fail-fast job, failed tests re-run early, and jobs chosen by rules and
  labels. For customers it names the Fail fast template alone: "Premium GitLab
  customers, who wish to incorporate the Fail-Fast job into their Ruby
  projects, can set it up with our Verify/Failfast template." It was last
  modified on 2026-03-06, when it moved within the handbook (FACT).

So nothing changed since 2026-12-05 in what either platform gives its users: on
GitHub Actions and GitLab, neither gives affected-test selection away, and C6's
fatal objection 1 does not hold. GitLab's own pipelines and its handbook's page
are how GitLab develops GitLab, as the check of 2026-12-05 said of the first
(OPINION); whether a project's own pipeline counts for C6's objection stays the
user's to say. The fifth bet, written next, can stand on this check, from pages
read on 2026-12-10; one written after news of either takes it again.

Sources: https://blog.github.com/changelog/2026/;
https://blog.github.com/changelog/feed/;
https://docs.gitlab.com/releases/19/;
https://docs.gitlab.com/releases/19/gitlab-19-7-released/;
https://docs.gitlab.com/ci/testing/fail_fast_testing/;
https://docs.gitlab.com/development/pipelines/;
https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/developer-experience/test-intelligence/.
