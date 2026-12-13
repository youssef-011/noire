// Optional read-only checks against a seeded, loopback QA store using the existing Playwright tools.
const { chromium } = require("playwright");
const assert = require("node:assert/strict");

async function verify(browser, port, width) {
  const page = await browser.newPage({ viewport: { width, height: 844 }, reducedMotion: "reduce" });
  const home = "http://127.0.0.1:" + port + "/";
  let unblock;
  const gate = new Promise(resolve => { unblock = resolve; });
  await page.route(/\.ttf$/, async route => {
    await gate;
    await route.continue();
  });
  await page.goto(home, { waitUntil: "domcontentloaded" });
  await page.waitForFunction(() => [...document.fonts].filter(f => f.status === "loading").length === 2,
                             null, { timeout: 5000 });
  const heroTop = () => page.locator(".hero").evaluate(el => el.getBoundingClientRect().top);
  const initial = await heroTop();
  unblock();
  await page.evaluate(() => document.fonts.ready);
  assert.equal(await page.evaluate(() => [...document.fonts].filter(f => f.status === "loaded").length), 2);
  assert.ok(Math.abs(await heroTop() - initial) < 2, "Header shifted on font load at " + width);

  for (const [path, selector] of [["", ".chapter h3"], ["shop/", ".product-line h2, .specimen span"],
                                  ["fragrances/nocturne/", ".detail-copy h1, .specimen span"]]) {
    if (path) await page.goto(home + path);
    if (path === "shop/") {
      assert.equal(await page.getByRole("link", { name: "Nocturne", exact: true }).count(), 1);
      const fits = await page.evaluate(() => {
        document.documentElement.style.fontSize = "200%";
        const visible = document.documentElement.scrollWidth <= innerWidth &&
          [...document.querySelectorAll(".plate")].every(el => el.scrollHeight <= el.clientHeight + 1);
        document.documentElement.style.removeProperty("font-size");
        return visible;
      });
      assert.ok(fits, "Navigation or product fallback clipped with enlarged text at " + width);
    }
    // Exercise valid unbroken catalogue names without writing to the server.
    const overflow = await page.evaluate(async selector => {
      await document.fonts.ready;
      const nodes = document.querySelectorAll(selector);
      if (!nodes.length) throw new Error("Missing catalogue fixture");
      for (const node of nodes) node.textContent = "Parfum" + "X".repeat(44);
      return Math.max(document.documentElement.scrollWidth - innerWidth,
        ...Array.from(nodes, node => node.parentElement.scrollWidth - node.parentElement.clientWidth));
    }, selector);
    assert.ok(overflow <= 1, path + " overflow at " + width);
  }
  await page.close();
}

(async () => {
  const port = Number(process.argv[2]);
  assert.ok(Number.isInteger(port) && port > 0 && port < 65536, "Supply the disposable server's port");
  const browser = await chromium.launch();
  try {
    for (const width of [320, 375, 390, 768, 1440]) await verify(browser, port, width);
    console.log("Font swap, long names and accessible product links passed at five widths.");
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
