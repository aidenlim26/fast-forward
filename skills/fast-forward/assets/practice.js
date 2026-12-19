function showDeck() {
  let queue, missed, index, round;
  workspace.className = "deck";
  document.body.className = "deck";

  function showPrompt(text) {
    if (text.length <= 260 && !text.includes("\n")) return el(workspace, "h2", text, "prompt");
    const prompt = el(workspace, "div", "", "prompt reading");
    prompt.setAttribute("role", "group");
    prompt.setAttribute("aria-label", "Question and supporting material");
    const blocks = text.split(/\r?\n[ \t]*\r?\n/);
    for (const part of blocks) {
      if (/^(Text|Source|Passage|Extract|Texto)\s+\d+$/i.test(part)) {
        el(prompt, "h3", part, "passage");
      } else if (/^[A-H][.)]\s+/.test(part)) {
        for (const line of part.split(/\r?\n(?=[A-H][.)]\s+)/)) {
          const choice = el(prompt, "p", "", "choice");
          el(choice, "b", line.slice(0, 2));
          el(choice, "span", line.slice(2).trim());
        }
      } else {
        el(prompt, "p", part, part.trim().endsWith("?") ? "question" : "");
      }
    }
    return prompt;
  }

  function focusPrompt(prompt) {
    prompt.tabIndex = -1;
    prompt.focus();
    if (prompt.classList.contains("reading")) prompt.scrollIntoView({ block: "start" });
  }

  function importList() {
    const editor = el(workspace.parentElement, "details", "", "editor");
    el(editor, "summary", "Practise a different list");
    el(editor, "p", "Paste up to 60 pairs from two spreadsheet columns or one question | answer per line.");
    const field = el(editor, "label", "New questions and answers");
    const list = el(field, "textarea");
    list.autocomplete = "off";
    list.spellcheck = false;
    list.placeholder = "to borrow | pedir prestado\nto lend | prestar";
    const warning = el(editor, "p", "", "warn");
    warning.setAttribute("role", "alert");
    button(editor, "Start new list", () => {
      let cards;
      try {
        cards = readPairs(list.value);
      } catch (error) {
        warning.textContent = error.message;
        list.focus();
        return;
      }
      if (inProgress() && !window.confirm("Replace this practice set and clear your progress?")) return;
      editor.open = false;
      list.value = "";
      warning.textContent = "";
      model.cards = cards;
      model.title = "Practice set";
      document.title = "Practice set · Fast Forward";
      document.querySelector("h1").textContent = model.title;
      begin();
      focusPrompt(workspace.querySelector(".prompt"));
    });
  }

  function inProgress() {
    return index || round > 1 || workspace.querySelector(".attempt")?.value ||
      workspace.querySelector(".answer");
  }

  function keepQuestions() {
    const cards = pendingCards(queue, index, missed);
    if (!cards.length) return;
    const block = el(workspace, "div", "", "save");
    const count = cards.length === 1 ? "1 question" : cards.length + " questions";
    const label = index === queue.length ? "Save missed questions" : "Save for later";
    saveButton(block, label, "practice.html", () => ({kind: "practice", title: model.title, cards}));
    el(block, "small", count + " to practise. The copy includes the title, hints and answer key. It leaves out your typed responses.");
  }

  function begin() {
    queue = model.cards;
    round = 1;
    missed = [];
    index = 0;
    render();
  }

  function render(focus = false) {
    workspace.replaceChildren();
    if (index === queue.length) {
      const report = el(workspace, "section", "", "call");
      const title = el(report, "h2", missed.length
        ? missed.length + (missed.length === 1 ? " question to retry." : " questions to retry.")
        : "You checked every answer.");
      title.tabIndex = -1;
      el(report, "p", "You marked " + (queue.length - missed.length) + " of " + queue.length +
        " correct in this round. These are your own ratings.");
      const actions = el(workspace, "div", "", "actions");
      if (missed.length) {
        button(actions, "Retry missed questions", () => {
          queue = missed;
          missed = [];
          index = 0;
          round++;
          render(true);
        });
        const list = el(workspace, "ol");
        missed.forEach(card => el(list, "li", card.question));
      } else {
        button(actions, "Practise again", () => { begin(); focusPrompt(workspace.querySelector(".prompt")); });
      }
      keepQuestions();
      title.focus();
      return;
    }
    const current = queue[index];
    const pair = el(workspace, "div", "", "pair");
    el(pair, "strong", "Question " + (index + 1) + " of " + queue.length);
    el(pair, "small", round === 1 ? "Try it from memory" : "Retry · round " + round);
    const progress = el(workspace, "div", "", "progress");
    progress.setAttribute("aria-hidden","true");
    queue.forEach((_,i) => el(progress,"i","", i < index ? "seen" : i === index ? "here" : ""));
    const prompt = showPrompt(current.question);
    const field = el(workspace, "label", "Say it aloud or write your answer here");
    const input = el(field, "textarea", "", "attempt");
    input.autocomplete = "off";
    input.spellcheck = false;
    input.placeholder = "Optional. Cleared on the next question.";
    if (current.hint) {
      const hint = el(workspace, "details");
      el(hint, "summary", "Show a hint");
      el(hint, "p", current.hint);
    }
    const response = el(workspace, "div");
    const actions = el(response, "div", "", "actions");
    function mark(retry) {
      if (retry) missed.push(current);
      index++;
      render(true);
    }
    button(actions, "Reveal answer", () => {
      input.readOnly = true;
      actions.remove();
      const answer = el(response, "section", "", "answer");
      answer.tabIndex = -1;
      el(answer, "h3", "Check your answer");
      el(answer, "p", current.answer);
      const rate = el(response, "div", "", "actions");
      button(rate, "Retry this one", () => mark(true), true);
      button(rate, "I got it", () => mark(false));
      answer.focus();
    });
    keepQuestions();
    if (focus) focusPrompt(prompt);
  }

  reset.addEventListener("click", () => {
    if (inProgress() && !window.confirm("Clear your answer and restart the whole set?")) return;
    begin();
    focusPrompt(workspace.querySelector(".prompt"));
  });
  begin();
  importList();
}

if (typeof document !== "undefined") showDeck();
