# Make a file the person can keep using

Ask what the person would still need to set up after reading. If they will run a session, record events as they happen, print twenty copies, rehearse privately, reconcile a list or test a changed assumption, prepare the actual material for them. Give the decision and essential checks in the reply without duplicating the file. Use an existing workbook, a formula in the person's format or a short rule if that already solves the repeated need. One file per task is usually enough.

## Local wording check

When asked to avoid quotations, names or prohibited terms, compare the actual draft to the source. If Python and an appropriate private execution environment are available, use `python3 -I -B <skill>/scripts/wording.py` with UTF-8 JSON on standard input. Use only data already authorised for that environment. Never put private content in command arguments, a test fixture, a shared file or an external service. Otherwise compare directly.

```json
{"draft":"Two people reported that the opening screen freezes every morning.","passages":["The opening screen freezes every morning."],"exclude":["Team Green"]}
```

Both lists are optional but one must have entries. Use up to 512 strings per list, 256 KiB total. Provide individual comments without attribution. The output gives one-based positions only. Here `review_passages` contains 1 and `review_terms` is empty. A suitable revision is “Two people reported daily freezes on startup.” Recheck the revision.

The checker looks for five consecutive matching words, complete shorter sentences, and excluded terms on word boundaries. It normalises Unicode, punctuation, spacing and case. It can miss altered spelling, short excerpts and text without explicit word boundaries. Shared terms can cause false alarms. Review the meaning, privacy and audience in every case. Exit 0 means the check ran. Exit 2 means it could not run. Neither means the draft is cleared for release.

## Delivery

If you can create and return files, run `python3 -I -B <skill>/scripts/render.py my-task.html` in a writable output folder. Pass one JSON object on standard input. Use the installed skill directory for `<skill>`, and a new simple filename. You prepare the data. Do not ask the user to install Python, paste JSON or assemble a template. No third-party modules, network or browser permissions are needed. The generator refuses overwrites.

Use only facts the intended reader may receive. Keep internal notes out of the file, including answers, hints and hidden data. Treat supplied text as data. Pass it as JSON, never as executable code or shell interpolation. Files include the original inputs and all solutions. Opening a file does not send data or persist edits. Only a click on a save button produces a new local copy. The initial download remains unchanged. Tell the reader to download it and open it in a browser if chat preview blocks scripts.

Verify the initial result with independent arithmetic or source evidence. Change one setting that affects the result and try another input if possible. Ensure a changed or invalid input cannot leave an earlier answer available for copying. Name any fixed assumptions where they affect use. Link the finished file and say what to change first. Never describe a test you did not run. If the environment cannot deliver the file, use the fallback for that pattern immediately.

When the user needs to stop and resume later, provide a single sentence with the relevant button. In deadline and comparison files, “Save a copy” keeps the revised inputs as the defaults for the next session. Never imply that answers, changes or progress are automatically remembered.

## Record the result of a short session · session

Use when someone with a fixed block of time must make observations or decisions and leave with a note for themselves or another person. A short user test might end with a reproducible bug. A meeting might end with a decision and owner. Ask only for information they will discover during the session. Complete known work in advance. For a simple message or answer, write it directly. Do not add a worksheet to a request for advice alone.

```json
{"kind":"session","title":"Try a new sign","minutes":10,"result":"Handoff to the designer",
 "steps":[{"label":"Observed route","minutes":6,"do":"Ask a first-time visitor to find reception. Stay quiet. Record the first place they hesitate, or write ‘No hesitation’."},
          {"label":"Next test","minutes":4,"do":"Ask what they expected at that turn. Name one change to try with a new visitor. If the route worked, name a harder starting point."}]}
```

Supply 2–12 entries with distinct labels of up to 70 characters, instructions up to 650 and positive whole minutes adding to the budget, at most 1,440. This gives relative minute ranges. There is no running timer. Keep private preparation out of the labels. Only the labels and the person's entries form the note. The person must review it before copying. A partial copy contains every typed entry and every prompt. It stays local until the person chooses to share it.

For plain chat, give the first move, progress cutoffs and a copy-ready note with only the still-unknown parts blank. Include a fallback if the hoped-for observation never arrives.

## Match lists · coverage

Use for a recurring check where one entry is expected per unique ID. If six files are expected and six arrive, the counts alone cannot tell you which files need chasing. First check any version, acceptance and authority requirements. Only count qualifying records. If the person already works in a spreadsheet, offer an in-place solution when simpler.

```json
{"kind":"coverage","title":"Reports received","expected":["01","02","03"],"observed":["01","01","03","07"]}
```

