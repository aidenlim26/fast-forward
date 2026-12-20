# Fast Forward

**Know what you need to finish, but unsure what to do next?**

Fast Forward is one on-demand AI skill for students, engineers and project leads. Describe the outcome, what you've already done and the constraint you're up against. The skill picks from 18 techniques and gets the next piece of work started.

> **You**<br>
> I’m back at 14:24. The build and slides are done.<br>
> QA needs 12 minutes and their slot ends at 14:35. I can ask them to stay.<br>
> Packaging takes another seven minutes. Delivery is at 14:45.<br>
> Can I still make it? What should I ask for?

> **Fast Forward · Critical path analysis**<br>
> **Ask QA now if they can stay until 14:36.** With the current slot you’ll miss review by one minute.<br>
> “Can we start now and finish at 14:36? That would let me deliver at 14:43.”<br>
> The last workable handoff is **14:38**. At 14:39, packaging ends a minute late. Keep delivery unconfirmed until QA agrees.

[Try this example offline](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip) · Open `deadline.html`, set **Resume at** to 14:24 and tick the first three steps. Change the time to 14:27. Extending QA alone can no longer save the plan.

<details>
<summary>See the actual worksheet at 14:24</summary>

![Three steps are done. The review would finish at 14:36, one minute late. Packaging would finish at 14:43.](docs/handoff.png)

</details>

## When to use it

| If this sounds familiar | What to bring | What to expect |
| --- | --- | --- |
| “Our numbers are up. Is it actually working?” | Two samples and the decision they affect | A fair comparison and a way to check the outcome next time |
| “I don’t know why my result got worse.” | Expected and actual results, plus one sample | A check that tells you which fix to try first |
| “I keep making the same mistake.” | Your attempt and where it went wrong | One fresh question at that step, with time to try it yourself |
| “I know the check but keep missing it.” | The last time it happened and your usual workflow | A cue and an action that fit the opportunity you actually get |
| “I got pulled away in the middle of debugging.” | Last passing check and first failure | A check to run now and what each result means |
| “The brief changed after we started.” | Approved change, existing draft and recipients | The exact edits and a message for each affected person |
| “We have a deadline and a shorter review window.” | Remaining durations, dependencies and cutoffs | A checked order, the critical handoff and what to ask for if it slips |
| “I work this out again every Friday.” | A sample in the format you use and the rule | Today's result plus a formula or small tool for next week's inputs |

**Use ordinary chat** for a quick fact, a straightforward rewrite or a calculation you only need once. For a clear-cut request, Fast Forward should simply do it. No vault, setup interview or technique name is required.

<details>
<summary>See the difference on a practice exam</summary>

> **You**<br>
> I’m losing marks on graphs. I missed four on a timed set.<br>
> I think I’ve forgotten the topic, so I’m planning to rewatch the lessons.<br>
> I still have my working and I haven’t opened the answer key. Where should I start?

> **Fast Forward · Root cause analysis**<br>
> **Keep the answer key closed and retry one missed graph without a timer.** Write down the unit for each axis and the two points you used. Compare that working with your original before marking both.<br>
> If the reasoning still breaks at the scale, review that step and try a fresh graph. If the retry is sound, do a fresh one at exam pace before spending the evening on lessons. One recovery alone cannot establish mastery.

</details>

## Try it

**[Download the examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip)** · **[Download the skill](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip)** · **[Use in a chat](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md)**

**In a chat** — Attach the Markdown file or paste its contents. Ask “Use Fast Forward” with a task. For assistants that accept custom skills, upload the skill ZIP once.

