<p align="center">
  <img src="docs/icon.svg" width="96" height="96" alt="Slice icon">
</p>

<h1 align="center">Slice</h1>

<p align="center">
  <b>Stop shipping one giant commit.</b><br>
  Say <i>"git commit and push"</i> and get one clean commit per thing you asked your AI agent to do.
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-green?style=flat-square"></a>
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude%20Code-skill-D97757?style=flat-square">
  <img alt="Conventional Commits" src="https://img.shields.io/badge/commits-conventional-FE5196?style=flat-square">
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#good-to-know">Good to know</a> ·
  <a href="README.th.md">ภาษาไทย</a>
</p>

<p align="center">
  <img src="docs/demo.svg" width="860" alt="Terminal animation: without Slice one commit named update files, with Slice a plan of three commits that are committed and pushed">
</p>

---

## Why Slice

You spend an hour with Claude: add a feature, fix a bug, tweak some styling. Then you say "commit" and everything lands in one commit called `update files`. You can't review it, you can't revert one piece, and the story of your session is gone.

Slice reads your conversation instead. Each request you made becomes its own commit, in the order you asked, holding only what that request changed.

<table>
  <tr>
    <td width="33%" valign="top"><h4>Zero explaining</h4>Just say <code>git commit and push</code>. Slice already knows how to split.</td>
    <td width="33%" valign="top"><h4>Follows your chat</h4>Groups by what you <i>asked for</i>, not by guessing from filenames.</td>
    <td width="33%" valign="top"><h4>Splits inside files</h4>One file touched by two requests? Each hunk is staged separately with <code>git add -p</code>.</td>
  </tr>
  <tr>
    <td valign="top"><h4>Right-sized</h4>Merges a request with its typo fix. About 2 to 8 commits a session, never dozens.</td>
    <td valign="top"><h4>You approve first</h4>See the plan, then answer once. Say "merge 2 and 3" or "split 1" to adjust.</td>
    <td valign="top"><h4>Safe by default</h4>Never force pushes. Never stages <code>.env</code> files or other secrets.</td>
  </tr>
</table>

## How it works

```mermaid
flowchart LR
    A["Your requests<br/>in the chat"] --> B["Match files and<br/>hunks to requests"]
    B --> C["Show the plan<br/>e.g. 3 commits"]
    C --> D{"You approve?"}
    D -- "merge / split" --> C
    D -- yes --> E["git add + commit<br/>in order"]
    E --> F["git push"]
```

One question, then it commits and pushes. That's the whole interaction:

```text
you    ›  git commit and push

claude ›  1. feat(ui): add dark mode toggle     Header.tsx, theme.css
          2. fix(api): handle empty response    api/client.ts
          3. style: tweak button spacing        Button.tsx

          OK to commit these 3 and push?
```

## Install

Slice is a standard [Agent Skill](https://agentskills.io): one `SKILL.md` with `name` and `description`, nothing tool-specific. Clone it into your agent's skills folder:

| Agent | Command |
|---|---|
| Claude Code | `git clone https://github.com/Pug-03/Slice ~/.claude/skills/slice` |
| Codex, GitHub Copilot, Cursor, Gemini CLI | `git clone https://github.com/Pug-03/Slice ~/.agents/skills/slice` |

Restart your agent. Done.

> **Tested on Claude Code.** The other paths come from each tool's skills docs and have not been tested with Slice yet. If one doesn't pick it up, check where your agent looks for skills. Reports welcome.

## Use

Anywhere you have uncommitted work, say any of these:

- `git commit and push`
- `commit`
- `commit รายการแก้`

Only want a commit? Say "commit" and Slice asks before pushing.

## Good to know

- **It reads your chat.** If the conversation was compacted and history is lost, Slice falls back to grouping by the diff and tells you.
- **Later requests can overwrite earlier ones.** A file can only be committed once, in its final state. The plan shows where it landed.
- **Messages are English [Conventional Commits](https://www.conventionalcommits.org/)** (`feat`, `fix`, `style`, `refactor`, ...).

## Contributing

Ideas and issues welcome. The whole skill is one readable file: [`SKILL.md`](SKILL.md).

## License

[MIT](LICENSE)
