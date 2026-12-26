// Arte: carrega os sprites da pasta 09 e desenha por código os blocos, paredes e ícones.
// Os blocos são desenhados aqui, e não em PNG, pra não depender de nenhum pacote de terceiros.
import IMAGENS from 'virtual:imagens';
import { BLOCOS, PAREDES } from './blocos.js';
import { ITENS } from './itens.js';
import { sorteio } from './mundo.js';

export const IMG = {}, T = 16;
export const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.imageSmoothingEnabled = false; return [c, x]; };
export const carregar = () => Promise.all(Object.entries(IMAGENS).map(([k, u]) => new Promise((ok, erro) => { const i = new Image(); i.onload = () => { IMG[k] = i; ok(); }; i.onerror = () => erro(new Error('imagem ' + k)); i.src = u; })));

const linha = (c, x0, y0, x1, y1, cor, e = 1) => { c.fillStyle = cor; const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1; for (let i = 0; i <= n; i++) c.fillRect(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), e, e); };
const R = (c, cor, x, y, w = 1, h = 1) => { c.fillStyle = cor; c.fillRect(x, y, w, h); };

const PINTA = {
  grao(c, [b, s, l], r) { R(c, b, 0, 0, 16, 16); for (let i = 0; i < 22; i++) R(c, r() < .55 ? s : l, r() * 16 | 0, r() * 16 | 0, r() < .3 ? 2 : 1, 1); },
  grama(c, k, r) { PINTA.grao(c, [k[0], k[1], k[0]], r); },
  pedra(c, [b, s, l], r) { R(c, b, 0, 0, 16, 16); for (let i = 0; i < 4; i++) { const x = r() * 13 | 0, y = r() * 13 | 0, w = 3 + r() * 5 | 0; R(c, l, x, y, w, 1); R(c, s, x, y + 3, w, 1); R(c, s, x + w, y + 1, 1, 2); } for (let i = 0; i < 6; i++) R(c, s, r() * 16 | 0, r() * 16 | 0); },
  laje(c, [b, s, l], r) { R(c, b, 0, 0, 16, 16); R(c, l, 0, 0, 16, 1); R(c, s, 0, 15, 16, 1); R(c, s, 15, 0, 1, 16); if (r() < .5) { R(c, s, 3 + r() * 9 | 0, 5 + r() * 6 | 0, 3, 1); } R(c, s, 2, 2); R(c, s, 13, 13); },
  tijolo(c, [b, s, l]) { R(c, s, 0, 0, 16, 16); for (let f = 0; f < 4; f++) for (let k = -1; k < 3; k++) { const x = k * 8 + (f % 2 ? 4 : 0); R(c, b, x, f * 4, 7, 3); R(c, l, x, f * 4, 7, 1); } },
  tabua(c, [b, s, l], r) { R(c, b, 0, 0, 16, 16); for (let f = 0; f < 3; f++) { R(c, s, 0, f * 5 + 4, 16, 1); R(c, l, 0, f * 5, 16, 1); R(c, s, 2 + r() * 11 | 0, f * 5 + 2, 3, 1); } R(c, s, 0, 15, 16, 1); },
  tronco(c, [b, s, l], r) { R(c, b, 4, 0, 8, 16); R(c, l, 5, 0, 2, 16); R(c, s, 10, 0, 2, 16); for (let i = 0; i < 4; i++) R(c, s, 5 + r() * 5 | 0, r() * 15 | 0, 1, 2); },
  folha(c, [b, s, l], r) { R(c, s, 0, 0, 16, 16); for (let i = 0; i < 16; i++) R(c, r() < .6 ? b : l, r() * 15 | 0, r() * 15 | 0, 3, 2); for (let i = 0; i < 9; i++) c.clearRect(r() < .5 ? 0 : 15, r() * 16 | 0, 1, 2); },
  cristalino(c, [b, s, l], r) { R(c, b, 0, 0, 16, 16); for (let i = 0; i < 3; i++) { const x = r() * 14 | 0, y = r() * 8 | 0; linha(c, x, y, x + 5, y + 7, l); linha(c, x + 1, y, x + 6, y + 7, s); } R(c, l, r() * 14 | 0, r() * 14 | 0, 2, 1); },
  minerio(c, [b, s, l], r) { PINTA.pedra(c, s === '#3a2620' ? BLOCOS.find(x => x.id === 'cinza').c : BLOCOS[3].c, r); for (let i = 0; i < 5; i++) { const x = 1 + r() * 11 | 0, y = 1 + r() * 11 | 0; R(c, '#1c2029', x, y, 4, 4); R(c, b, x, y, 3, 3); R(c, l, x, y, 1, 1); } },
  cristal(c, [b, s, l], r) { PINTA.pedra(c, BLOCOS[3].c, r); for (let i = 0; i < 3; i++) { const x = 2 + i * 4 + r() * 2 | 0, h = 5 + r() * 6 | 0; for (let k = 0; k < h; k++) R(c, k < 2 ? l : k % 5 === 4 ? s : b, x + (k >> 2), 14 - k, 3 - (k > h - 3 ? 1 : 0), 1); } },
  cano(c, [b, s, l]) { R(c, s, 0, 3, 16, 10); R(c, b, 0, 4, 16, 7); R(c, l, 0, 5, 16, 2); R(c, s, 0, 2, 2, 12); R(c, l, 0, 4, 1, 3); },
  brasa(c, [b, s, l], r) { R(c, s, 0, 0, 16, 16); for (let i = 0; i < 14; i++) R(c, r() < .7 ? b : l, r() * 14 | 0, r() * 15 | 0, 3, 1); },
  sucata(c, [b, s, l], r) { R(c, s, 0, 0, 16, 16); for (let i = 0; i < 7; i++) { const x = r() * 12 | 0, y = r() * 13 | 0; R(c, r() < .3 ? '#8a4a2e' : b, x, y, 5, 3); R(c, l, x, y, 5, 1); } },
  lanterna(c, [b, s, l]) { R(c, s, 5, 3, 6, 1); R(c, s, 7, 1, 2, 2); R(c, b, 5, 4, 6, 8); R(c, l, 7, 5, 2, 6); R(c, s, 4, 12, 8, 2); },
  bancada(c, [b, s, l]) { R(c, b, 0, 5, 16, 3); R(c, l, 0, 5, 16, 1); R(c, s, 1, 8, 3, 8); R(c, s, 12, 8, 3, 8); R(c, l, 5, 1, 2, 4); R(c, s, 4, 0, 4, 2); R(c, l, 10, 3, 5, 2); },
  forja(c, [b, s, l]) { R(c, s, 1, 2, 14, 14); R(c, b, 2, 3, 12, 12); R(c, '#1a0f0c', 4, 7, 8, 7); R(c, l, 5, 10, 6, 4); R(c, '#ffe1a0', 7, 11, 2, 3); R(c, b, 5, 0, 5, 3); },
  cartorio(c, [b, s, l]) { R(c, b, 0, 6, 16, 3); R(c, s, 1, 9, 14, 7); R(c, b, 3, 10, 4, 5); R(c, b, 9, 10, 4, 5); R(c, l, 3, 3, 6, 3); R(c, '#d2423e', 11, 3, 3, 3); R(c, l, 12, 1, 1, 2); },
  bau(c, [b, s, l]) { R(c, s, 1, 4, 14, 12); R(c, b, 2, 5, 12, 4); R(c, b, 2, 10, 12, 5); R(c, l, 7, 8, 2, 4); R(c, l, 1, 4, 14, 1); },
  porta(c, [b, s, l]) { R(c, s, 5, 0, 6, 16); R(c, b, 6, 0, 4, 16); R(c, l, 9, 7, 1, 2); },
  plataforma(c, [b, s, l]) { R(c, b, 0, 0, 16, 4); R(c, l, 0, 0, 16, 1); R(c, s, 0, 4, 16, 1); R(c, s, 7, 1, 1, 3); },
  cama(c, [b, s, l]) { R(c, '#634127', 0, 8, 1, 8); R(c, '#634127', 15, 6, 1, 10); R(c, b, 1, 9, 14, 4); R(c, l, 10, 7, 5, 3); R(c, s, 1, 13, 14, 1); },
  espinho(c, [b, s, l]) { for (const [x, h] of [[1, 9], [5, 14], [9, 11], [13, 8]]) { for (let k = 0; k < h; k++) R(c, k > h - 4 ? l : k % 3 ? b : s, x + (k > h / 2 ? 1 : 0), 15 - k, k > h - 4 ? 1 : 2, 1); } },
  letreiro(c, [b, s, l], r) { R(c, '#10151c', 2, 0, 12, 16); R(c, s, 2, 0, 1, 16); R(c, s, 13, 0, 1, 16); const g = r() * 3 | 0; R(c, b, 5, 3, 6, 2); if (g !== 1) R(c, b, 5, 3, 2, 10); if (g) R(c, b, 9, 3, 2, 10); R(c, b, 5, 7 + g, 6, 2); R(c, b, 5, 12, 6, 2); R(c, l, 5, 3, 6, 1); },
  bomba7(c, [b, s, l]) { R(c, s, 1, 12, 14, 4); R(c, b, 3, 3, 10, 10); R(c, l, 5, 5, 6, 5); R(c, s, 7, 6, 2, 3); },
  altar(c, [b, s, l]) { R(c, s, 0, 12, 16, 4); R(c, b, 1, 5, 14, 8); R(c, b, 3, 2, 10, 4); R(c, l, 6, 5, 4, 1); R(c, l, 7, 7, 2, 3); R(c, s, 2, 12, 12, 1); },
  selo(c, [b, s, l]) { R(c, s, 3, 5, 10, 10); R(c, b, 4, 4, 9, 10); R(c, s, 6, 7, 5, 4); R(c, l, 5, 5, 3, 1); R(c, b, 2, 8, 2, 4); R(c, b, 13, 9, 1, 3); },
  janela(c, [b, s, l], r) { R(c, s, 0, 0, 16, 16); R(c, r() < .62 ? l : b, 2, 2, 12, 12); R(c, s, 7, 2, 1, 12); R(c, s, 2, 8, 12, 1); },
};

