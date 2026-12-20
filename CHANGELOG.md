# Changes

## v32 · 20 December 2026

- Check that the right groups are present before approving a batch. Preserve legitimate new names when the roster is open.
- Test a value just beyond a supported boundary and correct it. Avoid giving a precise answer when a required rule is missing.
- Keep the v31 blind results separate from these targeted checks. Retain the same 18 techniques and on-demand behaviour.

## v31 · 20 December 2026

- Add Mistake proofing. Change the part of the task that lets a known error through. Check a working example, a likely mistake and the correction.
- Check copied wording locally when paraphrasing matters. Keep approved quotations intact. A wording check cannot tell whether a reader can identify someone.
- Evaluate work on recurring batches with the technique lines hidden. Compare the same requests with ordinary chat, v21 and a short prompt. Retain the wider tests and their failures.

## v30 · 20 December 2026

- Find the step someone struggles to carry out. Show it on their material before offering a shortcut.
- Separate a repeated mistake from a repetitive task. Let people adjust a setting that can change the answer. Test the setting as well as the data.
- Preserve instructions next to the calculator and worksheet references in the Markdown download. Compare with an assistant using the 36-word prompt.

## v29 · 20 December 2026

- Pick up recurring work from the request itself. Give the result and one way to run a meaningful next batch in the person's existing format.
- Carry uncertain dates, exact input versions and the cause of misleading numbers into the answer.
- Keep the time budget and note instructions in the single Markdown download when the worksheet files are unavailable.

## v28 · 20 December 2026

- Look for what somebody would still have to choose, prepare or verify after reading. Finish that part directly when possible. Give a specific way to proceed when important evidence is missing.
- Turn short sessions into a usable note. Set relative time ranges, save partial entries and copy a note made from the person's own observations. Keep the note unavailable if an entry is cleared.
- Update the development browser tests to Playwright 1.66.1. The skill does not depend on Playwright.

## v27 · 20 December 2026

- Put the decision and the fact that changes it first. Keep the cutoff or calculation that lets a reader respond when a number changes. Remove repeated explanations.
- Keep the scope of claims intact when editing. Check consecutive changes and an unaffected case when verifying a repair.
- Offer a new example of each missed or recovered step after independent practice. Start it now or save it for later. Keep the results separate.

## v26 · 20 December 2026

- Start from the last verified work. Show the evidence that changes the decision and give back the corrected work or a usable next step.
- Check variable batch sizes and misleading cases. A shortcut should still work when the next job gains another item.
- Add an offline list comparison. Keep leading zeros, catch repeats, separate missing IDs from unexpected ones and save revised lists.

## v25 · 20 December 2026

- Check a stronger plan against the first one that fits. Balance the tightest handoff and rehearse a likely failure before recommending a schedule.
- Use implementation intentions for an action people know how to perform but keep missing. Put a feasible step at the moment it matters.
- Give someone facing several later decisions a local guide with exact checks and drafts. Revising an earlier answer clears later choices. Save and resume when needed.

## v24 · 20 December 2026

- Let learners try again before seeing a solution. A saved set puts questions still needing work ahead of recoveries and leaves out both typed attempts. Ordinary one-pass practice stays available.
- Start from the user's intended move. Test it against the goal, complete the next usable piece and preserve a way to recover from a likely change.
- Vary example inputs when testing a fix, keep real constraints and verify the handoff.

## v23 · 20 December 2026

- Compare the outcome that matters with the activity being counted. Include effort, a fair denominator and any downside that changes the decision.
- Prepare a reusable offline sheet for repeated observations. Enter one or two groups, keep incomplete rows, save progress and distinguish an actual zero from an unknown result.
- Put the next stage of a handoff in the right person's hands. Preserve open decisions and track the replies needed before committing.

## v22 · 20 December 2026

- Add root cause analysis for a failure with competing explanations. Start with a safe check whose result changes the fix.
- Make the next move usable immediately. For example, preserve a timed attempt before showing an answer key, or give a cutoff for ending a call that shares time with another job.
- Check that both installers and the chat version carry the same decision rules, with all 15 guides linked.

## [v21](https://github.com/aidenlim26/fast-forward/tree/v21) · 20 December 2026

- Show the technique used at the top of a substantive reply. A second technique appears only when it changes a separate action. Keep exact outputs, standalone drafts and unaided exercises free of unwanted labels.
- Give the deciding fact in the opening sentence and include assumptions behind a calculation that changes the plan.

## [v20](https://github.com/aidenlim26/fast-forward/tree/v20) · 20 December 2026

- When one review window fails, check whether shifting it alone would protect delivery. The deadline worksheet and copied plan show the smallest request and the last workable handoff. They keep the original warning.
- Resume unaided exercises without adding a heading that gives the reasoning away. Keep flagged rows in recurring rankings unless the rule excludes them.
- Added a [guide to when to use Fast Forward](README.md) and [boundary checks](tests/README.md). The skill stays on demand with 14 techniques.

## [v19](https://github.com/aidenlim26/fast-forward/tree/v19) · 19 December 2026

- Resume an interrupted plan without repeating completed work. Report a new start time, tick finished steps and enter remaining minutes for work in progress. The worksheet rechecks prerequisites, resource order and hard handoffs.
- Copy a plain-text schedule that includes any missed cutoff. Save a local copy to keep progress. The portable chat instructions apply the same decision rule.
- Included the [published v18 retest](tests/README.md) and a [preview of the workshop calculator](docs/turnout.png) you can inspect before downloading.

