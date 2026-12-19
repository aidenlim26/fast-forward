"use strict";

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

function monitor(refresh) {
  function update() {
    let valid = true;
    for (const input of controls) {
      const good = input.validity.valid;
      input.setAttribute("aria-invalid", String(!good));
      if (!good) valid = false;
    }
    refresh(valid);
  }
  reset.textContent = "Reset values";
  reset.addEventListener("click", () => {
    for (const input of controls) input.value = input.defaultValue;
    update();
  });
  workspace.addEventListener("input", update);
  workspace.addEventListener("change", update);
  update();
}