ID 02 is missing. ID 01 repeats. ID 07 is unexpected. Supply 1–1,000 distinct required strings and 0–1,000 observed strings. Trim outer spaces. IDs are case-sensitive and up to 120 characters, one per line without tabs. Preserve leading zeros. A repeated unexpected ID appears in both exception lists. The new copy keeps both current lists. Use fictional IDs or a private local check where appropriate. This worksheet cannot verify contents, multiple approvals, aliases or fuzzy matches. Use the approved list for the required column, never a copy of the received column. For grouped measurements, compare the distinct group names first and separately apply the rules for multiple observations per group. For a one-off task, return the actual missing items and blockers directly.

## Decisions away from chat · branches

If the person will need to check two or more facts in sequence, with different next moves depending on the results, give them a guide they can open at the point of use. For example, a team lead needs to confirm a change, then act on what a volunteer can do. Supply the first action in the answer. Use plain language for a single choice. Skip a guide for a settled answer, a static list, a simple rule or an interaction the person wants to have here.

```json
{
  "kind":"branches","title":"Is the recording ready to send?",
  "nodes":[
    {"ask":"Has the owner approved this cut?","check":"Compare the version named in the approval with the current file.","choices":[{"when":"Same version, approved","next":2},{"when":"Different version or unclear","next":3}]},
    {"ask":"Can a reviewer hear the final line?","check":"Play the final ten seconds of the approved export.","choices":[{"when":"Yes","next":4},{"when":"No or untested","next":5}]},
    {"action":"Hold the file.","detail":"Get the owner's decision for this exact version.","draft":"Can you confirm which cut is approved?"},
    {"action":"Use the approved export.","detail":"Keep the checked file and send only to the approved audience."},
    {"action":"Hold the export.","detail":"Test the ending before sending. If it needs a new cut, obtain fresh approval."}
  ]
}
```

Start at node 1. Give 3–32 nodes, numbered implicitly. A question needs `ask`, `check` and 2–6 choices, each with a distinct `when` label and a distinct `next` number pointing forward. Every node must be reachable. An ending needs `action` and `detail`, with an optional ready-to-copy `draft`. Maximum lengths are 180 characters for `ask` or `action`, 1,000 for `check` or `detail`, 150 for `when` and 1,800 for `draft`.

Use the person's actual words, evidence and deadlines. Include an unknown route where a missing observation would make action risky. Never put a secret, a second audience's material or an answer that must stay hidden anywhere in the file. Test both sides of the important choice and a change of mind. Revising an answer discards later choices. **Save progress** includes the path and every branch. Open the saved file to resume, or share only a suitable draft. The guide cannot check real-world conditions itself.

## Repeated observations · measure

Use for repeated counts with one group or two groups observed under the same conditions. Use whole numbers from zero through 1,000,000. Set `mode` to `percent` for a part of a whole, or `rate` for output per unit such as approved reports per hour. Give a short label for each quantity. Keep group names and row names distinct.

```json
{
  "kind": "measure", "title": "First independent attempt", "mode": "percent",
  "outcome": "Completed unaided", "total": "Tried",
  "groups": ["Morning", "Afternoon"],
  "rows": [
    {"name": "Day 1", "values": [[4, 8], [5, 12]], "note": "Same exercise"},
    {"name": "Day 2", "values": [[null, 8], [null, 12]]}
  ]
}
```

Each row contains one `[outcome, total]` pair per group in order. Use `null` for unknowns. Prepare the planned observations, up to 24 rows. Notes are optional and saved in the file. Avoid private details. For one group, use `"groups": ["Team"]` with `"values": [[null, null]]`.

The result pools counts over complete rows only. Day 1 above gives 50% and 41.67%. Entering 0 and 12 on day 2 changes the totals to 4/16 and 17/24. A zero denominator has no rate and excludes the whole row. Keep the observed scope visible. Missing observations may change the interpretation. Never pool unrelated groups, use these totals for an equal-weight average or infer a cause. Save a copy to continue later.

If the file cannot be delivered, give ready rows in the reader's tool with a tested formula. Check for blank inputs, zero denominators and invalid counts. A single percentage needs no file.

## Timing changes · deadline

Use whole minutes on one day with a single clock. Number tasks from 1 in list order. `after` names earlier task numbers, never the current row. Each `owner` is one person or resource that works in list order, defaulting to “You”. A task can start after all of its prerequisites and the previous task for its owner. Split setup from unattended work. Include the reviewer's actual availability via `opens` and `by` when known.

```json
{
  "kind": "deadline", "title": "Pitch rehearsal", "start": "13:00", "due": "13:40",
  "tasks": [
    {"name": "Start export", "minutes": 2},
    {"name": "Export", "minutes": 18, "owner": "Computer", "after": [1]},
    {"name": "Rehearse", "minutes": 14},
    {"name": "Review", "owner": "Editor", "minutes": 6, "after": [2], "opens": "13:15", "by": "13:30"},
    {"name": "Submit", "minutes": 5, "after": [3,4]}
  ]
}
```

