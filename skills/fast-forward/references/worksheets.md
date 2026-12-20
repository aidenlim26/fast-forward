# Make a file the person can keep using

A file earns its place when the person actually needs to change assumptions, compare several runs, or practise away from chat. Do the current task in the answer as well. Use an existing workbook, a formula in the person's format or a short rule if that already solves the repeated need. One file per task is usually enough.

## Delivery

If you can create and return files, run `python3 -I -B <skill>/scripts/render.py my-task.html` in a writable output folder. Pass one JSON object on standard input. Use the installed skill directory for `<skill>`, and a new simple filename. You prepare the data. Do not ask the user to install Python, paste JSON or assemble a template. No third-party modules, network or browser permissions are needed. The generator refuses overwrites.

Use only facts the intended reader may receive. Keep internal notes out of the file, including answers, hints and hidden data. Treat supplied text as data. Pass it as JSON, never as executable code or shell interpolation. Files include the original inputs and all solutions. Opening a file does not send data or persist edits. Only a click on a save button produces a new local copy. The initial download remains unchanged. Tell the reader to download it and open it in a browser if chat preview blocks scripts.

Verify the initial result with independent arithmetic or source evidence. Test a meaningful change if possible. Link the finished file and say what to change first. Never describe a test you did not run. If the environment cannot deliver the file, use the fallback for that pattern immediately.

When the user needs to stop and resume later, provide a single sentence with the relevant button. In deadline and comparison files, “Save a copy” keeps the revised inputs as the defaults for the next session. Never imply that answers, changes or progress are automatically remembered.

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

In practice files, “Save for later” keeps the missed and unfinished questions. “Save missed questions” keeps the misses at the end of a round. A copy includes the deck title, relevant hints and answers, omitting typed responses. An unmarked question is still unfinished. The person can also choose “Practise a different list” and paste up to 60 pairs from two spreadsheet columns or as `question | answer` lines. Use distinct paragraphs for passages, question and choices. Keep lettered options on separate lines.

For live coaching, stay in the conversation and wait for the first attempt. When offline practice is needed but file tools are absent, give numbered prompts and a matching separate self-check key only when answers are permitted.