export const atlas = { b: null, p: null, i: {} };
export function pintarBlocos() {
  const faz = lista => { const [cv, c] = tela(T * 4, T * lista.length); lista.forEach((b, i) => { if (!b.c) return; for (let v = 0; v < 4; v++) { const [q, x] = tela(16, 16); PINTA[b.t](x, b.c, sorteio(i * 97 + v * 13 + 5)); c.drawImage(q, v * T, i * T); } }); return cv; };
  atlas.b = faz(BLOCOS); atlas.p = faz(PAREDES);
  for (const it of Object.values(ITENS)) atlas.i[it.id] = icone(it);
}

// Ícones: cabo embaixo à esquerda, ponta em cima à direita, pra servir também de arma na mão.
const DES = {
  chave(c, k, s, l) { linha(c, 3, 12, 9, 6, '#7a5232', 2); R(c, k, 9, 2, 3, 5); R(c, k, 8, 5, 6, 2); R(c, k, 12, 3, 3, 3); R(c, l, 9, 2, 1, 4); R(c, s, 12, 5, 2, 1); },
  faca(c, k, s, l) { linha(c, 3, 12, 5, 10, '#7a5232', 2); linha(c, 6, 8, 11, 3, k, 3); linha(c, 7, 8, 12, 3, l); },
  espada(c, k, s, l) { linha(c, 2, 13, 4, 11, '#7a5232', 2); linha(c, 3, 8, 7, 12, s, 2); linha(c, 6, 8, 13, 1, k, 2); linha(c, 6, 8, 13, 1, l); },
  bastao(c, k, s, l) { linha(c, 2, 12, 12, 2, k, 3); linha(c, 3, 12, 12, 3, l); R(c, s, 11, 1, 4, 4); },
  cano(c, k, s, l) { linha(c, 2, 12, 10, 4, k, 2); R(c, k, 9, 1, 3, 4); R(c, k, 12, 4, 3, 3); R(c, l, 9, 1, 1, 3); },
  livro(c, k, s, l) { R(c, s, 3, 2, 10, 12); R(c, k, 4, 2, 9, 11); R(c, '#efe7d6', 5, 12, 8, 1); R(c, l, 6, 5, 5, 1); R(c, l, 6, 7, 4, 1); },
  funda(c, k, s, l) { linha(c, 4, 13, 8, 8, '#7a5232', 2); linha(c, 8, 8, 6, 3, '#7a5232', 2); linha(c, 8, 8, 13, 6, '#7a5232', 2); linha(c, 6, 3, 13, 6, k); R(c, l, 9, 3, 3, 3); },
  pistola(c, k, s, l) { linha(c, 4, 13, 6, 9, '#7a5232', 3); R(c, k, 4, 6, 11, 4); R(c, l, 4, 6, 11, 1); R(c, s, 13, 7, 2, 2); },
  besta(c, k, s, l) { linha(c, 2, 13, 11, 4, k, 2); linha(c, 5, 2, 13, 10, s, 2); linha(c, 5, 2, 7, 8, '#e9e5dc'); linha(c, 13, 10, 7, 8, '#e9e5dc'); },
  arco(c, k, s, l) { linha(c, 3, 2, 10, 3, k, 2); linha(c, 10, 3, 13, 6, k, 2); linha(c, 13, 6, 13, 13, k, 2); linha(c, 3, 3, 13, 13, '#e9e5dc'); R(c, l, 11, 4, 1, 1); },
  pena(c, k, s, l) { linha(c, 2, 13, 13, 2, s); for (let i = 0; i < 6; i++) { linha(c, 6 + i, 9 - i, 9 + i, 9 - i, k); } R(c, l, 11, 2, 3, 2); },
  colete(c, k, s, l) { R(c, k, 3, 3, 10, 11); c.clearRect(6, 2, 4, 3); R(c, s, 7, 6, 2, 8); R(c, l, 3, 3, 2, 9); R(c, s, 3, 12, 10, 1); },
  botas(c, k, s, l) { R(c, k, 3, 2, 4, 8); R(c, k, 3, 9, 7, 3); R(c, l, 3, 2, 1, 8); for (let i = 0; i < 4; i++) R(c, i % 2 ? '#c3ccd6' : s, 4, 12 + i * .7 | 0, 6, 1); },
  guarda(c, k, s, l) { R(c, k, 2, 5, 12, 3); R(c, k, 4, 3, 8, 2); R(c, l, 5, 3, 3, 1); R(c, '#7a5232', 7, 7, 1, 7); R(c, '#7a5232', 8, 13, 2, 1); c.clearRect(10, 5, 1, 2); },
  lampiao(c, k, s, l) { DESB.lanterna(c, k, s, l); }, botijao(c, k, s, l) { R(c, k, 5, 4, 6, 10); R(c, l, 6, 5, 1, 8); R(c, s, 6, 1, 4, 3); R(c, s, 5, 9, 6, 1); },
  luvas(c, k, s, l) { R(c, k, 4, 5, 8, 7); for (let i = 0; i < 4; i++) R(c, k, 4 + i * 2, 2 + (i === 0 ? 1 : 0), 1, 4); R(c, k, 11, 7, 3, 2); R(c, s, 4, 12, 8, 2); R(c, l, 5, 6, 1, 4); },
  lente(c, k, s, l) { R(c, s, 1, 5, 14, 6); R(c, k, 2, 6, 5, 4); R(c, k, 9, 6, 5, 4); R(c, l, 3, 6, 2, 1); R(c, l, 10, 6, 2, 1); },
  fita(c, k, s, l) { R(c, k, 2, 5, 12, 5); R(c, l, 7, 6, 2, 3); R(c, l, 6, 7, 4, 1); R(c, s, 2, 10, 3, 3); },
  selo(c, k, s, l) { PINTA.selo(c, [k, s, l]); }, tigela(c, k, s, l) { R(c, k, 2, 7, 12, 2); R(c, '#e9e5dc', 2, 9, 12, 2); R(c, '#e9e5dc', 4, 11, 8, 2); R(c, l, 5, 7, 2, 1); R(c, '#cfd5da', 5, 3, 1, 3); R(c, '#cfd5da', 9, 2, 1, 4); },
  kit(c, k, s, l) { R(c, k, 2, 4, 12, 10); R(c, s, 6, 2, 4, 2); R(c, '#d2423e', 7, 6, 2, 6); R(c, '#d2423e', 5, 8, 6, 2); },
  frasco(c, k, s, l) { R(c, '#c3ccd6', 6, 1, 4, 4); R(c, k, 4, 6, 8, 8); R(c, l, 5, 7, 2, 4); R(c, s, 4, 13, 8, 1); }, xicara(c, k, s, l) { R(c, '#e9e5dc', 3, 5, 8, 8); R(c, '#e9e5dc', 11, 7, 3, 1); R(c, '#e9e5dc', 13, 8, 1, 2); R(c, '#e9e5dc', 11, 10, 3, 1); R(c, k, 4, 5, 6, 2); },
  papel(c, k, s, l) { R(c, '#efe7d6', 3, 1, 10, 14); R(c, '#8a8272', 5, 4, 6, 1); R(c, '#8a8272', 5, 6, 5, 1); R(c, '#8a8272', 5, 8, 6, 1); R(c, k, 8, 10, 4, 4); }, envelope(c, k, s, l) { R(c, '#efe7d6', 1, 4, 14, 9); linha(c, 1, 4, 7, 9, '#a39a8c'); linha(c, 14, 4, 8, 9, '#a39a8c'); R(c, k, 6, 8, 4, 3); },
  gota(c, k, s, l) { R(c, k, 7, 2, 2, 3); R(c, k, 5, 5, 6, 3); R(c, k, 4, 8, 8, 5); R(c, k, 5, 13, 6, 1); R(c, l, 6, 8, 1, 3); }, po(c, k, s, l) { for (const [x, y] of [[4, 11], [7, 10], [10, 11], [6, 8], [9, 8], [8, 5], [5, 5], [11, 6]]) R(c, k, x, y, 2, 2); R(c, l, 8, 5); R(c, l, 6, 8); },
  barra(c, k, s, l) { R(c, s, 2, 7, 12, 6); R(c, k, 3, 6, 11, 5); R(c, l, 4, 5, 9, 2); }, saque(c, k, s, l) { R(c, k, 4, 5, 8, 8); R(c, k, 6, 3, 5, 2); R(c, l, 5, 6, 3, 2); R(c, s, 9, 10, 3, 3); R(c, s, 3, 8, 1, 3); }, reliquia(c, k, s, l) { R(c, '#7a4c12', 3, 3, 10, 10); R(c, '#f0b44c', 4, 4, 8, 8); R(c, k, 6, 6, 4, 4); R(c, l, 6, 6, 1, 1); },
};
const DESB = { lanterna: (c, k, s, l) => PINTA.lanterna(c, [k, s, l]) };
export const tom = (hex, f) => '#' + [1, 3, 5].map(i => Math.max(0, Math.min(255, Math.round(parseInt(hex.slice(i, i + 2), 16) * f + (f > 1 ? (f - 1) * 60 : 0)))).toString(16).padStart(2, '0')).join('');
function icone(it) {
  const [cv, c] = tela(16, 16);
  if (it.tipo === 'bloco') { const i = BLOCOS.findIndex(b => b.id === it.id); c.drawImage(atlas.b, 0, i * T, 16, 16, 1, 1, 14, 14); if (it.id === 'grama') return cv; }
  else if (it.tipo === 'parede') { const i = PAREDES.findIndex(b => b.id === it.par); c.drawImage(atlas.p, 0, i * T, 16, 16, 2, 2, 12, 12); }
  else { const [f, k] = it.i; DES[f](c, k, tom(k, .62), tom(k, 1.35)); }
  const d = c.getImageData(0, 0, 16, 16), a = d.data.slice(), cheio = (x, y) => x >= 0 && y >= 0 && x < 16 && y < 16 && a[(y * 16 + x) * 4 + 3] > 40;
  for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) if (!cheio(x, y) && (cheio(x + 1, y) || cheio(x - 1, y) || cheio(x, y + 1) || cheio(x, y - 1))) d.data.set([14, 19, 24, 255], (y * 16 + x) * 4);
  c.putImageData(d, 0, 0); return cv;
}
export const iconeUrl = id => (atlas.i[id].url ||= atlas.i[id].toDataURL());
