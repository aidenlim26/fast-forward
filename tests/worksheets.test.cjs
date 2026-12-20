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
const { schedule, stamp, toMinutes, planText, handoffWindow } = source("deadline");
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

test("resuming a release drops only confirmed steps and keeps the review cutoff", () => {
  const { tasks } = fixture("deadline");
  const done = new Set([0, 1, 2]);
  const resume = schedule(tasks, toMinutes("14:22"), 885, done);
  assert.equal(resume.finish, toMinutes("14:41"));
  assert.equal(resume.latest, toMinutes("14:23"));
  assert.equal(resume.first, 3);
  assert.deepEqual(Array.from(resume.rows).slice(0, 3), [null, null, null]);
  assert.deepEqual(Array.from(resume.misses), []);
  const late = schedule(tasks, toMinutes("14:24"), 885, done);
  assert.equal(late.rows[3].finish, toMinutes("14:36"));
  assert.ok(late.finish < 885);
  assert.deepEqual(Array.from(late.misses), [3]);
  assert.equal(schedule(tasks, 862, 885).finish, 902);
  const finished = schedule(tasks, 886, 885, new Set([0, 1, 2, 3, 4]));
  assert.equal(finished.first, null);
  assert.equal(finished.finish, null, "Actual delivery time is unknown");
});

test("reject inconsistent progress before offering any result", () => {
  const { tasks } = fixture("deadline");
  for (const [done, blocked, needs] of [[[1], 1, 0], [[2], 2, 0], [[0, 2, 4], 4, 3]]) {
    const result = schedule(tasks, 866, 885, new Set(done));
    assert.equal(result.conflict.task, blocked);
    assert.equal(result.conflict.needs, needs);
    assert.equal(result.rows, undefined);
  }
  const early = schedule(tasks, 860, 885, new Set([0, 1, 3]));
  assert.equal(early.conflict.task, 3);
  assert.equal(early.conflict.opens, "14:20");
  assert.equal(early.rows, undefined);
});

test("remaining work matches exhaustive placement for every completion subset", () => {
  const tasks = [
    { minutes: 2, owner: "A", after: [] },
    { minutes: 2, owner: "B", after: [1], by: "00:07" },
    { minutes: 3, owner: "A", after: [] },
    { minutes: 1, owner: "C", after: [2], by: "00:08" },
    { minutes: 1, owner: "A", after: [3,4] }
  ];
  let feasible = 0, blocked = 0, late = 0;
  for (let mask = 0; mask < (1 << tasks.length); mask++) {
    const indices = tasks.map((_, i) => i);
    const done = new Set(indices.filter(i => mask & (1 << i)));
    const left = indices.filter(i => !done.has(i));
    const conflict = Array.from(done).some(i => left.some(j => j < i &&
      (tasks[i].after.includes(j + 1) || tasks[i].owner === tasks[j].owner)));
    for (let from = 1; from <= 9; from++) {
      const plan = schedule(tasks, from, 9, done);
      assert.equal(Boolean(plan.conflict), conflict);
      if (conflict) { blocked++; continue; }
      for (const i of done) assert.equal(plan.rows[i], null);
      if (!left.length) { assert.equal(plan.first, null); continue; }
      const reduced = left.map(i => ({...tasks[i],
        after: left.flatMap((p,j) => tasks[i].after.includes(p+1) ? [j+1] : [])}));
      const valid = placements(reduced, from, 9);
      assert.equal(!plan.misses.length, valid.length > 0);
      if (!valid.length) { late++; continue; }
      feasible++;
      left.forEach((i, j) => {
        assert.equal(plan.rows[i].begin, Math.min(...valid.map(v => v[j])));
        assert.equal(plan.rows[i].latest, Math.max(...valid.map(v => v[j])));
      });
    }
  }
  assert.ok(feasible > 0 && blocked > 0 && late > 0);
});

