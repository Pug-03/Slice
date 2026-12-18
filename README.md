<div align="center">

# 🍕 Slice

**Stop shipping one giant commit.**<br>
Slice turns *"git commit and push"* into a clean history: one commit per thing you asked Claude to do.

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-skill-D97757.svg)](https://claude.com/claude-code)
[![Conventional Commits](https://img.shields.io/badge/commits-conventional-FE5196.svg)](https://www.conventionalcommits.org/)

</div>

---

## The problem

You spend an hour with Claude: add a feature, fix a bug, tweak some styling. Then you say "commit" and get this:

```text
a1b2c3d  update files
```

Impossible to review. Impossible to revert one piece. The story of your session is gone.

## The fix

Say the same thing with Slice installed:

```text
e4f5a6b  style: tweak button spacing
9c8d7e6  fix(api): handle empty response
3b2a1f0  feat(ui): add dark mode toggle
```

Same code. Three commits, in the order you asked, each holding only what that request changed.

## See it work

```text
you    ›  git commit and push

claude ›  1. feat(ui): add dark mode toggle     Header.tsx, theme.css
          2. fix(api): handle empty response    api/client.ts
          3. style: tweak button spacing        Button.tsx

          OK to commit these 3 and push?

you    ›  merge 2 and 3
you    ›  ok
```

One question, then it commits and pushes. That's the whole interaction.

## Why you'll like it

|  |  |
|---|---|
| **Zero explaining** | Just say `git commit and push`. Slice already knows how to split. |
| **Follows your conversation** | Groups by what you *asked for*, not by guessing from filenames. |
| **Splits inside files** | One file touched by two requests? Slice stages each hunk separately with `git add -p`. |
| **Right-sized** | Merges a request with its typo fix. Typically 2 to 8 commits a session, never dozens. |
| **You stay in control** | See the plan first. Say "merge 2 and 3" or "split 1" to adjust. |
| **Safe** | Never force pushes. Never stages `.env` or other secrets. |

## Install

```bash
git clone https://github.com/Pug-03/Slice ~/.claude/skills/slice
```

Restart Claude Code. Done.

## Use

Anywhere you have uncommitted work, say any of these:

- `git commit and push`
- `commit`
- `commit รายการแก้`

Commit only? Say "commit" and Slice asks before pushing.

## Good to know

- **It reads your chat.** If the conversation was compacted and history is lost, Slice falls back to grouping by the diff and tells you.
- **Later requests can overwrite earlier ones.** A file can only be committed once, in its final state. The plan shows where it landed.
- **Messages are English Conventional Commits** (`feat`, `fix`, `style`, `refactor`, ...).

## Contributing

Ideas and issues welcome. The whole skill is a single readable file: [`SKILL.md`](SKILL.md).

## License

[MIT](LICENSE)
