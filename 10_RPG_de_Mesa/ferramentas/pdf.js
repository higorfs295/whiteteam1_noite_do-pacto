// Imprime HTML em PDF com o Chromium. Uso: node pdf.js entrada.html saida.pdf [paisagem] [semrodape]
const { chromium } = require('playwright');
(async () => {
  const trabalhos = JSON.parse(process.argv[2]);
  const nav = await chromium.launch();
  const fila = [...trabalhos], imprime = async t => {
    const pg = await nav.newPage();
    pg.on('requestfailed', r => { console.error('FALHOU', r.url()); process.exitCode = 1; });
    await pg.goto('file://' + t.html, { waitUntil: 'load' });
    await pg.evaluate(() => document.fonts.ready);
    const m = t.margem ?? '15mm';
    await pg.pdf({
      path: t.pdf, format: 'A4', landscape: !!t.paisagem, printBackground: true, tagged: true, outline: true,
      margin: { top: m, bottom: t.rodape ? '18mm' : m, left: m, right: m },
      displayHeaderFooter: !!t.rodape, headerTemplate: '<span></span>',
      footerTemplate: `<div style="font:8px sans-serif;color:#44505D;width:100%;padding:0 15mm;display:flex;justify-content:space-between"><span>${t.rodape || ''}</span><span class="pageNumber"></span></div>`,
    });
    await pg.close();
    console.log('ok', t.pdf.split('/').pop());
  };
  await Promise.all(Array.from({ length: 4 }, async () => { while (fila.length) await imprime(fila.shift()); }));   // quatro por vez
  await nav.close();
})();
