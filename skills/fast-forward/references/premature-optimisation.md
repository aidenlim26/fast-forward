# Premature optimisation detection

## When to use it

Someone is investing in scale, variants, polish or automation before knowing whether it will pay off. Apply Lean Startup's validated learning and the software principle YAGNI, “You Aren't Gonna Need It”.

## Method

1. Identify the assumption most likely to change the investment decision. Translate it into an observable signal such as successful completion, repeat use, error rate or time after corrections.
2. Pick the smallest representative test that could disprove it. Prefer a necessary task that tests the same assumption. Include hard cases and the current process as a baseline. Use safe copies and preserve essential quality.
3. State what would justify continuing, narrowing or stopping. Mark a proposed threshold as a proposal. Count setup, monitoring, checking, maintenance and exception handling.
4. If the user asked for a working implementation, deliver the required scope and isolate any speculative extensions.

## When to stop

Skip another pilot when demand and feasibility are established. Keep mandatory reliability, safety, accessibility, privacy and contractual work. Never invent time savings.

## Example

A developer wants to automate ticket triage for the whole support team.

> Try the rule on anonymised historical tickets with known outcomes, including ambiguous cases. Compare total handling time and missed escalations with manual triage. Automate only categories where review still saves effort and important cases stay visible.
