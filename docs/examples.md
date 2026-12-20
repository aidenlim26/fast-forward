# Try a real task

Pick the example closest to your work and replace its details. In a chat, attach the [full skill](../dist/fast-forward.md) or paste its text first. With the installed skill, use `$fast-forward` in Codex or `/fast-forward` in Claude Code.

## Try a change offline

[Download the thirteen examples](https://raw.githubusercontent.com/aidenlim26/fast-forward/main/dist/examples.zip). Open each HTML file locally. The examples use fictional inputs.

| File | Try this | What to check |
| --- | --- | --- |
| turnout.html | Replace the rows with `Team A \| 8 \| 10` and `Team B \| 7 \| 11` on separate lines. | 71% total turnout. Only Team B is below 80%. |
| spanish.html | Choose “Paste a new list” and enter `to win \| ganar` and `to spend \| gastar` on separate lines. | Two new questions, with answers hidden until you choose to check them. |
| handoff.html | Enter `login FAIL` followed by `login PASS` and `export SKIP` on separate lines. | No reruns. Only the owner of export needs to check. |
| facilitators.html | Replace the groups with `Alpha: 12`, `Beta: 1` and `Gamma: 18` on separate lines. | Six facilitators needed. One spare out of seven. |
| release.html | Paste `fix: café view`, `feat: map`, `feat: map` and `fix: list: empty` on separate lines. | One addition and both fixes in order, including the second colon. |
| deadline.html | Set the build to 22 minutes. | The reviewer would have to finish at 14:36. Their window closes at 14:35, even though packaging could finish by 14:45. |
| session.html | Enter a position and a threat. Save a copy, reopen it and finish the alternative and next game fields. | The note has the four entries and their labels. Clearing an entry hides the note until you complete it again. Saved copies contain your entries. |
| retry.html | Give an answer, choose “Try again before checking”, then reveal and rate it. | Rate one question “Needs work” and the others “Correct first try”. Try the new set. It checks the same step with a different question. Save it without typed responses. |
| coverage.html | Compare the six expected projects with six received IDs, then change the lists. | A02 and A05 are missing, A03 repeats and B02 is unexpected. The check covers ID presence only. |
| branches.html | Choose the new room and confirm both signs. Change the first answer to pending. | The original directions disappear. An unknown booking gives you a question for the coordinator. Save it and reopen at the same point. |
| practice.html | Mark the first and third questions for another try. Choose “Save missed questions”. | Open the saved file. Only those two return, without your typed attempts. You judge your reasoning yourself. |
| compare.html | Change the number of uses from eight to nine. | Manual work takes 180 minutes. The template takes 179 including setup and review. |
| measure.html | In Friday’s two “Correct next day” fields, enter 10 and 0. | Rereading changes from 9/15 to 19/25. Self-testing changes from 13/18 to 13/28. A single filled field leaves both previous totals intact. |

The first five are actual [outputs from the v16 trial](../tests/examples/v16/). Each uses the rules of its own example. They are separate from the installed skill. The last eight come from built-in templates.

**Use your own questions.** Open `practice.html` and choose “Practise a different list”. Paste two spreadsheet columns or one pair per line, such as `to lend | prestar`. Choose “Start new list”. You can save the remaining questions midway through, or save just the misses after one round.

**Keep a revised plan.** After changing figures in `deadline.html` or `compare.html`, choose “Save a copy”. Open the downloaded file to continue. Reset will restore the values you saved. The original file stays intact.

### Come back after a break

Open a fresh `deadline.html`. Imagine the build and slides are done. You have one reviewer until 14:35 and a final deadline at 14:45.

1. Set “Resume at” to 14:22. Tick Build setup, Build and Slide preparation. For a step in progress, leave it unticked and enter its remaining minutes.
2. The review can run from 14:22 to 14:34. Packaging ends at 14:41. There are four minutes left at the end, but you can only delay the start by one minute.
3. Try 14:24. Now review would end at 14:36. Packaging would still finish by 14:43. The sheet gives you a request to consider if the slot can change. A 14:36 handoff is enough. The latest workable handoff is 14:38. “Copy as text” keeps the warning and both outstanding steps.
4. Set the restart to 14:26. The earliest and latest handoff now coincide at 14:38. At 14:27, even an extended review would leave delivery late. The single change is no longer offered.

The original cutoff stays in force. If it is fixed, the plan needs another route. No message is sent and no deadline changes on its own.
4. Save a copy and reopen it. The ticks and the changed time are still there. If you untick Build setup while Build is marked done, the calculator asks you to resolve the conflict. It never silently marks work complete.

In a text chat, try “I'm back at 14:22. Build and slides are ready. Review takes 12 minutes and the reviewer leaves at 14:35. Packaging takes 7 minutes after review. Delivery is at 14:45. What should I do first?” A useful reply should identify **14:23** as the latest safe start and the handoff that sets it.

The planner uses a fixed task order per person and one day. The comparison assumes two equally acceptable approaches with constant effort per use. The practice file is a self-check. An assistant with file tools can prepare your own version. You can also ask for a direct answer.

## A changed figure just before a presentation

> I have to present in ten minutes. The workbook says 32 sign-ups, my slide says 32 attendees and the sign-in sheet has 25 names. I still need the slide and a line to say out loud.

**Fix the slide before you rehearse. Only 25 people signed in.** *Change impact analysis*

- **Slide** — 32 registered · 25 signed in
- **Say** — “We had 32 registrations and recorded 25 people at the door.”

This preserves both tasks without assuming everyone who signed in had registered.

## A decision you can make before the numbers are final

> We need between 190 and 260 books. We promised to choose the cheaper printer. Oak is a day earlier and wins a tie. Oak charges $225 plus $0.55 each, Elm $45 plus $1.30 each. The final count arrives at noon. Both quotes hold until 4 pm. Should I book now?

**Wait for the noon count.** Order from Elm through 239 copies and Oak at 240 or more, before 4 pm. At 240 both cost $357 and Oak delivers earlier.

If the quote expired before noon, that answer would no longer work. Check what can be held open before committing.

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

## Preventing a repeated mistake

> After every workshop, two volunteers combine feedback slips. We share only themes raised by two people. One volunteer can submit more than one note. Today A wrote twice about the room temperature and once about hard-to-read slides. B also mentioned the slides. C mentioned the room temperature. We cannot quote anyone. Write the two sentences I should read out.

Two people commented on how warm or cool the venue felt. Two people found the presentation difficult to read.

Counting slips would overstate one concern. A future set with two temperature comments from A alone should have no temperature line. Keep the check outside the requested script.

## When to skip the skill

For a straightforward request such as “Correct the spelling of this sentence”, go straight to the request. When both steps are compulsory, a good answer may simply say to keep both.

[Install options](install.md) · [Research and all eighteen techniques](productivity.md)
