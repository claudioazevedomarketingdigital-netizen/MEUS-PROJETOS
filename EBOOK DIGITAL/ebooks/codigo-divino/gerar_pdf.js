// Gera o PDF do ebook a partir de ebook-codigo-divino.html (rode depois de gerar_ebook.py).
// Uso: node gerar_pdf.js   (precisa do Playwright: npm i playwright && npx playwright install chromium)
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'ebook-codigo-divino.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: path.join(__dirname, 'ebook-codigo-divino.pdf'),
    format: 'A5',
    printBackground: true,
    preferCSSPageSize: true,
  });
  await browser.close();
  console.log('PDF gerado: ebook-codigo-divino.pdf');
})();
