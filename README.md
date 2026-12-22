<p align="center">
  <img src="docs/icon.svg" width="96" height="96" alt="Slice icon">
</p>

<h1 align="center">Slice</h1>

<p align="center">
  <b>Stop shipping one giant commit.</b><br>
  Say <i>"git commit and push"</i> and get one clean commit per thing you asked your AI agent to do.
</p>

<p align="center">
  <a href="https://github.com/Pug-03/Slice/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Pug-03/Slice/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/Pug-03/Slice/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/Pug-03/Slice?style=flat-square&color=52525b"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-green?style=flat-square"></a>
  <img alt="Conventional Commits" src="https://img.shields.io/badge/commits-conventional-FE5196?style=flat-square">
</p>

<p align="center">
  <sub>Works with</sub><br>
  <img alt="Claude Code: tested" src="https://img.shields.io/badge/Claude%20Code-tested-2ea043?style=flat-square">
  <img alt="Codex: tested, needs one AGENTS.md line" src="https://img.shields.io/badge/Codex-tested%20%C2%B7%20one--line%20setup-dfb317?style=flat-square">
  <img alt="GitHub Copilot: should work" src="https://img.shields.io/badge/GitHub%20Copilot-should%20work-52525b?style=flat-square">
  <img alt="Cursor: should work" src="https://img.shields.io/badge/Cursor-should%20work-52525b?style=flat-square">
  <img alt="Gemini CLI: should work" src="https://img.shields.io/badge/Gemini%20CLI-should%20work-52525b?style=flat-square"><br>
  <sub>and any agent that supports <a href="https://agentskills.io">Agent Skills</a></sub>
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#undo">Undo</a> ·
  <a href="#good-to-know">Good to know</a>
</p>

<p align="center">
  <img src="docs/demo.svg" width="860" alt="Terminal animation: without Slice one commit named update files; with Slice, a real Claude Code session where three requests become a two-commit plan, index.html is split by hunk, then committed and pushed">
  <br>
  <sub>The "with Slice" half replays a real Claude Code test session: the plan, hashes and result are its actual output; prompts are shortened.</sub>
</p>

---

## Why Slice

You spend an hour with your AI agent: add a feature, fix a bug, tweak some styling. Then you say "commit" and everything lands in one commit called `update files`. You can't review it, you can't revert one piece, and the story of your session is gone.

Slice reads your conversation instead. Each request you made becomes its own commit, in the order you asked, holding only what that request changed.

<table>
  <tr>
    <td width="33%" valign="top"><h4>Zero explaining</h4>Just say <code>git commit and push</code>. Slice already knows how to split.</td>
    <td width="33%" valign="top"><h4>Follows your chat</h4>Groups by what you <i>asked for</i>, not by guessing from filenames.</td>
    <td width="33%" valign="top"><h4>Splits inside files</h4>One file touched by two requests? A bundled helper stages each hunk separately, no interactive <code>git add -p</code> needed.</td>
  </tr>
  <tr>
    <td valign="top"><h4>Fits your repo</h4>Copies your history's message style. Conventional Commits only when the repo uses them or has no history.</td>
    <td valign="top"><h4>You approve first</h4>See the plan, then answer once. Say "merge 2 and 3" or "split 1" to adjust.</td>
    <td valign="top"><h4>Safe by default</h4>Never force pushes or stages secrets. Rebases if the remote moved, warns before pushing to <code>main</code>, and says "undo" to reset a bad split.</td>
  </tr>
</table>

## How it works

<p align="center">
  <img src="docs/flow.svg" width="860" alt="How Slice works: your requests in the chat, match files and hunks, show the plan, you approve or ask to merge or split, commit in order, push safely">
</p>

One question, then it commits and pushes. That's the whole interaction:

```text
you    ›  git commit and push

claude ›  1. feat(ui): add dark mode toggle     Header.tsx, theme.css
          2. fix(api): handle empty response    api/client.ts
          3. style: tweak button spacing        Button.tsx

          OK to commit these 3 and push?
```

## Install

