// O mundo: geração a partir de uma semente, consulta de biomas e água.
// Sem nada de navegador aqui dentro, pra poder testar no Node.
import { B, P, BLOCOS } from './blocos.js';

export const LARG = 900, ALT = 280, MAR = 98, NUCLEO = 240;

// O mapa de Arrebol visto de lado. A ordem segue o mapa de oeste pra leste, achatada.
export const FAIXAS = [['mar', 0, 140], ['espinhal', 140, 330], ['canal', 330, 385], ['cidade', 385, 525], ['semnome', 525, 600], ['ferro', 600, 705], ['sal', 705, 790], ['prata', 790, 835], ['geleira', 835, 900]];
export const LUGARES = { bomba7: [452, 165], clareira: [232, 0], elo: [66, 0], mesa_oca: [452, 0], praca: [452, 95] };

export function sorteio(semente) {           // mulberry32: pequeno, rápido e igual em toda máquina
  let a = semente >>> 0;
  return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
function ruido(semente) {
  const h = (x, y) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(semente, 1274126177) | 0; n = Math.imul(n ^ (n >>> 13), 1274126177); return ((n ^ (n >>> 16)) >>> 0) / 4294967296; };
  const s = t => t * t * (3 - 2 * t);
  const um = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = s(x - i), v = s(y - j); return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v; };
  return (x, y) => um(x, y) * .6 + um(x * 2.1 + 9, y * 2.1 + 5) * .28 + um(x * 4.3, y * 4.3) * .12;
}

export class Mundo {
  constructor(semente) {
    this.semente = semente >>> 0;
    this.f = new Uint8Array(LARG * ALT); this.p = new Uint8Array(LARG * ALT); this.a = new Uint8Array(LARG * ALT);
    this.visto = new Uint8Array(LARG * ALT); this.topo = new Int16Array(LARG); this.sup = new Int16Array(LARG);
    this.baus = new Map(); this.casas = [];
    this.gerar();
    for (let x = 0; x < LARG; x++) this.acharTopo(x);
    this.original = { f: this.f.slice(), p: this.p.slice(), a: this.a.slice() };
  }
  i(x, y) { return y * LARG + x; }
  dentro(x, y) { return x >= 0 && y >= 0 && x < LARG && y < ALT; }
  bloco(x, y) { return x < 0 || x >= LARG || y >= ALT ? B.cinza : y < 0 ? 0 : this.f[y * LARG + x]; }
  def(x, y) { return BLOCOS[this.bloco(x, y)]; }
  solido(x, y) { return BLOCOS[this.bloco(x, y)].s === 1; }
  parede(x, y) { return this.dentro(x, y) ? this.p[y * LARG + x] : 0; }
  agua(x, y) { return this.dentro(x, y) ? this.a[y * LARG + x] : 0; }
  por(x, y, b) { if (!this.dentro(x, y)) return; this.f[y * LARG + x] = b; if (BLOCOS[b].s) this.a[y * LARG + x] = 0; }
  mudar(x, y, b) { this.por(x, y, b); if (this.dentro(x, y)) this.acharTopo(x); }
  acharTopo(x) { let y = 0; while (y < ALT && !BLOCOS[this.f[y * LARG + x]].s && !this.p[y * LARG + x]) y++; this.topo[x] = y; }
  ret(x0, y0, x1, y1, b, p) { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { if (b !== undefined) this.por(x, y, b); if (p !== undefined && this.dentro(x, y)) { this.p[this.i(x, y)] = p; } } }

  faixa(x) { x = Math.max(0, Math.min(LARG - 1, x | 0)); return FAIXAS.find(f => x < f[2])[0]; }
  bioma(x, y) {
    const f = this.faixa(x), s = this.sup[Math.max(0, Math.min(LARG - 1, x | 0))];
    if (y >= NUCLEO) return 'nucleo';
    if (f === 'mar') return y < MAR - 1 ? 'ancoras' : y > 128 ? 'fossa' : 'mar';
    if (f === 'espinhal' && y > 135 && y < 205) return 'micelio';
    if (y > s + 14 && !['ferro', 'sal', 'geleira'].includes(f)) return 'subsolo';
    if (y > 172) return 'subsolo';
    return f;
  }

