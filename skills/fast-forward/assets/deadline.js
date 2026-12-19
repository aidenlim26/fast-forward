function toMinutes(clock) {
  const [hours, minutes] = clock.split(":").map(Number);
  return hours * 60 + minutes;
}

function stamp(time) {
  const offset = Math.floor(time / 1440);
  const day = time - offset * 1440;
  const pair = x => String(x).padStart(2, "0");
  const clock = pair(Math.floor(day / 60)) + ":" + pair(day % 60);
  return offset === 0 ? clock : clock + " (" + (offset > 0 ? "+" : "") + offset + "d)";
}

// Explicit prerequisites and an owner's fixed order form an acyclic graph.
// A reverse pass carries *all* downstream cutoffs back to the starting tasks.
function schedule(tasks, start, due) {
  const rows = [];
  const last = new Map();
  tasks.forEach((task, i) => {
    const owner = (task.owner || "You").trim().toLowerCase();
    const parents = new Set((task.after || []).map(number => number - 1));
    if (last.has(owner)) parents.add(last.get(owner));
    last.set(owner, i);
    const ready = Math.max(start, ...Array.from(parents, p => rows[p].finish));
    const begin = task.opens ? Math.max(ready, toMinutes(task.opens)) : ready;
    const finish = begin + task.minutes;
    const limit = task.by ? Math.min(due, toMinutes(task.by)) : due;
    rows.push({ begin, finish, parents, limit, latest:limit - task.minutes, bound:i });
  });
  for (let j = rows.length - 1; j >= 0; j--) {
    const row = rows[j];
    for (const p of row.parents) {
      const latest = row.latest - tasks[p].minutes;
      if (latest < rows[p].latest) {
        rows[p].latest = latest;
        rows[p].bound = row.bound;
      }
    }
  }
  const finish = Math.max(...rows.map(row => row.finish));
  const misses = rows.map((r, i) => i).filter(i => rows[i].finish > rows[i].limit);
  misses.sort((a,b) => rows[a].limit - rows[b].limit);
  const latest = Math.min(...rows.map(row => row.latest));
  const first = rows.findIndex(row => row.latest === latest);
  return { rows, finish, misses, latest, first };
}

function showSchedule() {
  const tell = verdict();
  const group = el(workspace, "div", "", "grid");
  const start = field(group, "Available from", model.start);
  const due = field(group, "Finish by", model.due);
  const panel = el(workspace, "div");
  const view = model.tasks.map((task, i) => {
    const row = el(panel, "section", "", "row");
    const title = el(row, "div");
    el(title, "h3", (i + 1) + ". " + task.name);
    const who = task.owner || "You";
    const slot = (task.opens ? " · from " + task.opens : "") + (task.by ? " · by " + task.by : "");
    const needs = task.after?.length ? " · after " + task.after.join(", ") : "";
    el(title, "small", who + slot + needs);
    const input = field(row, "Minutes", task.minutes, 1, 1440, task.name + " · minutes");
    const span = el(row, "div");
    const range = el(span, "p", "", "result");
    const bar = track(span);
    const info = el(span, "small");
    return {input, span, range, info, bar};
  });
  el(workspace, "p", "Times use one clock and one day. Each person or resource works in the listed order. Different resources can overlap once the numbered prerequisites are met. Delays shared along a path do not add together.", "note");

  monitor(valid => {
    const from = toMinutes(start.value);
    const stop = toMinutes(due.value);
    if (!valid || !(from < stop)) {
      if (from >= stop) due.setAttribute("aria-invalid", "true");
      for (const v of view) {
        v.span.hidden = true;
        v.range.textContent = v.info.textContent = "";
      }
      tell("Check the times.", "Use a later finish on the same day and a whole number of minutes from 1 to 1,440 per task.", true);
      return;
    }
    const tasks = model.tasks.map((item, i) => ({...item, minutes:+view[i].input.value}));
    const snapshot = {...model, start:start.value.slice(0,5), due:due.value.slice(0,5), tasks};
    const { rows, finish, misses, latest, first } = schedule(tasks, from, stop);
    const length = Math.max(stop, finish) - from;
    rows.forEach((row, i) => {
      const v = view[i];
      v.span.hidden = false;
      v.range.textContent = stamp(row.begin) + " – " + stamp(row.finish);
      v.bar((row.begin - from) / length, (row.finish - from) / length);
      v.span.classList.toggle("warn", row.latest < row.begin);
      v.info.textContent = row.latest < row.begin
        ? "Needs " + minutes(row.begin - row.latest) + " earlier to meet all cutoffs"
        : "Latest start " + stamp(row.latest) + " · " + minutes(row.latest - row.begin) + " available";
    });
    if (misses.length) {
      const i = misses[0];
      const m = rows[i];
      tell("“" + tasks[i].name + "” misses " + stamp(m.limit) + " by " + minutes(m.finish - m.limit) + ".",
           "Earliest finish for this step is " + stamp(m.finish) + " in this order. " +
           (misses.length > 1 ? "There are " + misses.length + " missed cutoffs. " : "") +
           "Check the order or agree a new window before committing.", true);
      return snapshot;
    }
    const bound = rows[first].bound;
    const constraint = rows[bound].limit < stop
      ? "“" + tasks[bound].name + "” must finish by " + stamp(rows[bound].limit) + "."
      : "The final deadline limits the start.";
    tell(stamp(latest) + " is the latest start for “" + tasks[first].name + "”.",
      constraint + " With a " + stamp(from) + " start you finish at " + stamp(finish) + ". You have " + minutes(stop - finish) + " to spare at the end. The start can slip by " + minutes(latest - from) + ".");
    return snapshot;
  });
}

if (typeof document !== "undefined") showSchedule();
