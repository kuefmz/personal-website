// Turns the pages written by build.py into the pictures in public/images/blog/.
import { createRequire } from "node:module";
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { execFileSync } from "node:child_process";
import path from "node:path";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const work = process.env.NOTEBOOK_WORK ?? "/tmp/notebook-figures";
const out = path.resolve(import.meta.dirname, "../public/images/blog");
const data = path.resolve(import.meta.dirname, "../src/data/articleFigures.json");
mkdirSync(out, { recursive: true });
const only = process.argv.slice(2);
const files = readdirSync(work).filter((f) => f.endsWith(".html") && (!only.length || only.includes(f.split(".")[0])));
const manifest = JSON.parse(readFileSync(data, "utf8"));
const pictures = files.filter((f) => !f.includes(".checklist."));
const browser = await chromium.launch();
await Promise.all([0, 1, 2, 3].map(async (lane) => {
  const page = await browser.newPage({ viewport: { width: 880, height: 600 }, deviceScaleFactor: 1.8 });
  for (const file of files.filter((_, i) => i % 4 === lane)) {
    await page.goto(`file://${work}/${file}`);
    if (file.includes(".checklist.")) {
      const id = file.split(".")[0];
      await page.pdf({ path: path.resolve(out, `../../downloads/${id}/${id}-checklist.pdf`), preferCSSPageSize: true, tagged: true });
      continue;
    }
    await page.evaluate(() => document.fonts.ready);
    const sheet = page.locator("#sheet");
    const box = await sheet.boundingBox();
    const [slug, theme] = file.split(".");
    await sheet.screenshot({ path: `${work}/${slug}.${theme}.png` });
    // Phones get the result without the code, so the text stays readable.
    await page.addStyleTag({ content: "#sheet{width:480px;padding:16px}.cell{display:none}.md{padding-left:0}.result{padding-left:0}pre{font-size:13px}table{font-size:13px}td,th{padding-right:10px}" });
    const small = await sheet.boundingBox();
    await sheet.screenshot({ path: `${work}/${slug}.${theme}.small.png` });
    // "light" is the English picture, "de-light" the German one.
    const [language, name] = theme.includes("-") ? theme.split("-") : [null, theme];
    if (name === "light") Object.assign(language ? manifest[slug][language] : manifest[slug], {
      width: Math.round(box.width), height: Math.round(box.height), smallWidth: Math.round(small.width), smallHeight: Math.round(small.height),
    });
  }
}));
await browser.close();
writeFileSync(data, JSON.stringify(manifest, null, 2) + "\n");
execFileSync("python3", ["-c", `
import sys, glob, os
from PIL import Image
for f in sys.argv[2:]:
    Image.open(f).convert("RGB").save(os.path.join(sys.argv[1], os.path.basename(f)[:-4].replace(".", "-") + ".webp"), quality=82, method=5)
`, out, ...pictures.flatMap((f) => ["png", "small.png"].map((end) => `${work}/${f.replace(/html$/, end)}`))]);
console.log(`${pictures.length} pictures`);
