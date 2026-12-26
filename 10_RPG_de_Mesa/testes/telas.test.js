// node --test testes/*.test.js   (precisa do playwright; abre as duas telas prontas no Chromium)
const { test, before, after } = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const { chromium } = require('playwright');
const raiz = path.join(__dirname, '..');
let nav;
before(async () => { nav = await chromium.launch(); });
after(() => nav.close());

async function abre(arquivo, largura = 1280) {
  const pg = await nav.newPage({ viewport: { width: largura, height: 900 } }), erros = [];
  pg.on('pageerror', e => erros.push(e.message)); pg.on('dialog', d => d.accept());
  await pg.goto('file://' + path.join(raiz, arquivo));
  return { pg, erros };
}
const torto = /undefined|NaN|\[object|null/;

test('ficha: os doze prontos abrem com origem completa', async () => {
  const { pg, erros } = await abre('fichas/Ficha_de_Personagem.html');
  const nomes = await pg.$$eval('#prontos option', o => o.slice(1).map(x => x.textContent));
  assert.equal(nomes.length, 12);
  for (let i = 0; i < 12; i++) {
    await pg.selectOption('#prontos', String(i));
    const f = await pg.evaluate(() => JSON.parse(localStorage.getItem('ficha-pacto')));
    for (const k of ['linhagem', 'antecedente', 'caminho']) assert.ok(f[k], `${nomes[i]}: ${k}`);
    assert.doesNotMatch(await pg.innerText('body'), torto, nomes[i]);
  }
  assert.deepEqual(erros, []);
});
test('ficha: todo par de povos dá um híbrido com duas vantagens e um peso', async () => {
  const { pg, erros } = await abre('fichas/Ficha_de_Personagem.html');
  const r = await pg.evaluate(() => {
    const ruins = []; let n = 0, comNome = 0;
    const poe = (el, v) => { el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
    const p1 = document.querySelector('[data-c="povo"]'), p2 = document.querySelector('#povo2');
    for (const a of D.povos) { poe(p1, a.id); for (const b of D.povos) if (a !== b) {
      poe(p2, b.id); n++; if (tipo()) comNome++;
      const t = tracos(), peso = t[2][0];
      if (t.length !== 3 || t.some(x => !x?.[1]) || F.hp === 'humano' || t[0][0] === t[1][0] || !document.querySelector('#hab').textContent.includes(peso)) ruins.push([a.id, b.id, ...t.map(x => x?.[0])].join('/'));
    } }
    return { n, comNome, ruins, tipos: D.tipos.length };
  });
  assert.equal(r.n, 21 * 20); assert.equal(r.comNome, r.tipos * 2); assert.deepEqual(r.ruins, []); assert.deepEqual(erros, []);
});
test('ficha: arquivo antigo de trocado abre como híbrido', async () => {
  const { pg, erros } = await abre('fichas/Ficha_de_Personagem.html');
  const velho = await pg.evaluate(() => { const f = NOVA(); f.povo = 'trocado'; f.nome = 'Velha'; for (const k of ['povo2', 'ha', 'hb', 'hp', 'linhagem', 'antecedente', 'caminho', 'talentos', 'implantes']) delete f[k]; return JSON.stringify(f); });
  await pg.setInputFiles('#arq', { name: 'v.json', mimeType: 'application/json', buffer: Buffer.from(velho) });
  await pg.waitForFunction(() => F.nome === 'Velha');
  assert.deepEqual(await pg.evaluate(() => [F.povo, F.povo2, F.antecedente, nomePovo()]), ['feerico', 'humano', 'Trocado no berço', 'Meio-fada']);
  assert.deepEqual(erros, []);
});
test('ficha: talento e implante entram, saem e contam', async () => {
  const { pg, erros } = await abre('fichas/Ficha_de_Personagem.html');
  await pg.selectOption('#maistal', { index: 1 }); await pg.selectOption('#maisimp', { index: 1 });
  assert.match(await pg.textContent('#ctal'), /1 de 0/); assert.match(await pg.textContent('#cimp'), /1 de \d/);
  await pg.click('[data-tira="tals"]'); await pg.click('[data-tira="imps"]');
  assert.deepEqual(await pg.evaluate(() => [F.talentos.length, F.implantes.length]), [0, 0]); assert.deepEqual(erros, []);
});
test('mesa: toda tabela sorteia texto inteiro', async () => {
  const { pg, erros } = await abre('mesa/Mesa_de_Dados.html');
  const r = await pg.evaluate(() => { const s = []; for (const b of document.querySelectorAll('#tabs button')) for (let i = 0; i < 5; i++) { b.click(); s.push(document.querySelector('#res').textContent); } return s; });
  assert.ok(r.length > 300); for (const x of r) { assert.doesNotMatch(x, torto); assert.doesNotMatch(x, /#|\.\./, x); }
  assert.deepEqual(erros, []);
});
test('ficha: o Herbário só aparece pra quem escreveu o nome dele, e arma sabe o atributo', async () => {
  const { pg, erros } = await abre('fichas/Ficha_de_Personagem.html');
  const conta = () => pg.$$eval('#maisclau option', o => o.length - 1), antes = await conta();
  assert.doesNotMatch(await pg.innerText('body'), /Herbário/);
  await pg.evaluate(() => { F.conceito = 'Dona do Herbário das Coisas Vivas'; pinta(); });
  assert.equal(await conta(), antes + 12);
  await pg.selectOption('#maisclau', 'Conversa de raiz');
  assert.match(await pg.textContent('#claus'), /Conversa de raiz/);
  assert.deepEqual(await pg.evaluate(() => D.armas.filter(a => /usa (voz|vontade)/i.test(a[3])).length > 0), true);
  assert.equal(await pg.evaluate(() => D.oficios.length), 20); assert.deepEqual(erros, []);
});
test('mesa: criatura secreta só entra na lista com a caixa marcada', async () => {
  const { pg, erros } = await abre('mesa/Mesa_de_Dados.html');
  const nomes = () => pg.$$eval('#bicho option', o => o.map(x => x.textContent).join('|'));
  assert.doesNotMatch(await nomes(), /Quebranto/);
  await pg.evaluate(() => { const c = document.querySelector('#seg'); c.checked = true; c.onchange(); });
  assert.match(await nomes(), /Quebranto, o Enjeitado · ND 14/); assert.deepEqual(erros, []);
});
test('telas cabem no celular', async () => {
  for (const a of ['fichas/Ficha_de_Personagem.html', 'mesa/Mesa_de_Dados.html']) {
    const { pg } = await abre(a, 375);
    assert.ok(await pg.evaluate(() => document.documentElement.scrollWidth <= innerWidth), a);
    const cobertos = await pg.evaluate(() => [...document.querySelectorAll('.per')].filter(l => { const [, nome, sel] = l.children; return nome.getBoundingClientRect().width < 60 || nome.scrollWidth > nome.clientWidth + 1; }).length);
    assert.equal(cobertos, 0, 'nome de perícia espremido');
  }
});
