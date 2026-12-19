# Fast Forward

**Find the work you can skip, reuse or start first.** One on-demand AI skill for students, engineers and people making decisions.

## Try it

Copy this short preview into an AI chat and add a real task underneath. No installation needed.

```text
Help me finish this with less work.
Keep every real requirement. Reuse what's done.
If a fact changed, trace what else it affects.
If time is tight, overlap only independent work.
Count setup, review and work I pass to others.
If I’m practising, let me try before you explain.
Do the useful part now. Skip unnecessary advice.
```

**Want the full skill?** [Open the single file](dist/fast-forward.md) and copy its raw text or attach it to a compatible chat. Ask “Use Fast Forward for this task” and add your request. You can also [download the ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip) for an app that accepts skill uploads.

### A 55-minute deadline

> I have 55 minutes to submit a project. My write-up needs 35 minutes. My finished video takes five minutes to start uploading, then 20 minutes unattended. I need ten minutes to check both and submit. Can I write first?

**Start the upload first.** Write while it runs. You’ll finish writing at minute 40 and submitting at minute 50, with five minutes left. Writing first takes 70 minutes.

The answer changes if the upload depends on the write-up. Fast Forward checks what can actually overlap.

[Try a study, engineering or team example](docs/examples.md) · [See the test results](tests/README.md)

## Install once

For coding assistants, run this in your project with Node.js installed.

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

Choose your assistant, then type `$fast-forward` in Codex or `/fast-forward` in Claude Code followed by the task. Use `-g` for a personal install.

**Already in Claude Code?** You can use this command instead.

```text
/plugin install fast-forward --marketplace aidenlim26/fast-forward
```

[Other apps, updates and removal](docs/install.md)

## What it does

Like [Strategy Frameworks’ `/think`](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md), Fast Forward chooses a method from the problem and combines methods only when that changes the result. Ask for a typo fix and you should get the corrected text. There is no checklist to fill out.

| When you're thinking… | Method |
| --- | --- |
| Do I really have to do this? | [Constraint elimination](skills/fast-forward/references/constraint-elimination.md) |
| Can I start before someone replies? | [Dependency elimination](skills/fast-forward/references/dependency-elimination.md) |
| Which part do I still need to practise? | [Knowledge compression](skills/fast-forward/references/knowledge-compression.md) |
| Do they actually need a dashboard? | [Outcome substitution](skills/fast-forward/references/outcome-substitution.md) |
| Can I do this once for two audiences? | [Work consolidation](skills/fast-forward/references/work-consolidation.md) |
| Will this automation ever pay off? | [Premature optimisation detection](skills/fast-forward/references/premature-optimisation.md) |
| Is this ready to submit? | [Stopping criteria](skills/fast-forward/references/stopping-criteria.md) |
| What has to happen first to hit the deadline? | [Critical path analysis](skills/fast-forward/references/critical-path-analysis.md) |
| What else changes if this figure changes? | [Change impact analysis](skills/fast-forward/references/change-impact-analysis.md) |

## Context and limits

The skill uses the conversation and materials you supply. If an authorised Obsidian vault is already connected, it can read a relevant passage when that would change the answer. It needs no vault, account connection or background service. You can exclude sources in ordinary language.

The skill contains text only and collects no ratings or activity. Your AI provider controls tool access and data handling. Codex and Claude Code support explicit activation. Other apps may select skills automatically.

A capable assistant can often reach the same answer on its own. The benefit to look for is a worthwhile change in what you do next. Our [tests](tests/README.md) measure specific behaviours. We do not have a measured time saving or a verified 95% real-world success rate.

[How the methods work](docs/productivity.md) · [Design decisions](docs/decisions.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT licence](LICENSE)
