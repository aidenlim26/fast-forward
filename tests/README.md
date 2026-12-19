# Does Fast Forward help?

The main question is whether the answer changes a concrete action while preserving the brief. Giving the same advice in fewer words is a tie for this test.

## What we observed while developing v5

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

1. Pick a scenario from [cases.json](cases.json), or bring a real task with identifying information removed. Keep the `check` and `exact` fields hidden from both assistants.
2. Use fresh conversations with the same model, materials and permissions. Give one the task with the skill invoked, and remove only the leading command for the baseline. Leave quoted text unchanged.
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
