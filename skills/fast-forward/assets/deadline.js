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
function schedule(tasks, start, due, done = new Set()) {
  const rows = [], pending = [];
  const last = new Map();
  for (const [i, task] of tasks.entries()) {
    const owner = (task.owner || "You").trim().toLowerCase();
    const parents = new Set((task.after || []).map(number => number - 1));
    if (last.has(owner)) parents.add(last.get(owner));
    last.set(owner, i);
    // A completed row cannot hide an outstanding prerequisite. Never infer
    // completion from the clock or assign invented times to past work.
    for (const p of parents) if (rows[p] === null) parents.delete(p);
    if (done.has(i)) {
      if (parents.size) return { conflict: {task:i, needs:parents.values().next().value} };
      if (task.opens && start <= toMinutes(task.opens)) {
        return { conflict: {task:i, opens:task.opens} };
      }
      rows.push(null);
      continue;
    }
    pending.push(i);
    const ready = Math.max(start, ...Array.from(parents, p => rows[p].finish));
    const begin = task.opens ? Math.max(ready, toMinutes(task.opens)) : ready;
    const finish = begin + task.minutes;
    const limit = task.by ? Math.min(due, toMinutes(task.by)) : due;
    rows.push({ begin, finish, parents, limit, latest:limit - task.minutes, bound:i });
  }
  if (!pending.length) return {rows, finish:null, misses:[], latest:null, first:null};
  for (let j = rows.length - 1; j >= 0; j--) {
    const row = rows[j];
    if (!row) continue;
    for (const p of row.parents) {
      const latest = row.latest - tasks[p].minutes;
      if (latest < rows[p].latest) {
        rows[p].latest = latest;
        rows[p].bound = row.bound;
      }
    }
  }
  const finish = Math.max(...pending.map(i => rows[i].finish));
  const misses = pending.filter(i => rows[i].finish > rows[i].limit);
  misses.sort((a,b) => rows[a].limit - rows[b].limit);
  const latest = Math.min(...pending.map(i => rows[i].latest));
  const first = pending.find(i => rows[i].latest === latest);
  return { rows, finish, misses, latest, first };
}

// A later cutoff can help only if every other obligation still fits. The
// earliest pass ignores cutoffs. The latest starts of direct successors
// already include all downstream limits and the owner's next job.
function handoffWindow(plan, due) {
  if (plan.conflict || plan.misses.length !== 1 || plan.finish > due) return null;
  const i = plan.misses[0];
  const earliest = plan.rows[i].finish;
  let latest = due;
  for (const row of plan.rows) {
    if (row?.parents.has(i)) latest = Math.min(latest, row.latest);
  }
  return {earliest, latest};
}

function handoffRequest(plan, due) {
  const window = handoffWindow(plan, due);
  if (!window) return "";
  const {earliest, latest} = window;
  return "If the cutoff can move, ask for " + stamp(earliest) + ". That would put delivery at " +
    stamp(plan.finish) + ". " + (latest === earliest
      ? "There is no room for any further delay."
      : "The latest handoff that still works is " + stamp(latest) + ".");
}

// Plain text for a handoff. Include the constraints whoever takes over needs,
// even if the projected finish still falls before the overall deadline.
function planText(tasks, plan, due) {
  if (plan.conflict || plan.first === null) return "";
  const {rows, first, latest, finish, misses} = plan;
  const lines = [
    (misses.length ? "Needs a change" : "Remaining plan") + " · finish " + stamp(finish) + " · due " + stamp(due)
  ];
  if (misses.length) {
    for (const i of misses) {
      lines.push(tasks[i].name + " would miss " + stamp(rows[i].limit) + " by " + (rows[i].finish - rows[i].limit) + " min.");
    }
    const request = handoffRequest(plan, due);
    if (request) lines.push(request);
  } else {
    lines.push("Start " + tasks[first].name + " by " + stamp(latest) + ".");
  }
  const pending = tasks.map((_, i) => i).filter(i => rows[i]);
  pending.sort((a, b) => rows[a].begin - rows[b].begin);
  for (const i of pending) {
    const {name, owner, opens, by} = tasks[i];
    const {begin, finish} = rows[i];
    lines.push(stamp(begin) + "–" + stamp(finish) + "  " + name +
      (owner ? " · " + owner : "") + (opens ? " · from " + opens : "") + (by ? " · by " + by : ""));
  }
  return lines.join("\n");
}

function handoffControl() {
  const area = el(workspace, "div", "", "handoff");
  let text = "";
  const copy = button(area, "Copy as text", async () => {
    const value = text;
    if (!value) return;
    try {
      await navigator.clipboard.writeText(value);
      if (text === value) status.textContent = "Schedule copied.";
    } catch {
      if (text !== value) return;
      manual.hidden = false;
      manual.value = value;
      manual.focus();
      manual.select();
      status.textContent = "Select and copy the text below.";
    }
  }, true);
  const status = el(area, "small", "Remaining steps and times.");
  status.setAttribute("role", "status");
  const manual = el(area, "textarea");
  manual.readOnly = true;
  manual.setAttribute("aria-label", "Remaining schedule");
  return value => {
    if (text !== value) {
      text = value;
      status.textContent = "Remaining steps and times.";
      manual.value = "";
      manual.hidden = true;
    }
    area.hidden = !value;
    copy.disabled = !value;
  };
}