## [v18](https://github.com/aidenlim26/fast-forward/tree/v18) · 19 December 2026

- Reopen a revised plan or cost comparison with your latest numbers. Reset in a saved copy returns to those numbers.
- Take only missed and unfinished practice questions into the next study session. Typed attempts stay out of the new file. Bring a new list from two spreadsheet columns or paste one question and answer per line.
- Added browser tests that close and reopen the actual downloads, including malformed lists, invalid inputs, multiple saves and text that looks like markup. No installed dependency is required to open the files.

## [v17](https://github.com/aidenlim26/fast-forward/tree/v17) · 19 December 2026

- Added [sensitivity analysis](skills/fast-forward/references/sensitivity-analysis.md) for decisions that depend on a changing fact. Separate a commitment due now from choices that can wait.
- Extended the optional calculator to compare up to eight options over 5,000 possible quantities, including ties, whole batches, capacity and unavailable routes.
- Tightened the reuse check to include the reason behind an answer. Added [twelve independently written cases](tests/benchmarks/decisions.json). The four conditions tied.

## [v16](https://github.com/aidenlim26/fast-forward/tree/v16) · 19 December 2026

- Added [standard work](skills/fast-forward/references/standard-work.md). Do today's task first. When the rules repeat, leave something the person can use on the next set of inputs.
- Added [five examples](docs/examples.md) produced by the skill during testing. Paste new data, check a different answer and keep the ones you use.
- Recorded [two comparisons](tests/README.md) with a separate check on new inputs. Treat incomplete explanations as misses, even if the new recommendation is right.

## [v15](https://github.com/aidenlim26/fast-forward/tree/v15) · 19 December 2026

- Added a local checker for the order of required work and the least-cost choice of overlapping activities. It can account for two people working together, availability windows, independent attempts, excluded pairs and setup shared across options.
- Added [eight complete comparisons](tests/benchmarks/routes.json) and tests against independent enumerations. All three conditions found the same best times.

## [v14](https://github.com/aidenlim26/fast-forward/tree/v14) · 19 December 2026

- Create a recalculating deadline plan, two-option effort comparison or independent practice set when a person will use it again. Each is a single offline file.
- The optional helper runs only on demand in a file-capable host. The portable Markdown version includes a text fallback.
- Tested all 18 generated working files in a new [comparison](tests/README.md). All three conditions handled every changed input.

## [v13](https://github.com/aidenlim26/fast-forward/tree/v13) · 19 December 2026

- Start or resume a concrete piece of work while keeping every commitment. A learner can try the next judgement independently. A returning user can continue from the last verified result.
- Added worked-example fading and task resumption to the same on-demand skill.
- Restored repository installation and stable plugin metadata. Replace the entire skill on upgrade to include all twelve guides.

## Preview history · 19 December 2026

The five earlier commits are preserved as development snapshots. The original experiments refer to the whole series as the “v8 preview”. The early manifests still carry their build-time versions. Use the current package for installation.

| Tag | Change |
| --- | --- |
| [v12](https://github.com/aidenlim26/fast-forward/tree/v12) | Preview packaging and comparisons with the shorter prompt |
| [v11](https://github.com/aidenlim26/fast-forward/tree/v11) | Keep restricted figures and indirect clues out of drafts |
| [v10](https://github.com/aidenlim26/fast-forward/tree/v10) | Put the actionable decision in the first sentence |
| [v9](https://github.com/aidenlim26/fast-forward/tree/v9) | Reconstruct requirements and compare overlapping choices |
| [v8](https://github.com/aidenlim26/fast-forward/tree/v8) | Show the method behind the decision |

- Reconstruct the work that remains from the acceptance conditions. Lead with the decision and its reason on open planning requests.
- Name the main technique once when it explains a decision. Preserve clean drafts, short answers and unaided practice.
- Added weighted set cover for choosing among overlapping activities. Treat setup costs, mandatory steps and independent attempts explicitly.
- Clarified that private source details can stay out of an internal message, including values that reveal a restricted number indirectly.
- Added [comparison results](tests/README.md) with a separate check on first sentences, a stronger chat prompt and the privacy correction. No real-world time gain has been established.

## [v7](https://github.com/aidenlim26/fast-forward/tree/v7) · 19 December 2026

- Added critical path analysis for deadlines with overlapping work and change impact analysis for revising dependent facts.
- Kept the seven original techniques and added guidance for resolving competing recommendations.
- Added an installation-free preview, examples for three audiences and comparison cases with practical file tasks.
- Hardened package generation against conflicting activation settings and interrupted replacements. The optional outcome tally now checks the 95% threshold before rounding.

**Upgrading** — Replace the entire previous skill folder or update through the installer you used. The invocation is unchanged. No account connection, migration or feedback step is needed.

## Earlier versions

| Tag | Change |
| --- | --- |
| [v6](https://github.com/aidenlim26/fast-forward/tree/v6) | Immediate deliverables, research notes and an optional local outcome tally. |
| [v5](https://github.com/aidenlim26/fast-forward/tree/v5) | Seven original names restored, dedicated modes removed. |
| [v4](https://github.com/aidenlim26/fast-forward/tree/v4) | Public MIT release with manual activation and separate export formats. |
| [v3](https://github.com/aidenlim26/fast-forward/tree/v3) | One entry point with seven techniques. |
| [v2](https://github.com/aidenlim26/fast-forward/tree/v2) | Optional read-only Obsidian context. |
| [v1](https://github.com/aidenlim26/fast-forward/tree/v1) | First on-demand task review. |
