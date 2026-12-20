# Fast Forward

**Fast Forward is an AI skill that selects the best fit from 18 productivity techniques to help you plan a new task.**

Tell Fast Forward what you need to finish, what you’ve done and what’s getting in the way. It recommends where to start, explains why and gets the first step underway.

[Use in a chat](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md) · [Download the skill](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip) · [Installation guide](docs/install.md) · [All 18 techniques](https://github.com/aidenlim26/fast-forward#when-to-use-it)

## Try it

**In a chat** — Save the [Markdown file](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md) and attach it to a conversation, or paste its contents. Start your request with “Use Fast Forward”. Here’s an example you can copy.

```
Use Fast Forward. I have two hours
to prepare a workshop on spotting
misleading AI summaries.
I need slides, a live demo and
an exercise for students.
Where should I start?
```

**Example response**

> **Fast Forward · Work consolidation**<br>
> **Write the exercise first.** Use the same two sentences for the slide, the exercise and the demo.
>
> Put this example on your opening slide.
>
> - **Original** — “Students who slept longer scored higher.”
> - **AI summary** — “Sleeping longer improved students’ scores.”
>
> Ask students which word turns a link into a claim about cause and effect. Give them a minute to rewrite the summary. For the live demo, ask AI to rewrite it too. Compare the answers. Does either still imply that sleep *caused* the higher scores?

**In Codex or Claude Code** — Install once with the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

Start with `$fast-forward` in Codex or `/fast-forward` in Claude Code, followed by your task. For custom skill uploads, use the [skill ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip). [Setup for ChatGPT, Claude, Gemini and other assistants](docs/install.md)

<details>
<summary>Short preview for chats with limited space</summary>

Paste this above your task to try the response style. This preview omits the 18 technique guides.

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

## How it works

Fast Forward matches your main obstacle to one of **18 techniques**. It names the method at the top of the reply and adds a second only if it changes what you should do.

The same workshop can call for different approaches.

- **Three things to prepare?** Work consolidation finds one exercise you can build them around.
- **Waiting for the room booking?** Dependency elimination drafts the question to send and identifies what you can prepare in either room.
- **A reviewer leaves at noon?** Critical path analysis works backwards to find the latest time to send the draft.

For a simple correction or a request for just the finished draft, expect a direct answer. The skill follows the selection approach of [Strategy Frameworks’ Think skill](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md) and works independently.

## When to use it

### Planning a new task

| Technique | How it helps |
| --- | --- |
| [Constraint elimination](skills/fast-forward/references/constraint-elimination.md) | Check which requirements come from the brief and which you assumed. |
| [Dependency elimination](skills/fast-forward/references/dependency-elimination.md) | Find the one decision you need and start the work that can go ahead. |
| [Outcome substitution](skills/fast-forward/references/outcome-substitution.md) | Find a simpler way to deliver the same result. |
| [Work consolidation](skills/fast-forward/references/work-consolidation.md) | Prepare shared material once and adapt it for each audience. |
| [Critical path analysis](skills/fast-forward/references/critical-path-analysis.md) | Work backwards from the deadline to find the steps that cannot slip. |
| [Weighted set cover](skills/fast-forward/references/weighted-set-cover.md) | Choose the lowest-effort combination of activities that meets every requirement. |

### Deciding where to focus

| Technique | How it helps |
| --- | --- |
| [Root cause analysis](skills/fast-forward/references/root-cause-analysis.md) | Run a check that distinguishes between possible causes before choosing a fix. |
| [Sensitivity analysis](skills/fast-forward/references/sensitivity-analysis.md) | Find the point where a change in cost, timing or demand would change your decision. |
| [Performance measurement](skills/fast-forward/references/performance-measurement.md) | Compare like with like to see whether the outcome improved. |
| [Premature optimisation detection](skills/fast-forward/references/premature-optimisation.md) | Test whether an improvement is worth the time it would take. |
| [Stopping criteria](skills/fast-forward/references/stopping-criteria.md) | Define what a finished result must pass before you submit it. |

### Learning and revision

| Technique | How it helps |
| --- | --- |
| [Knowledge compression](skills/fast-forward/references/knowledge-compression.md) | Use a fresh question or recent work to decide which optional review you can skip. |
| [Worked-example fading](skills/fast-forward/references/worked-example-fading.md) | Practise a difficult step with guidance, then attempt a new example independently. |

### Finishing and adapting a plan

| Technique | How it helps |
| --- | --- |
| [Change impact analysis](skills/fast-forward/references/change-impact-analysis.md) | Trace a changed fact through the plan and update only what it affects. |
| [Task resumption](skills/fast-forward/references/task-resumption.md) | Pick up from the last confirmed result after an interruption. |
| [Implementation intentions](skills/fast-forward/references/implementation-intentions.md) | Tie an easy-to-miss action to a specific cue in your day. |
| [Mistake proofing](skills/fast-forward/references/mistake-proofing.md) | Catch a likely error before it reaches someone else. |
| [Standard work](skills/fast-forward/references/standard-work.md) | Complete the current task and leave a repeatable check or tool for next time. |

## More examples

[Download 13 offline examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip) · [See what each file does](docs/examples.md)

<details>
<summary>Studying for an exam · Should I rewatch the lessons?</summary>

> **You**<br>
> I’m losing marks on graphs. I missed four on a timed set.<br>
> I think I’ve forgotten the topic, so I’m planning to rewatch the lessons.<br>
> I still have my working and I haven’t opened the answer key. Where should I start?

> **Fast Forward · Root cause analysis**<br>
> **Keep the answer key closed and retry one missed graph without a timer.** Write down the unit for each axis and the two points you used. Compare that working with your original before marking both.<br>
> If the reasoning still breaks at the scale, review that step and try a fresh graph. If the retry is sound, do a fresh one at exam pace before spending the evening on lessons. One recovery alone cannot establish mastery.

</details>

<details>
<summary>Planning a release · Can I still meet the deadline?</summary>

> **You**<br>
> I’m back at 14:24. The build and slides are done.<br>
> QA needs 12 minutes and their slot ends at 14:35. I can ask them to stay.<br>
> Packaging takes another seven minutes. Delivery is at 14:45.<br>
> Can I still make it? What should I ask for?

> **Fast Forward · Critical path analysis**<br>
> **Ask QA now if they can stay until 14:36.** With the current slot you’ll miss review by one minute.<br>
> “Can we start now and finish at 14:36? That would let me deliver at 14:43.”<br>
> The last workable handoff is **14:38**. At 14:39, packaging ends a minute late. Keep delivery unconfirmed until QA agrees.

Open `deadline.html` in the examples ZIP, set **Resume at** to 14:24 and tick the first three steps. Change the time to 14:27. Extending review alone can no longer save the plan.

![Three steps are done. The review would finish at 14:36, one minute late. Packaging would finish at 14:43.](docs/handoff.png)

</details>

### Try a weekly report

<details>
<summary>Reporting attendance · Can I reuse the result next week?</summary>

> **You** — After every workshop I add up attendance by hand. I need one sentence for the team with turnout and any session below 80%. Design 18/20, Policy 8/10, Robotics 15/24.
>
> **Fast Forward · Standard work**<br>
> Overall turnout was **76%** (41 of 54 booked), and only **Robotics** fell below 80% (15 of 24, or 62.5%).

Both ordinary chat and Fast Forward got the answer in [this trial](tests/README.md). Fast Forward also made a small file. Unzip the [examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip) and open `turnout.html`. Replace its rows with these two.

```
Team A | 8 | 10
Team B | 7 | 11
```

You should get **71%** and **Team B only**. Exactly 80% is fine.

![Workshop calculator with two new rows, 15 out of 21 attending and only Team B below the target](docs/turnout.png)

</details>

## How does it compare with regular chat?

The difference to look for is a change in your next action. Try the same task in two fresh chats, one with the skill and one without. Which answer helped you start sooner, meet the brief and spend less time checking or redoing work?

Our [strongest test results](tests/README.md) concern repeatable tasks with clear rules. In two blind comparisons on fictional work, model judges preferred v31 to ordinary chat on 14 of 15 tasks and 13 of 15 tasks. All approaches met the initial requirements. The advantage was smaller against a targeted prompt. These tests do **not** establish time savings or a general advantage for planning new tasks.

<details>
<summary>See the short prompt and limits of the comparison</summary>

Against the short prompt below, v31 won seven, tied seven and lost one in each set. Its replies were longer than ordinary chat. Eight earlier comparisons missed our target. These tests used file tools, so results in text-only chats may differ.

The [v32 follow-up](tests/README.md) checks two v31 failures. A named report could be missing despite the right count, and an impossible input could still give a plausible answer. The scores above belong to v31.

For a recurring job, try the 36-word prompt from the test in any chat.

> Do the task now. If this keeps coming up, give me the simplest way to handle the next batch without AI, in the format I already use. Test it on changed inputs. Skip extras for one-offs.

</details>

## Context and limits

- **Your information.** Fast Forward starts with your conversation and supplied materials. If an authorised Obsidian vault is already connected, it can use relevant passages that affect the answer. No vault is required.
- **Your tools.** Text assistants can give you a plan, formula or practice question. Assistants with file tools can also create [offline worksheets](docs/install.md). The [plan checker](skills/fast-forward/references/solve.md) can compare up to nine required tasks or sixteen overlapping activities where local calculations are available.
- **Your privacy.** The skill collects no ratings or activity. Your assistant controls tool access, activation and data handling. Keep saved worksheets private if they include personal material.

[Research](docs/productivity.md) · [Design decisions](docs/decisions.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT licence](LICENSE)
