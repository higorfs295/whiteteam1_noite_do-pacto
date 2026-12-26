// node --test testes/*.test.js
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { sorteia, lerExpressao, rolar } = require('../ferramentas/modelos/dados.js');
const fixo = v => () => v;

test('lê expressões comuns', () => {
  assert.equal(rolar('2d6+3', 0, fixo(4)).total, 11);
  assert.equal(rolar('d20 + 5', 3, fixo(10)).total, 18);
  assert.equal(rolar('2d6+1d8-1', 0, fixo(2)).total, 5);
  assert.equal(rolar('-1+d4', 0, fixo(3)).total, 2);
  assert.equal(lerExpressao('d%')[0].lados, 100);
});
test('mantém os maiores', () => {
  const fila = [1, 6, 3, 5]; let i = 0;
  const r = rolar('4d6m3', 0, () => fila[i++]);
  assert.equal(r.total, 14);
  assert.deepEqual(r.partes[0].dados.map(d => d.fora), [true, false, false, false]);
});
test('natural só vale com um d20', () => {
  assert.equal(rolar('d20+2', 0, fixo(20)).natural, 20);
  assert.equal(rolar('2d20', 0, fixo(20)).natural, null);
  assert.equal(rolar('2d20m1', 0, fixo(7)).natural, 7);
  assert.equal(rolar('d6', 0, fixo(1)).natural, null);
});
test('recusa o que não entende', () => {
  for (const x of ['', 'abc', '2d6x', 'd1', '0d6', '101d6', '2d6m3', '3 4 d', '2d6+', 'd6d6']) assert.throws(() => rolar(x), Error, x);
});
test('sorteio cobre todas as faces sem viés grosseiro', () => {
  for (const lados of [4, 6, 8, 10, 12, 20, 100]) {
    const n = 4000 * lados / 4, conta = Array(lados + 1).fill(0);
    for (let i = 0; i < n; i++) conta[sorteia(lados)]++;
    assert.equal(conta[0], 0);
    const esp = n / lados, qui = conta.slice(1).reduce((s, c) => s + (c - esp) ** 2 / esp, 0);
    // média do qui-quadrado = lados-1, desvio = raiz(2(lados-1)); 6 desvios é folga de sobra
    assert.ok(qui < lados - 1 + 6 * Math.sqrt(2 * (lados - 1)), `d${lados}: ${qui}`);
  }
});
