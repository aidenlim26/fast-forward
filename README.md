# Fast Forward

**Bring the work you're stuck on. Get the first useful part done.**

Fast Forward is one on-demand AI skill for students, engineers and project leads. It starts with the part you can do now, keeps your commitments intact and can leave you something you can use after you close the chat.

> **You** — After every workshop I add up the attendance by hand. I need one sentence for the team with turnout and any session below 80%. Design 18/20, Policy 8/10, Robotics 15/24.
>
> **Fast Forward** — Overall turnout was **76%** (41 of 54 booked), and only **Robotics** fell below 80% (15 of 24, or 62.5%).
>
> [Get the offline calculator in the examples ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip) · `turnout.html`

Both ordinary chat and Fast Forward got the answer. In [this trial](tests/README.md), Fast Forward also made a small file. Next week, paste the new rows and copy the new sentence. If you only want a sentence, that's all you should get.

<details>
<summary>See the result with next week's numbers</summary>

![Workshop calculator with two new rows, 15 out of 21 attending and only Team B below the target](docs/turnout.png)

</details>

## Try it

**[Download the examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip)** · **[Download the skill](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip)** · **[Use in a chat](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md)**

Unzip the examples and open `turnout.html`. Replace its rows with these two.

```
Team A | 8 | 10
Team B | 7 | 11
```

You should get **71%** and **Team B only**. Exactly 80% is fine. You can also try these two files from the same folder.

- **Studying** — Open `practice.html`. Try the first question, reveal the answer and choose “Retry this one”. Mark the others correct. Save the missed question and open the new file. You can also paste your own two-column list.
- **Building** — Open `deadline.html`. Set “Resume at” to 14:22 and tick the first three steps. The review must start by 14:23. Try 14:24. Can you spot the missed handoff before you promise delivery? Choose “Copy as text” for just the remaining plan.

[See all eight examples](docs/examples.md)

**In a chat** — Attach the Markdown file or paste its contents. Ask “Use Fast Forward” with a task. For assistants that accept custom skills, upload the skill ZIP once.

**In a coding assistant** — Install once with [the Skills CLI](https://github.com/vercel-labs/skills). Choose your assistant when asked.

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

Use `$fast-forward` in Codex or `/fast-forward` in Claude Code followed by your task. [Manual installation, other assistants and updates](docs/install.md)

### How does it compare with regular chat?

In a [small simulation](tests/README.md), all four approaches answered the 20 initial requests. We changed the inputs on 11 tasks and tried using just the first reply. Ordinary chat handled **1**, a general productivity prompt **2**, Fast Forward v16 **9** and a prompt written specifically for reuse **9**. We wrote that last prompt after seeing the first results.

A fresh run of the **v18 download** handled **8 of 11**. We did not rerun the other conditions. One model family had access to file tools throughout. Separate checks on one-off decisions ended in a tie. The tests cannot tell you how much time you personally will save.

For a recurring job, try the 36-word prompt from the test in any chat.

> Do the task now. If this keeps coming up, give me the simplest way to handle the next batch without AI, in the format I already use. Test it on changed inputs. Skip extras for one-offs.

Install the skill if you want the assistant to choose between a reusable tool, a focused exercise, a checked plan or just the finished answer.

<details>
<summary>Try the original 39-word prompt without installing anything</summary>

Paste this above your task in a fresh chat.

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

</details>

## When to use it

- **Studying** — “I can follow the answer key and still freeze on a new question.” Get one different example and a turn to try it yourself.
- **Building** — “I was halfway through debugging this when I got pulled away.” Get the next check and how to interpret its result.
- **Leading** — “The brief changed and I need to tell three people different things.” Get the changes applied once and the messages ready for each person.

[More examples](docs/examples.md) · [How we compare with regular chat](tests/README.md)

## How it works

Like [Strategy Frameworks’ `/think`](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md), Fast Forward matches the problem to a method, combines methods only when useful and returns one answer. The method changes what you get. A rehearsal starts with a real question. A deadline problem produces a feasible order or identifies the conflict. Ask for a spelling correction and you just get the correction.

| When you're thinking… | Method |
| --- | --- |
| Which requirements came from the brief? | [Constraint elimination](skills/fast-forward/references/constraint-elimination.md) |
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
| How do I avoid rebuilding this every week? | [Standard work](skills/fast-forward/references/standard-work.md) |
| What can I decide before the numbers are final? | [Sensitivity analysis](skills/fast-forward/references/sensitivity-analysis.md) |

Where local calculations are available, the [plan checker](skills/fast-forward/references/solve.md) compares up to nine required tasks or sixteen overlapping activities. It also checks which choice wins at each possible group size, even when costs jump in batches. [See the actual comparisons](tests/README.md).

## Context and limits

Start with the conversation and material you supply. If an authorised Obsidian vault is already connected, Fast Forward can use relevant passages when they change the answer. No vault or background service is required. You can exclude sources in ordinary language.

Assistants with file tools can create an offline worksheet with the relevant inputs and answer keys. You decide whether to save a copy. Keep the contents private when they include personal material. The text version can give a formula, a rehearsal or a cutoff in chat. [How files work](docs/install.md)

The skill collects no ratings or activity. Your AI provider controls tool access and data handling. Codex and Claude Code support explicit activation. Other apps can select skills automatically.

The [comparisons](tests/README.md) include wins, ties and failures. They test synthetic tasks. We have no measured time saving or verified 95% usefulness rate among real users.

[Research](docs/productivity.md) · [Design decisions](docs/decisions.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT licence](LICENSE)
