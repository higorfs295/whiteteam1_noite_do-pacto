// Desenha o que está em J. Um canvas pequeno, na resolução do mundo; o CSS amplia sem borrar.
import { BLOCOS, PAREDES, B } from './blocos.js';
import { LARG, ALT, MAR, NUCLEO, sorteio } from './mundo.js';
import { IMG, atlas, tela, tom, T } from './arte.js';
import { iluminar, MARGEM } from './luz.js';
import { ITENS } from './itens.js';
import { GENTE } from './gente.js';
import { NOME_EL } from './especies.js';
import { horas } from './jogo.js';

export const cam = { x: 0, y: 0, z: 2, w: 0, h: 0 };
let cv, c, luz, fundoAt = null, fundoAnt = null, troca = 0; const FUNDOS = {}, chuva = [];
export function preparar(canvas) { cv = canvas; c = cv.getContext('2d'); ajustar(); for (let i = 0; i < 110; i++) chuva.push([Math.random(), Math.random(), i % 5, .7 + Math.random() * .6]); }
export function ajustar() { if (!cv) return; const w = innerWidth, h = innerHeight; cam.z = Math.min(w, h) < 520 ? 1.67 : Math.max(1, Math.min(6, Math.floor(Math.min(w / 500, h / 290)))); cv.width = cam.w = Math.ceil(w / cam.z); cv.height = cam.h = Math.ceil(h / cam.z); cv.style.width = cam.w * cam.z + 'px'; cv.style.height = cam.h * cam.z + 'px'; c.imageSmoothingEnabled = false; }
export const mundoEm = (sx, sy) => [sx / cam.z + cam.x, sy / cam.z + cam.y];