test("a copied handoff keeps the binding review and excludes completed items", () => {
  const tasks = fixture("deadline").tasks;
  const done = new Set([0,1,2]);
  const early = planText(tasks, schedule(tasks, 862, 885, done), 885);
  assert.equal(early, [
    "Remaining plan · finish 14:41 · due 14:45",
    "Start QA review by 14:23.",
    "14:22–14:34  QA review · QA · from 14:20 · by 14:35",
    "14:34–14:41  Demo packaging"
  ].join("\n"));
  const late = planText(tasks, schedule(tasks, 864, 885, done), 885);
  assert.match(late, /^Needs a change/);
  assert.match(late, /QA review would miss 14:35 by 1 min/);
  assert.doesNotMatch(late, /Build|Slide|Start QA/);
  assert.equal(planText(tasks, schedule(tasks, 861, 885, new Set([2])), 885), "");
  assert.equal(planText(tasks, schedule(tasks, 875, 885, new Set([0,1,2,3,4])), 885), "");
  const multiple = planText(tasks, schedule(tasks, 885, 885, done), 885);
  assert.match(multiple, /Demo packaging would miss 14:45/);
  const independent = [{name:"Later", opens:"11:00", minutes:3}, {name:"Earlier",owner:"Desk",minutes:1}];
  const text = planText(independent, schedule(independent, 640, 720), 720);
  assert.ok(text.indexOf("  Earlier") < text.indexOf("  Later"));
});

test("only propose a changed handoff when that single change can work", () => {
  const { tasks } = fixture("deadline");
  const done = new Set([0, 1, 2]);
  function at(from) {
    const plan = schedule(tasks, from, 885, done);
    return handoffWindow(plan, 885);
  }
  assert.equal(at(863), null); // Still on time.
  for (const from of [864, 865, 866]) {
    const proposal = at(from);
    assert.equal(proposal.earliest, from + 12);
    assert.equal(proposal.latest, 878);
    const plan = schedule(tasks, from, 885, done);
    assert.match(planText(tasks, plan, 885), /If .*14:3[678]/);
    assert.equal(plan.rows[3].limit, 875); // The proposal never replaces the cutoff.
  }
  assert.equal(at(867), null); // Delivery also fails.
  assert.equal(handoffWindow(schedule(tasks, 862, 885, new Set([1])), 885), null);
  assert.equal(handoffWindow(schedule(tasks, 880, 885, new Set([0,1,2,3,4])), 885), null);
  assert.equal(handoffWindow(schedule([{minutes:8}], 12, 19), 19), null);
  const separate = [{minutes:5, by:"00:03"}, {minutes:4, by:"00:03", owner:"B"}];
  assert.equal(handoffWindow(schedule(separate, 0, 20), 20), null);
});

test("handoff bounds match every feasible placement after relaxing one cutoff", () => {
  // A has another job even without an explicit dependency. B has an opening
  // time and an earlier cutoff. Both branches must feed the final step.
  const tasks = [
    {owner:"A", minutes:2, after:[], by:"00:01"},
    {owner:"A", minutes:2, after:[]},
    {owner:"B", minutes:1, after:[1], opens:"00:04"},
    {owner:"C", minutes:1, after:[2,3]}
  ];
  const open = tasks.map(t => ({...t}));
  delete open[0].by;
  let proposals = 0;
  for (let from = 0; from <= 4; from++) {
    for (let by = 4; by <= 9; by++) {
      tasks[2].by = open[2].by = stamp(by);
      for (let due = 5; due <= 10; due++) {
        const valid = placements(open, from, due);
        const proposal = handoffWindow(schedule(tasks, from, due), due);
        if (!valid.length) {
          assert.equal(proposal, null);
          continue;
        }
        proposals++;
        const ends = new Set(valid.map(starts => starts[0] + tasks[0].minutes));
        assert.equal(proposal.earliest, Math.min(...ends));
        assert.equal(proposal.latest, Math.max(...ends));
        assert.equal(ends.size, proposal.latest - proposal.earliest + 1);
      }
    }
  }
  assert.ok(proposals > 0 && proposals < 180);
});

