// Match identifiers only. Presence cannot establish the quality of a file.
function checkCoverage(required, actual) {
  const columns = [];
  for (const [name, text] of [["Required", required], ["Received", actual]]) {
    if (text.length > 250000 || /[\x00-\x09\x0b\x0c\x0e-\x1f\x7f\u0085\u200b\u2028\u2029\ufeff]/.test(text)) {
      return {error: name + " needs one short ID per line. Check for tabs, hidden characters or extra columns."};
    }
    const ids = text.split(/\r\n?|\n/).map(line => line.trim()).filter(Boolean);
    if (ids.length > 1000 || ids.some(id => Array.from(id).length > 120)) {
      return {error: name + " accepts up to 1,000 IDs, each up to 120 characters."};
    }
    columns.push(ids);
  }
  const [expected, observed] = columns;
  if (!expected.length) return {error:"Add the IDs you expect before comparing the lists."};
  const wanted = new Set(expected);
  if (wanted.size !== expected.length) {
    const seen = new Set();
    for (const id of expected) {
      if (seen.has(id)) return {error:"The required list repeats “" + id + "”. Use one ID per obligation."};
      seen.add(id);
    }
  }
  const frequencies = new Map();
  for (const id of observed) frequencies.set(id, (frequencies.get(id) || 0) + 1);
  const missing = expected.filter(id => !frequencies.has(id));
  const extra = [...frequencies.keys()].filter(id => !wanted.has(id));
  const repeated = [...frequencies.keys()].filter(id => frequencies.get(id) > 1);
  return {expected, observed, missing, extra, repeated, matched: expected.length - missing.length};
}

function showCoverage() {
  const report = verdict();
  const fields = el(workspace, "div", "", "grid");
  function box(id, name, ids) {
    const wrap = el(fields, "div");
    const label = el(wrap, "label", name);
    const input = el(wrap, "textarea");
    input.id = label.htmlFor = id;
    input.rows = 6;
    input.autocomplete = "off";
    input.spellcheck = false;
    input.defaultValue = ids.join("\n");
    return input;
  }
  const required = box("required-ids", "Required IDs", model.expected);
  const actual = box("received-ids", "Received IDs", model.observed);
  el(workspace, "p", "One ID per line. Keep leading zeros and capitalisation. Blank lines and spaces around an ID are ignored. The required list must be unique.", "note");
  const results = el(workspace, "div", "", "coverage");
  const footer = el(workspace, "div", "", "save");
  const {save, message} = saveButton(footer, "Save a copy", "coverage.html", refresh);
  el(footer, "small", "A copy contains both current lists. Check who can see them before sharing.");

  function refresh() {
    const r = checkCoverage(required.value, actual.value);
    results.replaceChildren();
    message.textContent = "";
    save.disabled = Boolean(r.error);
    if (r.error) {
      report("Check your lists", r.error, true);
      return null;
    }
    const issues = r.extra.length + r.repeated.length;
    const title = r.missing.length ? r.missing.length + " missing" :
      (issues ? "All required IDs present. Check the exceptions." : "One match per required ID");
    const noun = n => n === 1 ? "ID" : "IDs";
    const status = r.matched + " of " + r.expected.length + " required IDs found in " + r.observed.length +
      (" received row" + (r.observed.length === 1 ? ". " : "s. ")) + r.extra.length + " unexpected " + noun(r.extra.length) +
      " and " + r.repeated.length + " repeated " + noun(r.repeated.length) + ". This checks presence only.";
    report(title, status, r.missing.length > 0 || issues > 0);
    for (const [label, ids] of [["Missing IDs", r.missing], ["Unexpected IDs", r.extra], ["Repeated IDs", r.repeated]]) {
      if (!ids.length) continue;
      const row = el(results, "div", "", "editor");
      const list = el(el(row, "label", label), "textarea");
      list.readOnly = true;
      list.rows = Math.min(8, ids.length);
      list.value = ids.join("\n");
      button(row, "Select " + label[0].toLowerCase() + label.slice(1), () => {list.focus();list.select();}, true);
    }
    return {kind:"coverage", title:model.title, expected:r.expected, observed:r.observed};
  }

  reset.textContent = "Reset lists";
  reset.addEventListener("click", () => {
    if ([required, actual].some(el => el.value !== el.defaultValue) &&
        !window.confirm("Replace both lists with the versions in this file?")) return;
    required.value = required.defaultValue;
    actual.value = actual.defaultValue;
    refresh();
  });
  for (const control of [required, actual]) control.addEventListener("input", refresh);
  refresh();
}
if (typeof document !== "undefined") showCoverage();
