import test from 'node:test';
import assert from 'node:assert/strict';
import { ESPECIES, COMUNS, FRACO, candidatos, danoEm } from '../fonte/especies.js';
import { FAIXAS, Mundo } from '../fonte/mundo.js';
import { mover } from '../fonte/fisica.js';
import { B } from '../fonte/blocos.js';
import fs from 'node:fs';

test('34 espécies, 21 variantes, 4 chefes e todas com sprite e comportamento', () => {
  const l = Object.values(ESPECIES), ias = fs.readFileSync(new URL('../fonte/monstros.js', import.meta.url), 'utf8');
  assert.equal(l.length, 55); assert.equal(l.filter(e => e.variante).length, 21); assert.equal(l.filter(e => e.chefe).length, 4);
  for (const e of l) { assert.ok(fs.existsSync(new URL(`../../09_Universo_Expandido/Arte/monstros/${e.id}.png`, import.meta.url)), e.id); assert.match(ias, new RegExp(`\\n  ${e.ia}\\(J`), e.ia); assert.ok(e.vida > 0 && e.dano > 0); }
  for (const k in FRACO) assert.ok(ESPECIES[k], k);
});
test('todo bioma tem monstro em qualquer fase', () => { for (const b of [...FAIXAS.map(f => f[0]), 'ancoras', 'fossa', 'micelio', 'nucleo', 'subsolo']) for (const t of [1, 3, 6, 12]) assert.ok(candidatos(b, t).length, `${b} ${t}`); assert.equal(new Set(COMUNS.flatMap(e => e.bioma)).size, 14); });
test('dano nunca zera', () => { assert.equal(danoEm(3, 90), 1); assert.equal(danoEm(20, 10), 15); });
test('física: cai no chão, sobe degrau, para na parede, atravessa plataforma por baixo', () => {
  const m = new Mundo(1); m.ret(440, 20, 470, 50, 0, 0); m.ret(440, 50, 470, 50, B.pedra); m.ret(455, 49, 470, 49, B.pedra); m.ret(462, 40, 462, 49, B.pedra);
  const e = { x: 445 * 16, y: 45 * 16, w: 12, h: 30, vx: 0, vy: 0, sobe: true }; const passo = vx => { e.vx = vx; e.vy = Math.min(e.vy + .38, 9); mover(m, e); };
  for (let i = 0; i < 60; i++) passo(0); assert.ok(e.chao); assert.equal(e.y + e.h, 50 * 16);
  for (let i = 0; i < 200; i++) passo(2.5); assert.equal(e.y + e.h, 49 * 16, 'subiu o degrau'); assert.ok(e.x + e.w <= 462 * 16 + .01 && e.x + e.w > 461 * 16, 'parou na parede');
  m.ret(444, 46, 448, 46, B.plataforma); e.x = 446 * 16; e.y = 50 * 16 - 30; e.vy = 0; mover(m, e); e.vy = -8; for (let i = 0; i < 90; i++) passo(0); assert.equal(e.y + e.h, 46 * 16, 'ficou em cima da plataforma');
  e.desce = true; for (let i = 0; i < 60; i++) passo(0); assert.equal(e.y + e.h, 50 * 16, 'desceu');
});
test('física: queda rápida não atravessa o chão', () => { const m = new Mundo(1); m.ret(440, 20, 450, 60, 0, 0); m.ret(440, 50, 450, 50, B.pedra); for (let k = 0; k < 40; k++) { const e = { x: 445 * 16, y: 30 * 16 + k, w: 12, h: 30, vx: 0, vy: 9 }; for (let i = 0; i < 80; i++) { e.vy = 9; mover(m, e); } assert.equal(e.y + e.h, 800); } });
