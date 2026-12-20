// Use a different example for each weak step. Self-ratings never become scores.
function freshCheck(cards, missed, recovered) {
  if (!cards.every(card => card.fresh)) return [];
  const review = [...missed, ...recovered];
  return (review.length ? review : cards).map(card => card.fresh);
}

function showDeck() {
  const diagnose = model.retryBeforeReveal === true;
  let queue, missed, recovered, index, round, beforeCheck;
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
      workspace.querySelector(".answer, .second-attempt");
  }

  function keepQuestions() {
    const cards = pendingCards(queue, index, missed).concat(recovered);
    if (!cards.length) return;
    const block = el(workspace, "div", "", "save");
    const count = cards.length === 1 ? "1 question" : cards.length + " questions";
    const label = !diagnose && index === queue.length ? "Save missed questions" : "Save for later";
    saveButton(block, label, "practice.html", () => ({
      kind: "practice", title: model.title, cards,
      ...(diagnose ? {retryBeforeReveal: true} : {})
    }));
    const contents = diagnose ? "Needs work first, then unfinished questions and retries."
      : "The copy includes the title and any hints.";
    el(block, "small", count + " to practise. " + contents +
      " The file includes the answer key and leaves out typed responses.");
  }

  function begin() {
    queue = model.cards;
    round = 1;
    beforeCheck = null;
    missed = [];
    recovered = [];
    index = 0;
    render();
  }

  function offerCheck(cards, correct, targeted) {
    const block = el(workspace, "section", "", "fresh");
    const number = cards.length + (cards.length === 1 ? " new question" : " new questions");
    el(block, "h3", number);
    el(block, "p", targeted
      ? "Try a different example for each step you missed or recovered. Use your normal pace."
      : "Check the same skills on different examples. You can save them for another day.");
    const row = el(block, "div", "", "actions");
    button(row, "Try new questions", () => {
      beforeCheck = "Previous set · " + correct + " of " + queue.length + " correct first try";
      queue = cards;
      missed = [];
      recovered = [];
      round++;
      index = 0;
      render(true);
    });
    saveButton(row, "Save new questions", "new-questions.html", () => ({
      kind: "practice", title: model.title, retryBeforeReveal: true, cards
    }));
    el(block, "small", "The new file includes solutions. It leaves out original questions, typed answers and ratings.");
  }

  function results() {
    const report = el(workspace, "section", "", "call");
    const review = missed.concat(recovered);
    const correct = queue.length - review.length;
    const title = el(report, "h2");
    title.tabIndex = -1;
    if (diagnose) {
      title.textContent = beforeCheck ? "New questions · your self-check" : "Your self-check";
      if (beforeCheck) el(report, "p", beforeCheck, "note");
      el(report, "p", correct + " correct first try · " + recovered.length +
        " correct on retry · " + missed.length + " to review");
      if (!review.length) el(report, "p", "Try a fresh example another day before skipping this topic.");
      if (missed.length) el(report, "p", "Review the first step you couldn't explain. Then try a fresh example.");
      if (recovered.length) {
        el(report, "p", "Recheck the ones you recovered at your usual pace. A second look alone can't tell you why you missed them.");
      }
    } else {
      title.textContent = missed.length
        ? missed.length + (missed.length === 1 ? " question to retry." : " questions to retry.")
        : "You checked every answer.";
      el(report, "p", "You marked " + correct + " of " + queue.length +
        " correct in this round. These are your own ratings.");
    }
    function showList(cards, heading) {
      if (!cards.length) return;
      if (diagnose) el(workspace, "h3", heading);
      const list = el(workspace, "ol");
      cards.forEach(card => el(list, "li", card.question));
    }
    const fresh = freshCheck(queue, missed, recovered);
    if (fresh.length) offerCheck(fresh, correct, review.length > 0);
    showList(missed, "Review the reasoning");
    showList(recovered, "Recheck at your usual pace");
    const actions = el(workspace, "div", "", "actions");
    if (review.length) {
      button(actions, diagnose ? "Practise these again" : "Retry missed questions", () => {
        beforeCheck = null;
        queue = review;
        missed = [];
        recovered = [];
        index = 0;
        round++;
        render(true);
      });
    } else {
      button(actions, beforeCheck ? "Restart original set" : "Practise again", () => {
        begin();
        focusPrompt(workspace.querySelector(".prompt"));
      });
    }
    keepQuestions();
    title.focus();
  }

  function render(focus = false) {
    workspace.replaceChildren();
    if (index === queue.length) return results();
    const current = queue[index];
    const pair = el(workspace, "div", "", "pair");
    el(pair, "strong", "Question " + (index + 1) + " of " + queue.length);
    el(pair, "small", beforeCheck ? "New set · check your reasoning" : round === 1 ? "Try it from memory" : "Retry · round " + round);
    const progress = el(workspace, "div", "", "progress");
    progress.setAttribute("aria-hidden","true");
    queue.forEach((_,i) => el(progress,"i","", i < index ? "seen" : i === index ? "here" : ""));
    const prompt = showPrompt(current.question);
    const field = el(workspace, "label", diagnose
      ? "Give your first answer at your usual pace" : "Say it aloud or write your answer here");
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
    let first = null;
    function mark(bucket) {
      if (bucket) bucket.push(current);
      index++;
      render(true);
    }
    if (diagnose) {
      const retry = button(actions, "Try again before checking", () => {
        first = input.value;
        input.value = "";
        field.firstChild.textContent = "Second attempt · Take your time and explain your choice";
        field.classList.add("second-attempt");
        retry.remove();
        input.focus();
      });
    }
    button(actions, "Reveal answer", () => {
      input.readOnly = true;
      actions.remove();
      if (first !== null) {
        const earlier = el(response, "p", "", "note");
        el(earlier, "strong", "First attempt ");
        el(earlier, "span", first.trim() || "No written answer");
      }
      const answer = el(response, "section", "", "answer");
      answer.tabIndex = -1;
      el(answer, "h3", "Check your answer");
      el(answer, "p", current.answer);
      const rate = el(response, "div", "", "actions");
      if (diagnose) {
        button(rate, "Correct first try", () => mark(null));
        if (first !== null) button(rate, "Correct on retry", () => mark(recovered), true);
        button(rate, "Needs work", () => mark(missed), true);
      } else {
        button(rate, "Retry this one", () => mark(missed), true);
        button(rate, "I got it", () => mark(null));
      }
      answer.focus();
    }, diagnose);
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
