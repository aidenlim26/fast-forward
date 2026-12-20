function sessionRange(steps, index) {
  const begin = steps.slice(0, index).reduce((n, step) => n + step.minutes, 0);
  return begin + "–" + (begin + steps[index].minutes) + " min";
}

function sessionOutput(steps, answers) {
  const values = answers.map(a => a.trim());
  const next = values.findIndex(s => !s);
  return {
    next,
    count: values.filter(Boolean).length,
    text: next < 0 ? steps.map((s, i) => s.label + "\n" + values[i]).join("\n\n") : ""
  };
}

function showSession() {
  const {steps, result} = model;
  workspace.className = "session";
  const restored = Array.isArray(model.answers) && model.answers.length === steps.length &&
    model.answers.every(a => typeof a === "string" && a.length <= 2500);
  const header = el(workspace, "section", "", "intro");
  el(header, "h2", model.minutes + " minutes · " + result);
  el(header, "p", "Use the minute ranges as a guide. Enter your findings below to build a note you can copy.");
  const status = el(header, "p", "", "session-status");
  status.setAttribute("role", "status");
  const fields = steps.map((step, i) => {
    const row = el(workspace, "section", "", "part");
    const title = el(row, "div", "", "pair");
    const heading = el(title, "h2", step.label);
    heading.id = "label-" + i;
    el(title, "span", sessionRange(steps, i));
    const prompt = el(row, "p", step.do);
    prompt.id = "task-" + i;
    const input = el(row, "textarea");
    input.setAttribute("aria-labelledby", heading.id);
    input.setAttribute("aria-describedby", prompt.id);
    input.autocomplete = "off";
    input.maxLength = 2500;
    if (restored) input.value = model.answers[i];
    input.addEventListener("input", update);
    return input;
  });
  const report = el(workspace, "section", "", "output");
  const label = el(report, "label", result);
  const output = el(label, "textarea");
  output.readOnly = true;
  output.rows = 10;
  const info = el(report, "p", "", "note");
  const copy = button(report, "Copy note", async () => {
    const text = output.value;
    if (!text) return;
    try {
      await navigator.clipboard.writeText(text);
      if (output.value === text) message.textContent = "Note copied.";
    } catch {
      if (output.value !== text) return;
      output.focus();
      output.select();
      message.textContent = "Note selected. Use your device’s Copy command.";
    }
  });
  const message = el(report, "small");
  message.setAttribute("role", "status");
  const foot = el(workspace, "div", "", "save");
  const snapshot = () => fields.map(field => field.value);
  const saved = saveButton(foot, "Save a copy", "session.html", () => ({...model, answers: snapshot()}));
  el(foot, "small", "The file includes these instructions and everything you enter. Keep it private. To share just the note, review it and use Copy note.");

  function update() {
    const answers = snapshot();
    const {next, count, text} = sessionOutput(steps, answers);
    message.textContent = saved.message.textContent = "";
    const phrase = count + " of " + steps.length + " entries · " +
      (next < 0 ? "Review the note below" : "Next up — " + steps[next].label);
    if (status.textContent !== phrase) status.textContent = phrase;
    output.value = text;
    copy.disabled = !text;
    label.hidden = !text;
    info.textContent = text ? "Check the wording and remove private details before sharing." :
      "Complete the remaining entries to assemble your note. You can save a partial copy now.";
    reset.disabled = !answers.some(Boolean);
  }
  reset.textContent = "Clear entries";
  reset.addEventListener("click", () => {
    if (!window.confirm("Clear all entries in this tab? Your saved file will stay unchanged.")) return;
    for (const field of fields) field.value = "";
    update();
    fields[0].focus();
  });
  update();
}
if (typeof document !== "undefined") showSession();
