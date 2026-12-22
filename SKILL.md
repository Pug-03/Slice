---
name: slice
description: Use this skill instead of running git commit yourself whenever the user asks to commit or push, in any wording ("git commit", "git commit and push", "commit and push", "commit", "push", "commit รายการแก้", "save to git") or wraps up a session with uncommitted changes. It splits the work into one commit per request the user made in the conversation, shows the plan for approval, then commits and pushes safely. A bare "git commit and push" is enough; the user never needs to explain how to split.
---

# Slice: one commit per request

The user wants the git history to replay the conversation: every request they made becomes its own commit, in the order given, holding only what that request changed. One "commit everything" commit hides the story and makes review and revert hard.

## Steps

1. **Collect requests.** List each user request that changed files, in order: features, fixes, tweaks, "also add X", corrections. Skip pure questions. Two sources:
   - The conversation itself.
   - The prompt log, if it exists: `$(git rev-parse --absolute-git-dir)/slice/prompts.jsonl` (one JSON object per line with `ts`, `session`, `prompt`). It is written by Slice's optional hook and survives compaction. Several sessions can share one repo, so find yours first: the newest entry is the commit request you are handling right now, and its `session` value is your session. Use only entries with that `session`, and only those newer than the `ts` in `slice/last-run-<session>` next to the log, if that file exists. Changes that no request in your session explains may come from another session: list them under "Leaving out" and ask, rather than committing someone else's work.
   If neither gives a usable history, group by logical change in the diff instead and say so in the plan.
2. **Inspect the tree, overview first.** Start with `git status --porcelain` and `git diff --stat` (plus `git diff --cached --stat` if anything is staged) to see which files changed and by how much. Then read diffs only where you need them, one file at a time with `git diff -- <file>`:
   - Skip reading files whose owner is already clear from the conversation and that belong whole to one request.
   - Never read lockfiles, generated, minified, vendored or binary files in full (`package-lock.json`, `yarn.lock`, `*.min.js`, `dist/`, images); their `--stat` line is enough. Attach each to the request that caused it, usually the one that added the dependency or ran the build, or put it in a `chore:` group.
   - For a very large file diff, read its hunk headers first (`stage_hunks.py list` or `git diff -U0`) before opening the full text.
   This keeps a big session cheap and fast. Also note the branch, its upstream, and `git log -n 20 --format=%s` for the repo's message style. If it is not a repo or has no commits, say so and stop.
