import test from 'node:test';
import assert from 'node:assert/strict';
import { Jogo, DIA } from './_carrega.mjs';
import { GENTE, PEDIDOS, CAMINHO } from '../fonte/gente.js';
import { ESPECIES } from '../fonte/especies.js';
import { LUGARES } from '../fonte/mundo.js';
import { B } from '../fonte/blocos.js';
import { ITENS } from '../fonte/itens.js';

const roda = (j, n) => { for (let i = 0; i < n; i++) j.atualizar(); };
const bom = j => { const e = j.eu; for (const v of [e.x, e.y, e.vx, e.vy, e.vida, e.tinta]) assert.ok(Number.isFinite(v)); for (const m of j.monstros) assert.ok(Number.isFinite(m.x + m.y + m.vida), m.id); };

for (const id in GENTE) test(`${id}: um dia inteiro andando, pulando e usando a habilidade`, () => {
  const j = new Jogo(id, 412), i = j.inp; let falas = 0; j.avisa = () => falas++;
  for (let t = 0; t < DIA; t++) { if (t % 97 === 0) { i.esq = Math.random() < .5 ? 1 : 0; i.dir = 1 - i.esq; } if (t % 41 === 0) { i.pulo = i.cima = 1; } if (t % 41 === 20) i.cima = 0; if (t % 300 === 0) { j.habilidade(); j.eu.sel = Math.random() * 4 | 0; } i.usa = t % 200 < 120 ? 1 : 0; i.x = j.eu.cx + Math.sin(t / 30) * 60; i.y = j.eu.cy + Math.cos(t / 47) * 60; j.atualizar(); if (t % 500 === 0) bom(j); }
  bom(j);
});
test('todos os 55 monstros rodam 20 segundos perto do jogador sem quebrar', () => {
  for (const id in ESPECIES) { const j = new Jogo('doc', 7); j.eu.vida = j.eu.vidaMax = 1e6; const a = ESPECIES[id].bioma.some(b => ['mar', 'fossa'].includes(b)); if (a) { j.eu.x = 66 * 16; j.eu.y = 120 * 16; j.eu.ar = 1e9; } if (ESPECIES[id].chefe && id !== 'leviata') { const [x, y] = LUGARES[{ bomba: 'bomba7', rainha: 'clareira', tabeliao: 'mesa_oca' }[id]]; j.eu.x = (x - 6) * 16; j.eu.y = (y - 1) * 16; } j.nascer(id, j.eu.x + 60, j.eu.y + 20); roda(j, 1200); bom(j); }
});
test('minerar, derrubar árvore e construir', () => {
  const j = new Jogo('ivone', 412), e = j.eu; j.aparecer = () => {}; let x = 150; while (j.m.bloco(x, j.m.sup[x] - 1) !== B.tronco) x++; const y = j.m.sup[x] - 1;
  e.x = (x - 2) * 16; e.y = (j.m.sup[x - 2]) * 16 - 31; e.sel = e.inv.v.findIndex(c => c?.[0] === 'chave_sucata'); j.inp.x = x * 16 + 8; j.inp.y = y * 16 + 8; j.inp.usa = 1; roda(j, 90); j.inp.usa = 0; assert.equal(j.m.bloco(x, y), 0); assert.notEqual(j.m.bloco(x, y - 2), B.tronco, 'a árvore cai inteira'); assert.ok(j.soltos.some(s => s.id === 'madeira') || e.inv.conta('madeira'));
  roda(j, 400); e.inv.por('tijolo', 5); e.sel = e.inv.v.findIndex(c => c?.[0] === 'tijolo'); const [bx, by] = [(e.cx / 16 | 0) + 3, j.m.sup[(e.cx / 16 | 0) + 3] - 1]; j.m.mudar(bx, by, 0); j.inp.x = bx * 16 + 8; j.inp.y = by * 16 + 8; j.inp.usa = 1; roda(j, 2); assert.equal(j.m.bloco(bx, by), B.tijolo); assert.equal(e.inv.conta('tijolo'), 4);
});
test('ferramenta fraca não quebra minério forte nem os lugares da história', () => { const j = new Jogo('doc', 412), [x, y] = LUGARES.bomba7; j.quebrar(x, y, 9); assert.equal(j.m.bloco(x, y), B.bomba7); j.m.mudar(450, 90, B.m_prata); j.quebrar(450, 90, 2); assert.equal(j.m.bloco(450, 90), B.m_prata); j.quebrar(450, 90, 3); assert.equal(j.m.bloco(450, 90), 0); });
test('fraqueza dobra o dano e ferro queima fada sem luva', () => {
  const j = new Jogo('doc', 1), m = j.nascer('lobo', 7000, 1000), media = el => { let s = 0; for (let k = 0; k < 3000; k++) { m.vida = 1e6; j.ferir(m, 20, el); s += 1e6 - m.vida; } return s / 3000; };
  const normal = media(''), fogo = media('fogo'); assert.ok(fogo > normal * 1.9 && fogo < normal * 2.4, `${normal} ${fogo}`);
  const c = new Jogo('corvina', 1); c.aparecer = () => {}; c.eu.inv.v[0] = ['espada_ferro', 1]; c.eu.sel = 0; const a = c.eu.vida; roda(c, 200); assert.ok(c.eu.vida < a); c.eu.vida = c.eu.vidaMax; c.eu.inv.amu[0] = 'luvas_couro'; roda(c, 200); assert.equal(c.eu.vida, c.eu.vidaMax);
});
test('pedidos dos cinco dão o nome de presente, e só uma vez', () => { const j = new Jogo('bene', 3); let n = 0; for (const k in PEDIDOS) if (k !== 'bene') { j.pedido(k); j.dar(...PEDIDOS[k].pede); j.entrega(k); n++; } assert.equal(n, 5); assert.equal(j.eu.inv.conta('nome_presente'), 1); });
test('chefe: chama, luta, vence, a história anda; se o jogador cai, o chefe some', () => {
  const j = new Jogo('ysolde', 412), e = j.eu; let faixa = 0; j.avisa = q => { if (q === 'faixa') faixa++; }; e.inv.por('partitura', 2);[e.x, e.y] = [446 * 16, 163 * 16]; j.chamar('bomba'); assert.ok(j.chefe); roda(j, 120); j.ferir(j.chefe, 1e6, ''); roda(j, 2); assert.ok(j.chefes.bomba && !j.chefe); assert.equal(j.fase, 1); assert.ok(faixa >= 2);
  j.chamar('bomba'); assert.ok(j.chefe); e.imune = 0; j.machucar(1e6, 'teste'); roda(j, 260); assert.ok(!j.chefe); assert.equal(e.vida, e.vidaMax);
});
test('noite do pacto no terceiro dia, com prêmio ao amanhecer', () => { const j = new Jogo('doc', 1); j.t = DIA * 2 + DIA * 19 / 24 - 2 | 0; j.aparecer = () => {}; roda(j, 4); assert.ok(j.evento); j.t = DIA * 3 + DIA * 5 / 24 - 2 | 0; roda(j, 4); assert.ok(!j.evento); assert.equal(j.eu.inv.conta('pagina'), 3); });
test('gravar no meio e voltar igual', () => { const j = new Jogo('lirio', 77); roda(j, 500); j.chefes.bomba = 1; j.dar('pedra', 33); j.m.mudar(450, 80, B.tijolo); const s = JSON.parse(JSON.stringify(j.salvar())), k = Jogo.abrir(s); assert.equal(k.eu.inv.conta('pedra'), 33); assert.equal(k.m.bloco(450, 80), B.tijolo); assert.equal(k.fase, 1); assert.equal(k.t, j.t); assert.ok(JSON.stringify(s).length < 200000, String(JSON.stringify(s).length)); assert.throws(() => Jogo.abrir({ versao: 99 })); });
test('caminho principal tem fim', () => { const j = new Jogo('doc', 1); for (const k of ['bancada', 'barra_cobre', 'chave_cobre', 'cartorio']) j.marcos[k] = 1; for (const k of ['bomba', 'rainha', 'leviata', 'tabeliao']) j.chefes[k] = 1; assert.equal(CAMINHO.findIndex(c => !c[2](j)), -1); assert.ok(ITENS.convocacao); });

test('a primeira dica é verdade: a praça dá nove tábuas e as palafitas completam', async () => {
  const { B } = await import('../fonte/blocos.js');
  for (const s of [1, 412, 99]) {
    const colhe = (x0, x1) => { const j = new Jogo('doc', s); for (let x = x0; x <= x1; x++) for (let y = 60; y < 130; y++) if (j.m.bloco(x, y) === B.tronco) j.quebrar(x, y, 1); return j.soltos.filter(o => o.id === 'madeira').reduce((a, o) => a + o.n, 0) + j.eu.inv.conta('madeira'); };
    assert.equal(colhe(430, 475), 9); assert.ok(colhe(330, 390) >= 1);
  }
});
