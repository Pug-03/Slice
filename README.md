# Slice

A Claude Code skill that turns "git commit and push" into a clean history: **one commit per request you made in the conversation**, instead of one giant commit of everything.

Say you asked Claude to add a dark mode toggle, then fix an API bug, then tweak button spacing. Slice commits them as three commits, in that order, each containing only what that request changed.

## How it works

1. Reads your conversation and lists each request that changed files.
2. Maps changed files (or single hunks, via `git add -p`) to the request that caused them.
3. Shows a compact plan and asks once for approval:

   ```
   1. feat(ui): add dark mode toggle     (Header.tsx, theme.css)
   2. fix(api): handle empty response    (api/client.ts)
   3. style: tweak button spacing        (Button.tsx)
   OK to commit these 3 and push?
   ```
4. Commits in order, then pushes if you asked for "commit and push". Never force pushes.

Related small requests (a request plus its typo fix) are merged, so you typically get 2-8 commits per session rather than dozens. You can answer with edits like "merge 2 and 3" or "split 1".

Commit messages are English [Conventional Commits](https://www.conventionalcommits.org/).

## Install

```bash
git clone https://github.com/Pug-03/Slice ~/.claude/skills/slice
```

Restart Claude Code, then just say:

> git commit and push

## Limits

- It relies on the conversation history. If the chat was compacted and history is lost, it falls back to grouping by the diff and tells you.
- If a later request rewrote what an earlier one added, that file can only be committed once, in its final state. The plan tells you where it landed.
- It never stages secrets such as `.env` files.

## License

MIT
