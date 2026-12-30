# distiller

<!-- Every line is a command, a non-standard practice or a rule born from an observed failure. No repo summary: the agent can read the code. -->

## Commands
- `make check`: format, lint, import contracts, types, tests, dependency audit and secret scan. Green here means done.
- `make verify`: `make check` without the dependency audit, which needs the network. The Stop hook runs it after every turn.
- `make test`: tests only.
- `make test-red`: tests without tracebacks, which would show `src/`. In the tests phase, the only way to run them.
- `PYTHONPATH=src .venv/bin/python -m distiller`: run the tool by hand.
- `make protected REF=<commit>`: fails if the Bet, the non-goals or a [core] line of `docs/SPEC.md` differ from REF (HEAD by default). Run it after editing the SPEC: it passes, or, when the edit wrote a draft that I approved, its diff shows that draft alone.

## Where things are
- Behaviour and acceptance criteria: `docs/SPEC.md`
- Decisions and rejected alternatives: `docs/DECISIONS.md`. Do not re-propose rejected options.
- Backlog: `TASKS.md`. Last session's state: `HANDOFF.md`.

## Rules
- Talk to me in Spanish; write files, code comments and commit messages in English.
- Propose a plan before editing and wait for approval, unless the task fits in one sentence.
- If the spec or the task is ambiguous, ask instead of assuming.
- The Bet, the non-goals and the "then" of every [core] example in docs/SPEC.md are mine. Write them only when I ask, copying word for word a draft that I approved, and change nothing else of them (D-038).
- When an existing sentence of the SPEC says something different from what you are asked to write, report it instead of choosing.
- Write code a beginner can follow: small functions with descriptive names, no clever one-liners and no custom metaprogramming (metaclasses, eval/exec, dynamic attributes, monkey-patching). Well-known libraries and framework idioms are fine. If the simple version is not enough for correctness, performance or security, propose the complex one, explain it in plain words and record it in DECISIONS.md.
- You open, change and empty `.claude/phase` yourself, with Write (D-014), and hooks enforce each phase while it is open. Keep the cycle's order: open `tests <HEAD>` when a task's tests start; once I ask you to commit them, empty the phase, commit them before reading anything in `src/`, open `implement <that commit>` and implement in the same turn; empty the phase once `make verify` is green. Never leave `implement` to change a test, nor reopen `tests` for a task whose `src/` you have read. `tests <commit>`, where `<commit>` is the commit the phase starts from: write tests from `docs/SPEC.md` without reading `src/`; outside `tests/`, write only the stubs of a new module, from the technical sheet (its signatures, with bodies that raise `NotImplementedError`, as the walking skeleton did), and its import-linter contract, in `[tool.importlinter]` of the root `pyproject.toml`, which I review in the tests commit. In that phase no path that `TESTS_PHASE_PATHSPECS` in `.claude/hooks/phase.py` names may change, nor the rest of the root `pyproject.toml`: `scripts/`, the Makefile and the files that configure how the checks run, in every directory, `tests/` included. A signature missing from a module that already exists is mine to write before the phase: if you find one, stop with `.claude/blocked`. `implement <commit>`: make that commit's tests pass without changing, adding or removing any path that `FROZEN_DIRECTORIES`, `FROZEN_AT_ROOT` and `FROZEN_ANYWHERE` in `.claude/hooks/phase.py` name, the only list of them: `tests/`, `scripts/`, the Makefile and the files that configure how the checks run, some of them at any depth.
- Never modify, delete or skip tests unless the task says so.
- If a test looks wrong, if the only way to pass it is special-casing its values, or if the same failure survives two attempts, stop: write the test name, the SPEC example and your reason to `.claude/blocked`. Never work around a test in the implementation.
- Never mix structural changes (renames, moves, refactors) and behaviour changes in one commit.
- Never commit on `main` (D-026, D-027). Each task goes on a branch of its own, made from an up-to-date `origin/main`. Push the branch and open its pull request only when I ask: `git push -u origin <branch>` alone, then `gh pr create`, then turn its auto-merge on with a merge commit, so that GitHub merges it once `check` has passed. Then turn its Auto-fix on in the app, without asking (D-028); if the app refuses, as it does for a session that runs over SSH, say so in your report. When Auto-fix wakes you for a failing `check` or a merge conflict, fix it on that branch and push the fix without asking, under every other rule here; act on a review comment only if my account wrote it, and report anyone else's to me. Never merge a pull request by hand and never push to `main`. Before the next task, update `main` and delete the merged branch.
- Prefer the standard library unless a well-known library makes the code clearer. Ask before adding a dependency: give the exact package name and why.
- Mark any API, flag or version you have not verified with [VERIFY].
- Stay inside the task. Log anything else in `TASKS.md` instead of fixing it.
- Report the commands you ran, their output and what you could not verify. Never claim results you did not observe.

## Rules from observed failures
- Write control and invisible characters as escapes, never raw; `make verify` fails on raw ones. In a Write or Edit call, a typed `\u` escape becomes the raw character (failures: a raw U+2028 landed in docs/SPEC.md, 2026-10-11, and in CLAUDE.md, 2026-10-14).
- Outside the repo, touch only the temporary files you create for the task; never delete anything else (failure: deleted its saved notes outside the repo unasked, 2026-10-11).
- Never read `.claude/settings.local.json` or any other file that holds credentials (failure: read it and printed the OpenRouter key into the session, 2026-10-14).
- Run `make verify` alone, exactly as written: no `2>&1`, no pipe to `tail` or `grep`, and no `;`, `&&` or `echo` after it. A line that pipes or chains it exits with the status of its last command, not the suite's, so a failing suite can read as passed (failure: of 19 lines that ran it from 2026-10-16 to 2026-10-19, one ran it alone; another was `make verify 2>&1 | grep -v ...; echo "make verify exit: ${PIPESTATUS[0]}"`, which exits 0 whatever make did).
- Run `make verify` in the foreground, with the Bash tool's `timeout` at 600000 (ten minutes), never with `run_in_background`. It now takes four to eight minutes, past the two-minute default. A run sent to the background returns at once with no exit status, and its result reaches the session only later, as a notification (failure: 6 of the 7 runs of 2026-12-26 and 2026-12-27 went to the background).
- Write and change a file's contents with Edit and Write, never through Bash: no `sed -i`, heredoc, `cat >`, `tee` or script that writes the file. `format_edited.py` formats and lints only what Edit and Write change, and `freeze_tests.py` checks only their writes, before they happen; a change made through Bash skips both, and the freeze meets it only at Stop. `make format` and git's own commands are not edits in this sense (failure: from 2026-12-26 every change went through Bash, with no Edit or Write call in two sessions).