function showSchedule() {
  const tell = verdict();
  const handoff = handoffControl();
  const group = el(workspace, "div", "", "grid timing");
  const start = field(group, "Planned start", model.start);
  const due = field(group, "Finish by", model.due);
  const resume = field(group, "Resume at", model.progress?.at || "");
  resume.required = false;
  const help = el(workspace, "p", "Back after a break? Set “Resume at”, tick finished steps and enter the minutes left for anything in progress.", "note return");
  help.id = "resume-help";
  resume.setAttribute("aria-describedby", help.id);
  const panel = el(workspace, "div");
  const view = model.tasks.map((task, i) => {
    const row = el(panel, "section", "", "row");
    const title = el(row, "div");
    el(title, "h3", (i + 1) + ". " + task.name);
    const who = task.owner || "You";
    const slot = (task.opens ? " · from " + task.opens : "") + (task.by ? " · by " + task.by : "");
    const needs = task.after?.length ? " · after " + task.after.join(", ") : "";
    el(title, "small", who + slot + needs);
    const label = el(title, "label", "", "tick");
    const box = el(label, "input");
    box.type = "checkbox";
    box.defaultChecked = model.progress?.done.includes(i + 1) || false;
    box.setAttribute("aria-label", "Done · " + (i + 1) + ". " + task.name);
    el(label, "span", "Done");
    controls.push(box);
    const input = field(row, "Minutes", task.minutes, 1, 1440, task.name + " · minutes");
    const span = el(row, "div");
    const range = el(span, "p", "", "result");
    const bar = track(span);
    const info = el(span, "small");
    return {input, box, row, span, range, info, bar};
  });
  el(workspace, "p", "One day, one clock. Each resource follows the listed order. Separate resources can overlap after their prerequisites. Delays on the same path share the available time. Check past deadlines against actual finish times.", "note");

  monitor(valid => {
    const done = new Set();
    view.forEach((v, i) => {
      const checked = v.box.checked;
      if (checked) done.add(i);
      v.input.disabled = checked && v.input.validity.valid;
      v.row.classList.toggle("finished", v.input.disabled);
    });
    const planned = toMinutes(start.value);
    const stop = toMinutes(due.value);
    const from = resume.value ? toMinutes(resume.value) : planned;
    function block(heading, detail, input) {
      handoff("");
      input?.setAttribute("aria-invalid", "true");
      for (const v of view) {
        v.span.hidden = true;
        v.range.textContent = v.info.textContent = "";
      }
      tell(heading, detail, true);
    }
    if (!valid || !(planned < stop)) {
      return block("Check the times.", "Use a later finish on the same day and a whole number of minutes from 1 to 1,440 per task.", planned >= stop ? due : null);
    }
    if (from < planned || (done.size && from === planned)) {
      return block("When did you resume?", "Enter a time after the planned start on the same day.", resume);
    }
    const tasks = model.tasks.map((item, i) => ({...item, minutes:+view[i].input.value}));
    const snapshot = {kind:model.kind, title:model.title, start:start.value.slice(0,5), due:due.value.slice(0,5), tasks};
    if (resume.value) snapshot.progress = {at:resume.value.slice(0,5), done:Array.from(done, i => i + 1)};
    const plan = schedule(tasks, from, stop, done);
    const { rows, finish, misses, latest, first, conflict } = plan;
    if (conflict) {
      const {task, needs, opens} = conflict;
      const reason = opens
        ? "This step only opens at " + opens + ". Check the resume time or untick the step."
        : "Step " + (needs + 1) + " (“" + tasks[needs].name + "”) must finish first. Check both ticks.";
      return block("Check “" + tasks[task].name + "”.", reason, view[task].box);
    }
    handoff(planText(tasks, plan, stop));
    const length = finish === null ? 0 : Math.max(stop, finish) - from;
    rows.forEach((row, i) => {
      const v = view[i];
      v.span.hidden = row === null;
      if (row === null) {
        v.range.textContent = v.info.textContent = "";
        return;
      }
      v.range.textContent = stamp(row.begin) + " – " + stamp(row.finish);
      v.bar((row.begin - from) / length, (row.finish - from) / length);
      v.span.classList.toggle("warn", row.latest < row.begin);
      v.info.textContent = row.latest < row.begin
        ? "Needs " + minutes(row.begin - row.latest) + " earlier to meet all cutoffs"
        : "Latest start " + stamp(row.latest) + " · " + minutes(row.latest - row.begin) + " available";
    });
    if (first === null) {
      tell("All steps marked done.", "Check actual finish times and confirm delivery. No work remains on this schedule.");
      return snapshot;
    }
    if (misses.length) {
      const i = misses[0];
      const m = rows[i];
      tell("“" + tasks[i].name + "” misses " + stamp(m.limit) + " by " + minutes(m.finish - m.limit) + ".",
           handoffRequest(plan, stop) ||
           ("Earliest finish for this step is " + stamp(m.finish) + " in this order. " +
            (misses.length > 1 ? "There are " + misses.length + " missed cutoffs. " : "") +
            "Check the order or agree a new window before committing."), true);
      return snapshot;
    }
    const bound = rows[first].bound;
    const constraint = rows[bound].limit < stop
      ? "“" + tasks[bound].name + "” must finish by " + stamp(rows[bound].limit) + "."
      : "The final deadline limits the start.";
    const heading = resume.value
      ? "Start “" + tasks[first].name + "” by " + stamp(latest) + "."
      : stamp(latest) + " is the latest start for “" + tasks[first].name + "”.";
    tell(heading,
      constraint + " Starting at " + stamp(from) + " leaves " + minutes(latest - from) +
      " before the plan slips. Finish at " + stamp(finish) + " with " + minutes(stop - finish) + " to spare.");
    return snapshot;
  });
}

if (typeof document !== "undefined") showSchedule();
