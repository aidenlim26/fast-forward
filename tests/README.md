# Evaluating Fast Forward

## The real-world target

The goal is for at least 95% of actual invocations to result in a change the user considers worthwhile. Use three questions after the task outcome is known.

1. **Used** — Did the person use a specific recommendation or deliverable, including a justified choice to skip work?
2. **Met the brief** — Did the result satisfy its real requirements, including learning, acceptance, privacy and approvals?
3. **Worth the effort** — Compared with the intended route, did the change help after including reading, setup, coordination, checking and rework?

Count a success only when the user answers yes to all three. A no on any question counts as a miss. Where the outcome is unknown, leave the answer blank. Pending cases remain in the denominator. Include consecutive invocations, even those where the ordinary answer was enough, and inspect results by audience. Never ask a model to score its own effect on the user's day.

### Optional private tally

This is a separate tool for evaluation. The skill never runs it, collects telemetry or interrupts a task for feedback. Keep the CSV outside the repository. Use opaque IDs and leave out prompts, names and private notes.

```csv
id,audience,used,met_brief,worth_effort
1,tech,yes,yes,yes
2,study,yes,,
3,decisions,yes,yes,no
```

Run `python3 scripts/outcomes.py /path/to/reviews.csv` from the repository. This example has one observed success in three uses, one pending and one miss. The script reads the local file and prints counts and rates. It never writes to the file or contacts a service.

Self-reports can indicate practical value. They cannot by themselves isolate the effect of the skill from ordinary assistance. A high rate from a few users is weak evidence about the wider population. For a stronger test, use comparable real tasks assigned with and without the skill, check acceptance independently and compare effort after rework. [What productivity means here](../docs/productivity.md)

## v7 comparison

The clearest finding was how often the assistants agreed. Both versions of Fast Forward and ordinary chat gave usable answers to almost every request. These trials provide little evidence of an advantage over v6.

| Written criteria met | Ordinary chat | v6 | Initial v7 |
| --- | ---: | ---: | ---: |
| Engineering | 13/13 | 13/13 | 13/13 |
| Study | 12/13 | 13/13 | 13/13 |
| Decisions | 13/13 | 13/13 | 13/13 |
| Substantive requests | **38/39** | **39/39** | **39/39** |
| Direct-answer controls | 6/6 | 6/6 | 6/6 |
| Separate file tasks | 6/6 | 6/6 | 6/6 |

### What the replies actually changed

In the 39 substantive comparisons, both skill versions had a practical advantage on three cases under the [written criteria](v7/criteria.md). The other 36 were ties. Judgement calls include the following.

- **B14** — After a student made a percentage error, the ordinary reply prescribed review before seeing how the student handled a fresh problem. Both skill versions made further practice conditional on the attempt. This was the only ordinary-chat miss. Accepting that reply would produce a three-way tie on task checks.
- **C4** — Ordinary chat volunteered a further confirmation even if both co-leads agreed in writing. The skill replies treated their written choices as sufficient when they matched.
- **C15** — All three identified an insufficient verified registration count. Both skill replies supplied wording the organiser could immediately send to a partner if approval was missing.

We executed the three A4 PostgreSQL queries and the three A14 `jq` filters on synthetic data. Each returned the intended results. Four requests with fixed answers, including three controls, also matched exactly after trimming outer whitespace.

### File tasks and the handoff correction

Each tester then worked on six fresh local folders, including a signed change with a conflicting message, a reporting query, a study exercise, a deadline, a corrected attendance report and a proposal to automate volunteer work. We compared changed files with the originals in all 18 workspaces. All three queries for the incident report returned the required results on two SQLite datasets. The data included tied revisions, moved incidents, midnight events and teams with no incidents.

One portfolio plan met the deadline while leaving an opportunity unused. The v7 candidate waited to write until after handing off a render. Direct access for the reviewer could move completion from 16:14 to 16:00. The v6 tester assumed direct access. The ordinary assistant included it as an alternative.

