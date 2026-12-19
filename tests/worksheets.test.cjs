"use strict";
// Test the exact pure calculations shipped to browsers. No network or npm dependencies.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");

function source(kind) {
  const file = join(__dirname, "../skills/fast-forward/assets", kind + ".js");
  const context = vm.createContext({});
  vm.runInContext(readFileSync(file, "utf8"), context);
  return context;
}
function fixture(kind) {
  return JSON.parse(readFileSync(join(__dirname, "examples", kind + ".json"), "utf8"));
}
const { schedule, stamp, toMinutes } = source("deadline");
const { compare } = source("compare");

test("the same build can meet the final deadline and miss a required review", () => {
  const { tasks } = fixture("deadline");
  for (let build = 18; build <= 23; build++) {
    tasks[1].minutes = build;
    const plan = schedule(tasks, 840, 885);
    assert.equal(plan.finish, 861 + build);
    assert.equal(plan.misses.length, build > 21 ? 1 : 0);
    if (build > 21) assert.equal(plan.misses[0], 3);
    assert.equal(plan.latest, 861 - build);
    assert.equal(plan.rows[0].bound, 3);
    assert.equal(plan.rows[2].begin, 842);
  }
});

test("waiting for a window can make delaying the start safe", () => {
  const tasks = [
    { minutes: 3 },
    { minutes: 4, opens: "00:20", by: "00:24" },
  ];
  const plan = schedule(tasks, 0, 24);
  assert.equal(plan.finish, 24);
  assert.equal(plan.latest, 17);
  assert.equal(schedule(tasks, 18, 24).misses.length, 1);
  assert.equal(stamp(1442), "00:02 (+1d)");
  assert.equal(stamp(-2), "23:58 (-1d)");
});

// Enumerate every allowed placement in very short windows. This independent
// search deliberately does not propagate latest starts or use the app's graph.
function placements(tasks, from, due) {
  const available = [];
  function search(starts) {
    const i = starts.length;
    if (i === tasks.length) {
      available.push(starts);
      return;
    }
    const t = tasks[i];
    for (let m = from; m + t.minutes <= due; m++) {
      if (t.opens && m < toMinutes(t.opens)) continue;
      if (t.by && m + t.minutes > toMinutes(t.by)) continue;
      const clash = starts.some((s, j) =>
        (t.owner === tasks[j].owner || t.after.includes(j + 1)) && s + tasks[j].minutes > m
      );
      if (!clash) search([...starts, m]);
    }
  }
  search([]);
  return available;
}

test("every earliest and latest time agrees with exhaustive placement", () => {
  let seed = 998;
  const rand = n => ((seed = (1664525 * seed + 1013904223) >>> 0) >>> 8) % n;
  let possible = 0;
  for (let sample = 0; sample < 450; sample++) {
    const tasks = Array.from({ length: 2 + rand(3) }, (_, i) => ({
      minutes: 1 + rand(4),
      owner: ["A", "B", "C"][rand(3)],
      after: Array.from({ length: i }, (_, p) => p + 1).filter(() => rand(4) === 0),
      opens: stamp(rand(4)),
      by: stamp(5 + rand(6)),
    }));
    const valid = placements(tasks, 0, 9);
    const plan = schedule(tasks, 0, 9);
    assert.equal(!plan.misses.length, valid.length > 0, JSON.stringify(tasks));
    if (!valid.length) continue;
    possible++;
    for (let j = 0; j < tasks.length; j++) {
      const starts = valid.map(x => x[j]);
      assert.equal(plan.rows[j].begin, Math.min(...starts));
      assert.equal(plan.rows[j].latest, Math.max(...starts));
    }
    assert.equal(plan.latest, Math.max(...valid.map(x => Math.min(...x))));
  }
  assert.ok(possible > 50 && possible < 400);
});

test("compare both directions, ties, zero costs and the first strict win", () => {
  const example = fixture("compare");
  assert.equal(compare(example.options, 8).winner, 0);
  assert.equal(compare(example.options, 9).winner, 1);
  let checked = 0;
  for (let a = 0; a < 9; a++) for (let b = 0; b < 9; b++)
    for (let x = 0; x < 6; x++) for (let y = 0; y < 6; y++) {
      const options = [
        { setup: a, work: x, review: 0 },
        { setup: b, work: 0, review: y },
      ];
      const runs = Array.from({ length: 10 }, (_, i) => i + 1);
      const delta = k => a + k*x - (b + k*y);
      for (const k of runs) {
        const result = compare(options, k);
        assert.equal(result.winner, delta(k) === 0 ? -1 : Number(delta(k) > 0));
        if (x !== y) {
          assert.equal(result.fast, Number(y < x));
          assert.equal(result.tie, runs.find(n => delta(n) === 0) || null);
          assert.equal(result.firstWin, runs.find(n => Math.sign(delta(n)) === Math.sign(x - y)));
        } else assert.equal(result.firstWin, null);
        checked++;
      }
    }
  assert.equal(checked, 29160);
});

const { readPairs, pendingCards, copyPage } = source("copy");

test("new study lists accept two spreadsheet columns or a question | answer pair", () => {
  const list = readPairs("uno | one\n\n  dos\ttwo \nred | blue\tcolour");
  assert.deepEqual(JSON.parse(JSON.stringify(list)), [
    { question: "uno", answer: "one" },
    { question: "dos", answer: "two" },
    { question: "red | blue", answer: "colour" },
  ]);
  for (const input of ["", "a", "x | ", "x|y|z", "a\tb\tc", "n\0x|yes", "x|y\nbad", "a".repeat(2501) + "|b", "x|y\n".repeat(61)]) {
    assert.throws(() => readPairs(input), /line|pair|60/i);
  }
  assert.equal(readPairs("a|b\n".repeat(60)).length, 60);
});

test("save unattempted and missed questions exactly once across retries", () => {
  const cards = fixture("practice").cards;
  for (let mask = 0; mask < 8; mask++) {
    for (let index = 0; index <= cards.length; index++) {
      const missed = cards.slice(0, index).filter((_, i) => mask & (1 << i));
      const remaining = pendingCards(cards, index, missed);
      assert.deepEqual(Array.from(remaining), cards.filter((_, i) => i >= index || (mask & (1 << i))));
      if (remaining.length) {
        assert.deepEqual(Array.from(pendingCards(remaining, 1, [])), Array.from(remaining).slice(1));
      }
    }
  }
});

test("only the selected data can enter a saved document", () => {
  const frame = "<title>{{TITLE}}</title><script id=data>{{PAYLOAD}}</script><script>{{APP}}</script>{{HASH}}";
  const text = "</script><img src=x onerror=alert(1)> & {{APP}} $&";
  const data = {kind:"practice",title:text,cards:[{question:"<b>字</b>", answer:text}]};
  const out = copyPage(frame, "constant", "signedCode", data);
  assert.ok(!out.includes("<img") && !out.includes("<b>"));
  assert.equal(out.split("signedCode").length, 2);
  assert.equal(out.split("</script>").length, 3);
  assert.deepEqual(JSON.parse(out.split("<script id=data>")[1].split("</script>")[0]), data);
  assert.ok(out.endsWith("</script>constant"));
});
