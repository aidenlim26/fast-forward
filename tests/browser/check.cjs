"use strict";

// Development only. Run the actual offline files in fresh, disconnected contexts.
const { strict: assert } = require("node:assert");
const { execFileSync } = require("node:child_process");
const { mkdtempSync, readFileSync, rmSync } = require("node:fs");
const { tmpdir } = require("node:os");
const { join } = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium, firefox, webkit } = require("playwright");

async function check(browser, folder) {
  const failures = [];
  let page;
  let number = 0;
  const byName = name => page.getByRole("button", { name, exact: true });
  const tap = name => byName(name).click();
  const start = name => open(join(folder, "Fast Forward", name + ".html"));

  async function open(filename) {
    if (page) await page.context().close();
    page = await browser.newPage({ viewport: { width: 375, height: 820 } });
    page.setDefaultTimeout(6000);
    await page.route(/^https?:/, route => {
      failures.push("Unexpected network request");
      return route.abort();
    });
    page.on("pageerror", error => failures.push(error.message));
    page.on("console", message => {
      if (message.type() === "error") failures.push(message.text());
    });
    await page.goto(pathToFileURL(filename).href);
    await page.locator("#work").waitFor();
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  }

  async function save(label) {
    const [download] = await Promise.all([page.waitForEvent("download"), tap(label)]);
    const file = join(folder, "result-" + (++number) + ".html");
    await download.saveAs(file);
    const text = readFileSync(file, "utf8");
    const payload = text.split('type="application/json">')[1].split("</script>")[0];
    return { file, text, data: JSON.parse(payload) };
  }

  async function mark(miss) {
    await tap("Reveal answer");
    await tap(miss ? "Retry this one" : "I got it");
  }

  await start("practice");
  await mark(true);
  await mark(false);
  await page.locator(".attempt").fill("discard-this-test-response");
  const rest = await save("Save for later");
  assert.equal(rest.data.cards.length, 2);
  assert.ok(!rest.text.includes("discard-this-test-response"));
  assert.ok(!rest.text.includes("invitation or no invitation"));
  await open(rest.file);
  await mark(false);
  await mark(true);
  const retry = await save("Save missed questions");
  assert.equal(retry.data.cards.length, 1);
  assert.ok(!retry.text.includes("chose tutoring"));
  await open(retry.file);
  assert.match(await page.locator(".prompt").innerText(), /membership/);
  await mark(false);
  assert.equal(await page.locator(".save").count(), 0);

  await page.locator(".editor summary").click();
  await page.locator(".editor textarea").fill("word | answer\nmissing");
  await tap("Start new list");
  assert.match(await page.locator(".editor .warn").innerText(), /Line 2/);
  assert.match(await page.locator("#work").innerText(), /checked every/);
  const literal = "</script><b>字</b> & {{APP}}";
  await page.locator(".editor textarea").fill(literal + "\tganar\nmoney | dinero");
  page.once("dialog", dialog => dialog.accept());
  await tap("Start new list");
  assert.equal(await page.locator(".prompt").innerText(), literal);
  const updated = await save("Save for later");
  assert.ok(!updated.text.includes("<b>字") && !updated.text.includes("defend this claim"));
  await open(updated.file);
  assert.equal(await page.locator(".prompt").innerText(), literal);
  assert.equal(await page.locator(".answer").count(), 0);
  await tap("Reveal answer");
  assert.equal(await page.locator(".answer p").innerText(), "ganar");

  for (const name of ["deadline", "compare"]) {
    await start(name);
    const field = () => name === "deadline"
      ? page.getByLabel("Build · minutes", { exact: true })
      : page.locator(".uses input");
    await field().fill("0");
    assert.equal(await byName("Save a copy").isEnabled(), false);
    const value = name === "deadline" ? "22" : "9";
    await field().fill(value);
    const result = await page.locator(".call h2").innerText();
    assert.match(result, name === "deadline" ? /misses/ : /1 min saved/);
    const revised = await save("Save a copy");
    await open(revised.file);
    assert.equal(await field().inputValue(), value);
    assert.equal(await page.locator(".call h2").innerText(), result);
    await field().fill("11");
    await tap("Reset values");
    assert.equal(await field().inputValue(), value);
    assert.equal((await save("Save a copy")).text, revised.text);
  }
  await start("deadline");
  const resume = () => page.getByLabel("Resume at", {exact:true});
  const done = index => page.getByRole("checkbox").nth(index);
  const verdict = () => page.locator(".call").innerText();
  const saveEnabled = () => byName("Save a copy").isEnabled();
  await done(1).focus();
  await page.keyboard.press("Space");
  assert.equal(await done(1).isChecked(), true);
  assert.equal(await saveEnabled(), false, "Finish time is missing");
  assert.equal(await page.locator(".result:visible").count(), 0);
  await resume().fill("14:22");
  assert.equal(await saveEnabled(), false, "Can't skip a prerequisite");
  assert.match(await verdict(), /Build setup/);
  await done(0).check();
  await done(2).check();
  assert.equal(await saveEnabled(), true);
  assert.match(await verdict(), /QA review.*14:23/s);
  assert.match(await verdict(), /14:41/);
  assert.equal(await page.locator(".track:visible").count(), 2);
  await resume().fill("14:24");
  assert.match(await verdict(), /misses 14:35 by 1 min/);
  const proposal = /If .*14:36.*14:43.*14:38/s;
  assert.match(await verdict(), proposal);
  await resume().fill("14:26");
  assert.match(await verdict(), /14:38.*14:45/s);
  await resume().fill("14:27");
  assert.doesNotMatch(await verdict(), /If the cutoff/);
  await resume().fill("14:24");
  // Do not touch the computer's clipboard in tests. Exercise both paths.
  await page.evaluate(() => Object.defineProperty(navigator, "clipboard", {
    configurable:true, value:{writeText: async text => { window.lastCopy = text; }}
  }));
  await tap("Copy as text");
  assert.match(await page.evaluate(() => window.lastCopy), /QA review would miss 14:35/);
  assert.doesNotMatch(await page.evaluate(() => window.lastCopy), /Slide preparation/);
  assert.match(await page.evaluate(() => window.lastCopy), proposal);
  const late = await save("Save a copy");
  assert.deepEqual(late.data.progress, {at:"14:24", done:[1,2,3]});
  await open(late.file);
  assert.match(await verdict(), /misses 14:35 by 1 min/);
  assert.match(await verdict(), proposal);
  assert.equal(await done(2).isChecked(), true);
  await page.evaluate(() => Object.defineProperty(navigator, "clipboard", {value:undefined}));
  await tap("Copy as text");
  const manual = page.getByLabel("Remaining schedule");
  assert.match(await manual.inputValue(), /Needs a change/);
  assert.equal(await page.getByLabel("Build · minutes", {exact:true}).isDisabled(), true);
  await page.getByLabel("QA review · minutes", {exact:true}).fill("11");
  assert.match(await verdict(), /14:42/);
  assert.doesNotMatch(await verdict(), /If the cutoff/);
  assert.ok(await manual.isHidden());
  assert.equal(await manual.inputValue(), "");
  await tap("Copy as text");
  assert.match(await manual.inputValue(), /Remaining plan.*14:42/);
  await done(0).uncheck();
  assert.equal(await saveEnabled(), false, "Undo must preserve a dependent's tick and block a broken order");
  assert.equal(await done(1).isChecked(), true);
  assert.equal(await manual.inputValue(), "");
  assert.equal(await byName("Copy as text").count(), 0);
  page.once("dialog", dialog => dialog.dismiss());
  await tap("Reset values");
  assert.equal(await done(0).isChecked(), false);
  page.once("dialog", dialog => dialog.accept());
  await tap("Reset values");
  assert.equal(await done(0).isChecked(), true);
  assert.equal((await save("Save a copy")).text, late.text);
  await resume().fill("14:19");
  await done(3).check();
  assert.equal(await saveEnabled(), false);
  assert.match(await verdict(), /14:20/);
  await resume().fill("14:44");
  await done(4).check();
  assert.match(await verdict(), /All steps marked done/);
  assert.equal(await page.locator(".track:visible").count(), 0);
  assert.equal(await byName("Copy as text").count(), 0);
  const complete = await save("Save a copy");
  await open(complete.file);
  assert.match(await verdict(), /All steps marked done/);
  await done(4).uncheck();
  assert.match(await verdict(), /misses 14:45 by 6 min/);
  await resume().fill("13:56");
  assert.equal(await saveEnabled(), false);
  await resume().fill("14:47");
  assert.match(await verdict(), /misses 14:45 by 9 min/);
  await start("retry");
  const enter = answer => page.locator(".attempt").fill(answer);
  const secret = "First answer <img> {{APP}}";
  const revisit = () => tap("Try again before checking");
  await enter(secret);
  await revisit();
  assert.equal(await page.locator(".answer").count(), 0);
  assert.equal(await page.locator(".attempt").inputValue(), "");
  assert.ok(!(await page.locator("body").innerText()).includes(secret));
  assert.equal(await page.locator(".attempt").evaluate(e => document.activeElement === e), true);
  page.once("dialog", dialog => dialog.dismiss());
  await tap("Start over");
  const during = await save("Save for later");
  assert.equal(during.data.retryBeforeReveal, true);
  assert.equal(during.data.cards.length, 3);
  assert.ok(!during.text.includes("First answer <img>"));
  await enter("A second response");
  await tap("Reveal answer");
  assert.ok((await page.locator("#work").innerText()).includes(secret));
  assert.equal(await page.locator("#work img").count(), 0);
  await tap("Correct on retry");
  await enter("Another attempt");
  await tap("Reveal answer");
  assert.equal(await byName("Correct on retry").count(), 0);
  await tap("Needs work");
  await enter("Already known");
  await tap("Reveal answer");
  await tap("Correct first try");
  const report = await page.locator("#work").innerText();
  assert.match(report, /1 correct first try/);
  assert.match(report, /1 correct on retry/);
  assert.match(report, /1 to review/);
  const targeted = await save("Save for later");
  assert.deepEqual(targeted.data.cards, [during.data.cards[1], during.data.cards[0]]);
  for (const text of ["First answer", "A second response", "Another attempt", "Already known"]) {
    assert.ok(!targeted.text.includes(text));
  }
  const fresh = await save("Save new questions");
  assert.deepEqual(fresh.data.cards, targeted.data.cards.map(card => card.fresh));
  for (const text of ["First answer", "Another attempt", "A second response",
    "Already known", "concert ended", "editor read", "match continued"]) {
    assert.ok(!fresh.text.includes(text));
  }
  await byName("Try new questions").press("Enter");
  assert.match(await page.locator(".prompt").innerText(), /researcher/);
  assert.equal(await page.locator(".prompt:focus").count(), 1);
  assert.equal(await page.locator(".attempt").inputValue(), "");
  assert.equal(await page.locator(".answer").count(), 0);
  await enter("second-set answer");
  await tap("Reveal answer");
  await tap("Correct first try");
  assert.match(await page.locator(".prompt").innerText(), /coach/);
  await tap("Reveal answer");
  await tap("Correct first try");
  assert.match(await page.locator("#work").innerText(), /Previous set · 1 of 3 correct first try/);
  assert.match(await page.locator("#work").innerText(), /2 correct first try · 0 correct on retry/);
  assert.equal(await byName("Try new questions").count(), 0);
  await tap("Restart original set");
  assert.match(await page.locator(".prompt").innerText(), /concert/);
  await open(fresh.file);
  assert.match(await page.locator(".prompt").innerText(), /researcher/);
  assert.equal(await page.locator(".answer").count(), 0);
  await tap("Reveal answer");
  await tap("Needs work");
  await tap("Reveal answer");
  await tap("Correct first try");
  assert.equal(await byName("Try new questions").count(), 0);
  assert.doesNotMatch(await page.locator("#work").innerText(), /Previous set/);
  await open(targeted.file);
  assert.match(await page.locator(".prompt").innerText(), /editor/);
  await revisit();
  await tap("Reveal answer");
  await tap("Correct first try");
  await tap("Reveal answer");
  await tap("Correct first try");
  assert.equal(await byName("Save for later").count(), 0);
  assert.equal(await byName("Try new questions").count(), 1);
  assert.match(await page.locator(".fresh").innerText(), /2 new questions/);
  await tap("Practise again");
  assert.equal(await byName("Try again before checking").count(), 1);
  {
    await start("session");
    const note = () => page.getByLabel("Note for my coach", {exact:true});
    const write = (name, value) => page.getByLabel(name, {exact:true}).fill(value);
    const canCopy = () => byName("Copy note").isEnabled();
    assert.ok(!(await canCopy()));
    assert.ok(await note().isHidden());
    await write("Position", literal);
    await write("Next game", "Ask at practice");
    await write("Threat", "h2");
    assert.match(await page.locator(".session-status").innerText(), /3 of 4 .*Alternative/);
    const partial = await save("Save a copy");
    assert.deepEqual(partial.data.answers, [literal, "h2", "", "Ask at practice"]);
    assert.ok(!partial.text.includes("<b>字"));
    await open(partial.file);
    assert.ok(!(await canCopy()));
    assert.equal(await page.getByLabel("Position", {exact:true}).inputValue(), literal);
    await write("Alternative", "   ");
    assert.ok(!(await canCopy()));
    await write("Alternative", "First option");
    assert.ok(await canCopy());
    assert.equal(await note().inputValue(), "Position\n" + literal +
      "\n\nThreat\nh2\n\nAlternative\nFirst option\n\nNext game\nAsk at practice");
    await page.evaluate(() => Object.defineProperty(navigator, "clipboard", {
      configurable:true, value:{writeText: async text => { window.lastNote = text; }}
    }));
    await tap("Copy note");
    assert.equal(await page.evaluate(() => window.lastNote), await note().inputValue());
    await page.evaluate(() => Object.defineProperty(navigator, "clipboard", {value:undefined}));
    await tap("Copy note");
    assert.match(await page.locator(".output [role=status]").innerText(), /selected/);
    await page.locator(".output [role=status]:not(:empty)").waitFor();
    await write("Alternative", "");
    assert.ok(!(await canCopy()));
    assert.ok(await note().isHidden());
    assert.equal(await page.locator(".output textarea").inputValue(), "");
    assert.equal(await page.locator(".output [role=status]").innerText(), "");
    await write("Alternative", "Second option");
    const finished = await save("Save a copy");
    assert.ok(!finished.text.includes("First option"));
    await open(finished.file);
    assert.match(await note().inputValue(), /Second option/);
    page.once("dialog", dialog => dialog.dismiss());
    await tap("Clear entries");
    assert.ok(await canCopy());
    page.once("dialog", dialog => dialog.accept());
    await tap("Clear entries");
    assert.ok(!(await canCopy()));
    const cleared = await save("Save a copy");
    assert.deepEqual(cleared.data.answers, ["", "", "", ""]);
    for (const value of ["字", "Ask at practice", "Second option"]) {
      assert.ok(!cleared.text.includes(value));
    }
    await open(cleared.file);
    assert.ok(await note().isHidden());
    assert.match(await page.locator(".session-status").innerText(), /0 of 4 .*Position/);
  }

  await start("coverage");
  const expectedIDs = () => page.getByLabel("Required IDs", {exact: true});
  const observedIDs = () => page.getByLabel("Received IDs", {exact: true});
  const missingIDs = () => page.getByLabel("Missing IDs", {exact: true});
  const reportIDs = () => page.locator(".call").innerText();
  assert.match(await reportIDs(), /4 of 6 required IDs/);
  assert.equal(await missingIDs().inputValue(), "A02\nA05");
  assert.equal(await page.getByLabel("Unexpected IDs").inputValue(), "B02");
  assert.equal(await page.getByLabel("Repeated IDs").inputValue(), "A03");
  await tap("Select missing IDs");
  assert.ok(await missingIDs().evaluate(t => t.selectionEnd === t.value.length));
  await expectedIDs().fill("01\nab\nAB\n01");
  assert.match(await reportIDs(), /repeats/);
  assert.equal(await missingIDs().count(), 0);
  assert.equal(await saveEnabled(), false);
  await expectedIDs().fill("01\nab\nAB");
  await observedIDs().fill(" AB \n01\n01\n\n");
  assert.equal(await missingIDs().inputValue(), "ab");
  const coverage = await save("Save a copy");
  assert.deepEqual(coverage.data.observed, ["AB", "01", "01"]);
  assert.deepEqual(coverage.data.expected, ["01", "ab", "AB"]);
  await observedIDs().fill("01\nab\nAB");
  assert.match(await reportIDs(), /One match per required ID/);
  assert.equal(await page.locator(".coverage textarea").count(), 0);
  await open(coverage.file);
  assert.equal(await missingIDs().inputValue(), "ab");
  await observedIDs().fill("AB\tab");
  assert.equal(await saveEnabled(), false);
  assert.equal(await page.locator(".coverage textarea").count(), 0);
  await observedIDs().fill("");
  assert.match(await reportIDs(), /3 missing/);
  page.once("dialog", dialog => dialog.dismiss());
  await tap("Reset lists");
  assert.equal(await observedIDs().inputValue(), "");
  page.once("dialog", dialog => dialog.accept());
  await tap("Reset lists");
  assert.equal(await missingIDs().inputValue(), "ab");
  const literalID = "</script><img src=unwanted>";
  await expectedIDs().fill(literalID);
  await observedIDs().fill(literalID + "\n" + literalID);
  assert.match(await reportIDs(), /Check the exceptions/);
  const inert = await save("Save a copy");
  await open(inert.file);
  assert.equal(await page.locator("img").count(), 0);
  assert.equal(await page.getByLabel("Repeated IDs").inputValue(), literalID);

  await start("branches");
  const draft = () => page.getByLabel("Draft to copy");
  const checkText = () => page.locator(".decision h2").innerText();
  assert.equal(await byName("Save progress").isDisabled(), true);
  assert.equal(await draft().count(), 0);
  // Pseudo-elements may add the decorative arrow to the accessible name.
  const choose = async label => {
    await page.locator(".answers").getByText(label, {exact: true}).click();
    assert.equal(await page.locator(".decision h2:focus").count(), 1);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  };
  await page.locator(".answers button").first().focus();
  await page.keyboard.press("Enter");
  assert.match(await checkText(), /both doors/);
  const branch = await save("Save progress");
  assert.deepEqual(branch.data.path, [1]);
  await choose("Both signs can be changed");
  assert.match(await draft().inputValue(), /earlier invitation/);
  await tap("Back one step");
  assert.equal(await draft().count(), 0);
  await choose("No, or I’m unsure");
  assert.match(await draft().inputValue(), /even if the sign/);
  // Never touch a system clipboard in the integration test.
  await page.evaluate(() => Object.defineProperty(navigator, "clipboard", {
    value: { writeText: () => Promise.reject(new Error("denied")) }
  }));
  await tap("Copy draft");
  assert.match(await page.locator(".draft small").innerText(), /selected/);
  assert.ok(await draft().evaluate(t => t.selectionStart === 0 && t.selectionEnd === t.value.length));
  await tap("Change 1");
  assert.equal(await draft().count(), 0);
  assert.equal(await page.locator(".trail .pair").count(), 0);
  await choose("No confirmation yet");
  await choose("Room 8 is confirmed");
  assert.match(await draft().inputValue(), /still in Room 8/);
  await tap("Change 2");
  assert.equal(await page.locator(".trail .pair").count(), 1);
  await choose("It’s unavailable or unknown");
  assert.match(await draft().inputValue(), /Which room/);
  const hold = await save("Save progress");
  assert.deepEqual(hold.data.path, [2, 2]);
  await open(branch.file);
  assert.match(await checkText(), /both doors/);
  assert.equal(await draft().count(), 0);
  await open(hold.file);
  assert.match(await draft().inputValue(), /Which room/);
  page.once("dialog", dialog => dialog.dismiss());
  await tap("Start over");
  assert.match(await draft().inputValue(), /Which room/);
  page.once("dialog", dialog => dialog.accept());
  await tap("Start over");
  assert.equal(await draft().count(), 0);
  assert.equal(await byName("Save progress").isDisabled(), true);
  assert.equal(await page.locator(".trail .pair").count(), 0);

  await start("measure");
  const summary = () => page.locator(".reading-summary").innerText();
  const read = (name) => page.getByLabel(name, {exact:true});
  const left = () => read("Friday · Rereading · Correct next day");
  const right = () => read("Friday · Self-testing · Correct next day");
  assert.match(await summary(), /2 of 3 observations included/);
  assert.match(await summary(), /60%/);
  assert.match(await summary(), /72[.]22%/);
  await left().fill("10");
  assert.match(await summary(), /9 \/ 15/);
  await right().fill("0");
  assert.match(await summary(), /3 of 3 observations included/);
  assert.match(await summary(), /19 \/ 25/);
  assert.match(await summary(), /13 \/ 28/);
  await left().fill("11");
  assert.equal(await saveEnabled(), false);
  assert.equal(await left().getAttribute("aria-invalid"), "true");
  assert.doesNotMatch(await summary(), /19 \/ 25/);
  await left().fill("2.3");
  assert.equal(await saveEnabled(), false);
  await left().fill("");
  assert.equal(await saveEnabled(), true);
  await read("Friday · Self-testing · Tried unaided").fill("0");
  assert.match(await summary(), /2 of 3 observations included/);
  assert.match(await page.locator(".measurement").last().innerText(), /0 out of 0/);
  const note = "Check <b>ratios</b> and </script> {{TITLE}}";
  await read("Friday · Note (optional)").fill(note);
  const partial = await save("Save a copy");
  assert.deepEqual(partial.data.rows[2].values, [[null,10],[0,0]]);
  assert.ok(!partial.text.includes(note));
  await open(partial.file);
  assert.equal(await read("Friday · Note (optional)").inputValue(), note);
  assert.match(await summary(), /2 of 3 observations included/);
  await tap("Add observation");
  assert.equal(await read("Observation 4 · Rereading · Correct next day").evaluate(
    e => document.activeElement === e), true);
  await left().fill("3");
  page.once("dialog", dialog => dialog.dismiss());
  await tap("Reset values");
  assert.equal(await left().inputValue(), "3");
  const extended = await save("Save a copy");
  assert.equal(extended.data.rows.length, 4);
  page.once("dialog", dialog => dialog.accept());
  await tap("Reset values");
  assert.equal(await left().inputValue(), "");
  assert.equal(await page.locator(".measurement").count(), 3);
  await open(extended.file);
  assert.equal(await page.locator(".measurement").count(), 4);
  for (let i = 4; i < 24; i++) await tap("Add observation");
  assert.equal(await byName("Add observation").isDisabled(), true);
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  assert.deepEqual(failures, []);
  console.log("Verified offline practice, changed plans and", number, "downloads.");
}

async function main() {
  const engine = process.argv[2] || "firefox";
  const engines = { chromium, chrome: chromium, firefox, webkit };
  assert.ok(Object.hasOwn(engines, engine), "Choose chrome, chromium, firefox or webkit");
  const folder = mkdtempSync(join(tmpdir(), "worksheet-check-"));
  let browser;
  try {
    execFileSync("python3", ["-I", "-m", "zipfile", "-e", join(__dirname, "../../dist/examples.zip"), folder]);
    browser = await engines[engine].launch(engine === "chrome" ? {channel: "chrome"} : {});
    await check(browser, folder);
  } finally {
    if (browser) await browser.close();
    rmSync(folder, { recursive: true, force: true });
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
