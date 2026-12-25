// dados.js — sorteio e leitura de expressões. Sem tela aqui dentro, pra poder testar no Node.

// Inteiro de 1 a lados, sem viés: descarta a sobra que faria os números baixos saírem mais.
function sorteia(lados, fonte = globalThis.crypto) {
  const limite = Math.floor(0x100000000 / lados) * lados, buf = new Uint32Array(1);
  do fonte.getRandomValues(buf); while (buf[0] >= limite);
  return (buf[0] % lados) + 1;
}

// Aceita "d20+5", "2d6 + 1d8 - 1", "4d6m3" (mantém os 3 maiores), "d%".
function lerExpressao(txt) {
  const s = String(txt).toLowerCase().replace(/\s+/g, '').replace(/−/g, '-').replace(/d%/g, 'd100');
  if (!s) throw new Error('Escreva algo como 2d6+3.');
  const partes = [], re = /([+-]?)(?:(\d*)d(\d+)(?:m(\d+))?|(\d+))/y;
  let i = 0;
  while (i < s.length) {
    re.lastIndex = i;
    const m = re.exec(s);
    if (!m || (i > 0 && !m[1])) throw new Error(`Não entendi "${s.slice(i)}". Exemplo: 2d6+3.`);
    const sinal = m[1] === '-' ? -1 : 1;
    if (m[3]) {
      const n = m[2] === '' ? 1 : +m[2], lados = +m[3], manter = m[4] ? +m[4] : n;
      if (n < 1 || n > 100) throw new Error('De 1 a 100 dados por vez.');
      if (lados < 2 || lados > 1000) throw new Error('O dado precisa ter de 2 a 1000 lados.');
      if (manter < 1 || manter > n) throw new Error('Não dá pra manter mais dados do que rolou.');
      partes.push({ sinal, n, lados, manter });
    } else partes.push({ sinal, fixo: +m[5] });
    i = re.lastIndex;
  }
  return partes;
}

function rolar(txt, extra = 0, sorte = sorteia) {
  const partes = lerExpressao(txt).map(p => {
    if (p.fixo !== undefined) return { ...p, soma: p.sinal * p.fixo };
    const v = Array.from({ length: p.n }, () => sorte(p.lados));
    const ordem = v.map((x, i) => i).sort((a, b) => v[b] - v[a]);
    const fora = new Set(ordem.slice(p.manter));
    const dados = v.map((valor, i) => ({ valor, fora: fora.has(i) }));
    return { ...p, dados, soma: p.sinal * dados.reduce((s, d) => s + (d.fora ? 0 : d.valor), 0) };
  });
  const d20 = partes.filter(p => p.lados === 20 && p.manter === 1).flatMap(p => p.dados.filter(d => !d.fora));
  return { partes, extra, total: partes.reduce((s, p) => s + p.soma, 0) + extra, natural: d20.length === 1 ? d20[0].valor : null };
}

if (typeof module !== 'undefined') module.exports = { sorteia, lerExpressao, rolar };
