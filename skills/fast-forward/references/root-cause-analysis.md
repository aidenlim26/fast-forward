# Root cause analysis

## When to use it

The result is surprising and plausible explanations call for different fixes. Use this when the person's next investment depends on which explanation fits. If the problem is already isolated, solve it directly. If the question is whether known skills can be skipped, use knowledge compression. An interruption alone calls for task resumption.

## Method

1. Specify what should have happened and the first observable mismatch. Work on one real record, attempt or handoff. Check whether the comparison itself is sound. Totals can hide missing items, different denominators or two mistakes cancelling out.
2. Check that the symptom reflects the intended outcome. A change in visits can hide a drop in successful completions. Choose one result to observe and check that the trial respects the time and permissions available. Pick the two most plausible explanations that would change the next move. Find the earliest point where they predict different observations. Use existing evidence first. A recent change, a single miss or a correlation is a lead.
3. Run the smallest safe check you can. Otherwise supply it ready to use, with expected outcomes. Hold other conditions steady. Prefer a read-only trace, an unaided retry before feedback or one comparison with a known good case. Never introduce a live failure to test a theory.
4. Tell the person what to do with the result. In data work, supply the final assertion as well as the initial probe when a plausible total could conceal bad records. Check missing, unexpected and repeated keys in the intended batch. If both causes could coexist or the check is inconclusive, preserve that uncertainty and narrow the next check. A small test can justify where to spend the next ten minutes without establishing a general cause.
5. Fix the demonstrated failure where authorised. Recheck the original requirement and one neighbouring case that must still work. For an unfamiliar skill, use a fresh example so recognition cannot masquerade as understanding.

For multiple dependent observations, leave the next check for each result in the order someone will need it. Include a known-good comparison or a control where an apparent pass can be misleading. Give the exact regression or transfer check that would retire the issue.

When the cause is established, repair it and use one representative run covering all required checks where possible. For stateful work, try consecutive changes without resetting. Verify what should persist and what should clear. Add isolated probes only where the result would change the repair.

## When to stop

Stop once the next action is justified. Skip speculative lists, demands to collect everything and diagnoses that leave the same action either way. If the user wants one hint or question, withhold the answer and the cue that would give it away.

## Example

A team wants to buy more ads. Sign-ups doubled from 20 to 40 while attendance stayed at 12. Some registrants say they never received the joining link.

> Trace one missed booking through the confirmation log before buying ads. Attendance per sign-up fell from 60% to 30%. Another 20 registrations produced no additional attendees.
>
> Pick a registrant who reported a missing link. Compare their booking with an attendee from the same session. If the booking exists but the confirmation was never queued, check the trigger and verify it with a test booking. If both were queued, check delivery status before changing the form. A delivery receipt alone cannot tell you whether they saw the message.

If the logs already show the trigger failed for a specific registration route, start there. If the request is just to calculate the two rates, give the rates.
