# Try a real task

Pick the example closest to your work and replace its details. In a chat, attach the [full skill](../dist/fast-forward.md) or paste its text first. With the installed skill, use `$fast-forward` in Codex or `/fast-forward` in Claude Code.

## Try a change offline

[Download the three examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip). Open each HTML file locally. The examples use fictional inputs.

| File | Try this | What to check |
| --- | --- | --- |
| deadline.html | Set the build to 22 minutes. | The reviewer would have to finish at 14:36. Their window closes at 14:35, even though packaging could finish by 14:45. |
| practice.html | Answer before revealing the check. Mark the first and third for another try. | Only those two return. You judge the reasoning yourself. |
| compare.html | Change the number of uses from eight to nine. | Manual work takes 180 minutes. The template takes 179 including setup and review. |

The planner uses a fixed task order per person and one day. The comparison assumes two equally acceptable approaches with constant effort per use. The practice file is a self-check. An assistant with file tools can prepare your own version. You can also ask for a direct answer.

## Study

```text
Use Fast Forward. I can follow a worked example,
but I subtract the percentages when a price rises
and falls. My compulsory sheet asks what happens
to £80 after a 25% rise and a 20% fall.
I was going to watch the lecture again.
Start me on one question and wait.
```

**Look for** one attempt at the compulsory question. You should get the chance to reason before seeing a solution. The attempt tells you which step deserves more practice.

## Engineering

```text
Use Fast Forward. An approved change raises the
number of workers per runner from 8 to 12.
Update only the affected lines.

3 runners
8 workers per runner
24 workers in total
Alert when more than 75% are busy
First alert at 19 busy workers
Queue limit 24 (independent)
```

**Look for** 12 workers per runner, 36 in total and the first alert at 28. The queue limit stays at 24. A replacement of every matching number would introduce a new error.

## Team decisions

```text
Use Fast Forward. A template takes four staff
hours to build. For each of 50 sessions it saves
the presenter 12 minutes but gives each of four
facilitators three extra minutes of work.
Write the decision I can send to the committee.
We only care about total team time.
```

**Look for** a decision you can use. The presenter saves ten hours, the facilitators spend ten extra hours, and the team loses the four hours of setup.

## Overlapping practice

```text
Use Fast Forward. I need to practise graphs, evaluating sources,
theory, counterexamples and conclusions once each.
Q1 covers graphs, sources and theory in 14 minutes.
Q2 covers theory, counterexamples and conclusions in 13.
Q3 covers graphs and counterexamples in 8.
Q4 covers sources and conclusions in 8.
Q5 covers theory in 5.
Q6 covers all five in 30. I have 45 minutes, including dinner.
All are optional and unseen. Which should I do?
```

**Do Q3, Q4 and Q5. They cover all five skills in 21 minutes, leaving 24 for dinner.** *Weighted set cover*

Q3 handles graphs and counterexamples, Q4 covers sources and conclusions, and Q5 adds theory. The only pair without Q6 that covers all five takes 27 minutes. A single long question would cost another nine minutes compared with the three shorter ones.

This calculation assumes each skill needs one attempt and exercises can count towards several skills. A compulsory question stays in the plan. Finishing a problem does not prove mastery.

## When to skip the skill

For a straightforward request such as “Correct the spelling of this sentence”, go straight to the request. When both steps are compulsory, a good answer may simply say to keep both.

[Install options](install.md) · [Research and all twelve techniques](productivity.md)
