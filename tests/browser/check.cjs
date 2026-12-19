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
