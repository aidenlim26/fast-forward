function compare(options, count) {
  const per = options.map(o => o.work + o.review);
  const totals = options.map((o, i) => o.setup + per[i] * count);
  const difference = totals[0] - totals[1];
  const winner = difference === 0 ? -1 : Number(difference > 0);
  if (per[0] === per[1]) return { totals, winner, firstWin: null };
  const slow = Number(per[0] < per[1]);
  const fast = 1 - slow;
  const gap = options[fast].setup - options[slow].setup;
  const saving = per[slow] - per[fast];
  const firstWin = Math.max(1, Math.floor(gap / saving) + 1);
  const tie = gap > 0 && gap % saving === 0 ? gap / saving : null;
  return { totals, winner, firstWin, fast, tie };
}

function showComparison() {
  const tell = verdict();
  const count = field(workspace, "Number of uses", model.uses, 1);
  count.parentElement.className = "uses";
  const container = el(workspace, "div", "", "options");
  const choices = model.options.map(o => {
    const block = el(container, "section", "", "option");
    el(block, "h3", o.name);
    const total = el(block, "div", "", "total");
    const bar = track(block);
    const input = (title, value) => field(block, title, value, 0, 1000000, o.name + " · " + title);
    const setup = input("One-time setup", o.setup);
    const work = input("Work per use", o.work);
    const review = input("Review per use", o.review);
    return {
      total, bar,
      read: () => ({name:o.name, setup:+setup.value, work:+work.value, review:+review.value})
    };
  });
  el(workspace, "p", "All figures are minutes of work across everyone involved. Total = remaining setup + uses × (work + review). The comparison assumes constant costs and equally acceptable results.", "note");
  monitor(valid => {
    if (!valid) {
      choices.forEach(c => { c.total.textContent = "—"; c.bar(0, 0); });
      tell("Check the highlighted figures.", "Use whole minutes from 0 to 1,000,000 and 1 to 1,000,000 uses.", true);
      return;
    }
    const options = choices.map(c => c.read());
    const n = +count.value;
    const { totals, winner, fast, firstWin, tie } = compare(options, n);
    choices.forEach((choice, i) => {
      choice.total.textContent = minutes(totals[i]) + " total";
      choice.bar(0, totals[i] / Math.max(1, ...totals));
    });
    const delta = Math.abs(totals[0] - totals[1]);
    const result = winner === -1
      ? "Both take " + minutes(totals[0]) + "."
      : minutes(delta) + " saved with “" + options[winner].name + "”.";
    let rule;
    if (firstWin === null) {
      rule = "Equal time per use. The number of uses never changes the result.";
    } else {
      rule = tie ? "Equal at " + num(tie) + (tie === 1 ? " use. " : " uses. ") : "";
      rule += (firstWin === 1 ? "From the first use" : "From use " + num(firstWin) + " onwards") + ", “" + options[fast].name + "” takes less time overall.";
    }
    tell(result, rule);
    return {...model, uses:n, options};
  });
}

if (typeof document !== "undefined") showComparison();
