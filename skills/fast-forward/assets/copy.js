// Rebuild from the static shell and selected data. Never serialise the live page.
function copyPage(frame, hash, code, data) {
  const tokens = {
    TITLE: data.title.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;"),
    PAYLOAD: JSON.stringify(data).replaceAll("&", "\\u0026").replaceAll("<", "\\u003c").replaceAll(">", "\\u003e"),
    HASH: hash,
    APP: code
  };
  return frame.replace(/\{\{([A-Z]+)\}\}/g, (_, name) => tokens[name]);
}

function readPairs(text) {
  if (text.length > 320000) throw new Error("Use up to 60 short pairs.");
  const cards = [];
  text.split(/\r\n?|\n/).forEach((line, index) => {
    if (!line.trim()) return;
    const parts = line.split(line.includes("\t") ? "\t" : "|").map(s => s.trim());
    if (parts.length !== 2 || parts.some(s => !s || s.length > 2500 || /[\x00-\x1f\x7f]/.test(s))) {
      throw new Error("Line " + (index + 1) + " needs a question and answer of up to 2,500 characters each.");
    }
    if (cards.length >= 60) throw new Error("Use up to 60 pairs at a time.");
    cards.push({ question: parts[0], answer: parts[1] });
  });
  if (!cards.length) throw new Error("Paste at least one pair.");
  return cards;
}

function pendingCards(queue, index, missed) {
  return missed.concat(queue.slice(index));
}
