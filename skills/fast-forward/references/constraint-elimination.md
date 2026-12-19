# Constraint elimination

## When to use it

The user suspects a costly step is necessary because of habit, a template or a previous project. Apply the elimination step from work study.

## Method

1. Trace the step to a current requirement, a user preference, a dependency or an assumption. Identify the person or system that accepts the result.
2. Remove the step in a thought experiment. Check each acceptance condition, including any need for an audit trail, accessibility or review.
3. Drop it only if every condition still holds. If authority is unclear, ask the owner the narrowest useful question and give a reversible action in the meantime.

## When to stop

Keep explicit constraints even when another route looks faster. If a genuine function would be lost, consider an alternative way to fulfil it. Never infer a waiver from silence.

## Example

An engineer expects to record a walkthrough for every change. The team explicitly requires recordings only for visible changes. This patch corrects a background retry.

> Skip the recording. Include the retry test and the required review. Revisit the recording if the change affects what a user sees.
