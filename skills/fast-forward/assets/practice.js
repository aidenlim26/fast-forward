function showDeck() {
  let queue, missed, index, round;
  workspace.className = "deck";
  document.body.className = "deck";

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
        button(actions, "Practise again", () => { begin(); workspace.querySelector("h2").focus(); });
      }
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
    const prompt = el(workspace, "h2", current.question, "prompt");
    prompt.tabIndex = -1;
    const field = el(workspace, "label", "Say it aloud or write your answer here");
    const input = el(field, "textarea");
    input.autocomplete = "off";
    input.spellcheck = false;
    input.placeholder = "Optional. Cleared on the next question.";
    if (current.hint) {
      const hint = el(workspace, "details");
      el(hint, "summary", "Show a hint");
      el(hint, "p", current.hint);
    }
    const actions = el(workspace, "div", "", "actions");
    function mark(retry) {
      if (retry) missed.push(current);
      index++;
      render(true);
    }
    button(actions, "Reveal answer", () => {
      input.readOnly = true;
      actions.remove();
      const answer = el(workspace, "section", "", "answer");
      answer.tabIndex = -1;
      el(answer, "h3", "Check your answer");
      el(answer, "p", current.answer);
      const rate = el(workspace, "div", "", "actions");
      button(rate, "Retry this one", () => mark(true), true);
      button(rate, "I got it", () => mark(false));
      answer.focus();
    });
    if (focus) prompt.focus();
  }

  reset.addEventListener("click", () => {
    const typed = workspace.querySelector("textarea")?.value;
    if ((typed || index || round > 1) && !window.confirm("Clear your answer and restart the whole set?")) return;
    begin();
    workspace.querySelector("h2").focus();
  });
  begin();
}

if (typeof document !== "undefined") showDeck();
