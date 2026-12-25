// Colisão de caixa contra a grade. x,y são o canto de cima à esquerda, em pixels.
import { BLOCOS } from './blocos.js';
export const G = .38;
const trava = (m, e, x, y) => { const d = BLOCOS[m.bloco(x, y)]; return d.s === 1 || (d.barra && e.mon); };
export const livre = (m, e, x, y) => { for (let j = Math.floor(y / 16); j <= Math.floor((y + e.h - .01) / 16); j++) for (let i = Math.floor(x / 16); i <= Math.floor((x + e.w - .01) / 16); i++) if (trava(m, e, i, j)) return false; return true; };

export function mover(m, e) {
  e.bateuX = 0; const antes = e.chao; e.chao = false; e.teto = false;
  if (e.vx) {                                                                    // lados, com degrau de 1 bloco
    const nx = e.x + e.vx;
    if (livre(m, e, nx, e.y)) e.x = nx;
    else if (e.sobe && antes && livre(m, e, e.x, e.y - 16) && livre(m, e, nx, e.y - 16)) { e.y -= 16; e.x = nx; e.degrau = 16; }
    else { const d = Math.sign(e.vx); while (livre(m, e, e.x + d, e.y) && Math.abs(nx - e.x) > 1) e.x += d; e.bateuX = d; e.vx = 0; }
  }
  const ny = e.y + e.vy;                                                         // cima e baixo
  if (e.vy >= 0) {
    const pe = e.y + e.h, np = ny + e.h; let para = null;
    for (let j = Math.floor(pe / 16); j <= Math.floor(np / 16) && para === null; j++) for (let i = Math.floor(e.x / 16); i <= Math.floor((e.x + e.w - .01) / 16); i++) {
      if (j * 16 < pe - .01) { if (trava(m, e, i, j)) para = j * 16; continue; }
      if (trava(m, e, i, j) || (BLOCOS[m.bloco(i, j)].plat && !e.desce && pe <= j * 16 + .5)) para = j * 16;
    }
    if (para !== null && para <= np) { e.y = para - e.h; e.vy = 0; e.chao = true; } else e.y = ny;
  } else if (livre(m, e, e.x, ny)) e.y = ny;
  else { while (livre(m, e, e.x, e.y - 1) && e.y - 1 > ny) e.y -= 1; e.vy = 0; e.teto = true; }
  const cx = Math.floor((e.x + e.w / 2) / 16), cy = Math.floor((e.y + e.h * .55) / 16); e.agua = m.agua(cx, cy) > 3;
}
export const toca = (a, b) => a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
export function ve(m, x0, y0, x1, y1) { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 8); for (let i = 1; i < n; i++) if (m.solido(Math.floor((x0 + (x1 - x0) * i / n) / 16), Math.floor((y0 + (y1 - y0) * i / n) / 16))) return false; return true; }
