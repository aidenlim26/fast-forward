# Fast Forward

**Get past “where do I start?” with the first piece of work already done.**

Give your AI assistant the problem as it stands. A half-written brief, a failed check or the question you keep missing is enough. Fast Forward chooses a way through it and starts there. One skill, invoked when you want it.

> **You** — I have to present in ten minutes. The workbook says 32 sign-ups, my slide says 32 attendees and the sign-in sheet has 25 names. I still need the slide and a line to say out loud.
>
> **Fast Forward** — **Change “32 attendees” to “32 sign-ups” before you rehearse. Only 25 people signed in.** *Change impact analysis*
>
> **Slide** — 32 registered · 25 signed in
>
> **Say** — “We had 32 registrations and recorded 25 people at the door.”

That answer preserves both obligations. It also avoids claiming that everyone who signed in had registered.

## Try it

**See a result before installing** — [Download three examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip). Unzip, open `deadline.html` in a browser and change the build from 19 to 22 minutes. The final deadline still looks possible. What happens to the review?

The other two examples let you repeat just the questions you missed and test when a template pays for itself. These files run offline. Edits last for the current tab.

**In a chat** — [Open the full instructions](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md). Copy the text or attach the file, then ask “Use Fast Forward” with a real task. For custom skill uploads, [download the ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip).

**In a coding assistant** — Install once with [the Skills CLI](https://github.com/vercel-labs/skills). Choose your assistant when asked.

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

Use `$fast-forward` in Codex or `/fast-forward` in Claude Code followed by your task. [Manual installation, other assistants and updates](docs/install.md)

### Try a shorter prompt first

This 39-word alternative did well in a [comparison](tests/README.md). Paste it above the same task in a fresh chat to see whether the extra guidance helps you.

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

## When to use it

- **Studying** — “I can follow the answer key and still freeze on a new question.” Get one different example and a turn to try it yourself.
- **Building** — “I was halfway through debugging this when I got pulled away.” Get the next check and how to interpret its result.
- **Leading** — “The brief changed and I need to tell three people different things.” Get the changes applied once and the messages ready for each person.

[More examples](docs/examples.md) · [How we compare with regular chat](tests/README.md)

## How it works

Like [Strategy Frameworks’ `/think`](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md), Fast Forward matches the problem to a method, combines methods only when useful and returns one answer. The method changes what you get. A rehearsal starts with a real question. A deadline problem produces a feasible order or identifies the conflict. Ask for a spelling correction and you just get the correction.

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
| I know the rule. How do I apply it? | [Worked-example fading](skills/fast-forward/references/worked-example-fading.md) |
| Where was I when I stopped? | [Task resumption](skills/fast-forward/references/task-resumption.md) |

Where local calculations are available, the [plan checker](skills/fast-forward/references/solve.md) compares up to nine required tasks or sixteen overlapping activities. It distinguishes a late finish from a missed review window. [See the actual comparisons](tests/README.md).

## Context and limits

Start with the conversation and material you supply. If an authorised Obsidian vault is already connected, Fast Forward can use relevant passages when they change the answer. No vault or background service is required. You can exclude sources in ordinary language.

Assistants with file tools can create an optional offline worksheet. It includes the supplied data and any answers. The text version can give a formula, a rehearsal or a cutoff in chat. [How files work](docs/install.md)

The skill collects no ratings or activity. Your AI provider controls tool access and data handling. Codex and Claude Code support explicit activation. Other apps can select skills automatically.

The [comparisons](tests/README.md) include wins, ties and failures. They test synthetic tasks. We have no measured time saving or verified 95% usefulness rate among real users.

[Research](docs/productivity.md) · [Design decisions](docs/decisions.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT licence](LICENSE)
