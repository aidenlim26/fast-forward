# What counts as useful?

The goal is to reach a required result with less total work. Count the cost of reading the answer, verifying it, correcting it and passing work to someone else. Keep the required quality, safety, approvals and learning intact.

For an engineer, that might mean reusing Friday's required data export as today's test. For a student, it might mean checking understanding with a compulsory question. For a team lead, it might mean sending the budget figures the chair needs to make a decision.

## Why these seven techniques?

The names come from the original Fast Forward library. The methods below are adaptations of existing work. Research on a method does not establish how much time this skill saves.

| Technique | Established idea | Decision boundary |
| --- | --- | --- |
| Constraint elimination | [ECRS work study](https://index.ieomsociety.org/index.cfm/item/44108) asks what activity can be eliminated. | Drop an assumed step only when the brief still passes. |
| Dependency elimination | The [Theory of Constraints](https://www.leanproduction.com/theory-of-constraints/) starts by identifying what limits progress. | Resolve the input that actually changes the work. If every answer leads to the same action, proceed. |
| Knowledge compression | [Curriculum compacting](https://gifted.uconn.edu/compacting/) checks existing proficiency. [Retrieval practice](https://pubmed.ncbi.nlm.nih.gov/21252317/) requires learners to reconstruct what they know. | Use an unaided example before trimming optional repetitions. Preserve required learning. |
| Outcome substitution | [Jobs to Be Done](https://www.christenseninstitute.org/theory/jobs-to-be-done/) asks what progress someone needs in their circumstances. | Substitute a smaller method only if it meets the same needs. |
| Work consolidation | The combination step in [ECRS](https://index.ieomsociety.org/index.cfm/item/44108) looks for related activities that can share work. | Reuse only genuinely common material. Deliver all audience-specific requirements. |
| Premature optimisation detection | [Lean Startup](https://leanstartup.co/resources/articles/lean-startup-method/) tests assumptions. [YAGNI](https://martinfowler.com/bliki/Yagni.html) highlights the cost of speculative functionality. | Test the risky assumption before investing. Preserve known reliability requirements. |
| Stopping criteria | Scrum's [Definition of Done](https://scrumguides.org/scrum-guide.html#definition-of-done) makes quality conditions explicit. | Stop discretionary polish when the brief is satisfied. Required checks stay open until verified. |

**Why separate elimination from substitution?** A recording required only for visual changes can be dropped from a background fix. A release decision still has to happen, even if an email can replace a meeting. These tests lead to different actions.

**Why keep just seven?** Checking an AI claim belongs wherever it could change a decision. Adding friction to every answer has a cost, as [research on AI overreliance](https://arxiv.org/abs/2102.09692) illustrates. Likewise, [research on interrupted work](https://pubsonline.informs.org/doi/10.1287/orsc.2017.1184) supports a short plan for resuming a task under pressure. Both behaviours remain available without extra commands. Timers, matrices and mandatory daily routines would often add steps without changing the result.

## How the skill chooses

[Strategy Frameworks](https://github.com/ironyjk/strategy-frameworks) uses `/think` to classify a request, choose relevant frameworks, apply them and synthesise the result. Fast Forward follows that sequence with a check before selection. If doing the task directly is cheapest, do it. Otherwise start with one technique. Add another only when a separate action changes.

For example, wait for a language decision before translating two documents. Once confirmed, translate the shared paragraph once. That leaves all unique text in both documents to finish. Each technique has [its own guide](../skills/fast-forward/references/) with selection criteria, a method, a stopping rule and an example.

## What we borrow from Strategy Frameworks

Use the [think skill](https://github.com/ironyjk/strategy-frameworks/blob/main/think/SKILL.md) as the reference on each revision. These are the design checks for v6.

| Reference behaviour | Fast Forward adaptation |
| --- | --- |
| Classify by domain and problem | Identify whether success means functioning software, independent learning or a decision someone can act on. The user need not choose a role. |
| Choose a specific primary method | Focus on the current obstacle. If the outcome is already obvious, answer directly. |
| Break ties using urgency and scope | Protect hard deadlines with reversible work. Keep an available hour distinct from a release cutoff. |
| Sequence complementary methods | Test an uncertain assumption before scaling. Stop if it removes the need for the next action. |
| Synthesise a single answer | Substitute a usable question, calculation or decision for a description of how to produce it. Avoid recapping what the draft already says. |

The reference is a design model. It supplies neither evidence of a specific success rate nor a runtime dependency. See [productivity and effort](productivity.md) for the measurement criteria.

## Repository conventions

On 19 December 2026, a [GitHub repository search](https://github.com/search?q=skills+in%3Aname%2Cdescription+fork%3Afalse+archived%3Afalse+stars%3A%3E15000&type=repositories&s=stars&o=desc) ranked non-archived, non-fork repositories by stars with “skills” in their name or description and over 15,000 stars. The first five results all contained installable skills. Stars measure repository popularity. They tell us little about time saved.

| Repository | Stars at review | Pattern worth adopting |
| --- | ---: | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb) | 352,587 | A dedicated skills directory, separate maintainer scripts and examples near the install command. |
| [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | 340,680 | Reusable skill directories with tests and host integrations outside them. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/794513ac4b188d2bca645a9e44e258c89c8ba92e) | 324,891 | Distinct documentation and provider metadata. |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | 241,980 | A single skill under `skills/` and a plain-text way to use it. |
| [anthropics/skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) | 209,697 | An installable directory with a `SKILL.md` entry point and marketplace discovery. |

All five included `skills/` and `.claude-plugin/marketplace.json`. These five results reflect that specific search on that date. Fast Forward uses a single public skill and seven plain Markdown references to avoid seven extra entries in the user's menu. [Agent Skills specification](https://agentskills.io/specification) · [Agent Plugins manifest](https://developers.openai.com/plugins/build/plugins)

[See how we tested the design](../tests/README.md).