3. **Map changes to requests.** Assign each file, or each hunk when one file serves several requests, to the request that caused it. The conversation is the source of truth; the diff verifies it. If a later request rewrote what an earlier one added, the final state can only be committed once: give it to the latest request and say so in the plan.
4. **Show the plan and wait.** Use the compact format below. Mention unassigned changes, files you will leave out, and history you could not reconstruct. Do not commit until the user approves or edits the plan, because a wrong grouping is painful to fix afterwards.
5. **Remember the starting point.** Before the first commit, run `git rev-parse HEAD` and keep the hash, so you can undo.
6. **Commit in order.** For each group, stage exactly that group, check `git diff --cached --stat` matches it, then commit.
   - Whole files: `git add -- <files>`.
   - Part of a file: use the bundled helper rather than `git add -p`, which waits for keyboard answers an agent cannot give reliably:
     ```
     python3 <this skill's folder>/scripts/stage_hunks.py list  <file>
     python3 <this skill's folder>/scripts/stage_hunks.py stage <file> 1 3
     ```
     Numbers come from the latest `list`; list again after each stage, since the rest renumber.
   - Part of a brand-new file (one diff hunk, so `stage` can't split it): `stage_hunks.py lines <file> 1-12 30-41` stages only those lines, numbered as in `cat -n`. Commit, then the rest shows up as an ordinary diff for later groups.
   - Never `git add -A`, `git add .` or `git commit -a`; they collapse everything back into one commit.
7. **Verify.** `git status` should be clean apart from what you meant to leave out. Show `git log --oneline <start>..HEAD`. If the prompt log exists, now write the current Unix time to `slice/last-run-<session>` next to it, so the next run of this session only reads newer prompts. Do this before pushing, so a failed push doesn't skip it.
8. **Push safely** (only when the user asked to push; if they only asked to commit, ask first):
   - No upstream: `git push -u origin <branch>`.
   - Run `git fetch`. If the branch is behind its upstream, `git pull --rebase --autostash` first. On a conflict, stop, run `git rebase --abort`, and tell the user; do not resolve it silently.
   - On `main` or `master` in a repo whose history shows merged pull requests, warn before pushing and offer a new branch instead.
   - If the push is rejected (protected branch, hook), report the reason and offer a branch. Never force push.

## Undo

If the user says the grouping is wrong ("undo", "redo it", "split differently") before pushing, run `git reset --mixed <start hash>`. Their changes stay in the working tree, unstaged; then plan again. After a push, do not rewrite history; offer `git revert` instead.

## Granularity

Aim for commits a reviewer would call "one idea each". Too many tiny commits is noise; too few lumps unrelated work together.

- Merge a request with its immediate fix-ups (typo, "a bit bigger"), and small requests on the same feature.
- Split a request only when it holds clearly separate ideas, such as a feature plus an unrelated fix.
- Keep a follow-up as its own commit when it changes direction or adds something new; the user wants those versions visible.
- Typical session: 2 to 8 commits. Well beyond that, merge again before showing the plan.

**Every-request mode.** If the user asks for it ("every request", "one commit per prompt", "don't merge", "แยกทุกคำสั่ง", "strict"), skip the merging above: each request that still leaves a change in the final diff gets its own commit, even a one-word tweak. A request whose change was fully overwritten later still cannot be committed on its own; say so in the plan. Remember the choice for the rest of the conversation.

## Plan format

Compact, no explanation of the method:

```
1. feat(ui): add dark mode toggle        Header.tsx, theme.css
2. fix(api): handle empty response       api/client.ts (hunks 1-2)
3. style: tweak button spacing           Button.tsx
Leaving out: .env (secret)
```

Then one question: "OK to commit these 3 and push to origin/main?" Accept edits like "merge 2 and 3" or "split 1".

## Message style

Match the repository. If most recent subjects follow Conventional Commits (`type(scope): summary`), use that with types feat, fix, refactor, style, docs, test, chore. Otherwise copy what the history does: prefixes, capitalisation, tense. With no history, use Conventional Commits. Write in English unless the history is clearly in another language. Imperative, under 72 characters, describing what the request did ("add dark mode toggle"), not file names. Add a body only when the why is not obvious.

## Edge cases

- **Secrets** (`.env`, keys, credentials, tokens): never stage them; list them under "Leaving out" and warn.
- **Personal AI notes** (`CLAUDE.local.md` in any folder, `.claude/settings.local.json`, anything matching `*.local.md`): never stage them, same as secrets, even when git shows them. List them under "Leaving out" with the reason "personal notes, stays on this machine". `git status` can collapse a new folder into one line (`?? .claude/`), so list its files with `git ls-files --others --exclude-standard -- <folder>` and stage them by name, never the folder. Offer to add `*.local.md` and `**/.claude/settings.local.json` to `$(git rev-parse --git-common-dir)/info/exclude`, which is local and never pushed; edit `.gitignore` only if the user agrees. Check for tracked or already staged ones with `git ls-files -- '*.local.md' ':(glob)**/.claude/settings.local.json'`; if it prints any, warn the user and ask before doing anything with them. Never run `git rm --cached` without asking.
- **Changes from no request** (formatter noise, generated files, lockfile churn): a separate `chore:` commit, or ask whether to leave them out.
- **Binary files:** whole file only; `stage_hunks.py` refuses them.
- **Already-staged changes when you start:** include them in the plan; ask if their grouping is unclear.
- **Pre-commit hook fails:** fix the cause and commit again; never `--no-verify`.
- **Detached HEAD or a rebase/merge in progress:** stop and tell the user.
