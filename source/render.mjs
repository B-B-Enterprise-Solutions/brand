// Rasterizes the SVGs into PNGs with Chrome (Playwright). Run from the repository root:
//   npm i playwright && node source/render.mjs
import { chromium } from "playwright";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";

const jobs = [
  // [svg, png, width, height, background]
  ["favicon/favicon.svg", "favicon/favicon-32.png", 32, 32],
  ["favicon/app-icon.svg", "favicon/apple-touch-icon.png", 180, 180],
  ["favicon/app-icon.svg", "favicon/icon-512.png", 512, 512],
  ["logo/bnb-mark-black.svg", "logo/bnb-mark-black.png", 1024, 888],
  ["logo/bnb-mark-white.svg", "logo/bnb-mark-white.png", 1024, 888],
  ["logo/bnb-mark-header-black.svg", "logo/bnb-mark-header-black.png", 74, 64],   // 32 px high at 2x
  ["logo/bnb-mark-header-white.svg", "logo/bnb-mark-header-white.png", 74, 64],
  ["logo/bnb-mark-header-bold-black.svg", "logo/bnb-mark-header-bold-black.png", 74, 64],
  ["logo/bnb-mark-header-bold-white.svg", "logo/bnb-mark-header-bold-white.png", 74, 64],
];
const browser = await chromium.launch({ channel: "chrome" });
for (const [src, out, w, h] of jobs) {
  const page = await browser.newPage({ viewport: { width: 1100, height: 1000 }, deviceScaleFactor: 1 });
  const svg = readFileSync(resolve(src), "utf8");
  await page.setContent(`<html><body style="margin:0;background:transparent">
    <img src="data:image/svg+xml;base64,${Buffer.from(svg).toString("base64")}" width="${w}" height="${h}" style="display:block;object-fit:contain"></body></html>`);
  await page.waitForTimeout(200);
  await page.locator("img").screenshot({ path: out, omitBackground: true, timeout: 15000 });
  await page.close();
  console.log(out);
}
await browser.close();
