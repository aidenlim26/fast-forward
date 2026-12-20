// A pair is [outcome, denominator]. Blank, zero and no exposure are distinct.
function observation(pair, mode) {
  const [n, d] = pair;
  if (pair.some(v => v !== null && (!Number.isInteger(v) || v < 0 || v > 1000000))) {
    return "invalid";
  }
  if (n === null || d === null) return "pending";
  if (d === 0) return n ? "invalid" : "unavailable";
  if (mode === "percent" && n > d) return "invalid";
  return "complete";
}

function measure(data) {
  const totals = data.groups.map(() => [0, 0]);
  let used = 0;
  const rows = data.rows.map(row => {
    const cells = row.values.map(pair => observation(pair, data.mode));
    const state = ["invalid", "unavailable", "pending"].find(s => cells.includes(s)) || "complete";
    if (state === "complete") {
      row.values.forEach(([n, d], j) => {
        totals[j][0] += n;
        totals[j][1] += d;
      });
      used++;
    }
    return { state, cells };
  });
  return { rows, used, totals: rows.some(r => r.state === "invalid") ? null : totals };
}

function showMeasurements() {
  const percent = model.mode === "percent";
  const paired = model.groups.length === 2;
  workspace.className = "observations";
  const summary = el(workspace, "section", "", "reading-summary");
  summary.setAttribute("role", "status");
  summary.setAttribute("aria-atomic", "true");
  const caption = el(summary, "h2");
  const rollup = el(summary, "div", "", "rollup");
  const cards = model.groups.map(name => {
    const card = el(rollup, "div");
    el(card, "h3", name);
    const number = el(card, "strong");
    const detail = el(card, "p");
    const bar = percent ? track(card) : null;
    return {number, detail, bar};
  });
  const explanation = el(summary, "p");
  const list = el(workspace, "div");
  const entries = [];
  const actions = el(workspace, "div", "", "save");
  const more = button(actions, "Add observation", add);
  const { save, message } = saveButton(actions, "Save a copy", "measure.html", refresh);
  el(actions, "small", "The copy keeps your figures and notes. Leave out names and private details.");
  reset.textContent = "Reset values";

  function display([n,d]) {
    const v = n / d * (percent ? 100 : 1);
    const suffix = percent ? "%" : "";
    if (v > 0 && v < 0.01) return "<0.01" + suffix;
    if (percent && v > 99.99 && n < d) return ">99.99%";
    return v.toLocaleString("en-US", { maximumFractionDigits: 2 }) + suffix;
  }

  function numberInput(block, title, value, group) {
    const label = el(block, "label", title);
    const input = el(label, "input");
    input.inputMode = "numeric";
    input.autocomplete = "off";
    input.defaultValue = value === null ? "" : String(value);
    input.setAttribute("aria-label", group + " · " + title);
    return input;
  }

  function rowView(row) {
    const box = el(list, "section", "", "measurement");
    const heading = el(box, "div", "", "pair");
    el(heading, "h2", row.name);
    const state = el(heading, "span");
    const body = el(box, "div", "", "readings");
    const cells = model.groups.map((group, j) => {
      const label = row.name + " · " + group;
      const area = el(body, "div");
      const top = el(area, "div", "", "pair");
      el(top, "h3", group);
      const result = el(top, "span");
      const inputs = el(area, "div", "", "counts");
      const n = numberInput(inputs, model.outcome, row.values[j][0], label);
      const d = numberInput(inputs, model.total, row.values[j][1], label);
      const error = el(area, "small", "", "field-error");
      error.id = "check-" + entries.length + "-" + j;
      for (const input of [n, d]) input.setAttribute("aria-describedby", error.id);
      return { n, d, result, error };
    });
    const noteLabel = el(box, "label", "Note (optional)", "observation-note");
    const note = el(noteLabel, "input");
    note.autocomplete = "off";
    note.defaultValue = row.note || "";
    note.maxLength = 180;
    note.setAttribute("aria-label", row.name + " · Note (optional)");
    entries.push({name: row.name, cells, note, state});
    more.disabled = entries.length >= 24;
  }

  function add() {
    if (entries.length >= 24) return;
    let i = entries.length + 1;
    while (entries.some(e => e.name.trim().toLowerCase() === "observation " + i)) i++;
    rowView({name: "Observation " + i, values: model.groups.map(() => [null, null])});
    refresh();
    entries[entries.length - 1].cells[0].n.focus();
  }

  function read(input) {
    const text = input.value.trim();
    if (!text) return null;
    return /^\d+$/.test(text) ? Number(text) : NaN;
  }

  function refresh() {
    const rows = entries.map(({name, cells, note}) => ({
      name, values: cells.map(({n,d}) => [read(n), read(d)]), note: note.value.trim()
    }));
    const snapshot = {...model, rows};
    const {rows: checks, used, totals} = measure(snapshot);
    const names = {invalid:"Check the values", complete:"Included", pending:"Incomplete",
      unavailable:"No denominator"};
    entries.forEach(({cells, state}, i) => {
      state.textContent = names[checks[i].state];
      state.className = checks[i].state;
      cells.forEach(({n,d,result,error}, j) => {
        const s = checks[i].cells[j];
        const invalid = s === "invalid";
        result.textContent = s === "complete" ? display(rows[i].values[j]) : "—";
        for (const input of [n,d]) input.setAttribute("aria-invalid", String(invalid));
        if (invalid) {
          const [top, base] = rows[i].values[j];
          const bad = [top,base].some(x => x !== null && (!Number.isInteger(x) || x < 0 || x > 1000000));
          error.textContent = bad ? "Enter whole numbers from 0 to 1,000,000."
            : base === 0 ? model.total + " must be positive for a nonzero result."
            : model.outcome + " cannot exceed " + model.total + ".";
        } else {
          error.textContent = s === "unavailable" ? "0 out of 0 has no rate. This observation is excluded." : "";
        }
      });
    });
    const firstBad = checks.findIndex(r => r.state === "invalid");
    caption.textContent = firstBad >= 0 ? "Check " + rows[firstBad].name + " before comparing"
      : used + " of " + rows.length + (rows.length === 1 ? " observation included" : " observations included");
    summary.classList.toggle("error", !totals);
    cards.forEach(({number, detail, bar}, j) => {
      const pair = used && totals ? totals[j] : null;
      number.textContent = pair ? display(pair) : "—";
      detail.textContent = pair ? num(pair[0]) + " / " + num(pair[1]) : "No result yet";
      if (bar) bar(0, pair ? pair[0] / pair[1] : 0);
    });
    explanation.textContent = !totals ? "Correct the marked inputs to show totals and save a copy."
      : model.outcome + " ÷ " + model.total + ". " +
        (paired ? "Totals include only observations with both groups. " : "Totals include only complete observations. ") +
        "Leave unknowns blank.";
    save.disabled = !totals;
    message.textContent = "";
    return totals ? snapshot : null;
  }

  function restore() {
    list.replaceChildren();
    entries.length = 0;
    model.rows.forEach(rowView);
    refresh();
  }

  list.addEventListener("input", refresh);
  list.addEventListener("change", refresh);
  reset.addEventListener("click", () => {
    const changed = entries.length !== model.rows.length ||
      Array.from(list.querySelectorAll("input")).some(f => f.value !== f.defaultValue);
    if (changed && !window.confirm("Reset figures and notes to the values in this file?")) return;
    restore();
  });
  restore();
}

if (typeof document !== "undefined") showMeasurements();
