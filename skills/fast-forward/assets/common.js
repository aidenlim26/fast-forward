const model = JSON.parse(document.getElementById("data").textContent);
const workspace = document.getElementById("work");
const controls = [];
const reset = document.getElementById("reset");
const num = n => n.toLocaleString("en-US");
const minutes = n => num(n) + " min";

function el(parent, tag, text = "", className = "") {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = text;
  parent.append(node);
  return node;
}

function button(parent, label, action, secondary = false) {
  const b = el(parent, "button", label, secondary ? "secondary" : "");
  b.type = "button";
  b.addEventListener("click", action);
  return b;
}

function field(parent, label, value, min = 0, max = 1000000, description) {
  const block = el(parent, "label", label);
  const input = el(block, "input");
  input.required = true;
  if (typeof value === "number") {
    input.type = "number";
    input.min = min;
    input.max = max;
    input.step = 1;
    input.inputMode = "numeric";
  } else {
    input.type = "time";
  }
  if (description) input.setAttribute("aria-label", description);
  input.defaultValue = value;
  controls.push(input);
  return input;
}

function verdict() {
  const div = el(workspace, "section", "", "call");
  div.setAttribute("role", "status");
  div.setAttribute("aria-atomic", "true");
  const heading = el(div, "h2");
  const text = el(div, "p");
  return (title, body, warning = false) => {
    div.classList.toggle("caution", warning);
    heading.textContent = title;
    text.textContent = body;
  };
}

function track(parent) {
  const rail = el(parent, "div", "", "track");
  rail.setAttribute("aria-hidden", "true");
  const fill = el(rail, "div", "", "fill");
  return (from, to) => {
    fill.style.left = 100 * from + "%";
    fill.style.width = 100 * (to - from) + "%";
  };
}

// Only a click can export a copy. Reuse the exact script covered by this page's CSP.
const signedCode = document.currentScript.textContent;
const savedPolicy = document.querySelector('meta[http-equiv="Content-Security-Policy"]').content;
let downloadURL;

function saveButton(where, label, filename, selection) {
  const message = el(where, "small");
  message.setAttribute("role", "status");
  const save = button(where, label, () => {
    const data = selection();
    if (!data) return;
    try {
      const match = savedPolicy.match(/script-src 'sha256-([A-Za-z0-9+/]{43}=)'/);
      if (!match) throw new Error("Missing script policy");
      const page = copyPage(sheetFrame, match[1], signedCode, data);
      if (downloadURL) URL.revokeObjectURL(downloadURL);
      downloadURL = URL.createObjectURL(new Blob([page], { type: "text/html;charset=utf-8" }));
      const link = el(where, "a");
      link.download = filename;
      link.href = downloadURL;
      link.click();
      link.remove();
      message.textContent = "Check your downloads for the new copy.";
    } catch {
      message.textContent = "Open this file in a browser that allows local downloads.";
    }
  }, true);
  where.append(message);
  return {save, message};
}

function monitor(refresh) {
  const block = el(workspace, "div", "", "save");
  const {save, message} = saveButton(block, "Save a copy", model.kind + ".html", update);
  el(block, "small", "Download this worksheet with the current figures.");
  function update() {
    let valid = true;
    for (const input of controls) {
      const good = input.validity.valid;
      input.setAttribute("aria-invalid", String(!good));
      if (!good) valid = false;
    }
    const snapshot = refresh(valid);
    save.disabled = !snapshot;
    message.textContent = "";
    return snapshot;
  }
  reset.textContent = "Reset values";
  reset.addEventListener("click", () => {
    const changed = controls.some(input => input.type === "checkbox" && input.checked !== input.defaultChecked);
    if (changed && !window.confirm("Reset times and completed steps to the values in this file?")) return;
    for (const input of controls) {
      if (input.type === "checkbox") input.checked = input.defaultChecked;
      else input.value = input.defaultValue;
    }
    update();
  });
  workspace.addEventListener("input", update);
  workspace.addEventListener("change", update);
  update();
}
