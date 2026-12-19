# Fast Forward

One on-demand skill for Codex and Claude Code. Use it when you suspect you're about to do work you could skip, reuse or postpone.

> **You**<br>
> $fast-forward I'm preparing two versions of a workshop, one online and one offline. The venue hasn't confirmed guest Wi-Fi. What should I do tonight?
>
> **Fast Forward**<br>
> Prepare one set of sample files that works either way. Ask the venue if guests can sign in without a staff account. If a guest login works before the printing deadline, run the live exercise. Otherwise print the samples. You can skip writing two sets of instructions tonight.

Already know what you want? A small request should stay small.

> **You**<br>
> $fast-forward Fix the typo. Return only the sentence. “Can you send the fiel today?”
>
> **Fast Forward**<br>
> Can you send the file today?

## Install

Choose the download for your app. Both contain the same instructions. The Claude Code copy adds its own manual-invocation setting.

| App | Download | Put the extracted folder in | Call it with |
| --- | --- | --- | --- |
| Codex | [Download ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward.zip) | `~/.agents/skills/` | `$fast-forward` |
| Claude Code | [Download ZIP](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/fast-forward-claude-code.zip) | `~/.claude/skills/` | `/fast-forward` |

After extraction, check for `skills/fast-forward/SKILL.md` with no extra folder in between. For a single project, use `.agents/skills/` or `.claude/skills/` inside that project. If upgrading, keep one copy and move the old folder outside the skills directory first. Start a new session if needed.

These are standalone skills. Each host controls discovery and permissions. See the [Codex skill guide](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skill guide](https://code.claude.com/docs/en/skills).

## Try it

Start with a real decision and include the constraints you care about.

```text
$fast-forward I have 25 minutes. The worksheet is compulsory.
I watched an AI solve this topic yesterday. Which optional problems
can I skip? Give me one diagnostic question and wait.
```

```text
/fast-forward A draft says sign-ups improved. We had 30 from 120
visitors, then 36 from 160. Should I recommend rolling this out?
Answer in two sentences.
```

The second example is a reason to slow down. Six more people signed up, but conversion fell from 25% to 22.5%. The figures alone don't justify rollout.

### What changes compared with ordinary chat?

You can ask a capable assistant to do each of these checks directly. Fast Forward saves you specifying the checks every time. It looks for a concrete action worth changing, usually chooses one technique, and uses a second only when it changes another action. It can also choose none. The result should still be your email, decision, code or one-line answer.

| When you're about to… | What the skill can do |
| --- | --- |
| Arrange a meeting just to pick a date | [Simplify the route](fast-forward/references/shorter-route.md) by drafting a two-option poll. |
| Build two versions while waiting for a decision | [Unblock work](fast-forward/references/dependency-elimination.md) by finding the one question that separates the options. |
| Repeat a whole practice set | [Target practice](fast-forward/references/knowledge-compression.md) with a fresh problem that tests the distinction you might have missed. |
| Write a staff brief and a public invitation | [Reuse shared work](fast-forward/references/work-consolidation.md) while keeping private details in the staff copy. |
| Spend a week automating a task | [Test before investing](fast-forward/references/premature-optimisation.md) on representative examples, including time spent fixing errors. |
| Rewrite the title for a seventh time | [Stop revising](fast-forward/references/stopping-criteria.md) if the only outstanding requirement is a signed release. |
| Act on a confident AI recommendation | [Check the decisive claim](fast-forward/references/verify-claim.md) against its source or calculation. |
| Put a half-debugged task down | [Resume work](fast-forward/references/resume-work.md) with the last verified result and the next test in one line. |

### Context and control

Fast Forward starts with this conversation and material you supply. No Obsidian setup is needed. With one authorised, connected vault, it may check a relevant note when past work could change the answer. A draft can show what was written. Approval needs separate evidence.

- Add **chat only** to exclude lookups and prior vault findings.
- Add **use Obsidian** and name the relevant folder or note to request a specific read.
- Add **show why** to see which choices changed the work.
- Add **select only** to see the suggested technique names or `None`.

The ZIP contains text files only. There is no background process, tracking or account connection. Your assistant handles any retrieval under its own permissions and data policies. These instructions guide model behaviour. For strict isolation, also restrict access in the host.

## Inspect the project

- [How the eight techniques were chosen](docs/decisions.md) covers the research, trade-offs and inspiration from [Strategy Frameworks](https://github.com/ironyjk/strategy-frameworks).
- [Run the checks](evals/README.md) to reproduce the builds, review 24 examples or compare replies with ordinary chat.
- [v1](https://github.com/aidenlim26/fast-forward/tree/v1) introduced the skill. [v2](https://github.com/aidenlim26/fast-forward/tree/v2) added optional notes. [v3](https://github.com/aidenlim26/fast-forward/tree/v3) introduced seven guides. [v4](https://github.com/aidenlim26/fast-forward/tree/v4) adds focused verification, restart notes and manual packages for both hosts.

[MIT licence](LICENSE)