test("pool only matched observations and distinguish missing from zero", () => {
  const { measure } = source("measure");
  const series = fixture("measure");
  let totals = measure(series);
  assert.equal(totals.used, 2);
  assert.equal(totals.rows[2].state, "pending");
  assert.equal(totals.totals[0][0], 9);
  assert.equal(totals.totals[0][1], 15);
  assert.equal(totals.totals[1][0], 13);
  assert.equal(totals.totals[1][1], 18);
  series.rows[2].values = [[0,10],[null,10]];
  assert.equal(measure(series).used, 2);
  series.rows[2].values[1] = [0,0];
  assert.equal(measure(series).rows[2].state, "unavailable");
  assert.equal(measure(series).used, 2);
  series.rows[2].values[1] = [0,10];
  totals = measure(series);
  assert.equal(totals.used, 3);
  assert.equal(totals.totals[0][1], 25);
  assert.equal(totals.totals[1][1], 28);
});

test("a bad entry invalidates the result, while genuine rates may exceed one", () => {
  const { measure } = source("measure");
  const model = fixture("measure");
  for (const invalid of [[12, 10],[1,0],[-1,6],[2,2.5],[NaN,2],[1,1000001]]) {
    model.rows[0].values[0] = invalid;
    const result = measure(model);
    assert.equal(result.rows[0].state, "invalid");
    assert.equal(result.totals, null);
  }
  model.mode = "rate";
  model.rows[0].values[0] = [12,10];
  assert.equal(measure(model).totals[0][0], 15);
  model.rows[0].values[0] = [1,0];
  assert.equal(measure(model).totals, null);
});

test("paired sums agree with a direct count over all four-state row sequences", () => {
  const { measure } = source("measure");
  const input = [[[0, 5],[2, 7]], [[null, 5],[1, 7]], [[1, 4],[0, 0]], [[7, 8],[3, 3]]];
  for (let mask = 0; mask < 1024; mask++) {
    const states = Array.from({length:5}, (_,i) => (mask >> (2*i)) & 3);
    const n = states.filter(x => x===0).length, m = states.filter(x => x===3).length;
    const rows = states.map(i => ({values:input[i]}));
    const result = measure({mode:"percent",groups:["A","B"],rows});
    assert.equal(result.used, n+m);
    assert.deepEqual(Array.from(result.totals,v=>[...v]), [[7*m,5*n+8*m],[2*n+3*m,7*n+3*m]]);
  }
});

const { traceChoices } = source("branches");
test("a revised answer cannot leave a stale instruction or draft", () => {
  const { nodes } = fixture("branches");
  assert.equal(traceChoices(nodes, []).current, nodes[0]);
  for (let first = 1; first <= 2; first++) {
    const parent = [first];
    assert.equal(traceChoices(nodes, parent).current, nodes[first]);
    for (let second = 1; second <= 2; second++) {
      const path = [first, second];
      const trace = traceChoices(nodes, path);
      assert.equal(trace.current, nodes[first * 2 + second]);
      assert.equal(trace.past.length, 2);
      assert.equal(trace.past[0].answer, nodes[0].choices[first - 1].when);
      assert.equal(trace.past[1].answer, nodes[first].choices[second - 1].when);
      assert.deepEqual(path, [first, second]);
      assert.equal(traceChoices(nodes, path.slice(0, 1)).current.draft, undefined);
    }
  }
});
test("invalid or overlong saved trails never guess a path", () => {
  const { nodes } = fixture("branches");
  for (const bad of [null, "1", [0], [true], [1, 3], [1.5], [1, 2, 1]]) {
    assert.equal(traceChoices(nodes, bad), null);
  }
});

const { checkCoverage } = source("coverage");

