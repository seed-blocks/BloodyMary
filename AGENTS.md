# BloodyMary

A headless character animation and rigging engine in Blood. `engine/` is the pure library `bm`, `cli/` is the `bm` command, `docs/formats.md` holds the file formats of other programs and `docs/design.md` how the engine thinks.

This is a Blood workspace (`workspace.blood` lists the members). Run `blood guide` for syntax, `blood guide std` for standard library signatures and `blood guide list` for all topics. After edits, run `blood check` and the tests of what you changed.

## Commits

Git history is the record of what changed and when.

- **Atomic.** One commit makes one logical change and holds its code, tests and docs together. If the subject needs "and", split it.
- **Working.** `blood check` and the tests of the changed code pass at every commit.
- **Prompt.** Commit each change when it passes. Do not start the next one on top of uncommitted work.
- **Conventional.** Write `type(scope): subject`, in the imperative, in lower case, without a full stop, 72 characters or fewer.
  - Types: `feat`, `fix`, `perf`, `refactor`, `test`, `docs`, `build`, `chore`.
  - Scope: the module or package, such as `ik`, `check`, `raster`, `pivot` or `cli`. Leave it out when a change has no single home.
  - Body: why, and anything a reader could not see in the diff. Mark a break in the scene format or public API with `!` and a `BREAKING CHANGE:` footer.
- Commit only what you wrote. Do not push, and do not rewrite commits that are already on `main`, unless you are asked to.

## Worktrees

Use a worktree when work runs in parallel. Each one has one owner, one topic and one branch.

1. **Create** it from an up-to-date `main`, beside the repository: `git worktree add -b <type>/<topic> ../BloodyMary-<topic> main`.
2. **Finish** it: everything is committed, and its check and tests pass.
3. **Merge** it from the main checkout, one branch at a time: `git merge --no-ff <branch> -m "<type>(<scope>): merge <topic>"`. Then run `blood check` and the merged tests on `main`. Fix a failure before the next merge.
4. **Clean up** at once: confirm that `git branch --merged main` lists the branch and that `git status --short --ignored` in the worktree shows nothing to keep. Then run `git worktree remove <path>`, `git branch -d <branch>` and `git worktree prune`.

Never use `--force` or `-D` to get past a refusal: it means that work is not merged. Before you report a task as done, `git worktree list` shows only the main checkout, or your report says which worktrees remain and why.

## This repository is public

Commit only what a user or a contributor of `bm` needs. Plans for promotion, drafts of posts, private notes, paths and names of private folders stay out of it, also out of commit messages.

## Clean up after yourself

Before you report, delete what you made and no longer need: temp files and folders, test copies, frames, strips, probe scenes, browser tabs and profiles, servers and processes.

- Keep what git holds, what your report names, and generated media that somebody still needs.
- Never delete what you did not make, and never stop a process by a pattern that could match another agent's: only your own process ids.
- A cleanup command names full paths and stops when its folder is missing: `cd <path> && rm ...`, never `cd <path>; rm ...`.
- End the report with one line: what you deleted, how much, what remains and where.

## Reviews

Every milestone is reviewed before anything is built on it. A milestone is a merged feature branch, or a group merged together.

- An agent that did not write the code reads the whole diff and proves each finding with a scene or a command.
- Fix every confirmed finding with one commit and one test each. A finding that is wrong gets an answer with evidence.
- The reviewer then reads the fixes. The milestone is done when no blocker or major finding is open.
- A release needs all of this for its full diff.

## Our own work

- Do not open, copy or translate the source, tests or files of other projects.
- Work expected numbers out ourselves: by hand, from a public standard, or in `engine/golden/reference.py`.
- Choose looks by eye, on strips, and never from another program's defaults.
- Name the standard or the paper in the code when a method is not ours.
