// Question and choice numbers in a worksheet start at one.
// Replaying the whole path keeps dependent answers out after a correction.
function traceChoices(nodes, path) {
  if (!Array.isArray(path) || path.length >= nodes.length) return null;
  let current = nodes[0];
  const past = [];
  for (const choice of path) {
    if (!Number.isInteger(choice) || !current.choices) return null;
    const option = current.choices[choice - 1];
    if (!option || !nodes[option.next - 1]) return null;
    past.push({question: current.ask, answer: option.when});
    current = nodes[option.next - 1];
  }
  return {current, past};
}

function showBranches() {
  const supplied = Object.hasOwn(model, "path") ? model.path : [];
  const valid = traceChoices(model.nodes, supplied);
  let path = valid ? supplied.slice() : [];
  const front = el(workspace, "div");
  const history = el(workspace, "section", "", "trail");
  const foot = el(workspace, "div", "", "save");
  const {save, message} = saveButton(foot, "Save progress", "next-step.html", () => ({...model, path}));
  el(foot, "small", "Saves your selections and all possible routes. Share only the draft if the rest is private.");

  function update(next, focus = true) {
    const step = traceChoices(model.nodes, next);
    if (!step) return;
    path = next;
    const {current, past} = step;
    front.replaceChildren();
    history.replaceChildren();
    save.disabled = reset.disabled = path.length === 0;
    message.textContent = "";
    if (!valid && !focus) el(front, "p", "Saved choices were invalid. Start at the first check.", "caution");
    if (valid && path.length && !focus) el(front, "p", "Saved choices restored. Check that they still apply.", "note");
    const isCheck = Boolean(current.choices);
    const card = el(front, "section", "", "decision" + (isCheck ? "" : " result"));
    const eyebrow = isCheck ? "Check " + (path.length + 1) : "Your next move";
    el(card, "div", eyebrow, "step");
    const heading = el(card, "h2", isCheck ? current.ask : current.action);
    heading.tabIndex = -1;
    el(card, "p", isCheck ? current.check : current.detail);
    if (isCheck) {
      const list = el(front, "div", "", "answers");
      current.choices.forEach((item, i) => {
        button(list, item.when, () => update([...next, i + 1]), true);
      });
    } else if (current.draft) {
      const draft = el(front, "div", "", "draft");
      const label = el(draft, "label", "Draft to copy");
      const words = el(label, "textarea");
      words.readOnly = true;
      words.value = current.draft;
      words.rows = 4;
      const notice = el(draft, "small");
      notice.setAttribute("role", "status");
      button(draft, "Copy draft", async () => {
        try {
          await navigator.clipboard.writeText(words.value);
          notice.textContent = "Copied.";
        } catch {
          if (!words.isConnected) return;
          words.focus();
          words.select();
          notice.textContent = "Draft selected. Use your device’s Copy command.";
        }
      }, true);
      draft.append(notice);
    }

    if (past.length) {
      button(front, "Back one step", () => update(next.slice(0, -1)), true);
      el(history, "h3", "Your choices");
      for (const [i, entry] of past.entries()) {
        const row = el(history, "div", "", "pair");
        const facts = el(row, "div");
        el(facts, "small", entry.question);
        el(facts, "p", entry.answer);
        button(row, "Change " + (i + 1), () => update(next.slice(0, i)), true);
      }
    }
    if (focus) heading.focus();
  }

  reset.addEventListener("click", () => {
    if (path.length && window.confirm("Clear your choices and return to the first check?")) update([]);
  });
  update(path, false);
}
if (typeof document !== "undefined") showBranches();