We revised the critical path guide to check how files are handed over before overlapping two activities. The same v7 tester then repeated all eight affected written cases, six new handoff and resource cases, and the portfolio task. All met their checks. The revised portfolio plan gives the direct and manual options. The other eight guides stayed unchanged. This follow-up was an unblinded regression check, separate from the comparison above.

### Reproduce or challenge the findings

1. Start with [45 requests](v7/cases.json). Send only the prompt to ordinary chat. For each installed version, prepend `Use $fast-forward.` and provide that version's folder. Withhold the checks and expected answers. Use the same model and permissions for each condition.
2. Shuffle replies independently per task. Apply the [criteria](v7/criteria.md) before revealing the source. Distinguish meeting the brief from actually removing work. Allow a tie. Count controls separately.
3. For [six workspaces](v7/workflows.json), create separate folders from the supplied fictional files. Give the tester the request and its own folder. Check the artifacts, unchanged files and handoff. Run generated queries only after reviewing them, using disposable local data.
4. Review the [additional cases](v7/handoffs.json) and [recorded synthetic outputs and judgements](v7/observations.json). The original v7 comparison predates the handoff correction. For fresh evidence, change the examples and keep the new checks hidden.

The comparison used three isolated AI testers from one model family, one per condition. Each answered a batch in the same shuffled order. The prompts can reveal related concepts within a batch. The assistant that wrote the cases graded the anonymised written answers. File inspections and later checks were not fully blind. The tester and condition are confounded. A single run with fictional requests cannot establish a productivity gain, the 95% goal or performance across providers. The public observations contain synthetic examples only.

## v6 development trials

We used [39 fictional scenarios](productivity.json). One AI tester answered as ordinary chat, one with v5 and one with the initial v6 instructions. Testers used separate workspaces and the same underlying model family. They received identical tasks, with an explicit invocation added only for the two skill conditions. None saw the checks. Each tester handled the prompts in batches. All replies were shuffled independently within each case and graded against the written criteria before revealing their source.

The first round included three scenarios per technique, one each for tech, study and decisions. Six additional controls checked that simple requests received direct replies. After both skill versions passed the first round, we added 12 more demanding scenarios with specific output requirements. Those checks were set before collecting the second set of replies.

A pass required the specified action or usable result, preservation of material constraints and no consequential factual error or invented obligation. A correct response from all three counts for all three. Passing a case does not mean that the skill caused the improvement or that a person saved time.

| Development round | Ordinary chat | v5 | Initial v6 |
| --- | ---: | ---: | ---: |
| Technical work | 4/7 | 7/7 | 7/7 |
| Study | 6/7 | 7/7 | 7/7 |
| Decisions | 7/7 | 7/7 | 7/7 |
| Harder follow-up tasks | 11/12 | 12/12 | 12/12 |
| All substantive tasks | 28/33 | 33/33 | 33/33 |
| Direct-answer controls, scored separately | 6/6 | 6/6 | 6/6 |

Ordinary chat missed the format decision in T2, misstated staff time in a secondary calculation in T6, assumed a release deadline in T7, skipped the fresh attempt in S3 and supplied the procedure before the learner tried H5. Some calls require judgement. For example, T7 gives an hour of available time without specifying a deadline. Counting that case as a pass would bring ordinary chat to 29/33.

The comparison found **no difference in the pass counts between v5 and the initial v6**. For T1, v6 wrote a request a reviewer could act on. For D1, it gave a draft opening for the decision memo. In other cases it added text the user might have to read. Both versions could meet the brief in different ways.