  // ------------------------------------------------------------------ geração
  gerar() {
    const s = this.semente, r = sorteio(s), n1 = ruido(s), n2 = ruido(s + 77), n3 = ruido(s + 501);
    this.r = r;
    // 1. relevo
    for (let x = 0; x < LARG; x++) {
      const o = (n1(x / 26, 3) - .5) * 2, f = this.faixa(x); let y;
      if (f === 'mar') { const d = (140 - x) / 140; y = 96 + d * 46 + o * 5; const g = Math.max(0, 1 - Math.abs(x - 66) / 30); y += Math.min(1, g * 2.2) * 62; if (x > 128) y = Math.min(y, 97 + (140 - x) * .8); }
      else if (f === 'espinhal') { y = 95 + o * 11 + (n2(x / 9, 1) - .5) * 4; const c = Math.abs(x - 232); if (c < 20) y = c < 14 ? 95 : y + (95 - y) * (20 - c) / 6; }
      else if (f === 'canal' || f === 'cidade') y = 96;
      else if (f === 'semnome') y = 96 + o * 2;
      else if (f === 'ferro') { const m = Math.sin((x - 600) / 105 * Math.PI); y = 96 - m * 40 + o * 9 + (n2(x / 6, 7) - .5) * 5; }
      else if (f === 'sal') y = 95 + Math.sin(x / 7) * 1.5 + o * 3;
      else if (f === 'prata') y = 74 + o * 2;
      else y = 76 + o * 7 + (n2(x / 7, 9) - .5) * 3;
      if (f === 'espinhal') { const b = Math.min(1, (x - 140) / 8, (330 - x) / 8); y = 96 + (y - 96) * b; }
      if (f === 'sal' && x > 780) y -= (x - 780) * 2; if (f === 'ferro' && x > 698) y = 95;
      this.sup[x] = Math.round(y);
    }
    // 2. camadas, cavernas e minérios
    const capa = { mar: [B.areia, 5], espinhal: [B.terra, 9], canal: [B.concreto, 4], cidade: [B.concreto, 4], semnome: [B.nada, 9], ferro: [B.sucata, 5], sal: [B.sal, 16], prata: [B.marmore, 8], geleira: [B.gelo, 22] };
    for (let x = 0; x < LARG; x++) {
      const f = this.faixa(x), t = this.sup[x], [cb, ce] = capa[f];
      for (let y = t; y < ALT; y++) {
        const i = this.i(x, y), pf = y - t, bi = this.bioma(x, y);
        let b = pf < ce ? cb : pf < ce + 8 && f !== 'mar' ? (n2(x / 5, y / 5) > .5 ? B.pedra : cb) : B.pedra, p = pf < 2 ? 0 : pf < ce + 3 ? (f === 'geleira' ? P.gelo : P.terra) : P.pedra;
        if (pf === 0 && f === 'espinhal') b = B.grama;
        if (bi === 'micelio') { b = n2(x / 6, y / 6) > .42 ? B.micelio : B.pedra; p = P.micelio; }
        if (y >= NUCLEO - 6) { b = B.cinza; p = P.cinza; }
        const oco = pf > 7 && f !== 'mar' && y < NUCLEO - 6 && !((f === 'cidade' || f === 'canal') && y < 128);
        if (oco) {
          const c = n1(x / 17 + 40, y / 10), g = n3(x / 34, y / 24);
          if (Math.abs(c - .5) < (bi === 'micelio' ? .075 : .042) || g > (bi === 'micelio' ? .66 : .73)) b = 0;
        }
        if (y >= NUCLEO + 3 && y < ALT - 8) { const c = n1(x / 22, y / 9); if (c > .36) b = 0; else if (c < .3 && y > ALT - 18) b = B.brasa; }
        if (y >= ALT - 8) b = y === ALT - 8 ? B.brasa : B.cinza;
        if (b && b !== B.brasa && pf > 3 && y < ALT - 8 && (y < NUCLEO - 6 || y >= NUCLEO)) {
          const o = n2(x / 4 + 70, y / 4), q = n3(x / 4 + 11, y / 4 + 90), z = n1(x / 4 + 200, y / 4 + 30);
          if (o > .73 && y < 190) b = B.m_cobre;
          else if (q > (f === 'ferro' ? .7 : .755) && (y > 122 || f === 'ferro')) b = B.m_ferro;
          else if (z > .762 && y > 108 && (bi === 'micelio' || f === 'mar' || f === 'espinhal' || f === 'semnome' || y > 150)) b = B.vidro_neon;
          else if (o < .25 && (y > 168 || f === 'prata' && pf > 12)) b = B.m_prata;
          else if (q < .27 && y > 212) b = B.m_ambar;
        }
        this.f[i] = b; this.p[i] = p;
      }
    }
    // 3. mar, ilhas e fossa
    for (let x = 0; x < 140; x++) for (let y = MAR; y < this.sup[x]; y++) this.a[this.i(x, y)] = 8;
    for (const [cx, w] of [[18, 9], [46, 6], [104, 8]]) { this.ret(cx - w, 95, cx + w, 95, B.madeira); this.ret(cx - w + 1, 96, cx + w - 1, 97, B.sucata); for (let y = 98; y < 118; y++) if (y % 2) this.por(cx, y, B.aco); this.arv(cx - w + 2, 94, 4, r); this.casinha(cx, 95, 7, P.madeira, B.madeira); }
    const fundo = this.sup[66]; LUGARES.elo[1] = fundo - 1; this.ret(58, fundo, 74, fundo + 2, B.aco); this.ret(58, fundo - 6, 74, fundo - 1, 0); for (let y = fundo - 6; y < fundo; y++) for (let x = 58; x <= 74; x++) this.a[this.i(x, y)] = 8;
    this.por(66, fundo - 1, B.elo); this.a[this.i(66, fundo - 1)] = 8;
    // 4. floresta, cogumelos e enfeites de cada lugar
    for (let x = 148; x < 324; x++) if (Math.abs(x - 232) > 16) { if (r() < .2) { this.arv(x, this.sup[x] - 1, 6 + (r() * 9 | 0), r); x += 3; } else if (r() < .07) this.por(x, this.sup[x] - 1, B.espinho); }
    this.por(232, 94, B.clareira); LUGARES.clareira[1] = 94;
    for (const d of [-13, 13]) { this.arv(232 + d, 94, 15, r); }
    for (let x = 152; x < 326; x++) for (let y = 138; y < 203; y++) if (this.f[this.i(x, y)] === B.micelio && !this.f[this.i(x, y - 1)]) { let v = 0; while (v < 9 && !this.f[this.i(x, y - 1 - v)]) v++; if (v > 5 && r() < .16) this.cogu(x, y - 1, 2 + (r() * (v - 4) | 0)); }
    for (let x = 712; x < 786; x++) if (r() < .13) { const h = 1 + r() * 4 | 0; for (let k = 1; k <= h; k++) this.por(x, this.sup[x] - k, B.sal); }
    for (let x = 604; x < 698; x++) if (r() < .1) for (let k = 1; k <= 1 + r() * 2; k++) this.por(x, this.sup[x] - k, B.sucata);
    for (let x = 840; x < 895; x++) if (r() < .1) { const h = 2 + r() * 4 | 0; for (let k = 1; k <= h; k++) this.por(x, this.sup[x] - k, B.gelo); }
    for (const x of [540, 556, 572, 588]) this.casinha(x, this.sup[x], 9, P.concreto, B.concreto, true);
    for (let x = 800; x < 830; x += 10) { const t = this.sup[x]; this.ret(x, t - 9, x + 1, t - 1, B.marmore); this.ret(x - 1, t - 10, x + 2, t - 10, B.marmore); this.por(x + 4, t - 1 - (this.sup[x + 4] > t ? 0 : t - this.sup[x + 4]), B.letreiro_p); }
    // 5. canal, palafitas e Nova Aurora
    this.ret(342, 96, 374, 103, 0, 0); this.ret(341, 104, 375, 105, B.concreto); for (let y = 97; y <= 103; y++) for (let x = 342; x <= 374; x++) this.a[this.i(x, y)] = 8;
    for (let x = 341; x <= 375; x++) if (x < 348 || x > 368 || x % 7 < 5) this.por(x, 95, B.plataforma);
    for (const x of [350, 363]) { this.ret(x - 4, 91, x + 4, 91, B.madeira); this.casinha(x, 91, 9, P.madeira, B.madeira); for (const d of [-3, 3]) for (let y = 92; y < 104; y++) { this.por(x + d, y, B.tronco); } for (const [px, py] of [[x - 5, 93], [x + 5, 93]]) this.por(px, py, B.plataforma); }
    this.cidade(r);
    this.subsolo(r);
    // 6. Núcleo
    LUGARES.mesa_oca[1] = 262; this.ret(428, 250, 476, 262, 0, P.cinza); this.ret(426, 263, 478, 266, B.cinza);
    for (const x of [436, 444, 460, 468]) this.por(x, 262, B.lanterna); this.por(452, 262, B.mesa_oca);
    for (let x = 6; x < LARG - 6; x += 9 + (r() * 9 | 0)) for (let y = 250; y < 270; y += 6) if (Math.abs(x - 452) > 30) for (let k = 0; k < 4; k++) if (!this.f[this.i(x + k, y)]) this.por(x + k, y, B.plataforma);
    // 7. selos de cera, baús e lagos de caverna
    let q = 0; for (let t = 0; t < 60000 && q < 26; t++) { const x = 145 + r() * 750 | 0, y = 115 + r() * 118 | 0; if (this.chao(x, y)) { this.por(x, y, B.selo); q++; } }
    q = 0; for (let t = 0; t < 90000 && q < 46; t++) { const x = 5 + r() * 890 | 0, y = 105 + r() * 160 | 0; if (this.chao(x, y) && !this.a[this.i(x, y)]) { this.por(x, y, B.bau); this.baus.set(this.i(x, y), this.recheio(x, y, r)); q++; } }
    for (let t = 0; t < 260; t++) { const x = 145 + r() * 750 | 0, y = 125 + r() * 100 | 0; if (this.chao(x, y) && !this.casaEm(x, y)) for (let d = -5; d <= 5; d++) for (let k = 0; k < 3; k++) { const i = this.i(x + d, y + k); if (!this.f[i] && this.f[i + LARG]) this.a[i] = 8; } }
  }
  chao(x, y) { return !this.bloco(x, y) && !this.bloco(x, y - 1) && this.solido(x, y + 1) && this.parede(x, y) > 0; }
  casaEm(x, y) { return this.casas.some(c => x >= c.x0 - 2 && x <= c.x1 + 2 && y >= c.y0 - 2 && y <= c.y1 + 2); }
  arv(x, y, h, r) {
    for (let k = 0; k < h; k++) if (!this.f[this.i(x, y - k)]) this.por(x, y - k, B.tronco);
    const R = h > 9 ? 3 : 2;
    for (let dy = -R; dy <= 1; dy++) for (let dx = -R; dx <= R; dx++) if (dx * dx + dy * dy <= R * R + 1 + r() * 2 && !this.bloco(x + dx, y - h + dy)) this.por(x + dx, y - h + dy, B.folha);
  }
  cogu(x, y, h) { for (let k = 0; k < h; k++) this.por(x, y - k, B.talo); const R = h > 3 ? 2 : 1; for (let dx = -R; dx <= R; dx++) if (!this.bloco(x + dx, y - h)) this.por(x + dx, y - h, B.chapeu); for (let dx = 1 - R; dx < R; dx++) if (!this.bloco(x + dx, y - h - 1)) this.por(x + dx, y - h - 1, B.chapeu); }
  casinha(cx, chao, w, parede, bloco, vazia) {
    const a = cx - (w >> 1), b = a + w - 1, t = chao - 6;
    this.ret(a, t, b, chao - 1, 0, parede); this.ret(a, t, b, t, bloco); this.ret(a, t, a, chao - 4, bloco); this.ret(b, t, b, chao - 4, bloco); this.ret(a, chao, b, chao, bloco);
    this.por(cx, t + 1, B.lanterna); this.p[this.i(cx - 2, t + 2)] = this.p[this.i(cx + 2, t + 2)] = P.janela;
    if (!vazia) this.casas.push({ x0: a, x1: b, y0: t, y1: chao, cx, chao: chao - 1 });
  }
  // Prédio: paredes, lajes com vão de plataforma, janelas acesas e letreiro na fachada.
  predio(x0, w, andares, alto, tij, par, letra) {
    const x1 = x0 + w - 1, base = 95, topo = base - andares * alto;
    this.ret(x0, topo, x1, base, 0, par);
    for (let a = 0; a <= andares; a++) { const y = base + 1 - a * alto; this.ret(x0, y, x1, y, tij); if (a) { const vx = a % 2 ? x1 - 4 : x0 + 2; this.ret(vx, y, vx + 2, y, B.plataforma); this.ret(vx, y + 3, vx + 2, y + 3, B.plataforma); } }
    this.ret(x0, topo, x0, base - 3, tij); this.ret(x1, topo, x1, base - 3, tij);
    for (let a = 0; a < andares; a++) { const y = base - a * alto; for (let x = x0 + 2; x < x1 - 1; x += 3) this.ret(x, y - 3, x + 1, y - 2, undefined, P.janela); this.por(x0 + (w >> 1), y - alto + 2, B.lanterna); }
    if (letra) for (let y = topo + 2; y < base - 5; y += 1) if ((y - topo) % 4) this.por(x0 - 1, y, letra);
    this.casas.push({ x0, x1, y0: base - alto + 1, y1: base, cx: x0 + (w >> 1), chao: base });
    for (let x = x0; x <= x1; x += 4) this.por(x, topo - (andares > 1 ? 0 : 0), tij);
  }
  cidade() {
    // torre do Espinho, casas, torre de Prata, praça, Casa Vésper e torre da Maré
    this.predio(390, 15, 8, 6, B.tijolo, P.tijolo, B.letreiro_r);
    this.predio(409, 11, 2, 6, B.concreto, P.concreto);
    this.predio(423, 11, 3, 6, B.tijolo, P.tijolo, B.letreiro_p);
    this.predio(463, 13, 10, 6, B.marmore, P.marmore, B.letreiro_p);
    this.predio(480, 11, 3, 6, B.concreto, P.concreto);
    this.predio(494, 12, 2, 6, B.tijolo, P.tijolo, B.letreiro_a);
    this.predio(509, 14, 8, 6, B.aco, P.concreto, B.letreiro_a);
    for (const x of [407, 421, 440, 446, 458, 478, 492, 507]) { for (let y = 92; y < 96; y++) if (!this.bloco(x, y)) this.por(x, y, y === 92 ? B.lanterna : B.tronco); }
  }
  subsolo(r) {
    // duas galerias de serviço, bueiros com plataforma, a casa de bombas velha e o poço que desce
    for (const y of [110, 122]) { this.ret(388, y - 1, 522, y + 6, B.concreto, P.cano); this.ret(389, y, 521, y + 5, 0, P.cano); for (let x = 392; x < 520; x++) { if (x % 16 < 12) this.por(x, y, B.cano); if (x % 22 === 5) this.por(x, y + 1, B.lanterna); } }
    const poco = (x, y0, y1) => { this.ret(x - 2, y0, x + 3, y1, B.concreto, P.cano); this.ret(x - 1, y0, x + 2, y1, 0, P.cano); for (let y = y0; y <= y1; y += 3) this.ret(x - 1, y, x + 2, y, B.plataforma); };
    poco(437, 96, 109); poco(500, 116, 121); poco(400, 116, 121); poco(488, 128, 153);
    this.ret(424, 148, 486, 168, B.tijolo, P.cano); this.ret(426, 150, 484, 165, 0, P.cano); this.ret(484, 150, 487, 154, 0, P.cano); this.ret(486, 155, 492, 156, B.concreto);
    this.ret(484, 156, 484, 165, 0); for (let y = 156; y < 166; y += 3) this.ret(481, y, 484, y, B.plataforma);
    for (let x = 430; x < 480; x += 7) { this.por(x, 150, B.cano); this.por(x + 1, 150, B.cano); this.por(x, 151, B.lanterna); }
    for (const x of [434, 468]) this.ret(x, 160, x + 6, 160, B.plataforma); for (const x of [430, 444, 460, 476]) this.por(x, 161, B.lanterna);
    this.por(452, 165, B.bomba7);
    // o poço que "empurra alguma coisa pra baixo"
    this.ret(428, 169, 434, 262, B.aco, P.cano); this.ret(429, 166, 433, 262, 0, P.cano); this.ret(429, 166, 433, 167, B.cinza); for (let y = 168; y < 262; y += 4) this.ret(y % 8 ? 429 : 431, y, y % 8 ? 431 : 433, y, B.plataforma);
    this.ret(428, 234, 434, 236, B.cinza);
    for (let k = 0; k < 14; k++) { const x = 392 + r() * 126 | 0; if (this.chao(x, 115)) this.por(x, 115, B.sucata); }
  }
  recheio(x, y, r) {
    const n = y > NUCLEO ? 4 : y > 190 ? 3 : y > 145 ? 2 : 1, it = [];
    const poe = (id, a, b = a) => it.push([id, a + (r() * (b - a + 1) | 0)]);
    poe('gotas', 15 * n, 40 * n); poe('lanterna', 5, 12); if (r() < .7) poe('caldo', 1, 3); if (r() < .5) poe('frasco_tinta', 1, 3);
    poe(['barra_cobre', 'barra_cobre', 'barra_ferro', 'barra_prata', 'barra_ambar'][n], 3, 7);
    const raros = [['botas_mola', 'guarda_chuva', 'lanterna_mina'], ['botas_mola', 'botijao', 'lente', 'apito'], ['lente', 'botijao', 'caso_fortuito', 'arco_cabo'], ['caso_fortuito', 'remendo', 'kit']][n - 1];
    if (r() < .6) poe(raros[r() * raros.length | 0], 1);
    return it;
  }

