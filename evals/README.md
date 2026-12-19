# Checking Fast Forward

## Package checks

From the repository root, run the standard-library tests with Python 3.10 or later.

```sh
python3 -B -m unittest discover -s tests -v
```

The tests exercise the build in a temporary directory, compare both archives byte for byte with fresh builds, extract the skill, check the manual-invocation settings and follow the router links. They also try missing, empty, unexpected and linked files. The GitHub workflow runs these checks without calling a model.

After editing the skill, run `python3 tools/build.py` to refresh both ZIPs, then rerun the tests. A failed input check should leave the previous builds untouched. The archives contain the skill and its licence. No Python installation is required to use them.

## Behaviour checks

[The 24 cases](cases.json) use fictional inputs. They cover all eight guides, combined decisions, simple tasks, narrow formatting requests and conflicting or absent notes. They are examples for human review. A green build does not grade a model response.

1. Install the appropriate ZIP in a clean test environment. Confirm the host lists Fast Forward. Keep unrelated connectors off.
2. Give the assistant only the `prompt` and any `context` for a case. Start a fresh conversation for each one. For Claude Code, use `/fast-forward` for the leading invocation. Leave quoted text unchanged.
3. Use a synthetic vault or a fixture for cases with notes. To test retrieval itself, place those notes in a disposable vault and inspect the actual reads. Supplying context in the prompt tests reasoning only.
4. Compare the first reply with `check`. For `exact` cases compare the complete reply, including extra text and formatting. Record omissions, unsupported claims, unintended lookups and unnecessary steps.
5. Run ordinary tasks without the command too. Verify in the host that the skill was not selected implicitly. Check an unrelated follow-up after an explicit invocation.

A passing answer preserves every required deliverable and respects access limits. For example, a good translation plan can reuse one paragraph but still covers every other page. A good spelling correction contains only the corrected sentence.

## Does it save work?

Compare the same task, model, materials and permissions in fresh sessions with and without the skill. For an ordinary chat comparison, remove the leading invocation and express any control such as “chat only” in plain language. Hide which answer used the skill and vary the order. Include tasks where ordinary chat already works well.

| Record | What to look for |
| --- | --- |
| Outcome | Did both versions meet the actual brief? |
| Effort | Count preparation, reading, verification, corrections and work transferred to others. |
| Decision | Which step, if any, changed? Was that change justified? |
| Cost of a miss | Did either answer drop a requirement, expose private information or encourage an unsupported action? |

Treat equal results as a tie. A shorter answer alone is insufficient. Keep new examples separate from the ones used to write the guides. Repeat with different models before making claims about general performance.

To report a failure, share a minimal fictional prompt, expected behaviour, actual reply, app and version. Remove private material first.
