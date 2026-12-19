# Dependency elimination

## When to use it

Multiple tasks are blocked or might become unnecessary after one answer. Borrow the first step of the Theory of Constraints by finding what currently limits progress.

## Method

1. Trace backwards from the required result. List the possible answers to the earliest unresolved question. Discard questions whose answers lead to the same work.
2. Check whether the answer already exists. Distinguish a proposal, estimate or AI summary from an actual decision. Where a fact controls the decision, verify it at the source.
3. Draft a precise request to whoever can settle it. Start only the work that survives either answer. Tie the next action to a specific event or deadline.

## When to stop

Keep required dependencies and approvals. If a decision is late, name the reversible fallback and what still needs confirmation. Once the constraint changes, reconsider the remaining work.

## Example

A technical lead is preparing two migrations. An existing client might still need the old API.

> Ask the account owner which API version the client is contractually entitled to use. Run the shared data checks now. If support has ended, drop the compatibility branch. Otherwise scope the adapter before committing to either migration.