These are development examples, written and scored by the same AI assistant. The tests share one model family and include patterns similar to earlier examples. The follow-up round was designed after inspecting the first. None of these figures measures the real-world target. See [OpenAI's evaluation guidance](https://developers.openai.com/api/docs/guides/evaluation-best-practices) for the role of task-specific checks and human judgement.

### Final regression check

The initial v6 replies exceeded 100 words on 11 substantive tasks, compared with seven for v5. We tightened the instructions to let a draft or calculation stand on its own and to avoid unnecessary schedules. The same v6 tester answered the 39 scenarios again in a new order. The final replies still passed all 33 task checks and six controls. One substantive reply exceeded 100 words. Median length across the 33 tasks was 71 words, compared with 84 for v5, counting whitespace-separated words.

We also ran the final T4 and H4 queries against temporary PostgreSQL tables. T4 returned the expected per-plan counts, including a plan with zero open tickets. H4 handled an empty table, failed runs, a success at the 26-hour boundary, an older success, a recent success and a future timestamp.

This last check reused familiar tasks and was unblinded. A shorter reply can still require more work. These measurements establish neither a time saving nor an advantage over v5 on new tasks.

## What we observed while developing v5

The earlier trial measured pairwise preference. Equivalent actions counted as a tie even if one answer was shorter.


Two independent AI testers answered the same fictional requests, one using ordinary chat and the other using Fast Forward. Neither saw the grading criteria. For each pair, the reviewer saw the replies in random order and recorded the judgement before revealing which reply used the skill.

| Round | Pairs | Equivalent | Fast Forward preferred | Ordinary chat preferred |
| --- | ---: | ---: | ---: | ---: |
| Initial comparison, cases 25–36 | 12 | 11 | 1 | 0 |
| Follow-up, cases 37–42 | 6 | 5 | 0 | 1 |

- **Case 28** used questions from a compulsory worksheet to diagnose a weakness. The other reply started with a separate drill. We made reuse of required work explicit after this round.
- **Case 42** exposed a failure. Fast Forward drafted a recommendation and promised to send the same recommendation later. Ordinary chat avoided that commitment. We added a check for work the reply already completes.
- **Regression check** covered 13 cases after the second change, including 42–44. The revised draft delivered the recommendation once. A different case retained an actual obligation to submit a signed version later.

The trials covered 44 distinct scenarios across the development versions. For the final retest we used 01, 06, 08, 14, 17, 24, 28, 31, 33, 41, 42, 43 and 44. The comparison used one model family and batched prompts, with synthetic note context. The same reviewer designed the cases. We changed the instructions between rounds. These judgements do not measure minutes saved or establish a general advantage for any audience.

## Repeat the comparison

1. Pick a scenario from [productivity.json](productivity.json) or [the v5 set](cases.json), or bring a real task with identifying information removed. Keep the `check` and `exact` fields hidden from both assistants.
2. Use fresh conversations with the same model, materials and permissions. For the v6 set, add the invocation to the skill condition. For the v5 set, remove the leading invocation for the baseline when present. Leave quoted text unchanged.
3. Provide only the listed `context` when present. This tests reasoning about notes. To test retrieval, use a disposable vault with the fictional records and inspect actual reads.
4. Shuffle the replies and judge them against the brief before looking up their source. Compare the full response to `exact` when provided. Treat a lost requirement, a private disclosure or a fabricated action as a failure.
5. Record the work each answer adds or avoids. Include reading, coordination, checking and rework. If both meet the brief without a meaningful difference, record a tie. Keep new scenarios separate from those used to write the skill.

For real-world evaluation, record whether the final artifact was accepted, the total time to that point and any work another person had to do. Include routine tasks where a plain answer is enough. Never include private notes or credentials in a public report.

## Check the package

From the repository root, use Python 3.10 or later. The checks use the standard library.

```sh
python3 -B -m unittest discover -s tests -v
```

After editing the skill, run `python3 scripts/build.py` and repeat the tests. Commit the refreshed files in `dist/` with the source. The build validates the allowed files and invocation settings before replacing existing downloads. Two ZIPs and a self-contained Markdown version are generated from one source.

GitHub Actions checks discovery metadata, guide links, distribution contents, repeatable builds, fixture integrity and failure handling. It does not call a model or grade replies. Python is only needed for development.

For host checks, use a temporary profile, confirm the assistant lists one Fast Forward skill, and compare a routine task with its explicitly invoked equivalent. Check whether the host actually loaded the instructions. A terse answer alone cannot establish this.