**In a coding assistant** — Install once with [the Skills CLI](https://github.com/vercel-labs/skills). Choose your assistant when asked.

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

Use `$fast-forward` in Codex or `/fast-forward` in Claude Code followed by your task. [Manual installation, other assistants and updates](docs/install.md)

### Try a weekly report

> **You** — After every workshop I add up attendance by hand. I need one sentence for the team with turnout and any session below 80%. Design 18/20, Policy 8/10, Robotics 15/24.
>
> **Fast Forward · Standard work**<br>
> Overall turnout was **76%** (41 of 54 booked), and only **Robotics** fell below 80% (15 of 24, or 62.5%).

Both ordinary chat and Fast Forward got the answer in [this trial](tests/README.md). Fast Forward also made a small file. Unzip the examples and open `turnout.html`. Replace its rows with these two.

```
Team A | 8 | 10
Team B | 7 | 11
```

You should get **71%** and **Team B only**. Exactly 80% is fine.

<details>
<summary>See the result with next week's numbers</summary>

![Workshop calculator with two new rows, 15 out of 21 attending and only Team B below the target](docs/turnout.png)

</details>

**More examples you can try offline**

- **Running a session** — Open `session.html`. Try a 30-minute chess review. Enter the position and the threat, then save a copy. Reopen it and finish the other two fields to get a note for your coach.
- **Collecting submissions** — Open `coverage.html`. Six files arrived for six projects. A02 and A05 still have no match. Replace both lists to check your own batch.
- **Running a workshop** — Open `branches.html`. Confirm a room change and check the signs. Then change the first answer. The draft switches from visitor directions to the next check for the coordinator.
- **Exam prep** — Open `retry.html`. Give a first answer, choose “Try again before checking” and explain it without a time limit. Mark a question “Correct on retry” or “Needs work”. Choose “Try new questions” for different examples on just those steps. You can save them for another day. Typed answers stay out of the download.
- **Studying** — Open `practice.html`. Try the first question, reveal the answer and choose “Retry this one”. Mark the others correct. Save the missed question and open the new file. You can also paste your own two-column list.
- **Building** — Open `deadline.html`. Set “Resume at” to 14:22 and tick the first three steps. The review must start by 14:23. Try 14:24. Choose “Copy as text” to keep the missed cutoff and the proposed change with the remaining plan.

[See all thirteen examples](docs/examples.md)

### How does it compare with regular chat?

The strongest case is **repeated work with rules you can state**. Bring a real batch. Check that the answer solves it today, then try next week’s data without another conversation.

Two [blind comparisons](tests/README.md) used different sets of 15 such jobs. Both v21 and v31 beat ordinary chat on 14 in the first set and 13 in the second. All four approaches, including a short prompt, met the initial requirements. The difference was often what the person could do next. On a route with two drivers, for example, v31 made each driver’s stops separately copyable.

The v31 replies won seven, tied seven and lost one against the short prompt in each set. They were longer than ordinary chat. The eight earlier comparisons missed our target. These were model judgements on fictional work with file tools. They cannot establish human preferences, time saved or results in a text-only chat.

The [v32 follow-up](tests/README.md) checks two v31 failures. A named report could be missing despite the right count, and an impossible input could still give a plausible answer. The scores above belong to v31.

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

## How it works

Look at the first line. **Fast Forward · Critical path analysis** means the timing of a required step shaped the answer. A second name appears only when it changes another action. You still get a clean draft, a precise output or an unaided exercise when you request one. If no technique helps, you get a direct reply.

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
| Which explanation should I test before I start fixing things? | [Root cause analysis](skills/fast-forward/references/root-cause-analysis.md) |
| Did we actually improve the outcome? | [Performance measurement](skills/fast-forward/references/performance-measurement.md) |
| I know the step. Why do I keep missing it? | [Implementation intentions](skills/fast-forward/references/implementation-intentions.md) |
| A familiar mistake keeps getting through. Can we prevent it? | [Mistake proofing](skills/fast-forward/references/mistake-proofing.md) |

Where local calculations are available, the [plan checker](skills/fast-forward/references/solve.md) compares up to nine required tasks or sixteen overlapping activities. It also checks which choice wins at each possible group size, even when costs jump in batches. [See the actual comparisons](tests/README.md).

## Context and limits

Start with the conversation and material you supply. If an authorised Obsidian vault is already connected, Fast Forward can use relevant passages when they change the answer. No vault or background service is required. You can exclude sources in ordinary language.

Assistants with file tools can create an offline worksheet with the relevant inputs and answer keys. You decide whether to save a copy. Keep the contents private when they include personal material. The text version can give a formula, a rehearsal or a cutoff in chat. [How files work](docs/install.md)

The skill collects no ratings or activity. Your AI provider controls tool access and data handling. Codex and Claude Code support explicit activation. Other apps can select skills automatically.

The [comparisons](tests/README.md) include wins, ties and failures. They test synthetic tasks. We have no measured time saving or verified 95% usefulness rate among real users.

[Research](docs/productivity.md) · [Design decisions](docs/decisions.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT licence](LICENSE)
