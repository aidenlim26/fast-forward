# Check competing plans

Use the bundled calculator when an intuitive ordering or selection could cost time or miss a hard constraint. If the choice is obvious, do it directly. Use the evidence the user already provided. Translate their words into the model yourself. Include an existing plan as a comparison only if it is valid and the costs are comparable.

If Python 3.10+ is available, run `python3 -I -B <skill>/scripts/solve.py`. Pass a single JSON object via standard input as data, keeping shell syntax separate. It reads no other input and writes only a result on standard output or a diagnostic on standard error. Use short unique task names. Do not put secrets or unnecessary personal information in the data.

## Check a changing quantity · switch

Compare 2–8 mutually exclusive ways to handle the same whole quantity. Use this for a one-off choice where costs jump at capacity or batch boundaries. Give low, high and now on one scale (0 to 1,000,000 inclusive, at most 5,000 values). The options must be equally acceptable at any quantity they serve. Use integer costs in one common unit, such as minutes or cents.

```json
{"kind":"switch","low":1,"high":10,"now":5,"options":[{"name":"Singles","each":3},{"name":"Packs of five","batch":5,"per_batch":12}]}
```

Total cost is `fixed + each × quantity + per_batch × ceil(quantity / batch)`. Supply at least one charge, even for zero. The other charges default to zero. Supply `batch` and `per_batch` together. Batch size must be positive. A fixed charge applies even at zero. All inputs for an option are whole numbers from 0 to 1,000,000. Use inclusive `min` and `max` on an option to limit availability. A single optional top-level `limit` excludes costs above it.

The result gives feasible `now_costs`, every contiguous range with the same cheapest options and two separate lists. `feasible_throughout` includes options that work everywhere. `best_throughout` identifies those always at least tied for best. An empty winner list means no option works at those quantities. Here, five singles cost 15 versus one pack at 12. At six, singles cost 18 versus two packs at 24. At eight the options tie again. If the decision is binding now, do not assume a switch remains possible.

Check the actual terms. This model cannot mix options, waive a fee at a subtotal or represent arbitrary changes in price. For those, check the full rule separately. Never substitute this simpler model.

## Choose activities · cover

Use up to 16 simultaneous choices for **serial effort** measured in whole minutes. Give every required outcome a minimum count. An option contributes at most one attempt to each outcome it covers. All selected options must be eligible. A named setup is paid once across options. Any pair listed in `excludes` cannot be selected together, in either order. Keep compulsory work even if covered elsewhere. If the person has already done a required task and it counts, keep it at zero remaining minutes. Do not double-count shared evidence.

```json
{
  "kind": "cover", "needs": {"graph": 1, "argument": 2}, "budget": 30,
  "setup": {"lab": 4},
  "options": [
    {"name": "Class", "minutes": 12, "covers": ["graph", "argument"], "required": true},
    {"name": "Practice", "minutes": 8, "covers": ["argument"], "setup": "lab", "excludes": ["Essay"]},
    {"name": "Essay", "minutes": 14, "covers": ["argument"]}
  ]
}
```

Read the coverage back against the original brief. The result ranks valid combinations by total minutes, then item count. The nearest alternative can be a tie or include extra work. The budget is optional. A negative margin states how much extra time the cheapest plan needs. If no combination meets the requirements, keep the missing requirement visible.

## Order required work · order

Use up to nine non-interruptible tasks on one day, whole positive minutes. This is a search over **possible orders**. List order alone adds no dependency. `after` lists required task numbers, starting at 1. Assign the same resource name to every task that consumes it. An omitted owner means “You”. Use a list for work that needs people together. Give unattended work its actual resource, separately from hands-on setup. Use one 24-hour clock. `opens` and `by` are hard windows on that task. Give every affected step the relevant window. `due` is the final target.

```json
{
  "kind": "order", "start": "09:00", "due": "09:40",
  "tasks": [
    {"name": "Rehearsal", "minutes": 15},
    {"name": "Launch export", "minutes": 3},
    {"name": "Export", "owner": "Computer", "minutes": 18, "after": [2]},
    {"name": "Approval", "owner": ["You", "Lead"], "minutes": 5, "after": [1,3], "opens": "09:20", "by": "09:30"}
  ]
}
```

Each task occupies its owners from start to finish. Check the sequence against the user's words, especially who hands work to whom. The solver finds an earliest achievable finish for these assumptions. `first_action_finish` compares finishes when each eligible task goes first for “You”. Null means that first choice cannot fit the prerequisites and windows. It can include necessary waiting. The latest start applies to the selected order only. Protect headroom if estimates are uncertain.

A late result can meet the hard windows but misses the final target. Infeasible means a later final deadline alone cannot solve the task that day. Check a feasible alternative before recommending a change. Keep permission boundaries.

## Return the useful part

Lead with the move that matters and a figure the user can check. If the obvious start is just as good, say so. Give the order, evidence or ready message needed to act. Show one useful contrast or threshold if it changes the choice. Keep internal data structures out of the reply.

If a model does not fit, use other available calculations or provide a checked feasible route and identify the limit. Do not drop tasks to meet a size cap, pretend an unavailable solver ran, assume estimates are exact, or call an unchecked plan optimal. Distinguish hours of effort from elapsed time.
