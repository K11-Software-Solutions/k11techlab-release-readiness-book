// Print pdf/book.html (the body, with page numbers) and pdf/cover.html (full bleed) with Playwright's Chromium.
// tools/build_pdf.py runs this and then puts the cover in front.
//   node tools/print_pdf.cjs <path to the playwright package>
const { chromium } = require(process.argv[2] || "playwright");
const path = require("path");
const { pathToFileURL } = require("url");

(async () => {
  const dir = path.join(__dirname, "..", "pdf");
  const browser = await chromium.launch();

  const page = await browser.newPage();
  await page.goto(pathToFileURL(path.join(dir, "book.html")).href, { waitUntil: "networkidle" });
  await page.waitForFunction(() => document.body.getAttribute("data-ready"), null, { timeout: 60000 });
  if ((await page.evaluate(() => document.body.getAttribute("data-ready"))) !== "1") console.warn("warning: diagrams did not render");
  const footer = `<div style="font-size:7.5pt;width:100%;padding:0 20mm;color:#7a849a;display:flex;justify-content:space-between;font-family:Segoe UI,Arial,sans-serif">
    <span>Release Readiness Agent · Shipping with Evidence</span><span class="pageNumber"></span></div>`;
  await page.pdf({
    path: path.join(dir, "body.pdf"), format: "A4", printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: "<span></span>", footerTemplate: footer,
  });

  const cover = await browser.newPage();
  await cover.goto(pathToFileURL(path.join(dir, "cover.html")).href);
  await cover.pdf({ path: path.join(dir, "cover.pdf"), width: "210mm", height: "297mm", printBackground: true,
                    margin: { top: "0", right: "0", bottom: "0", left: "0" } });

  await browser.close();
  console.log("printed pdf/body.pdf and pdf/cover.pdf");
})();
