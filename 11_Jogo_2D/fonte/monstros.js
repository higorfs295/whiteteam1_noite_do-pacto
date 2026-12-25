// Comportamento dos monstros e dos quatro chefes. Cada `ia` do Bestiário é uma função daqui.
import { mover, livre, ve, G } from './fisica.js';
import { ESPECIES } from './especies.js';
import { B, BLOCOS } from './blocos.js';
import { IMG } from './arte.js';
import { toca as som } from './som.js';
import { MAR } from './mundo.js';

const R = Math.random, ang = (a, b) => Math.atan2(b.y + b.h / 2 - a.y - a.h / 2, b.x + b.w / 2 - a.x - a.w / 2);
export class Monstro {
  constructor(id, x, y) {
    const e = ESPECIES[id], i = IMG['m_' + id]; Object.assign(this, { e, id, mon: true, sobe: true, vx: 0, vy: 0, vida: e.vida, max: e.vida, t: R() * 200 | 0, dir: 1, preso: 0, tonto: 0, pisca: 0, golpes: new Map() });
    this.iw = i.width / 2; this.ih = i.height; this.w = Math.max(10, this.iw - 6); this.h = Math.max(10, this.ih - 2);
    if (this.w > 28 && !e.chefe) this.w = 28; if (this.h > 40 && !e.chefe) this.h = 40;
    this.x = x - this.w / 2; this.y = y - this.h;
  }
  get cx() { return this.x + this.w / 2; } get cy() { return this.y + this.h / 2; }
}

const tiro = (J, m, a, v, o) => J.projeteis.push({ x: m.cx, y: m.cy, vx: Math.cos(a) * v, vy: Math.sin(a) * v, r: 5, dano: m.e.dano * .8, de: 'mon', vida: 240, cor: '#e9e5dc', ...o });
const COR = { cobrador: '#e9e5dc', recibo: '#6a8cff', cogumelo: '#a9d4ff', miragem: '#ffb37a', arquivista: '#c9ecfa', gargula: '#ff6b6b' };

