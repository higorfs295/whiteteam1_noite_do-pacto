// Luz por quadradinho, em três cores. Cada fonte entra com sua cor e quatro varreduras espalham,
// perdendo força mais rápido dentro de bloco sólido. O resultado vira uma imagem minúscula que o
// navegador amplia com suavização: daí o contorno macio sem custar nada.
import { BLOCOS, PAREDES } from './blocos.js';
import { LARG, ALT } from './mundo.js';
import { tela } from './arte.js';

let cv, cx, img, W = 0, H = 0, r, g, b, q;
export const MARGEM = 12;
export function iluminar(m, x0, y0, w, h, ceu, fontes, extra) {
  w += MARGEM * 2; h += MARGEM * 2; x0 -= MARGEM; y0 -= MARGEM;
  if (w !== W || h !== H) { W = w; H = h; [cv, cx] = tela(W, H); img = cx.createImageData(W, H); r = new Float32Array(W * H); g = new Float32Array(W * H); b = new Float32Array(W * H); q = new Float32Array(W * H); }
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const X = x0 + i, Y = y0 + j, k = j * W + i; let R = .05, G = .052, Bb = .07, d = .92;
    if (X >= 0 && X < LARG && Y < ALT) {
      if (Y < 0) { [R, G, Bb] = ceu; }
      else {
        const n = Y * LARG + X, f = BLOCOS[m.f[n]], p = PAREDES[m.p[n]];
        if (Y < m.topo[X] || (!f.s && !m.p[n])) { if (Y <= m.topo[X] + 1 || Y < 105) { [R, G, Bb] = ceu; } }
        if (f.s) d = .7; else if (m.a[n]) d = .87;
        if (Y < 105 && Y >= m.topo[X] && p.casa) { R = Math.max(R, ceu[0] * .34); G = Math.max(G, ceu[1] * .34); Bb = Math.max(Bb, ceu[2] * .36); }
        const l = f.l || (!f.s && p.l); if (l) { R = Math.max(R, l[0]); G = Math.max(G, l[1]); Bb = Math.max(Bb, l[2]); }
        if (extra && extra[m.f[n]]) { const e = extra[m.f[n]]; R = Math.max(R, e[0]); G = Math.max(G, e[1]); Bb = Math.max(Bb, e[2]); }
      }
    }
    r[k] = R; g[k] = G; b[k] = Bb; q[k] = d;
  }
  for (const [fx, fy, c] of fontes) { const i = (fx / 16 | 0) - x0, j = (fy / 16 | 0) - y0; if (i >= 0 && j >= 0 && i < W && j < H) { const k = j * W + i; r[k] = Math.max(r[k], c[0]); g[k] = Math.max(g[k], c[1]); b[k] = Math.max(b[k], c[2]); } }
  const passa = (k, n) => { const d = q[k]; let v = r[n] * d; if (v > r[k]) r[k] = v; v = g[n] * d; if (v > g[k]) g[k] = v; v = b[n] * d; if (v > b[k]) b[k] = v; };
  for (let z = 0; z < 2; z++) {
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const k = j * W + i; if (i) passa(k, k - 1); if (j) passa(k, k - W); }
    for (let j = H - 1; j >= 0; j--) for (let i = W - 1; i >= 0; i--) { const k = j * W + i; if (i < W - 1) passa(k, k + 1); if (j < H - 1) passa(k, k + W); }
  }
  const D = img.data; for (let k = 0, o = 0; k < W * H; k++, o += 4) { D[o] = Math.min(1, r[k] * 1.12) * 255; D[o + 1] = Math.min(1, g[k] * 1.12) * 255; D[o + 2] = Math.min(1, b[k] * 1.12) * 255; D[o + 3] = 255; }
  cx.putImageData(img, 0, 0);
  return { cv, W, H, x0, y0, em: (X, Y) => { const i = X - x0, j = Y - y0; if (i < 0 || j < 0 || i >= W || j >= H) return 0; const k = j * W + i; return Math.max(r[k], g[k], b[k]); } };
}