test("equal file and project counts can hide several kinds of mismatch", () => {
  const data = fixture("coverage");
  const r = checkCoverage(data.expected.join("\n"), data.observed.join("\r\n"));
  assert.deepEqual([...r.missing], ["A02", "A05"]);
  assert.deepEqual([...r.extra], ["B02"]);
  assert.deepEqual([...r.repeated], ["A03"]);
  assert.equal(r.matched, 4);
  assert.ok(checkCoverage("A\n A ", "A").error);
  assert.ok(checkCoverage("", "A").error);
  assert.ok(checkCoverage("A", "B\tC").error);
  assert.ok(checkCoverage("A", "B\0C").error);
  assert.ok(checkCoverage("A", "C\n".repeat(1001)).error);
  assert.equal(checkCoverage("A\n B\n\n", " B ").matched, 1);
  assert.equal(checkCoverage("0\n00\na\nA\n__proto__", "a\n00\n__proto__").matched, 3);
  assert.equal(checkCoverage("A", "").missing.length, 1);
});

test("a near match cannot replace the missing group and a correction restores coverage", () => {
  const expected = "Map\nList";
  const substitute = checkCoverage(expected, "Map\nmap");
  assert.equal(substitute.matched, 1);
  assert.deepEqual([...substitute.missing], ["List"]);
  assert.deepEqual([...substitute.extra], ["map"]);
  const corrected = checkCoverage(expected, "List\nMap");
  assert.equal(corrected.matched, 2);
  assert.equal(corrected.missing.length + corrected.extra.length, 0);
  const different = checkCoverage("Map\nmap", "Map\nmap");
  assert.equal(different.matched, 2);
});

test("a new batch can add, remove, duplicate and reorder entries", () => {
  const ids = ["A","B","C","D"];
  let n=0;
  for (let mask=1; mask<16; mask++) {
    const required=ids.filter((_,i)=>mask&(1<<i));
    for (let digits=0; digits<81; digits++) {
      const counts=ids.map((_,i)=> Math.floor(digits / (3 ** i)) % 3);
      const rows=ids.flatMap((id,i)=>Array(counts[i]).fill(id)).reverse();
      const o=checkCoverage(required.join("\n"),rows.join("\n"));
      const set=[...new Set(rows)];
      assert.equal(o.matched, required.filter(x=>rows.includes(x)).length);
      assert.deepEqual([...o.missing],required.filter(x=>!rows.includes(x)));
      assert.deepEqual([...o.repeated],set.filter(x=>rows.lastIndexOf(x)!==rows.indexOf(x)));
      assert.deepEqual([...o.extra],set.filter(x=>!required.includes(x)));
      n++;
    }
  }
  assert.equal(n,1215);
});

const { freshCheck } = source("practice");
test("new items address misses before recoveries and omit stable work", () => {
  const {cards} = fixture("retry");
  for (let n=0;n<27;n++) {
    const missed=[], recovered=[];
    for (let i=0;i<cards.length;i++) {
      const rating=Math.floor(n/(3**i))%3;
      if (rating===1) missed.push(cards[i]);
      if (rating===2) recovered.push(cards[i]);
    }
    const copy=freshCheck(cards,missed,recovered);
    const wanted=[...missed,...recovered];
    const chosen=wanted.length?wanted:cards;
    assert.deepEqual([...copy],chosen.map(item=>item.fresh));
    assert.equal(freshCheck(copy,[],[]).length,0);
  }
  assert.equal(freshCheck(fixture("practice").cards,[],[]).length,0);
});

test("a session preserves partial notes but only assembles a complete handoff", () => {
  const { sessionOutput, sessionRange } = source("session");
  const { steps } = fixture("session");
  const notes = ["Game 1", "0", "</textarea> & 🙂", "Ask about b4"];
  for (let mask = 0; mask < 16; mask++) {
    const values = notes.map((item, i) => mask & (1 << i) ? item : "   ");
    const out = sessionOutput(steps, values);
    assert.equal(out.next, values.findIndex(s => !s.trim()));
    assert.equal(out.count, values.filter(s => s.trim()).length);
    if (mask !== 15) assert.equal(out.text, "");
    else {
      assert.equal(out.text, steps.map((s, i) => s.label + "\n" + notes[i]).join("\n\n"));
      for (const step of steps) assert.ok(!out.text.includes(step.do));
    }
  }
  assert.equal(sessionRange(steps, 0), "0–6 min");
  assert.equal(sessionRange(steps, 3), "22–30 min");
});
