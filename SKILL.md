---
name: slice
description: Commit and push the working tree as a series of commits, one per request the user made in this conversation, instead of one big commit. Use whenever the user says "git commit", "git commit and push", "commit and push", "commit", "push", "commit รายการแก้", "save to git", or wraps up a session with uncommitted changes. A bare "git commit and push" is enough; the user does not need to explain how to split commits, this skill already knows.
---

# Commit by request

The user wants the git history to replay the conversation: every request they gave becomes its own commit, in the order given, containing only what that request changed. A single "commit everything" commit hides the story and makes revert/review hard.

## Steps

1. **Collect requests.** Walk the conversation from the start and list each distinct user request that changed files (new feature, fix, tweak, "also add X", follow-up corrections). Skip pure questions. A follow-up that adjusts an earlier request (e.g. "make it blue instead") is its own entry; it was a separate instruction, and the user wants every version kept.
2. **Inspect the tree.** Run `git status` and `git diff` (plus untracked files). If the repo has no commits or isn't a repo, say so and stop.
3. **Map changes to requests.** Assign each file, or each hunk when one file serves several requests, to the request that caused it. Use the conversation as the source of truth and the diff to verify. If a later request rewrote what an earlier one added, the file's final state can only be committed once: attach it to the latest request and say so in the plan.
4. **Show the plan and wait for confirmation.** Print a numbered list: commit message, files (or hunks) in each. Mention any unassigned changes and any history you could not reconstruct (e.g. the conversation was compacted). Do not commit until the user approves or edits the plan. Wrong grouping is painful to undo, so this check is mandatory.
5. **Commit in order.** For each group: `git add <files>` or `git add -p` for partial files, check `git diff --cached` matches the group, then commit. Never use `git add -A` or `git commit -a` across groups, since that collapses everything back into one commit.
6. **Verify.** Finish with `git status` (should be clean, or list leftovers) and `git log --oneline` for the new commits.
7. **Push.** The user asked for "commit and push", so push is part of the one confirmation in step 4: when they approve the plan, commit then push. If they only asked to commit, ask before pushing. Never force push.

## Granularity

Aim for commits a reviewer would call "one idea each". Too many tiny commits is noise; too few lumps unrelated work together.

- Merge requests that are really one idea: a request plus its immediate typo/tweak fix-ups, or several small requests touching the same feature, become one commit.
- Split a request only when it contains clearly separate ideas (e.g. a feature plus an unrelated bug fix).
- Keep a follow-up as its own commit when it changes direction or adds something meaningfully new, since the user wants those versions visible.
- Typical session: roughly 2-8 commits. If the plan goes well beyond that, re-merge before showing it.

## Output of the plan

Keep the plan compact so the user can approve at a glance. No explanation of the method, just the list:

```
1. feat(ui): add dark mode toggle        (Header.tsx, theme.css)
2. fix(api): handle empty response       (api/client.ts)
3. style: tweak button spacing           (Button.tsx)
Push to origin/main after? 
```

Then ask one question: "OK to commit these 3 and push?" Accept edits like "merge 2 and 3" or "split 1".

## Message format

English, Conventional Commits: `type(scope): summary`, imperative, under 72 characters. Types: feat, fix, refactor, style, docs, test, chore. Add a short body only if the why is not obvious. Phrase the summary from what the request did ("add dark mode toggle"), not from the file names.

## Edge cases

- **Conversation history unavailable or too fuzzy:** fall back to grouping by logical change in the diff, and tell the user you did.
- **Changes that belong to no request** (formatter noise, generated files): put in a separate `chore:` commit, or ask whether to leave them out.
- **Secrets** (`.env`, credentials, keys): never stage; warn the user.
- **Pre-commit hook fails:** fix the issue and make a new commit; do not skip hooks.