Three steps, about a minute. Slice is a standard [Agent Skill](https://agentskills.io): one `SKILL.md` with `name` and `description`, nothing tool-specific.

<p align="center">
  <img src="docs/steps.svg" width="860" alt="Three install steps: 1 clone Slice into the skills folder, 2 restart your agent, 3 say git commit and push">
</p>

### 1. Clone it into your agent's skills folder

<p align="center">
  <img src="docs/install.svg" width="860" alt="Terminal animation of installing Slice: git clone into the skills folder, list the files, restart the agent, then say git commit and push">
</p>

Pick the line for your agent:

| Agent | Status | Command |
|---|---|---|
| **Claude Code** | Tested | `git clone https://github.com/Pug-03/Slice ~/.claude/skills/slice` |
| **Codex** | Tested, needs one line in `AGENTS.md` (below) | `git clone https://github.com/Pug-03/Slice ~/.agents/skills/slice` |
| **GitHub Copilot** | Should work, untested | same as Codex |
| **Cursor** | Should work, untested | same as Codex |
| **Gemini CLI** | Should work, untested | same as Codex |

**Codex setup:** Codex loads Slice but, in my tests, didn't pick it for a bare "git commit and push" on its own (0 of 3 runs). Add this line to `~/.codex/AGENTS.md` (or your project's `AGENTS.md`) and it did (2 of 2 runs):

```markdown
When the user asks to commit or push in any wording, use the `slice` skill instead of running git commit yourself.
```

You can also call it directly with `$slice git commit and push`. A fresh `codex exec` run has no earlier chat to read, so Slice groups by the diff there and says so.

"Should work" means the tool documents support for the `SKILL.md` standard and reads `~/.agents/skills/`. Skill folders differ between tools and versions, so if your agent doesn't pick Slice up, check where it looks for skills. Test results and reports are welcome.

<details>
<summary>Other installer: <code>npx skills</code> (third-party, untested)</summary>

<br>

[skills.sh](https://skills.sh) by Vercel installs Agent Skills from GitHub for many agents. Slice hasn't been tested with it yet:

```bash
npx skills add Pug-03/Slice -g
```

</details>

### 2. Restart your agent

Open a new session so it loads the skill. Slice needs an agent that can see your conversation and run `git`.

### 3. Say it

In any repo with uncommitted changes, type `git commit and push`. See [Use](#use).

**Update later:** `git -C ~/.claude/skills/slice pull` (use your agent's folder). **Uninstall:** delete the `slice` folder.

## Use

Anywhere you have uncommitted work, say any of these:

- `git commit and push`
- `commit`
- `commit รายการแก้`

Only want a commit? Say "commit" and Slice asks before pushing.

**Every-request mode.** By default Slice merges tiny follow-ups ("make it blue") into the request they belong to. Want every single request as its own commit? Say `git commit and push every request` (or `แยกทุกคำสั่ง`). Slice remembers it for the rest of the conversation.

## Undo

Grouping looks wrong after the commits? Say **"undo"** before pushing. Slice resets to where it started (`git reset --mixed`), your changes stay in the working tree, and it plans again. After a push it offers `git revert` instead of rewriting history.

## Optional: never lose your request history (Claude Code)

Slice reads your conversation to know what you asked. In a long session that gets compacted, the early requests can vanish. Turn on the bundled hook and every prompt you send inside a git repo is saved to `.git/slice/prompts.jsonl`, which lives inside `.git`, so it is never committed or pushed.

Add this to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [{ "type": "command", "command": "python3 ~/.claude/skills/slice/hooks/log_prompt.py" }] }
    ]
  }
}
```

The hook prints nothing and always exits successfully, so it can't block a prompt. Note that it stores your prompts as plain text on your disk. Delete `.git/slice/` any time to clear it.

## Good to know

- **It reads your chat.** If history is lost and the optional hook is off, Slice falls back to grouping by the diff and tells you.
- **Later requests can overwrite earlier ones.** A file can only be committed once, in its final state. The plan shows where it landed.
- **Personal AI notes stay on your machine.** Slice never commits `CLAUDE.local.md`, `.claude/settings.local.json` or any `*.local.md`, and asks first if git already tracks one.
- **Messages match your repo.** English [Conventional Commits](https://www.conventionalcommits.org/) by default; otherwise the style your history already uses.
- **Closing the chat?** [Relay](https://github.com/Pug-03/Relay), Slice's sibling, saves what the next Claude Code chat needs to `CLAUDE.local.md`, which Slice never commits.
- **Needs `python3`** for the hunk helper. Most macOS and Linux machines have it.

## Contributing

Ideas and issues welcome. The skill itself is one readable file, [`SKILL.md`](SKILL.md). Run the tests with `python3 -m unittest discover -s tests`. See the [CHANGELOG](CHANGELOG.md).

## License

[MIT](LICENSE)

---

<p align="center"><sub>© 2026 <a href="https://github.com/Pug-03">Pug-03</a> · Slice is open source under the <a href="LICENSE">MIT License</a>.</sub></p>
