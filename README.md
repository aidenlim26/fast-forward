# Fast Forward

**A skill library of 18 productivity techniques for deciding how to approach a task.**

You access the entire library through one AI skill, **Fast Forward**. Describe your goal, deadline and progress so far. The skill selects the technique that best fits your task, recommends what to do first and explains why.

## Use Fast Forward

| Assistant | How to access the library |
| --- | --- |
| ChatGPT, Claude or another chat assistant | Attach the [full library (.md)](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.md) or paste its contents. Start your request with **Use Fast Forward**. |
| Assistants with custom skill uploads | Upload the [skill ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip) once. Select **Fast Forward** when you need it. |
| Codex or Claude Code | Install with the command below. Start your request with `$fast-forward` in Codex or `/fast-forward` in Claude Code. |

```sh
npx skills add aidenlim26/fast-forward --skill fast-forward
```

[Installation and updates](docs/install.md)

## How it selects a technique

Fast Forward looks for the main obstacle to your goal. A tight deadline points to **Critical path analysis**. Overlapping deliverables point to **Work consolidation**. Uncertainty about what you already know points to **Knowledge compression**.

The first line names the technique used, such as **Fast Forward · Critical path analysis**. The skill combines techniques only when a second one changes what to do. If a direct answer is enough or you ask for just the finished work, it skips the label.

## When to use it

The library includes 18 techniques. Each guide explains when the technique helps, how to apply it and when to stop.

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

## Context and privacy

Fast Forward uses the conversation and materials you provide. If an authorised Obsidian vault is already connected, the skill can use relevant passages that change the answer. A vault is optional.

The skill collects no ratings or activity. Your AI assistant controls tool access and data handling.

[Research](docs/productivity.md) · [Design decisions](docs/decisions.md) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT licence](LICENSE)
