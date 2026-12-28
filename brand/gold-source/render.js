// Renders the gold mark. node render.js <out folder> <lock|light|test> <samples> [from] [to]
// lock: 30 frames, the halves slide together. light: 41 frames, the light crosses the metal; the site uses the first 30.
const { chromium } = require("../../../AField/node_modules/playwright"), fs = require("fs");
const [out, set, samples = 48, from = 0, to = 99] = process.argv.slice(2);
const ease = (x) => 1 - Math.pow(1 - x, 2.2);
const sets = {
  lock: [...Array(30)].map((_, i) => [1.45 * (1 - ease(i / 29)), 0]),
  light: [...Array(41)].map((_, i) => [0, i / 40]),
  test: [[1.2, 0], [0.3, 0], [0, 0], [0, 0.3], [0, 0.5], [0, 0.75]],
};
(async () => {
  const browser = await chromium.launch({ channel: "chrome", args: ["--use-angle=metal", "--enable-gpu"] });
  const page = await browser.newPage();
  page.on("pageerror", (e) => console.log(e.message));
  await page.goto(`file://${__dirname}/gold.html?w=1440&h=810&n=${samples}`);
  for (let i = +from; i < Math.min(sets[set].length, +to); i++) {
    const png = await page.evaluate(([g, l]) => window.shoot(g, l), sets[set][i]);
    fs.writeFileSync(`${out}/${set}-${String(i).padStart(2, "0")}.png`, Buffer.from(png.split(",")[1], "base64"));
  }
  await browser.close();
})();