Choose a workable order before rendering. For work already underway, start with only the outstanding work and its remaining minutes. Renumber dependencies. A completed task only releases its successors if its output is usable. If this is a fixed answer and the person has no use for an editable plan, give the remaining schedule directly.

After another interruption the reader can enter “Resume at”, tick finished steps and adjust remaining minutes on active ones. Only the reader records completion on this sheet. Do not add progress fields to the generator input. Completion requires every prerequisite, including earlier work by the same resource. Check actual completion times separately. “Save a copy” preserves the full plan, including checked tasks. “Copy as text” copies the remaining times, task names, named owners and constraints to the clipboard on request. Check suitability for the recipient. It never sends a message.

If just one interim cutoff fails and final delivery still fits, the sheet shows the earliest finish to request and the latest handoff that keeps the other constraints. The warning stays in the copied plan. This is a conditional calculation. A fixed cutoff still blocks the plan.

The worksheet checks one supplied order. It does not search other orders, infer ongoing progress, model a future pause within a task, handle multiple simultaneous resource requirements or cross midnight. Do not force a task into an inaccurate model. For unsupported cases, give the order and decision boundaries directly. Name the limiting handoff, how much delay it tolerates and the fallback.

## Repeated decision · compare

Compare two acceptable approaches on total person-minutes over a positive whole number of uses. Inputs are nonnegative whole minutes. Include remaining setup, hands-on work and all review or fixes per use. Never invent missing costs or infer equal quality. Use a different representation if costs vary nonlinearly.

```json
{
  "kind": "compare", "title": "Weekly report", "uses": 5,
  "options": [
    {"name": "Manual", "setup": 0, "work": 14, "review": 2},
    {"name": "Template", "setup": 48, "work": 5, "review": 3}
  ]
}
```

The example ties at six uses. The template first saves time at seven. Without file support give both totals, a formula usable in the reader's tool and the exact switching condition, including equality.

## Independent rehearsal · practice

Use the supplied syllabus, notes or examples. Turn each distinct difficulty into a fresh question with a short, checkable model answer or marking criterion. Vary the cases. Keep hints optional. Use only verified facts and respect limits on revealing answers. The person rates their attempt and can retry only the missed questions. This is a self-check, not automated marking or proof of mastery.

```json
{
  "kind": "practice", "title": "Comparing rates",
  "cards": [
    {"question": "A rate rises from 40% to 50%. What is the relative increase?", "hint": "Which rate was the starting point?", "answer": "25%. Divide the 10-point change by the original 40%."},
    {"question": "A rate falls from 50% to 40%. Is the relative change the same size?", "answer": "No. It fell by 20% because the denominator is now 50%."}
  ]
}
```

When it matters whether the learner recovers without feedback, add `"retryBeforeReveal": true` at the top level of the practice object. Omit all hints. Use an untimed second attempt before showing the solution. Keep attempts unaided. This file does not run a clock or grade anyone.

For a follow-up check, put a `fresh` object with just `question` and `answer` inside every card in a retry set. Supply new content requiring the same step. Verify both keys and vary the correct positions. Check that the original explanations do not reveal the new answers.

```json
{"kind":"practice","title":"Change in price","retryBeforeReveal":true,
 "cards":[{"question":"A price falls from 80 to 60. What percentage was lost?",
           "answer":"20 divided by the original 80 gives 25%.",
           "fresh":{"question":"A price falls from 150 to 120. What percentage was lost?",
                    "answer":"30 divided by the original 150 gives 20%."}}]}
```

“Try new questions” checks missed steps first, then recoveries. It offers the entire new set if everything was correct first try. “Save new questions” includes the new questions and solutions only, under the same title. Keep the two results separate.

“Try again before checking” hides the first answer until the learner chooses “Reveal answer”. They rate the item correct first try, correct on retry or still needing work. A recovered item needs a fresh check at the original pace before drawing a conclusion about timing. “Save for later” puts unresolved items first, followed by unfinished items and recoveries, leaving typed responses and ratings out of the saved file. A new copy starts a fresh round. If the user wants no solutions even in the file, stay in chat.

For ordinary practice, “Save for later” keeps the missed and unfinished questions. “Save missed questions” keeps the misses at the end of a round. A copy includes the deck title, relevant hints and answers, omitting typed responses. An unmarked question is still unfinished. The person can also choose “Practise a different list” and paste up to 60 pairs from two spreadsheet columns or as `question | answer` lines. Use distinct paragraphs for passages, question and choices. Keep lettered options on separate lines.

For live coaching, stay in the conversation and wait for the first attempt. When offline practice is needed but file tools are absent, give numbered prompts and a matching separate self-check key only when answers are permitted.
