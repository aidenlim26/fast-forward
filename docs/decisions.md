# Why these eight techniques?

A technique earns a place if it changes a specific action, has a recognisable situation where it helps, and has a clear reason to leave it out. The cost includes checking the answer, correcting mistakes and any work passed to someone else.

The [Strategy Frameworks selector](https://github.com/ironyjk/strategy-frameworks) inspired the design. One entry point chooses relevant guides and combines the results. Fast Forward adds an early exit. If the ordinary answer is already the shortest useful route, give it immediately.

## Changes from v3

| Decision | Practical consequence |
| --- | --- |
| Merge constraint elimination and outcome substitution | First check whether the step is required. If it serves a real purpose, look for a cheaper way to meet that purpose. A required PDF stays a PDF. |
| Keep unblocking and reuse separate | The first can eliminate an entire branch of work. The second reduces repeated effort across outputs that still have to exist. |
| Keep targeted practice | A confident explanation from a tutor cannot establish what a learner can do unaided. Keep mandatory practice. |
| Keep testing before investment and stopping criteria separate | One asks whether to begin a costly build. The other asks whether more work on an existing result is justified. |
| Add a decisive claim check | When one number or statement would change a decision, verify that point first. A targeted check leaves the rest unverified. |
| Add a restart note | A real interruption can make the next session expensive. Capture the last verified state and the first useful check. Skip the recap if the next move is obvious. |

## Evidence behind the choices

These studies tested related behaviours. None evaluated Fast Forward.

**Interruptions.** In four studies, Leroy and Glomb found that briefly planning how to return to interrupted work reduced attention left on that work when people anticipated time pressure. That supports a short, specific restart note at a real interruption. It gives no reason to append a recap to every answer. [Organization Science](https://pubsonline.informs.org/doi/10.1287/orsc.2017.1184)

**Waiting for decisions.** A review of 642 tests found stronger effects when plans tied an action to a condition, with motivation and rehearsal also relevant. We use that idea inside existing guides. “If guest login fails by the print deadline, print the samples” can replace preparing every branch now. [Sheeran, Listrom and Gollwitzer](https://doi.org/10.1080/10463283.2024.2334563)

**AI review.** A field experiment with 758 consultants showed that the usefulness of AI varied across tasks. Another experiment with 199 participants found that requiring more deliberation could reduce overreliance on AI, yet participants liked the most effective interventions least. We reserve the extra check for evidence that could change what someone does. [Harvard Business School AI Institute](https://aiinstitute.hbs.edu/navigating-the-jagged-technological-frontier/) and [Buçinca, Malaya and Gajos](https://arxiv.org/abs/2102.09692)

**Learning.** Research on retrieval practice found benefits when learners reconstructed knowledge. A separate experiment with developers learning an unfamiliar programming library found that AI assistance could hurt conceptual understanding and debugging. One fresh diagnostic can identify a gap. One correct answer alone is weak evidence of lasting mastery. [Karpicke and Blunt](https://pubmed.ncbi.nlm.nih.gov/21252317/) and [Shen and Tamkin](https://arxiv.org/abs/2601.20245)

## What stayed out

- **Fixed timers and daily routines.** Useful for some people, but the skill often has no evidence about their energy or available time. Respect a time budget when supplied.
- **Priority matrices and a separate planning step.** A ranked list adds little when the bottleneck is a single pending answer. Use the relevant dependency directly.
- **Automatic delegation or bulk fact-checking.** The user may want a particular check or deliverable. Honour that scope and keep consequential actions under their control.
- **A ninth guide for if–then plans.** A trigger fits within unblocking, resuming and stopping. A separate selection would often repeat the same advice.

## What would change the design?

Measure the final outcome, including verification and rework. A faster first draft can create more work later. [METR's experiment update](https://metr.org/blog/2026-02-24-uplift-update/) illustrates why task selection and time measurement can distort productivity estimates.

Keep examples where the ordinary reply wins. If the same technique repeatedly adds explanation without changing the next step, narrow its trigger or remove it. [Evaluation instructions](../evals/README.md)
