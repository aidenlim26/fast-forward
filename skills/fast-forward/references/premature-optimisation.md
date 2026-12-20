# Premature optimisation detection

## When to use it

Someone is investing in scale, variants, polish or automation before knowing whether it will pay off. Apply Lean Startup's validated learning and the software principle YAGNI, “You Aren't Gonna Need It”.

## Method

1. Identify the assumption most likely to change the investment decision. Translate it into an observable signal such as successful completion, repeat use, error rate or time after corrections.
2. For recurring work, compare like with like. From today, exclude effort already spent. Per-run effort saved equals current effort minus new hands-on effort, review and fixes across everyone affected. Separate waiting time from staff time. Compare the remaining setup and upkeep with total savings over realistic remaining uses. For constant per-run savings, divide remaining setup by positive net savings per run. Round up for whole uses. Equality only recovers the investment. If savings are zero or negative, there is no time payoff on those figures.
3. If the evidence already decides the question, skip the pilot. Otherwise pick a safe, representative test that could disprove the assumption. Prefer a necessary task. Include exceptions and compare with the current process.
4. State what would justify continuing, narrowing or stopping. Label any proposed threshold. Where a cost is missing, give the condition that would change the decision instead of making up an estimate.
5. If the user asked for a working implementation, deliver the required scope and isolate any speculative extensions.

If the plan saves time by preventing a failure, compare against the cheapest improvement they can make now. Test one instance of the suspected failure before projecting savings. Count remaining uses, checks and maintenance. Compare the volume that disappears with the volume entering the workflow. Charge setup once. When the calculator includes it, a positive saving already clears that cost. Leave an updateable rule if a forecast is fragile.

## When to stop

Skip another pilot when demand and feasibility are established. Keep mandatory reliability, safety, accessibility, privacy and contractual work. Never invent time savings.

## Example

A developer wants to automate ticket triage for the whole support team.

> Try the rule on anonymised historical tickets with known outcomes, including ambiguous cases. Compare total handling time and missed escalations with manual triage. Automate only categories where review still saves effort and important cases stay visible.
