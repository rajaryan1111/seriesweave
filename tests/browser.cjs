// Optional local Playwright smoke suite. The runtime never imports this module.
const { chromium } = require("playwright");
const { spawn } = require("node:child_process");
const { once } = require("node:events");
const path = require("node:path");
const assert = require("node:assert/strict");
const output = process.argv[2];

async function run() {
  const pilot = process.env.SERIESWEAVE_PILOT;
  const server = spawn(
    "python3",
    ["-E", "-B", "-S", "-m", "seriesweave.web", ...(pilot ? ["--pilot", pilot] : [])],
    {
      cwd: path.resolve(__dirname, "../src"),
      stdio: ["ignore", "pipe", "inherit"],
    },
  );
  let browser;
  try {
    const [buffer] = await Promise.race([
      once(server.stdout, "data", { signal: AbortSignal.timeout(10000) }),
      once(server, "exit").then(() => {
        throw Error("Server exited before printing a loopback URL");
      }),
    ]);
    const url = buffer.toString().trim();
    assert.match(url, /^http:\/\/127\.0\.0\.1:\d+$/);
    browser = await chromium.launch({ channel: "chrome", headless: true });
    const page = await browser.newPage({ viewport: { width: 1440, height: 1050 } });
    page.setDefaultTimeout(5000);
    const errors = [],
      external = [];
    page.on("pageerror", (err) => errors.push(err.message));
    page.on("console", (m) => {
      if (m.type() === "error") errors.push(m.text());
    });
    await page.route("**/*", (r) => {
      if (new URL(r.request().url()).origin !== url) {
        external.push("external");
        return r.abort();
      }
      return r.continue();
    });
    const button = (name) => page.getByRole("button", { name, exact: true });
    const click = async (name) => button(name).click();
    const has = async (text) => page.getByText(text, { exact: false }).first().waitFor();
    const snap = async (name) => {
      if (output)
        await page.screenshot({
          path: path.join(output, name + ".png"),
          fullPage: !["eurostat", "receipts", "controls", "pilot-mobile", "models"].includes(name),
        });
    };
    const response = page.waitForResponse(url + "/api/review");
    await page.goto(url);
    const payload = await (await response).json();
    await has("Ridership revisions");
    const total = payload.effects.at(-1);
    assert.equal(
      await page.locator(".big").nth(1).textContent(),
      Number(total.after).toLocaleString("en-US"),
    );
    assert.equal(await page.locator("tbody tr").count(), 7);
    await snap("overview");
    await page.locator("#series").selectOption({ label: "North" });
    await click("Apr");
    await has("Apr 2026");
    await click("Jun");
    await page.locator("tbody button").first().click();
    await has(payload.history[0].hash);
    await click("Close");
    await click("Schema changes");
    await has("Harbor → Bank");
    await click("Impact graph");
    await has("Dependencies");
    await page.locator(".nodes button").first().click();
    await has("North, South");
    assert.equal(await page.locator(".nodes button[aria-pressed=true]").count(), 1);
    await has("Top-level total");
    await snap("impact");
    await click("History & replay");
    await click("Replay E3");
    await has("E2 → E3 · Jan");
    await page.locator("#edition").selectOption("2");
    await has("E1 → E2 · Jan");
    await click("Provenance");
    await has(payload.history[1].hash);
    await click("Field mappings");
    await click("Elm ↗");
    await has("Global loss on removal");
    await page.locator("#reason").selectOption("identity");
    assert(await button("Reject").isDisabled());
    await snap("explain");
    await click("Approve");
    await has("Approve");
    await click("Review edition");
    await click("Approve");
    await page.getByRole("heading", { name: "Field mappings" }).waitFor();
    await page.locator("#content .title .approve").waitFor();
    await click("Activity log");
    await has("Session decisions");
    await has("v1 · identity");
    await click("Test recovery");
    await has("2 decisions restored");
    await snap("recovery");
    await page.locator("#source").selectOption("grid");
    await has("Arden Grid ·");
    await click("Field mappings");
    await has("Parent region only");
    await page.getByRole("button", { name: "South · field 3 ↗" }).first().click();
    await has("Approval is blocked");
    assert.equal(await button("Approve").count(), 0);
    await has("Multiple optimal plans");
    await snap("ambiguity");
    await click("Close");
    await click("Review edition");
    await page.locator("#reason").selectOption("ambiguous");
    await click("Reject");
    await page.locator("#content .title .reject").waitFor();
    await click("Model lab");
    await has("Historical experiments");
    assert.equal(await button("Review edition").count(), 0);
    await has("Both advanced candidates");
    assert.equal(await page.locator("tbody tr").count(), 14);
    await has("Adjusted ECE");
    await has("Residual comparison");
    assert.equal(await page.locator(".arms article").count(), 3);
    await page.locator(".arms summary").last().click();
    await page.locator(".arms details[open]").getByText("estimated ·").first().waitFor();
    assert((await page.locator("main svg circle").count()) > 0);
    await snap("models");
    await click("Benchmarks");
    await has("No measurements");
    const timings = page.waitForResponse(url + "/api/benchmark");
    await click("Run benchmark");
    const measured = (await (await timings).json()).at(-1);
    await has("80-edge sensitivity");
    await has(measured.p95.toFixed(3) + " ms");
    const scale = measured.classification;
    assert.equal(scale.cases[1].objective, null);
    assert.equal(scale.cases[0].solved, 2460);
    await has("Entire component held");
    const cases = page.locator("#scale-results tbody tr");
    assert.equal(await cases.count(), scale.cases.length);
    for (const [i, c] of scale.cases.entries()) {
      const cells = await cases.nth(i).locator("td").allTextContents();
      assert.equal(cells[3], c.solved.toLocaleString("en-US"));
      assert.equal(cells[4], c.held.toLocaleString("en-US"));
    }
    assert.equal(
      await page.locator("#control-results tbody tr").count(),
      Object.keys(scale.controls).length,
    );
    assert.equal(await page.locator("#content .title .badge").count(), 0);
    await snap("scale");
    await page.setViewportSize({ width: 390, height: 844 });
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.setViewportSize({ width: 1440, height: 1050 });
    await has("Transit review");
    await snap("benchmarks");
    const gotPilot = page.waitForResponse(url + "/api/pilot");
    await click("Eurostat pilot");
    const receipt = await (await gotPilot).json();
    if (pilot) {
      const series = receipt.evidence.series;
      await has("EU quarterly GDP");
      assert.equal(series.rows.length, 22);
      assert.equal(await page.locator("#content tbody [data-act=pilot-proof]").count(), 22);
      assert.equal(series.revised, 0);
      assert.equal(receipt.evidence.gate.fit_allowed, false);
      assert.equal(await page.locator(".filters").isVisible(), false);
      await snap("eurostat");
      await click(series.rows[0].quarter + " ↗");
      await has(series.hashes[1]);
      assert((await page.locator("#modal").innerText()).includes(series.rows[0].before));
      await snap("receipts");
      await page.keyboard.press("Escape");
      await click("Revised only");
      await has("No revised quarters");
      await click("All quarters");
      await page.getByText("Metadata and control results").click();
      await has("Without period");
      await page
        .getByText("Metadata and control results")
        .evaluate((e) => e.scrollIntoView({ block: "start" }));
      await snap("controls");
      await click("Review comparison");
      await click("Confirm lineage");
      await page.locator("#content .title .approve").waitFor();
      await click("Activity log");
      await has("v1 · lineage");
      await click("Test recovery");
      await has("4 decisions restored");
      await snap("pilot-log");
      await click("Eurostat pilot");
      await has("EU quarterly GDP");
    } else {
      await has("Private receipts unavailable");
      assert.equal(receipt.evidence, null);
    }
    await page.setViewportSize({ width: 390, height: 844 });
    if (pilot) {
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page
        .locator(".nav.active")
        .evaluate((e) => e.scrollIntoView({ inline: "nearest", block: "nearest" }));
      await snap("pilot-mobile");
    }
    await click("Overview");
    await has("Energy revisions");
    await has("Missing or suppressed");
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await snap("mobile");
    await click("Impact graph");
    await has("Select a node");
    const graph = page.getByRole("region", { name: "Network dependency tree" });
    await graph.focus();
    await page.keyboard.press("Tab");
    assert(await page.locator(".nodes button:focus").count());
    await page.keyboard.press("Enter");
    await page.locator(".nodes button[aria-pressed=true]:focus").waitFor();
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await snap("mobile-impact");
    const alignment = page.waitForResponse(url + "/api/classification");
    await click("Classification");
    const graphData = await (await alignment).json();
    await has("Lumen craft register");
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await snap("alignment-mobile");
    await button("01 Lamp glass").focus();
    await page.keyboard.press("Enter");
    await has("Split proposal");
    assert.equal(await button("01 Lamp glass").getAttribute("aria-pressed"), "true");
    await click("30 Lantern lamp repair");
    await has("Merge proposal");
    await click("Show source 03");
    assert.equal(await button("03 Lamp repair").getAttribute("aria-pressed"), "true");
    await click("06 Lamp hire");
    await has("No selected link");
    await click("06 Kiln inspection");
    await has("No incoming proposal");
    await page.keyboard.press("Escape");
    await page.setViewportSize({ width: 320, height: 720 });
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.setViewportSize({ width: 1400, height: 960 });
    await click("05 Glass polishing");
    await has("Review required");
    await has(graphData.view);
    assert.equal(
      await page.locator(".weave path").count(),
      graphData.rows.filter((r) => ["tie", "proposed"].includes(r.state)).length,
    );
    await has("1 split source");
    await has("1 merged destination");
    await has("2 tied links");
    await snap("alignment");
    await click("30 Lantern lamp repair");
    await snap("merge");
    await click("Close");
    await click("Inspect 51");
    await has("Machine tools");
    await has("Either choice preserves");
    await snap("comparison");
    await click("Reject link");
    await has("Rejected");
    await click("Inspect 50");
    await click("Approve link");
    await has("Approved");
    await has("0 tied links");
    await snap("approved");
    await click("Previous step");
    await has("Read-only replay");
    await page.locator(".weave [aria-pressed=true]").waitFor();
    await click("Next step");
    await has("Approved");
    await click("Original graph");
    await has("Read-only replay");
    await click("Inspect 50");
    assert.equal(await button("Approve link").count(), 0);
    await click("Close");
    await click("Latest graph");
    await has("Approved");
    await click("Activity log");
    await click("Test recovery");
    await has(`Rollback verified · ${graphData.revision + 2} decisions restored`);
    await page.setViewportSize({ width: 390, height: 844 });
    await page.route(
      "**/api/review",
      (route) => route.fulfill({ status: 200, contentType: "application/json", body: "invalid" }),
      { times: 1 },
    );
    await click("Overview");
    await has("Workspace unavailable");
    assert.equal(await page.locator("#content").getAttribute("aria-busy"), "false");
    await click("Refresh workspace");
    await has("Energy revisions");
    await page.route("**/api/review", async (route) => {
      const reply = await route.fetch();
      const json = await reply.json();
      json.meta[0] = '<img src=x onerror="alert(1)">';
      for (const effect of json.effects) effect.spans[0][1] = "<em>untrusted offset</em>";
      await route.fulfill({ response: reply, json });
    });
    await click("Overview");
    await has("<img src=x");
    assert.equal(await page.locator("img").count(), 0);
    await page.locator("tbody button").first().click();
    await has("Provenance");
    await page.locator("#modal").waitFor();
    assert.equal(await page.locator("#modal em").count(), 0);
    assert.match(await page.locator("#modal").innerText(), /invalid/);
    assert.deepEqual(external, []);
    assert.deepEqual(errors, []);
    console.log(
      "Browser passed",
      browser.version(),
      pilot
        ? "· Eurostat receipt parity, filters, provenance, review, restore, mobile"
        : "· pilot unavailable as expected",
      "· classification graph, tie, correction, replay, recovery · API parity, timeline, graph, pin, approval, hold, rejection, recovery, model reports, timings, mobile width, inert metadata and no off-origin page requests",
    );
  } finally {
    if (browser) await browser.close();
    server.kill("SIGINT");
  }
}
run().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
