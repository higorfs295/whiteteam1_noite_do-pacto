import test from 'node:test';
import assert from 'node:assert/strict';
import { Mundo, LARG, ALT, LUGARES, MAR } from '../fonte/mundo.js';
import { B, BLOCOS } from '../fonte/blocos.js';
import { ITENS, RECEITAS, LOJA, Inventario } from '../fonte/itens.js';
import { GENTE, PEDIDOS, FALAS } from '../fonte/gente.js';
import MONSTROS from '../../09_Universo_Expandido/dados/monstros.json' with { type: 'json' };

const SEMENTES = [1, 7, 412, 99999];
test('mesma semente, mesmo mundo', () => { const a = new Mundo(412), b = new Mundo(412); assert.deepEqual(a.f, b.f); assert.deepEqual(a.a, b.a); assert.notDeepEqual(a.f, new Mundo(413).f); });

for (const s of SEMENTES) test(`semente ${s}: tudo que a história precisa existe e tem apoio`, () => {
  const m = new Mundo(s), n = {}; for (const b of m.f) n[BLOCOS[b].id] = (n[BLOCOS[b].id] || 0) + 1;
  for (const k of ['bomba7', 'clareira', 'elo', 'mesa_oca']) { assert.equal(n[k], 1, k); const [x, y] = LUGARES[k]; assert.equal(m.f[m.i(x, y)], B[k]); assert.ok(m.solido(x, y + 1), k + ' flutua'); }
  for (const [k, q] of [['tronco', 120], ['m_cobre', 800], ['m_ferro', 600], ['vidro_neon', 500], ['m_prata', 400], ['m_ambar', 200], ['selo', 12], ['bau', 30], ['gelo', 200], ['cano', 60], ['chapeu', 20]]) assert.ok(n[k] >= q, `${k}: ${n[k]}`);
  assert.ok(m.casas.length >= 7); assert.ok(m.agua(66, MAR + 3) === 8);
});

// Um caminhante que sobe até 4, cai o quanto quiser, passa por plataforma e quebra até o nível dado.
function alcanca(m, nivel, de, ate) {
  const v = new Uint8Array(LARG * ALT), fila = [de], passa = (x, y) => m.dentro(x, y) && (!m.solido(x, y) || m.def(x, y).n <= nivel);
  while (fila.length) { const [x, y] = fila.pop(); if (x === ate[0] && Math.abs(y - ate[1]) < 2) return true; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + a, Y = y + b; if (passa(X, Y) && !v[m.i(X, Y)]) { v[m.i(X, Y)] = 1; fila.push([X, Y]); } } }
  return false;
}
test('a bomba sete se alcança com a primeira ferramenta, o Núcleo só com prata', () => {
  for (const s of SEMENTES) { const m = new Mundo(s), p = LUGARES.praca; assert.ok(alcanca(m, 1, p, LUGARES.bomba7)); assert.ok(alcanca(m, 1, p, LUGARES.clareira)); assert.ok(alcanca(m, 1, p, LUGARES.elo)); assert.ok(!alcanca(m, 3, p, LUGARES.mesa_oca), 'Núcleo aberto cedo demais'); assert.ok(alcanca(m, 4, p, LUGARES.mesa_oca)); }
});
test('gravar e abrir devolve o mesmo mundo', () => {
  const m = new Mundo(5); m.mudar(450, 60, B.tijolo); m.mudar(200, m.sup[200], 0); m.p[m.i(10, 10)] = 3; m.acharTopo(10); m.visto.fill(1, 500, 900); m.escorrer(330, 80, 390, 110);
  const d = JSON.parse(JSON.stringify(m.diferenca())), o = new Mundo(5); o.aplicar(d);
  for (const k of ['f', 'p', 'a', 'visto', 'topo']) assert.deepEqual(o[k], m[k], k); assert.equal(o.baus.size, m.baus.size);
});
test('água cai, se espalha e não se multiplica', () => {
  const m = new Mundo(3); m.ret(440, 30, 460, 60, 0, 0); m.ret(440, 60, 460, 60, B.pedra); m.ret(440, 50, 440, 60, B.pedra); m.ret(460, 50, 460, 60, B.pedra); m.a[m.i(450, 40)] = 8; m.a[m.i(451, 40)] = 8;
  for (let i = 0; i < 80; i++) m.escorrer(438, 28, 462, 62);
  let t = 0; for (let y = 28; y < 60; y++) for (let x = 441; x < 460; x++) t += m.a[m.i(x, y)]; assert.ok(t > 0 && t <= 16, String(t)); assert.equal(m.a[m.i(450, 40)], 0);
});
test('receitas: ingredientes existem e dá pra conseguir tudo, na ordem', () => {
  const fonte = new Set(['gotas', 'pagina', 'coracao', 'nome_presente']); BLOCOS.forEach(b => b.cai && fonte.add(b.cai)); MONSTROS.forEach(m => fonte.add('s_' + m.id));
  for (const r of RECEITAS) { assert.ok(ITENS[r.id], r.id); for (const k in r.ing) assert.ok(ITENS[k], `${r.id} pede ${k}`); }
  const tem = new Set(fonte); let mudou = true;
  while (mudou) { mudou = false; for (const r of RECEITAS) if (!tem.has(r.id) && Object.keys(r.ing).every(k => tem.has(k)) && (!r.est || tem.has(r.est))) { tem.add(r.id); mudou = true; } }
  for (const r of RECEITAS) assert.ok(tem.has(r.id), 'inalcançável: ' + r.id);
  const soltos = Object.values(ITENS).filter(i => ['ferramenta', 'corte', 'tiro', 'armadura', 'amuleto', 'clausula', 'chama'].includes(i.tipo) && !tem.has(i.id) && !LOJA.some(l => l[0] === i.id)).map(i => i.id);
  const deInicio = new Set(Object.values(GENTE).flatMap(g => g.kit)), premio = new Set(Object.values(PEDIDOS).flatMap(p => p.da.map(d => d[0])));
  assert.deepEqual(soltos.filter(i => !deInicio.has(i) && !premio.has(i) && i !== 'apito'), []);
});
test('inventário: empilha, gasta, veste e não perde item se não couber', () => {
  const v = new Inventario(3); assert.equal(v.por('pedra', 1000), 0); assert.equal(v.conta('pedra'), 1000); assert.ok(v.tira('pedra', 1)); assert.ok(!v.tira('pedra', 5000)); assert.equal(v.conta('pedra'), 999);
  const c = new Inventario(2); c.por('capa_chuva'); assert.ok(c.veste(0)); assert.equal(c.arm, 'capa_chuva'); assert.equal(c.v[0], null); c.por('colete_cobre'); c.veste(0); assert.deepEqual(c.v[0], ['capa_chuva', 1]); c.por('pedra'); assert.ok(!c.despe('arm'), 'cheio');
  const f = new Inventario(1); f.por('madeira', 11); assert.ok(!f.faz(RECEITAS.find(r => r.id === 'bancada')), 'sem espaço'); assert.equal(f.conta('madeira'), 11);
});
test('todo personagem tem fala, pedido e itens que existem', () => { for (const k in GENTE) { assert.equal(FALAS[k].length, 5); assert.ok(ITENS[PEDIDOS[k].pede[0]]); for (const i of GENTE[k].kit) assert.ok(ITENS[i], i); for (const [i] of PEDIDOS[k].da) assert.ok(ITENS[i], i); } });