// --------------------------------------------------------------- fundos
const CEU = { espinhal: ['#0e2a2a', '#1c5140', '#4d8a5c'], semnome: ['#5d6266', '#8a8f91', '#b6b9b8'], ferro: ['#3a2c33', '#7d4c3f', '#d18a55'], sal: ['#5b4a72', '#b98aa0', '#f2cdb0'], prata: ['#33436a', '#7f93bd', '#dfe6f2'], geleira: ['#17324f', '#4c8bb0', '#bfe6f5'], mar: ['#14263f', '#33688f', '#e0a884'], ancoras: ['#14263f', '#33688f', '#e0a884'], canal: ['#0d1f1c', '#15382c', '#2c7a52'], cidade: ['#0d1f1c', '#15382c', '#2c7a52'] };
function serra(x, w, h, base, amp, cor, r, forma) {
  x.fillStyle = cor; let y = base; const passo = 4; for (let i = 0; i < w; i += passo) { const k = i / w * Math.PI * 2; y = base - (Math.sin(k * 2 + r * 9) * .5 + Math.sin(k * 5 + r * 4) * .3 + Math.sin(k * 11 + r) * .2) * amp; x.fillRect(i, y | 0, passo, h - y); if (forma) forma(x, i, y | 0); }
}
function fundo(b) {
  if (FUNDOS[b]) return FUNDOS[b]; const w = 640, h = 260, l = [], cs = CEU[b], g = tela(1, h), gr = g[1].createLinearGradient(0, 0, 0, h); gr.addColorStop(0, cs[0]); gr.addColorStop(.6, cs[1]); gr.addColorStop(1, cs[2]); g[1].fillStyle = gr; g[1].fillRect(0, 0, 1, h);
  if (b === 'cidade' || b === 'canal') return (FUNDOS[b] = { ceu: g[0], camadas: [[IMG.cidade_1, .12, 142], [IMG.cidade_2, .22, 150], [IMG.cidade_3, .38, 104]] });
  const r = sorteio(b.length * 71 + b.charCodeAt(0));
  const f = { espinhal: (x, i, y) => { if (r() < .3) { const a = 14 + r() * 46 | 0; x.fillRect(i, y - a, 3, a); for (let k = 0; k < 4; k++) x.fillRect(i - 6 + r() * 6, y - a + k * 5 - 6, 9 + r() * 6, 4); } }, ferro: (x, i, y) => { if (r() < .13) { const a = 8 + r() * 26 | 0; x.fillRect(i, y - a, 6, a); if (r() < .5) x.fillRect(i - 6, y - a, 18, 2); } }, sal: (x, i, y) => { if (r() < .1) { const a = 6 + r() * 20 | 0; for (let k = 0; k < a; k += 2) x.fillRect(i + k * .12, y - k, 5 - k * 4 / a, 2); } }, prata: (x, i, y) => { if (r() < .12) { const a = 26 + r() * 50 | 0; x.fillRect(i, y - a, 7, a); x.fillRect(i - 3, y - a, 13, 3); } }, geleira: (x, i, y) => { if (r() < .2) { const a = 14 + r() * 40 | 0; for (let k = 0; k < a; k += 2) x.fillRect(i - (a - k) / 4, y - k, (a - k) / 2, 2); } }, semnome: (x, i, y) => { if (r() < .1) { x.fillRect(i, y - 16, 20, 16); x.fillRect(i + 3, y - 20, 14, 4); } } }[b];
  for (let k = 0; k < 3; k++) { const [q, x] = tela(w, h); const cor = tom(cs[k === 0 ? 1 : 0], [.88, 1.05, .62][k]); if (b === 'mar' || b === 'ancoras') { if (k === 2) { x.fillStyle = '#2c5f86'; x.fillRect(0, 170, w, 90); x.fillStyle = '#5b93b5'; for (let i = 0; i < 60; i++) x.fillRect(r() * w, 172 + r() * 60, 8 + r() * 18, 1); } else if (k === 1) serra(x, w, h, 176, 7, cor, .4); } else serra(x, w, h, 130 + k * 30, 26 - k * 5, cor, k * .7 + .3, f); l.push([q, .08 + k * .1, h]); }
  return (FUNDOS[b] = { ceu: g[0], camadas: l });
}
function pintarFundo(b, alfa, J) { const f = fundo(b), { w, h } = cam; c.globalAlpha = alfa; c.drawImage(f.ceu, 0, 0, w, h); const desce = Math.max(-60, Math.min(90, (cam.y + h - 100 * 16) * .16)); for (const [im, v, alt] of f.camadas) { const e = Math.max(1, Math.round(h / 260)), iw = im.width * e; let x = -((cam.x * v) % iw); if (x > 0) x -= iw; for (; x < w; x += iw) c.drawImage(im, x | 0, (h - alt * e + 10 - desce * (1 + v)) | 0, iw, im.height * e); } c.globalAlpha = 1; void J; }

// --------------------------------------------------------------- quadros
export function figura(img, q, x, y, vira, { quadros = 2, alfa = 1, brilho = 0, w = img.width / quadros } = {}) { c.save(); c.globalAlpha = alfa; if (brilho) c.filter = `brightness(${brilho})`; c.translate(Math.round(x), Math.round(y)); if (vira) c.scale(-1, 1); c.drawImage(img, q * w, 0, w, img.height, -w / 2, -img.height, w, img.height); c.restore(); }
function boneco(img, e, x, y, o) { const q = e.agua && !e.chao ? 1 + (e.t2 = (e.t2 || 0) + .08 | 0) % 4 : !e.chao ? 5 : e.passo ? 1 + Math.floor(e.passo * 2) % 4 : 0; figura(img, q, x, y, e.dir < 0, { quadros: 6, ...o }); }
const txt = (s, x, y, cor, tam = 8, al = 'center') => { c.font = `${tam}px Silkscreen, monospace`; c.textAlign = al; c.fillStyle = '#0b1014'; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) c.fillText(s, x + a, y + b); c.fillStyle = cor; c.fillText(s, x, y); };

