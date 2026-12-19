# Fast Forward

**Cut unnecessary work without compromising the result.**

Fast Forward is an on-demand AI skill for engineers, product teams, students and anyone who turns analysis into decisions. Give it the task you're facing. It looks for work you can safely skip, reuse or defer, then helps you finish what's left.

> **You**<br>
> I have 20 minutes to revise. I keep getting reverse percentages wrong, and the whole mixed worksheet is due tomorrow. What should I do?
>
> **Fast Forward**<br>
> Start with two reverse-percentage questions from the worksheet, one increase and one decrease. Identify which value represents 100%, solve each without hints and check by applying the change. If both work, continue the worksheet. If you miss one, review just the step where you chose the starting value. Skip the extra drills.

The worksheet doubles as the diagnostic. You still finish the required work.

## Get started

With Node.js installed, run this in your project and choose your assistant when prompted.

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

Then type `$fast-forward` in Codex or `/fast-forward` in Claude Code, followed by your task. One request is enough. There's no setup questionnaire, mode selection or required notes app.

For the Claude Code marketplace, use this instead.

```text
/plugin install fast-forward --marketplace aidenlim26/fast-forward
```

**Prefer a download?** Get the [skill ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip) for Codex or supported skill uploads, or the [Claude Code ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward-claude-code.zip). For a chat without skill support, [open the single-file version](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md) and paste it alongside your task.

See [installation by assistant](docs/install.md) for ChatGPT, Claude, Gemini, GitHub Copilot, Cursor, OpenCode and other clients. Use one installation method per app.

## When to call it

| Situation | Example prompt |
| --- | --- |
| Engineering | `$fast-forward Our CLI already imports data. I have 90 minutes to prove a new schema works. What should I demo?` |
| Studying | `$fast-forward The bibliography is due Friday and my outline on Monday needs three citations. I have page-numbered notes. Help me start.` |
| Decisions | `$fast-forward We can open in May or June, but the licence starts in June. Finance answers next week. What can the team decide now?` |

Straightforward work should stay straightforward. Ask for a typo fix and you should get the corrected sentence. If every step is mandatory, the skill should say so.

## Seven techniques, one skill

Inspired by [Strategy Frameworks](https://github.com/ironyjk/strategy-frameworks), Fast Forward picks one relevant method, adds another only when it changes a separate action, and returns one useful answer. It can also choose none.

| Technique | Question it answers |
| --- | --- |
| [Constraint elimination](skills/fast-forward/references/constraint-elimination.md) | Which apparent requirement did we impose on ourselves? |
| [Dependency elimination](skills/fast-forward/references/dependency-elimination.md) | Which decision could remove an entire branch of work? |
| [Knowledge compression](skills/fast-forward/references/knowledge-compression.md) | What can I already do without help? |
| [Outcome substitution](skills/fast-forward/references/outcome-substitution.md) | Can a simpler method achieve the same accepted outcome? |
| [Work consolidation](skills/fast-forward/references/work-consolidation.md) | Which obligations can share a deliverable or preparation? |
| [Premature optimisation detection](skills/fast-forward/references/premature-optimisation.md) | What should we learn before investing more? |
| [Stopping criteria](skills/fast-forward/references/stopping-criteria.md) | What would another pass actually improve? |

## Context and limits

The skill starts with your conversation and supplied material. If one authorised Obsidian vault is already connected and past work could change the decision, it can check a relevant passage. You can set limits in everyday language. The skill never needs to create a connection.

The downloads contain text only. Your assistant controls retrieval, permissions and data handling. Codex and Claude Code support explicit invocation settings. Other hosts may still select a skill automatically. For strict control, use the single-file version only in the chats where you want it.

A capable assistant can make the same suggestions without this skill. The value is having the checks ready when you need them. [Research and design](docs/decisions.md) explains the methods and [evaluation](tests/README.md) covers the trials, limitations and how to reproduce the checks.

[MIT licence](LICENSE) · [Version history](https://github.com/aidenlim26/fast-forward/tags)