  // ---------------------------------------------------------------------- água
  // Autômato simples: cada quadrado guarda de 0 a 8 partes. Desce, depois reparte com os lados.
  escorrer(x0, y0, x1, y1) {
    const { a, f } = this; x0 = Math.max(1, x0); x1 = Math.min(LARG - 2, x1); y0 = Math.max(0, y0); y1 = Math.min(ALT - 2, y1);
    for (let y = y1; y >= y0; y--) for (let k = 0, w = x1 - x0; k <= w; k++) {
      const x = y & 1 ? x0 + k : x1 - k, i = y * LARG + x; let q = a[i]; if (!q) continue;
      const b = i + LARG;
      if (!BLOCOS[f[b]].s && a[b] < 8) { const m = Math.min(q, 8 - a[b]); a[b] += m; a[i] = q -= m; if (!q) continue; }
      for (const l of [i - 1, i + 1]) if (!BLOCOS[f[l]].s && a[l] < q - 1) { const m = (q - a[l]) >> 1; a[l] += m; q -= m; a[i] = q; }
      if (q === 1 && !BLOCOS[f[i - 1]].s && !BLOCOS[f[i + 1]].s && !a[i - 1] && !a[i + 1] && BLOCOS[f[b]].s) a[i] = 0;
    }
  }

  // ------------------------------------------------------------------ gravação
  // Guarda só o que mudou em relação ao mundo recém-gerado: a semente refaz o resto.
  diferenca() {
    const o = {}; for (const k of ['f', 'p', 'a']) { const l = []; let ant = 0; const A = this[k], O = this.original[k]; for (let i = 0; i < A.length; i++) if (A[i] !== O[i]) { l.push(i - ant, A[i]); ant = i; } o[k] = l; }
    const v = []; let c = 0, at = 0; for (let i = 0; i < this.visto.length; i++) if (this.visto[i] === at) c++; else { v.push(c); c = 1; at ^= 1; } v.push(c);
    return { ...o, v, baus: [...this.baus] };
  }
  aplicar(d) {
    for (const k of ['f', 'p', 'a']) { let i = 0; for (let j = 0; j < d[k].length; j += 2) { i += d[k][j]; this[k][i] = d[k][j + 1]; } }
    let i = 0, at = 0; for (const c of d.v) { this.visto.fill(at, i, i += c); at ^= 1; }
    this.baus = new Map(d.baus); for (let x = 0; x < LARG; x++) this.acharTopo(x);
  }
}
