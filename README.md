# Fast Forward

**Bring the work you were about to do. Leave with the part that still matters.**

This is the v8 preview. One on-demand skill for study, engineering and decisions. The [v7 release](https://github.com/aidenlim26/fast-forward/tree/v7) remains available.

## Try it

[Open the complete instructions](dist/fast-forward.md) and attach the file to a fresh chat. Ask “Use Fast Forward for this task” and add the messy version of your plan. For an app that takes skill uploads, use the [standard ZIP](dist/fast-forward.zip).

For a quick comparison, copy this 39-word prompt and add your task. It came close to the full skill in our [follow-up tests](tests/README.md) and omits the ten detailed guides.

```text
Start with one
sentence telling me
what to do and the
fact that makes it
worthwhile. Cut
unnecessary steps,
do the useful work
now and say when to
stop. If I request
a specific output,
give me only that.
```

### What that looks like

> We invited 50 students. We need 30 to run the event. We have 28 confirmed and six others told me informally they’d come. I've got another meeting in five minutes. Do I need to chase everyone?

**Ask the six informal yeses to confirm and stop chasing once two reply yes.** *Dependency elimination*

> Thanks for saying you can come. Could you reply “Yes” on the invitation so we can count you towards the 30 we need?

If you’re still short after the meeting, follow up with the wider group. Keep the event unconfirmed until the count reaches 30.

[More examples](docs/examples.md) · [What changed in comparison with ordinary chat](tests/README.md)

## Install once

In a checkout of this preview, use the local skill folder with Node.js installed.

```sh
npx skills add . --skill fast-forward
```

Choose your assistant. Use `$fast-forward` in Codex or `/fast-forward` in Claude Code, followed by the task. For a manual setup, see [other apps, updates and removal](docs/install.md). The default GitHub branch and the public marketplace may still serve an earlier release.

## What it does

Like [Strategy Frameworks’ `/think`](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md), Fast Forward chooses a method from the problem and combines methods only when that changes the result. For planning it puts a decision and its reason in the first sentence, names the main technique once and does the useful work. Ask for a typo fix and you should get the corrected text. There is no checklist to fill out.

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
| Which combination covers everything with the least effort? | [Weighted set cover](skills/fast-forward/references/weighted-set-cover.md) |

## Context and limits

The skill uses the conversation and materials you supply. If an authorised Obsidian vault is already connected, it can read a relevant passage when that would change the answer. It needs no vault, account connection or background service. You can exclude sources in ordinary language.

The skill contains text only and collects no ratings or activity. Your AI provider controls tool access and data handling. Codex and Claude Code support explicit activation. Other apps may select skills automatically.

In a small [comparison](tests/README.md), the clearest difference was how quickly the first sentence conveyed the decision. The full answers often reached the same conclusion. The benefit to look for is a worthwhile change in what you do next. Our [tests](tests/README.md) measure specific behaviours. We do not have a measured time saving or a verified 95% real-world success rate.

[How the methods work](docs/productivity.md) · [Design decisions](docs/decisions.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT licence](LICENSE)