const IA = {
  andador(J, m, d, dist) {
    const v = m.e.vel * (m.agua && m.id !== 'afogado' ? .5 : 1), persegue = dist < 420;
    if (persegue && Math.abs(d) > 6) m.dir = Math.sign(d); else if (!persegue && m.t % 180 === 0) m.dir = R() < .5 ? -1 : 1;
    m.vx += (m.dir * v * (persegue ? 1 : .4) - m.vx) * .12; m.vy = Math.min(m.vy + G, 8);
    if (m.agua && J.eu.y < m.y) m.vy = Math.max(m.vy - .6, -2.4);
    if (m.chao && (m.bateuX || (persegue && J.eu.y + 20 < m.y && Math.abs(d) < 90 && m.t % 50 === 0))) m.vy = -7.2;
    mover(J.m, m);
    // Cabo-Cobra: faísca em volta. Escorpião Estático também.
    if ((m.e.base === 'cabocobra' || m.id === 'escorpiao_estatico') && m.t % 150 === 0 && dist < 130) for (let k = 0; k < 6; k++) tiro(J, m, k * Math.PI / 3, 3, { vida: 26, cor: '#ffe14b', dano: m.e.dano * .5 });
    if (m.id === 'viralata_tres' && m.t % 130 === 0 && dist < 260) for (const k of [-.2, 0, .2]) tiro(J, m, ang(m, J.eu) + k, 3.6, { cor: '#ffb37a', dano: m.e.dano * .5 });
  },
  saltador(J, m, d) { m.vy = Math.min(m.vy + G, 8); if (m.chao) { m.vx *= .7; if (m.t % 70 === 0) { m.dir = Math.sign(d) || 1; m.vy = -5.6 - R() * 2; m.vx = m.dir * m.e.vel * 1.7; } } else if (!m.vx) m.vx = m.dir * m.e.vel; if (m.agua) m.vy = Math.max(m.vy - .7, -2); mover(J.m, m); },
  teto(J, m, d, dist) {
    if (!m.caindo) { m.vx = 0; m.vy = 0; if (Math.abs(d) < 26 && J.eu.y > m.y && dist < 300) { m.caindo = 1; } }
    else { m.vy = Math.min(m.vy + G * 1.3, 9); mover(J.m, m); if (m.chao) IA.saltador(J, m, d); }
  },
  voador(J, m, d, dist) {
    const a = ang(m, J.eu), v = m.e.vel * (dist < 460 ? 1 : .3), o = Math.sin(m.t / 18) * .9; m.dir = Math.sign(m.vx) || 1;
    // mariposa vai pra lanterna mais próxima antes de ir pra você
    let ax = Math.cos(a), ay = Math.sin(a); if (m.e.base === 'mariposa' && m.t % 40 === 0) { m.luz = null; for (let k = 0; k < 40; k++) { const x = (m.cx / 16 | 0) + (R() * 18 - 9 | 0), y = (m.cy / 16 | 0) + (R() * 12 - 6 | 0); if (J.m.bloco(x, y) === B.lanterna) { m.luz = [x * 16 + 8, y * 16 + 8]; break; } } }
    if (m.luz) { const q = Math.atan2(m.luz[1] - m.cy, m.luz[0] - m.cx); ax = Math.cos(q); ay = Math.sin(q); }
    m.vx += (ax * v * 1.5 - m.vx) * .045; m.vy += (ay * v * 1.5 + o * .5 - m.vy) * .045; mover(J.m, m); if (m.bateuX) { m.vx = -m.bateuX * v; m.vy -= 1; }
    if (m.id === 'gargula' && m.t % 170 === 0 && dist < 300 && ve(J.m, m.cx, m.cy, J.eu.cx, J.eu.cy)) tiro(J, m, a, 4, { cor: COR.gargula });
  },
  voador_tiro(J, m, d, dist) {
    const q = 130, alvo = J.eu.cx - Math.sign(d || 1) * q; m.dir = Math.sign(d) || 1; m.vx += (Math.sign(alvo - m.cx) * m.e.vel - m.vx) * .05; m.vy += (Math.sign(J.eu.cy - 50 - m.cy) * m.e.vel * .8 + Math.sin(m.t / 20) * .4 - m.vy) * .05; mover(J.m, m);
    if (m.t % 115 === 0 && dist < 340 && ve(J.m, m.cx, m.cy, J.eu.cx, J.eu.cy)) { const a = ang(m, J.eu); if (m.e.base === 'arquivista') for (const k of [-.25, 0, .25]) tiro(J, m, a + k, 3.6, { cor: COR.arquivista, frio: 90 }); else tiro(J, m, a, 3.4, { cor: COR[m.e.base], persegue: m.id === 'recibo' ? .03 : 0 }); }
  },
  atirador(J, m, d, dist) {
    m.dir = Math.sign(d) || 1; const q = Math.abs(d), v = q > 170 ? 1 : q < 90 ? -1 : 0; m.vx += (m.dir * v * m.e.vel - m.vx) * .15; m.vy = Math.min(m.vy + G, 8); if (m.bateuX && m.chao) m.vy = -7; mover(J.m, m);
    if (m.t % 95 === 0 && dist < 330 && ve(J.m, m.cx, m.cy, J.eu.cx, J.eu.cy)) { const a = ang(m, J.eu); for (const k of m.id === 'cobrador_juros' ? [-.16, 0, .16] : [0]) tiro(J, m, a + k, 4.4, { cor: COR.cobrador, papel: 1 }); som('tiro'); }
  },
  nadador(J, m, d, dist) {
    if (m.agua) { const a = ang(m, J.eu), v = m.e.vel, vai = dist < 340 && J.eu.agua; m.dir = Math.sign(m.vx) || 1; m.vx += ((vai ? Math.cos(a) : Math.sin(m.t / 90)) * v - m.vx) * .05; m.vy += ((vai ? Math.sin(a) : Math.cos(m.t / 60) * .4) * v - m.vy) * .05; if (J.m.agua(m.cx / 16 | 0, (m.y - 4) / 16 | 0) < 4 && m.vy < 0) m.vy = .4; mover(J.m, m);
      if (m.t % 160 === 0 && dist < 150) for (let k = 0; k < 8; k++) tiro(J, m, k * Math.PI / 4, 2.6, { vida: 34, cor: m.e.base === 'enguia' ? '#ffe14b' : '#7fe0ff', dano: m.e.dano * .5 }); }
    else { m.vy = Math.min(m.vy + G, 7); if (m.chao && m.t % 24 === 0) { m.vy = -3; m.vx = R() * 3 - 1.5; } mover(J.m, m); if (m.t % 60 === 0) J.ferir(m, Math.ceil(m.max * .12), '', 0, true); }
  },
  escavador(J, m, d, dist) {
    const a = ang(m, J.eu), dentro = J.m.solido(m.cx / 16 | 0, m.cy / 16 | 0) || J.m.agua(m.cx / 16 | 0, m.cy / 16 | 0) > 3, v = m.e.vel * 1.25;
    if (dentro) { m.vx += Math.cos(a) * .11; m.vy += Math.sin(a) * .11; const n = Math.hypot(m.vx, m.vy); if (n > v) { m.vx *= v / n; m.vy *= v / n; } if (m.t % 14 === 0 && dist < 300) J.poeira(m.cx, m.cy, '#6b7280', 3); } else m.vy = Math.min(m.vy + G * .45, 6);
    m.x += m.vx; m.y += m.vy; m.dir = Math.sign(m.vx) || 1; seguir(m, m.id === 'verme_frag' ? 5 : 8, 13);
  },
  fixo_tiro(J, m, d, dist) { m.dir = Math.sign(d) || 1; m.vx = 0; m.vy = Math.min(m.vy + G, 8); mover(J.m, m); if (m.t % 130 === 0 && dist < 230) { som('magia'); for (let k = 0; k < (m.id === 'cogumelo_mor' ? 9 : 5); k++) tiro(J, m, -Math.PI / 2 + (R() - .5) * 1.7, 2.6 + R() * 1.6, { g: .07, cor: COR.cogumelo, y: m.y }); } },

  // --------------------------------------------------------------- chefes
  chefe_bomba(J, m, d, dist) {
    const f = m.vida / m.max; m.dir = Math.sign(d) || 1; m.vy = Math.min(m.vy + G, 9); if (m.chao) { if (m.t > 60 && !m.pousou) { m.pousou = 1; J.treme = 10; som('explode'); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) tiro(J, m, 0, 0, { x: m.cx + s * 20, y: m.y + m.h - 8, vx: s * (2.6 + k), vy: -.5, vida: 60, cor: '#5fd3a0' }); } m.vx *= .8; } else m.pousou = 0;
    const c = m.t % (f < .5 ? 330 : 420);
    if (c === 60 || c === 160) { m.vy = -8.5; m.vx = Math.max(-4, Math.min(4, d / 45)); }
    if (c > 220 && c < 300 && c % (f < .5 ? 6 : 9) === 0) { tiro(J, m, -Math.PI / 2 + Math.sin(c / 9) * .95, 6.5, { g: .14, y: m.y + 4, cor: '#4ba8ff', r: 6 }); som('tiro'); }
    if (c === 310) { som('sino'); for (let k = 0; k < (f < .5 ? 16 : 11); k++) tiro(J, m, k / (f < .5 ? 16 : 11) * Math.PI * 2, 2.5, { cor: '#5fd3a0', nota: 1, vida: 200, parede: 1 }); if (J.monstros.length < 5) J.nascer(R() < .5 ? 'goteira' : 'rato', m.cx, m.y - 10); }
    mover(J.m, m);
  },
  chefe_rainha(J, m, d) {
    const f = m.vida / m.max, c = m.t % (f < .5 ? 300 : 400); m.dir = 1; const px = 232 * 16 + 8, chao = 95 * 16;
    if (c === 1) { m.some = 26; m.alvoX = px + (R() * 300 - 150); } if (m.some) { m.some--; if (m.some === 13) { m.x = m.alvoX - m.w / 2; m.y = chao - m.h; J.poeira(m.cx, m.cy, '#e0384c', 26); } }
    if (c === 60 || c === 110 || (f < .5 && c === 160)) { const a = ang(m, J.eu); for (let k = -3; k <= 3; k++) tiro(J, m, a + k * .17, 4.3, { cor: '#d8c9a0', espinho: 1 }); som('tiro'); }
    if (c === 190) { m.avisos = [-2, -1, 0, 1, 2].map(k => J.eu.cx + k * 54); som('chefe'); }
    if (m.avisos && c > 190 && c < 235 && c % 6 === 0) m.avisos.forEach(x => J.poeira(x, chao - 4, '#7fbf6a', 1));
    if (c === 236 && m.avisos) { for (const x of m.avisos) for (let k = 0; k < 5; k++) tiro(J, m, -Math.PI / 2, 5 + k * 1.1, { x, y: chao - 6, vida: 40, cor: '#3f6b38', espinho: 1, r: 7, parede: 1 }); m.avisos = null; J.treme = 7; }
    if (c === 270 && J.monstros.length < 6) J.nascer(f < .4 ? 'espinheiro_flor' : 'espinheiro', px + (R() * 260 - 130), chao);
    m.vx = m.vy = 0;
  },
  chefe_serpente(J, m, d, dist) {
    const c = m.t % 520, f = m.vida / m.max, v = m.e.vel * (f < .5 ? 1.45 : 1.15); const na = J.m.agua(m.cx / 16 | 0, m.cy / 16 | 0) > 2 && !J.m.solido(m.cx / 16 | 0, m.cy / 16 | 0);
    if (m.cy > MAR * 16 - 20) { const alvo = c < 200 ? { x: J.eu.x + Math.cos(m.t / 40) * 190, y: Math.max(J.eu.y + Math.sin(m.t / 40) * 120, MAR * 16 + 60), w: 0, h: 0 } : J.eu, a = ang(m, alvo), k = c > 260 && c < 330 ? .3 : .1, mv = c > 260 && c < 330 ? v * 2.3 : v; if (c === 260) som('chefe'); m.vx += Math.cos(a) * k; m.vy += Math.sin(a) * k; const n = Math.hypot(m.vx, m.vy); if (n > mv) { m.vx *= mv / n; m.vy *= mv / n; } } else m.vy += G * .6;
    m.x += m.vx; m.y += m.vy; m.x = Math.max(20, Math.min(138 * 16, m.x)); m.dir = Math.sign(m.vx) || 1;
    if (c > 380 && c < 470 && c % 18 === 0 && dist < 500) { tiro(J, m, ang(m, J.eu) + (R() - .5) * .3, 4.4, { cor: '#4ba8ff', r: 7 }); som('tiro'); } if (c === 480 && J.monstros.length < 6) J.nascer(R() < .5 ? 'medusa' : 'enguia', m.cx, m.cy);
    seguir(m, 15, 30); void na;
  },
  chefe_tabeliao(J, m, d) {
    const f = m.vida / m.max, fase = f > .66 ? 0 : f > .33 ? 1 : 2, c = m.t % (420 - fase * 60), cx = 452 * 16, y0 = 253 * 16; m.dir = Math.sign(d) || 1;
    m.vx += ((cx + Math.sin(m.t / 70) * 250 - m.cx) * .02 - m.vx) * .1; m.vy += ((y0 + Math.sin(m.t / 41) * 26 - m.cy) * .03 - m.vy) * .1; m.x += m.vx; m.y += m.vy;
    if (c > 30 && c < 130 && c % (13 - fase * 3) === 0) tiro(J, m, Math.PI / 2, 2.8, { x: cx + (R() * 2 - 1) * 350, y: 250 * 16 + 10, papel: 1, r: 7, cor: '#efe7d6', vida: 160 });
    if (c === 170 || (fase && c === 200) || (fase > 1 && c === 230)) { for (let k = 0, n = 12 + fase * 3; k < n; k++) tiro(J, m, k / n * Math.PI * 2 + m.t, 3, { cor: '#b28dff', vida: 210, parede: 1 }); som('magia'); }
    if (c === 260) { m.carimbo = J.eu.cx; som('chefe'); } if (m.carimbo && c > 260 && c < 300 && c % 5 === 0) for (let k = -2; k <= 2; k++) J.poeira(m.carimbo + k * 12, 263 * 16 - 4, '#ff6b6b', 1);
    if (c === 300 && m.carimbo) { for (let k = -2; k <= 2; k++) tiro(J, m, Math.PI / 2, 11, { x: m.carimbo + k * 14, y: 250 * 16 + 8, r: 9, cor: '#d2423e', dano: m.e.dano * 1.1, vida: 40 }); m.carimbo = 0; J.treme = 12; som('explode'); }
    if (c === 330 && J.monstros.length < 5) J.nascer(fase > 1 ? 'quebrajura' : 'semrosto', cx + (R() < .5 ? -260 : 260), 262 * 16);
  },
};
// Corpo de verme: cada segmento vai pra onde o da frente estava.
function seguir(m, n, passo) { m.seg ||= Array.from({ length: n }, () => [m.cx, m.cy]); let [px, py] = [m.cx, m.cy]; for (const s of m.seg) { const dx = px - s[0], dy = py - s[1], q = Math.hypot(dx, dy); if (q > passo) { s[0] += dx * (q - passo) / q; s[1] += dy * (q - passo) / q; } [px, py] = s; } }

export function atualizarMonstro(J, m) {
  m.t++; if (m.pisca) m.pisca--; if (J.congela && !(m.e.chefe && J.congela < 120)) return;
  if (m.preso) { m.preso--; m.vx = 0; m.vy = Math.min(m.vy + G, 6); if (!m.seg && !m.e.chefe) mover(J.m, m); return; }
  const d = J.eu.cx - m.cx, dist = Math.hypot(d, J.eu.cy - m.cy); if (m.tonto) { m.tonto--; if (!m.seg && !m.e.chefe) { m.vy = Math.min(m.vy + G * .6, 6); mover(J.m, m); m.vx *= .93; return; } }
  IA[m.e.ia](J, m, d, dist);
}
export { IA, livre, BLOCOS };
