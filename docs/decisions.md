# What counts as useful?

The goal is to reach a required result with less total work. Count the cost of reading the answer, verifying it, correcting it and passing work to someone else. Keep the required quality, safety, approvals and learning intact.

For an engineer, that might mean reusing Friday's required data export as today's test. For a student, it might mean checking understanding with a compulsory question. For a team lead, it might mean sending the budget figures the chair needs to make a decision.

## Why these eighteen techniques?

Seven names come from the original Fast Forward library. Two additions in v7 address work that must happen in a particular order and work that is already partly complete. The preview added a way to choose among overlapping activities. Version 13 addresses starting unfamiliar work and resuming interrupted work. Version 16 looks at what happens the next time a job comes up. Version 17 separates what to commit to now from what to do once an unknown is settled. Version 22 addresses failures with competing explanations. Version 23 checks whether a measure can improve while the actual goal stalls. The methods below are adaptations of existing work. Research on a method does not establish how much time this skill saves.

| Technique | Established idea | Decision boundary |
| --- | --- | --- |
| Constraint elimination | [ECRS work study](https://index.ieomsociety.org/index.cfm/item/44108) asks what activity can be eliminated. | Drop an assumed step only when the brief still passes. |
| Dependency elimination | The [Theory of Constraints](https://www.leanproduction.com/theory-of-constraints/) starts by identifying what limits progress. | Resolve the input that actually changes the work. If every answer leads to the same action, proceed. |
| Knowledge compression | [Curriculum compacting](https://gifted.uconn.edu/compacting/) checks existing proficiency. [Retrieval practice](https://pubmed.ncbi.nlm.nih.gov/21252317/) requires learners to reconstruct what they know. | Use an unaided example before trimming optional repetitions. Preserve required learning. |
| Outcome substitution | [Jobs to Be Done](https://www.christenseninstitute.org/theory/jobs-to-be-done/) asks what progress someone needs in their circumstances. | Substitute a smaller method only if it meets the same needs. |
| Work consolidation | The combination step in [ECRS](https://index.ieomsociety.org/index.cfm/item/44108) looks for related activities that can share work. | Reuse only genuinely common material. Deliver all audience-specific requirements. |
| Premature optimisation detection | [Lean Startup](https://leanstartup.co/resources/articles/lean-startup-method/) tests assumptions. [YAGNI](https://martinfowler.com/bliki/Yagni.html) highlights the cost of speculative functionality. | Test the risky assumption before investing. Preserve known reliability requirements. |
| Stopping criteria | Scrum's [Definition of Done](https://scrumguides.org/scrum-guide.html#definition-of-done) makes quality conditions explicit. | Stop discretionary polish when the brief is satisfied. Required checks stay open until verified. |
| Critical path analysis | The [GAO schedule guide](https://www.gao.gov/products/gao-16-89g) and [PMI on resource levelling](https://www.pmi.org/learning/library/scheduling-resource-leveling-project-progression-8006) connect dependencies, time and resource availability. | Overlap independent work only when resources allow it. Check handoffs, fixed windows and the earliest required finish. |
| Change impact analysis | [NASA guidance on evaluating changes](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695459/SWE-080%2B-%2BTrack%2Band%2BEvaluate%2BChanges) traces a change through affected work products. | Update derived quantities and decisions, preserve unrelated matches and identify checks that no longer hold. |
| Weighted set cover | [MIT notes on set cover](https://classes.csail.mit.edu/6.856/current/Notes/n22-randomizedrounding.html) describe selecting a collection that covers every required element. | Compare the total cost of valid combinations. Retain compulsory work, independence requirements and shared setup costs. |
| Worked-example fading | The [Institute of Education Sciences practice guide](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf#page=20) recommends alternating worked solutions with independent problems. | Offer a parallel example when needed. Leave the next judgement to the learner. A request for unaided practice takes precedence. |
| Task resumption | [Leroy and Glomb](https://pubsonline.informs.org/doi/10.1287/orsc.2017.1184) studied short ready-to-resume plans at interruptions. | Leave a specific restart point before leaving. On return, act on it. Check what has changed first. |
| Standard work | The [Lean Enterprise Institute](https://www.lean.org/lexicon-terms/standardized-work/) describes a repeatable sequence for a known process. [Programming by examples](https://www.microsoft.com/en-us/research/publication/programming-examples-applications-data-wrangling/) highlights how a single example can support many interpretations. | Extract the stable operation and keep the input format. Test a changed batch before offering the result for reuse. Do not automate a judgement call. |
| Sensitivity analysis | [HM Treasury’s Green Book, sections 6.102–6.104](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026) describes the values at which the preferred option changes. | Check which options work across the stated range, including exact ties. Distinguish a decision that must hold throughout from a choice that can wait. |
| Root cause analysis | [ASQ](https://asq.org/quality-resources/root-cause-analysis) describes finding causes. [Google SRE](https://sre.google/sre-book/effective-troubleshooting/) tests hypotheses against observations. | Find one safe check whose outcomes send the person to different fixes. Avoid claiming the check establishes a sole cause. |
| Performance measurement | [GOV.UK](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service) starts with the service purpose. [IHI](https://www.ihi.org/library/model-for-improvement/establishing-measures) distinguishes outcomes, processes and adverse effects. | Measure success for the intended recipient and check a side effect if it could reverse the choice. Compare like populations. |
| Implementation intentions | [Sheeran and colleagues](https://doi.org/10.1080/10463283.2024.2334563) studied plans linking a recognisable situation to an action. | A person already knows the step but misses the chance to act. Check the cue against the last miss and place the step before the opportunity closes. |
| Mistake proofing | [ASQ](https://asq.org/quality-resources/mistake-proofing) describes preventing errors or making them apparent. [Microsoft](https://learn.microsoft.com/en-us/windows/apps/design/controls/dialogs-and-flyouts/dialogs) recommends specific button labels. | Prevent a known slip at the point of action. A label can explain what the action preserves. A local check can flag copied wording. |

**Why a separate route for missing a known action?** Standard work helps repeat a process with different inputs. Task resumption restores interrupted work. A learner who keeps looking at the answer too soon has neither problem. The new method moves a specific action to a point they reliably encounter. The research did not test Fast Forward. Like the primary and secondary choices in Strategy Frameworks, a second method must change another action. A simple cue needs no additional guide or mode.

**Why separate elimination from substitution?** A recording required only for visual changes can be dropped from a background fix. A release decision still has to happen, even if an email can replace a meeting. These tests lead to different actions.

**What did v7 add?** All tasks may be compulsory, yet a different order can protect the deadline. All facts may be known, yet one revised input can invalidate a previously sound conclusion. The new guides deal with these situations directly. They adapt established methods to everyday tasks. They do not certify a formal project schedule or compliance review.

**Why add weighted set cover?** Work consolidation shares preparation across fixed outputs. In set cover, users can choose which activities to do at all. One expensive activity covering everything can be slower than three smaller ones. Use a complete comparison or a lower bound before calling a choice optimal. The [practice example](examples.md) gives a checkable case that all three assistants solved. The method documents how to reach that decision. The test did not establish a unique advantage.

**Why stop there?** Checking an AI claim belongs wherever it could change a decision. Adding friction to every answer has a cost, as [research on AI overreliance](https://arxiv.org/abs/2102.09692) illustrates. Likewise, [research on interrupted work](https://pubsonline.informs.org/doi/10.1287/orsc.2017.1184) supports a short plan for resuming a task under pressure. Both behaviours remain available without extra commands. Timers, matrices and mandatory daily routines would often add steps without changing the result.

## How should earlier work affect the answer?

Follow Strategy Frameworks in matching the specific obstacle first and using a second method only if it changes the action. When an answer depends on an earlier attempt, identify its source, version and acceptance condition. Recalculate the part that affects the decision, including any remaining gap. In a fresh chat the same approach should work on a pasted excerpt. A vault stays optional.

A recurring job needs two tests. Change the size of the next batch. Then make a plausible bad case look successful, such as equal totals hiding two missing IDs or three wrong examples agreeing with each other. An exact match cannot prove acceptance. Keep the original record and identify what needs checking.

## When to compare competing plans

The [job-shop scheduling example](https://developers.google.com/optimization/scheduling/job_shop) separates precedence, resource exclusivity and the time of the final completion. Our order checker enumerates dependency-respecting task sequences, placing each operation at its earliest possible time for that order. Every legal non-interruptible schedule has an ordering by start time. Placing those tasks as early as their prerequisites, resource order and opening times allow cannot delay a successor. The minimum finish across orders is therefore attainable under these assumptions. Different orders can describe the same timetable.

This is a small, one-day model with fixed durations. A later final deadline might fix a late result. It cannot repair a missed hard review window if no order fits. The [calculator guide](../skills/fast-forward/references/solve.md) explains the limits. The optional checker also enumerates small weighted set cover choices. Coverage does not establish quality or independent learning. Check eligibility first.

## How the skill chooses

[Strategy Frameworks](https://github.com/ironyjk/strategy-frameworks) uses `/think` to classify a request, choose relevant frameworks, apply them and synthesise the result. Fast Forward follows that sequence with a check before selection. If doing the task directly is cheapest, do it. Otherwise start with one technique. Add another only when a separate action changes.

The [Strategy Frameworks selection rules](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md) favour specific problems over broad signals. A repeated error may have an unknown cause, a missed opportunity or an avoidable trap in the work. Diagnose an unknown cause. Use a cue for an action people forget. Where the design allows the slip, change that design first. A short draft can embody this correction without displaying a method name.

For example, wait for a language decision before translating two documents. Once confirmed, translate the shared paragraph once. That leaves all unique text in both documents to finish. Each technique has [its own guide](../skills/fast-forward/references/) with selection criteria, a method, a stopping rule and an example.

To decide whether a batch is ready, first identify what is uncertain. A known requirement with missing evidence points to Stopping criteria. A repeated import that accepts a substitution points to Mistake proofing within Standard work. This follows the specific-over-general rule in [Strategy Frameworks](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md). The result can be a single sentence naming the outstanding item. A list that legitimately changes each time should still accept new names.

## Which comparison answers the question?

In the [Strategy Frameworks selector](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md), a performance question has a different starting point from a causal investigation. Here the test is whether a better number could still leave the user worse off. When output rises along with rework, count accepted output per unit of labour, including corrections. When a sample changes composition, report the observed averages and compare equivalent groups. Applying the same weights to both sets of group rates follows the logic of [direct standardisation](https://fingertips.phe.org.uk/static-reports/public-health-technical-guidance/Standardisation/Overview_standardisation.html).

For repeated counts the worksheet divides the sum of outcomes by the sum of eligible units over complete observations. A day with 50 attempts carries more weight than a day with five. Check whether that is the comparison the person needs. A missing day could change the conclusion. Do not present a pooled rate as an equally weighted mean of days.

## When a result is surprising

A person about to redo a course may have a gap in knowledge, a pacing problem or both. [Retrieval practice research](https://doi.org/10.1007/s10648-021-09595-9) supports asking learners to retrieve what they know. It does not establish a diagnostic cutoff. Keep the original attempt and retry before seeing the solution. Use the result to choose one small intervention and check it on a fresh example.

Following the [Strategy Frameworks selector](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md), choose by the decision. Recovering an interrupted investigation calls for task resumption. Finding which step lost data calls for root cause analysis. Deciding whether to skip optional practice calls for knowledge compression. A wrong denominator already visible in the person's work can go straight to a worked example. These distinctions change the first task the person actually performs.

## How to handle an interrupted deadline

A half-finished schedule exposes a gap between task resumption and critical path analysis. The first establishes what is done. The second uses what remains to find the limiting handoff. Following the [Strategic Thinking selector](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md), use the second technique only when timing can change what the person does. A request to continue writing a paragraph needs no calendar.

[Parnin and Rugaber](https://chrisparnin.me/pdf/parnin-sqj11.pdf) describe how developers recover context when they resume programming. [Leroy and Glomb](https://pubsonline.informs.org/doi/10.1287/orsc.2017.1184) examined making a brief plan when interrupted. Neither study tested this worksheet. The test here is narrower. An interrupted user should be able to change the time, keep confirmed progress, see an impossible handoff and take the revised plan into their existing workflow.

## When time and understanding are both in doubt

Apply the [Strategy Frameworks selector](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md) to the learner's actual decision. If a mistake is isolated, demonstrate the missing step. If two explanations remain plausible, preserve the chance to try before showing feedback. For an independent learner this can be a second attempt in the practice file. A live tutor should wait for the learner. The first and second attempts share a question, so practice and familiarity can affect the result. Neither the self-rating nor the file proves mastery.

A learner may remember the exact answer just seen. For a separate check, use a new example of the same step. The learner rates the attempt. Check the reasoning before making a decision about future study. The skill can verify that the question texts differ, while the author must check that each new question tests the intended distinction.

## A session that produces a note

A plan for a half-hour review can still leave a student with a long list of moments to sort. Set a limit and a criterion for picking one. When the results are unknown until the session, turn the observations directly into the handoff. The person checks the wording and decides whether to share it. Use the original task to choose the medium. For an ordinary message, send back a draft in the reply.

## What we borrow from Strategy Frameworks

Use the [think skill](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md) as the reference on each revision. The original preview brought the primary method and core insight into the answer itself.

| Reference behaviour | Fast Forward adaptation |
| --- | --- |
| Classify by domain and problem | Identify whether success means functioning software, independent learning or a decision someone can act on. The user need not choose a role. |
| Choose a specific primary method | Identify the method on the first line. Keep the decision and deciding fact together immediately below. |
| Break ties using urgency and scope | Protect hard deadlines with reversible work. Keep an available hour distinct from a release cutoff. |
| Sequence complementary methods | Test an uncertain assumption before scaling. Stop if it removes the need for the next action. |
| Identify the core insight | Put a usable choice and the number, rule or fact that determines it in the first sentence. |
| Synthesise a single answer | Substitute a usable question, calculation or decision for a description of how to produce it. Avoid recapping what the draft already says. |

The reference is a design model. It supplies neither evidence of a specific success rate nor a runtime dependency. See [productivity and effort](productivity.md) for the measurement criteria.

## What the most installed skills do well

On 19 December 2026 we checked the [all-time Skills leaderboard](https://skills.sh/), then read each skill at the GitHub revision linked below. The [directory documents](https://skills.sh/docs) installs reported by the CLI. These numbers are rounded. They cannot tell us how many individuals use a skill, how often they use it or whether it improves their work.

| Rank | Public skill | Installs shown | Useful pattern adopted here |
| --- | --- | ---: | --- |
| 1 | [find-skills](https://github.com/vercel-labs/skills/blob/97dc068369c333513f644050f39315cb745d73d4/skills/find-skills/SKILL.md) | 4.9M | Make the first action obvious and give a fallback. The README has a copyable preview, a full text file and a single install command. |
| 2 | [agent-browser](https://github.com/vercel-labs/agent-browser/blob/bc164e7293773c52daa7444d79984543099a5c2f/skills/agent-browser/SKILL.md) | 2.1M | Keep discovery light. One entry point loads the relevant reference, and the packaged references match that version. |
| 3 | [design-mobile-apps](https://github.com/designed-by-ai/skills/blob/f47b51b1bccec1eb6394709edd0230db0c32863f/skills/design-mobile-apps/SKILL.md) | 2.1M | Route by the work in front of you. An existing draft that needs a correction gets a different process from a new decision. |
| 4 | [hyperframes-cli](https://github.com/heygen-com/hyperframes/blob/a0e2ff4e28e66dee98f0d8b67223310d55a8398f/skills/hyperframes-cli/SKILL.md) | 2.0M | Match jobs to concrete operations. Check the result and make failures actionable. We exercise the actual build command, including a forced failure. |
| 5 | [hyperframes](https://github.com/heygen-com/hyperframes/blob/a0e2ff4e28e66dee98f0d8b67223310d55a8398f/skills/hyperframes/SKILL.md) | 2.0M | Preserve editable work, then inspect the output. The file trials check both what changed and what stayed untouched. |

Two top-five entries belong to the same repository. For a fifth distinct implementation we also read [grill-me](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grill-me/SKILL.md), ranked seventh at 1.7M installs. It keeps its manual entry point tiny and delegates to a related skill. Fast Forward uses the same idea with local references to avoid a dependency on another installed skill.

### How closely do we follow the strategy library?

The [reference implementation](https://github.com/ironyjk/strategy-frameworks/blob/146aa1c4dfe0eccc51a77c25a32f3e1958773f6c/think/SKILL.md) uses a detection matrix, primary and secondary frameworks, conflict resolution and one combined answer. We use the same selection process internally. Time and scope break ties. For example, first resolve a pending change that could cancel work, then schedule the remaining steps. A changed input takes precedence over reusing a stale calculation.

Fast Forward names the primary technique above the answer. A second name needs a separate consequence. Keep the label out of copy-ready work, exact output and exercises where it would give away the next step. All guides still fit in one installable folder. The work often takes less time than a formal strategy analysis would. There is no requirement to select a method for every prompt.

## Earlier comparison by GitHub stars

On 19 December 2026, a [GitHub repository search](https://github.com/search?q=skills+in%3Aname%2Cdescription+fork%3Afalse+archived%3Afalse+stars%3A%3E15000&type=repositories&s=stars&o=desc) ranked non-archived, non-fork repositories by stars with “skills” in their name or description and over 15,000 stars. The first five results all contained installable skills. Stars measure repository popularity. They tell us little about time saved.

| Repository | Stars at review | Pattern worth adopting |
| --- | ---: | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb) | 352,587 | A dedicated skills directory, separate maintainer scripts and examples near the install command. |
| [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | 340,680 | Reusable skill directories with tests and host integrations outside them. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/794513ac4b188d2bca645a9e44e258c89c8ba92e) | 324,891 | Distinct documentation and provider metadata. |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | 241,980 | A single skill under `skills/` and a plain-text way to use it. |
| [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | 209,697 | An installable directory with a `SKILL.md` entry point and marketplace discovery. |

All five included `skills/` and `.claude-plugin/marketplace.json`. These five results reflect that specific search on that date. Fast Forward uses a single public skill and nine plain Markdown references to avoid nine extra entries in the user's menu. [Agent Skills specification](https://agentskills.io/specification) · [Agent Plugins manifest](https://developers.openai.com/plugins/build/plugins)

[See how we tested the design](../tests/README.md).