export function desenhar(J) {
  const e = J.eu, m = J.m, { w, h } = cam, tr = J.treme ? (Math.random() - .5) * Math.min(6, J.treme) : 0;
  const olhaX = e.cx + Math.max(-60, Math.min(60, (J.inp.x - e.cx) * .12)) - w / 2, olhaY = e.cy - 14 - h / 2; if (Math.abs(olhaX - cam.x) > 700 || Math.abs(olhaY - cam.y) > 500) { cam.x = olhaX; cam.y = olhaY; } cam.x += (olhaX - cam.x) * .16; cam.y += (olhaY - cam.y) * .2;
  cam.x = Math.max(0, Math.min(LARG * 16 - w, cam.x)); cam.y = Math.max(0, Math.min(ALT * 16 - h, cam.y)); const X = Math.round(cam.x + tr), Y = Math.round(cam.y + tr);
  const hr = horas(J.t), sol = Math.max(0, Math.min(1, hr < 12 ? (hr - 4.6) / 2 : (20 - hr) / 2)), n = 1 - sol, fx = m.faixa(e.cx / 16), seco = fx === 'cidade' || fx === 'canal';
  const ceu = [(seco ? .62 : 1) * sol + .2 * n, (seco ? .72 : 1) * sol + .27 * n, (seco ? .78 : 1) * sol + .46 * n]; if (J.evento) { ceu[0] += .16; ceu[2] += .12; }
  // fundo
  const y0 = e.cy / 16, sob = y0 > m.sup[Math.max(0, Math.min(LARG - 1, e.cx / 16 | 0))] + 16; let b = m.faixa(e.cx / 16); if (b === 'mar') b = 'ancoras'; if (b !== fundoAt) { fundoAnt = fundoAt; fundoAt = b; troca = 50; }
  c.setTransform(1, 0, 0, 1, 0, 0); pintarFundo(fundoAt, 1, J); if (troca > 0 && fundoAnt) { troca--; pintarFundo(fundoAnt, troca / 50, J); }
  if (n > .5) { c.fillStyle = '#e9e5dc'; for (let i = 0; i < 60; i++) { const sx = (i * 173.3) % w, sy = (i * 71.7) % (h * .55); c.globalAlpha = (n - .5) * (.4 + .5 * Math.abs(Math.sin(J.tick / 60 + i))); c.fillRect(sx | 0, sy | 0, 1, 1); } c.globalAlpha = n; c.fillRect((w * .7) | 0, 30, 14, 14); c.fillRect((w * .7 | 0) - 2, 32, 18, 10); c.fillRect((w * .7 | 0) + 2, 28, 10, 18); c.globalAlpha = 1; }
  if (sob) { const cor = { micelio: '#0f1020', nucleo: '#1a0c0a', geleira: '#12222f' }[J.bioma()] || '#0b0e14'; c.fillStyle = cor; c.fillRect(0, 0, w, h); if (fx === 'cidade') { const im = IMG.bombas; let x = -((X * .3) % im.width); for (; x < w; x += im.width) for (let yy = -((Y * .3) % im.height); yy < h; yy += im.height) c.drawImage(im, x | 0, yy | 0); } }
  if (e.cx < 142 * 16 && cam.y + h > MAR * 16) { const im = IMG.mare, t = Math.max(0, MAR * 16 - Y), es = Math.max(1, h / 192); c.globalAlpha = .9; let x = -((X * .25) % (im.width * es)); for (; x < w; x += im.width * es) c.drawImage(im, 0, 0, im.width, im.height, x, t, im.width * es, 192 * es); c.fillStyle = '#0d2c52'; const pf = Math.min(.92, Math.max(0, (cam.y / 16 - 96) / 70)); c.globalAlpha = pf; c.fillRect(0, t, w, h); c.globalAlpha = 1; }

  // blocos
  c.translate(-X, -Y); const i0 = Math.max(0, X >> 4), i1 = Math.min(LARG - 1, (X + w >> 4)), j0 = Math.max(0, Y >> 4), j1 = Math.min(ALT - 1, (Y + h >> 4));
  for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const k = j * LARG + i, p = m.p[k]; if (p && !BLOCOS[m.f[k]].s) { c.drawImage(atlas.p, ((i * 7 + j * 13) & 3) * T, p * T, 16, 16, i * 16, j * 16, 16, 16); c.fillStyle = '#0008'; if (!m.p[k - 1] && !m.solido(i - 1, j)) c.fillRect(i * 16, j * 16, 1, 16); if (!m.p[k + 1] && !m.solido(i + 1, j)) c.fillRect(i * 16 + 15, j * 16, 1, 16); } }
  for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
    const k = j * LARG + i, q = m.f[k]; if (!q) continue; const d = BLOCOS[q], x = i * 16, y = j * 16; if (q === B.bomba7) { figura(IMG.m_bomba, J.tick / 40 & 1, x + 8, y + 16, false, { alfa: J.chefe?.id === 'bomba' ? .25 : .85 }); continue; }
    c.drawImage(atlas.b, ((i * 5 + j * 11 + (i * j & 1)) & 3) * T, q * T, 16, 16, x, y, 16, 16);
    if (d.s) { const cima = !m.solido(i, j - 1); if (d.t === 'grama' && cima) { c.fillStyle = d.c[2]; c.fillRect(x, y, 16, 3); for (let z = 0; z < 16; z += 2) c.fillRect(x + z, y + 3, 1, (i * 7 + z * 5) % 4); for (let z = 1; z < 16; z += 5) c.fillRect(x + z, y - 2 - (i + z) % 2, 1, 3); } c.fillStyle = '#0b1014b0'; if (cima && d.t !== 'grama') c.fillRect(x, y, 16, 1); if (!m.solido(i, j + 1)) c.fillRect(x, y + 15, 16, 1); if (!m.solido(i - 1, j)) c.fillRect(x, y, 1, 16); if (!m.solido(i + 1, j)) c.fillRect(x + 15, y, 1, 16); }
  }
  if (e.mina) { const { x, y, p } = e.mina, d = m.def(x, y); if (d.id !== 'ar') { c.strokeStyle = '#0b1014'; c.fillStyle = '#0b1014aa'; const z = Math.ceil(p * 5); for (let k = 0; k < z; k++) { c.fillRect(x * 16 + 3 + (k * 5) % 11, y * 16 + 2 + (k * 7) % 12, 4, 1); c.fillRect(x * 16 + 5 + (k * 5) % 9, y * 16 + 3 + (k * 7) % 11, 1, 3); } } }

  // gente, monstros, jogador
  const fontes = [];
  for (const g of J.gente) { if (g.id === 'oco') figura(IMG.m_tabeliao, J.tick / 40 & 1, g.x + 6, g.y + g.h, g.dir < 0); else boneco(g.id === 'tiao' ? IMG.povo_capivano : IMG['p_' + g.id], g, g.x + 6, g.y + g.h + 1, {}); }
  for (const s of J.soltos) c.drawImage(atlas.i[s.id], Math.round(s.x - 2), Math.round(s.y - 4 + Math.sin((J.tick + s.x) / 14) * 1.5), 12, 12);
  for (const o of J.monstros) {
    const im = IMG['m_' + o.id], o2 = { alfa: o.some ? Math.abs(o.some - 13) / 13 : 1, brilho: o.pisca > 3 ? 2.4 : o.preso ? .6 : J.congela ? .75 : 0 }; if (o.vida <= 0) continue;
    if (o.seg) { for (let k = o.seg.length - 1; k >= 0; k--) { const s = o.seg[k]; figura(im, 1, s[0], s[1] + im.height / 2, false, { ...o2, brilho: k === o.seg.length - 1 && o.e.base === 'verme' ? 1.7 : o2.brilho }); } figura(im, 0, o.cx, o.cy + im.height / 2, o.dir < 0, o2); }
    else { const voa = ['voador', 'voador_tiro', 'nadador', 'chefe_tabeliao'].includes(o.e.ia); figura(im, (o.t / (voa ? 9 : 12) | 0) & 1 && (o.vx || voa || o.e.chefe) ? 1 : 0, o.cx, o.y + o.h + (o.e.ia === 'teto' && !o.caindo ? 4 : 1), o.dir < 0, o2); }
    if (['recibo', 'salamandra', 'medusa', 'lodo', 'enguia', 'mineiro', 'pixel'].includes(o.e.base)) fontes.push([o.cx, o.cy, { recibo: [.3, .4, .9], salamandra: [.9, .4, .1], medusa: [.1, .5, .7], lodo: [.1, .4, .25], enguia: [.5, .5, .1], mineiro: [.7, .5, .2], pixel: [.3, .3, .35] }[o.e.base]]); if (o.e.chefe) for (const k of [-90, 0, 90]) fontes.push([o.cx + k, o.cy - 20, [1, .92, .9]]);
  }
  if (!e.morto) {
    const img = IMG['p_' + e.id]; if (!(e.imune % 8 > 4 && e.semDor < 60)) boneco(img, e, e.cx, e.y + e.h + 1 + e.degrau, { brilho: e.pressa && J.tick % 30 < 4 ? 1.3 : 0 }); const it = e.mao;
    if (it && e.usando > 0 && atlas.i[it.id]) {
      const ic = atlas.i[it.id], p = 1 - e.usando / e.total, mx = e.cx + e.dir * 5, my = e.y + 18 + e.degrau; c.save(); c.translate(Math.round(mx), Math.round(my));
      if (e.golpe) { c.scale(e.dir, 1); c.rotate(-1.5 + p * 2.7); const z = Math.max(1, it.alc ? it.alc / 26 : 1.25); c.scale(z, z); c.drawImage(ic, -2, -14); } else { const a = Math.atan2(J.inp.y - my, J.inp.x - mx); if (['tiro', 'clausula'].includes(it.tipo)) { c.rotate(a); if (Math.abs(a) > 1.57) c.scale(1, -1); if (it.tipo === 'clausula') c.rotate(.78); c.drawImage(ic, -4, -8); } else c.drawImage(ic, -6 + e.dir * 4, -12, 12, 12); } c.restore();
    } else if (it && atlas.i[it.id]) c.drawImage(atlas.i[it.id], Math.round(e.cx + e.dir * 7 - 5), Math.round(e.y + 14 + e.degrau), 10, 10);
    const lz = [...e.inv.amu, e.inv.arm, it?.id].map(k => k && ITENS[k]?.luz).find(Boolean) || (it?.id === 'lanterna' ? [.8, .62, .35] : [.3, .3, .34]); fontes.push([e.cx, e.cy, lz]); if (e.visao || e.inv.efeito('lente')) fontes.push([e.cx, e.cy, [.6, .7, .85]]);
  }
  for (const p of J.projeteis) { c.fillStyle = p.cor; const x = Math.round(p.x), y = Math.round(p.y); if (p.papel) { c.fillStyle = '#efe7d6'; c.fillRect(x - 4, y - 5, 8, 10); c.fillStyle = '#8a8272'; c.fillRect(x - 2, y - 3, 4, 1); c.fillRect(x - 2, y - 1, 4, 1); c.fillStyle = '#d2423e'; c.fillRect(x, y + 2, 2, 2); } else if (p.nota) { c.fillRect(x - 3, y + 1, 4, 3); c.fillRect(x, y - 6, 1, 8); c.fillRect(x, y - 6, 4, 2); } else { const v = Math.hypot(p.vx, p.vy) || 1; for (let k = 0; k < 4; k++) c.fillRect(Math.round(p.x - p.vx / v * k * 3 - 2), Math.round(p.y - p.vy / v * k * 3 - 2), k ? 3 : p.r - 1, k ? 3 : p.r - 1); } if (!p.papel) fontes.push([p.x, p.y, [1, 3, 5].map(i => parseInt(p.cor.slice(i, i + 2), 16) / 300)]); }
  for (const p of J.part) { c.fillStyle = p.c; c.fillRect(p.x | 0, p.y | 0, p.s, p.s); }
  // água por cima de tudo que está nela
  for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const a = m.a[j * LARG + i]; if (!a) continue; const topo = j > 0 && m.a[(j - 1) * LARG + i] > 0, hh = topo ? 16 : a * 2, y = j * 16 + 16 - hh; c.fillStyle = i > 330 && i < 390 ? '#1f7a6a90' : '#1f5fa888'; c.fillRect(i * 16, y, 16, hh); if (!topo && !m.solido(i, j - 1)) { c.fillStyle = '#a9dcf5'; c.fillRect(i * 16, y + (Math.sin(J.tick / 20 + i) > .3 ? 1 : 0), 16, 1); } }

  // luz
  const extra = e.visao || e.inv.efeito('lente') ? { [B.m_cobre]: [.5, .3, .15], [B.m_ferro]: [.45, .4, .35], [B.m_prata]: [.6, .65, .75], [B.m_ambar]: [.9, .6, .2], [B.bau]: [.6, .45, .1], [B.selo]: [.9, .2, .25] } : null;
  if (!luz || J.tick % 2 === 0 || luz.w0 !== w) { luz = iluminar(m, X >> 4, Y >> 4, (w >> 4) + 2, (h >> 4) + 2, ceu, fontes, extra); luz.w0 = w; }
  c.save(); c.globalCompositeOperation = 'multiply'; c.imageSmoothingEnabled = true; c.drawImage(luz.cv, luz.x0 * 16, luz.y0 * 16, luz.W * 16, luz.H * 16); c.restore(); c.imageSmoothingEnabled = false;
  if (J.tick % 12 === 0) for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) if (!m.visto[j * LARG + i] && luz.em(i, j) > .13) m.visto[j * LARG + i] = 1;

  // por cima da luz: chuva, vida, números, mira
  tempoRuim(J, fx, X, Y, ceu);
  for (const o of J.monstros) { if ((o.visto || e.id === 'doc') && !o.e.chefe && o.vida > 0) { if (o.visto) o.visto--; const lx = Math.round(o.cx - 11), ly = Math.round(o.y - 7); c.fillStyle = '#0b1014'; c.fillRect(lx, ly, 22, 4); c.fillStyle = '#ff6b6b'; c.fillRect(lx + 1, ly + 1, Math.max(1, 20 * o.vida / o.max), 2); if (e.id === 'doc' && Math.hypot(o.cx - J.inp.x, o.cy - J.inp.y) < 26) txt(`${o.e.nome}${o.e.fraco ? ' · ' + NOME_EL[o.e.fraco] : ''}`, o.cx, ly - 4, '#ffd37a'); } if (e.visao) { c.strokeStyle = '#ff6b6b'; c.strokeRect(Math.round(o.x) - 1.5, Math.round(o.y) - 1.5, o.w + 3, o.h + 3); } }
  if (J.onda) { c.strokeStyle = J.onda.c; c.lineWidth = 2; c.beginPath(); c.arc(J.onda.x, J.onda.y, J.onda.r, 0, 7); c.stroke(); c.lineWidth = 1; }
  for (const q of J.nums) { c.globalAlpha = Math.min(1, q.v / 15); txt(String(q.s), q.x | 0, q.y | 0, q.c); } c.globalAlpha = 1;
  const pt = J.chefe ? null : J.perto(); if (pt && !e.morto) { const [px, py] = pt.tipo === 'gente' ? [pt.n.x + 6, pt.n.y - 6] : [pt.x * 16 + 8, pt.y * 16 - (pt.tipo === 'bomba7' ? 50 : 6)]; txt(pt.tipo === 'gente' ? `[F] ${pt.n.id === 'tiao' ? 'Seu Tião' : pt.n.id === 'oco' ? (J.fim?.texto || 'Tabelião') : GENTE[pt.n.id].nome.split(' ')[0].replace('Tobias', 'Doc').replace('Benedito', 'Bené')}` : '[F]', px, py, '#ffd37a'); }
  for (const g of J.gente) if (J.pedidos[g.id] === undefined && g.id in GENTE && !(pt?.n === g)) txt('!', g.x + 6, g.y - 5 + Math.sin(J.tick / 14) * 2, '#ffd37a', 12);
  const it = e.mao, [ax, ay] = J.alvo; if (it && ['ferramenta', 'bloco', 'parede'].includes(it.tipo) && !e.morto) { const ok = J.alcance(ax, ay); c.strokeStyle = ok ? '#ffd37a' : '#ff6b6b66'; c.strokeRect(ax * 16 + .5, ay * 16 + .5, 15, 15); }
  c.setTransform(1, 0, 0, 1, 0, 0); if (e.agua) { c.fillStyle = '#12407022'; c.fillRect(0, 0, w, h); } if (J.congela) { c.fillStyle = '#eef2fa1c'; c.fillRect(0, 0, w, h); } if (e.vida < e.vidaMax * .3 && !e.morto) { c.fillStyle = `rgba(210,66,62,${.1 + .06 * Math.sin(J.tick / 12)})`; c.fillRect(0, 0, w, h); }
}
const NEON = ['#ff4fa3', '#4ba8ff', '#5fd3a0', '#b28dff', '#f0b44c'];
function tempoRuim(J, fx, X, Y, ceu) {
  const { w, h } = cam, m = J.m, tipo = fx === 'cidade' || fx === 'canal' ? 'neon' : fx === 'geleira' ? 'neve' : fx === 'sal' ? 'pó' : fx === 'espinhal' ? 'folha' : ''; if (!tipo || Y > 110 * 16) return; const clara = J.fim?.qual === 'reescrever'; void ceu;
  for (const g of chuva) { g[1] += (tipo === 'neon' ? .022 : .004) * g[3]; g[0] += tipo === 'neon' ? -.0012 : Math.sin(J.tick / 50 + g[2]) * .0008 + (tipo === 'pó' ? .004 : 0); if (g[1] > 1) { g[1] = 0; g[0] = Math.random(); } const x = X + (((g[0] * w * 1.1 - X * .5) % w) + w) % w, y = Y + g[1] * h, tx = x / 16 | 0; if (tx < 0 || tx >= LARG || y / 16 > m.topo[tx]) continue; c.globalAlpha = tipo === 'neon' ? .75 : .6; c.fillStyle = tipo === 'neon' ? clara ? '#cfe6f5' : NEON[g[2]] : tipo === 'neve' ? '#eef6fb' : tipo === 'pó' ? '#f2e6f0' : '#5c9c6a'; if (tipo === 'neon') c.fillRect(x | 0, y | 0, 1, 7 * g[3]); else c.fillRect(x | 0, y | 0, 2, tipo === 'neve' ? 2 : 1); } c.globalAlpha = 1;
}
export function mapa(J, alvo) { const x = alvo.getContext('2d'), im = x.createImageData(LARG, ALT), D = im.data, m = J.m, rgb = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)); const cb = BLOCOS.map(b => rgb(tom(b.c[0].length === 7 ? b.c[0] : '#000000', 1))), cp = PAREDES.map(p => rgb(p.c ? p.c[0] : '#1f3a4f')); for (let i = 0; i < LARG * ALT; i++) { const o = i * 4; if (!m.visto[i]) { D[o] = 11; D[o + 1] = 16; D[o + 2] = 20; D[o + 3] = 255; continue; } const f = m.f[i], q = f ? cb[f] : m.a[i] ? [40, 95, 170] : (i / LARG | 0) >= NUCLEO && !m.p[i] ? [40, 20, 18] : cp[m.p[i]]; D[o] = q[0]; D[o + 1] = q[1]; D[o + 2] = q[2]; D[o + 3] = 255; } x.putImageData(im, 0, 0); }
export { MARGEM };
