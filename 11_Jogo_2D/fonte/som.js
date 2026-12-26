// Som sintetizado na hora, sem arquivo de áudio. A "música da bomba" é uma melodia curta que volta em vários pontos.
let ac, mestre, musica, ligado = true, passo = 0, prox = 0, clima = 'cidade', chefe = false;
export const ligar = () => { if (ac) { ac.resume(); return; } try { ac = new (window.AudioContext || window.webkitAudioContext)(); mestre = ac.createGain(); mestre.gain.value = ligado ? .5 : 0; mestre.connect(ac.destination); musica = ac.createGain(); musica.gain.value = .32; musica.connect(mestre); prox = ac.currentTime + .1; } catch { ac = null; } };
export const mudo = v => { if (v !== undefined) { ligado = !v; if (mestre) mestre.gain.value = ligado ? .5 : 0; } return !ligado; };
function nota(f, t, d, tipo = 'square', v = .12, saida = mestre, desce = 0) { const o = ac.createOscillator(), g = ac.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t); if (desce) o.frequency.exponentialRampToValueAtTime(Math.max(30, f * desce), t + d); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .008); g.gain.exponentialRampToValueAtTime(.0008, t + d); o.connect(g); g.connect(saida); o.start(t); o.stop(t + d + .02); }
let bufRuido; function chiado(t, d, v, corte) { if (!bufRuido) { bufRuido = ac.createBuffer(1, ac.sampleRate * .5, ac.sampleRate); const x = bufRuido.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = Math.random() * 2 - 1; } const s = ac.createBufferSource(), g = ac.createGain(), f = ac.createBiquadFilter(); s.buffer = bufRuido; f.type = 'lowpass'; f.frequency.value = corte; g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); s.connect(f); f.connect(g); g.connect(mestre); s.start(t, Math.random() * .3, d); }
const FX = {
  bate: t => { chiado(t, .06, .22, 1600); nota(150, t, .05, 'square', .05); }, quebra: t => { chiado(t, .13, .3, 1100); nota(110, t, .09, 'triangle', .12, mestre, .5); }, poe: t => nota(210, t, .07, 'triangle', .18, mestre, .8),
  corte: t => chiado(t, .1, .14, 4200), tiro: t => { nota(620, t, .1, 'square', .07, mestre, .4); chiado(t, .05, .1, 3000); }, magia: t => { nota(880, t, .22, 'sine', .14, mestre, 1.5); nota(1320, t + .05, .2, 'sine', .08); }, acerto: t => { chiado(t, .07, .25, 2200); nota(260, t, .08, 'square', .07, mestre, .5); },
  morre: t => { nota(330, t, .22, 'square', .08, mestre, .3); chiado(t, .18, .16, 1300); }, dor: t => { nota(190, t, .16, 'sawtooth', .12, mestre, .6); }, pega: t => nota(990, t, .06, 'square', .035), faz: t => [523, 659, 784].forEach((f, i) => nota(f, t + i * .06, .12, 'triangle', .13)),
  sino: t => { nota(196, t, 2.6, 'sine', .26); nota(392.5, t, 1.8, 'sine', .11); nota(587, t, 1.2, 'sine', .06); }, chefe: t => { nota(65, t, 1.5, 'sawtooth', .2, mestre, .7); chiado(t, 1, .22, 500); }, explode: t => { chiado(t, .45, .5, 700); nota(80, t, .4, 'triangle', .25, mestre, .4); }, cura: t => [440, 554, 659].forEach((f, i) => nota(f, t + i * .07, .2, 'sine', .11)), pulo: t => nota(280, t, .08, 'triangle', .06, mestre, 1.5), fala: t => nota(300 + Math.random() * 120, t, .04, 'square', .03), vence: t => [392, 494, 587, 784, 988].forEach((f, i) => nota(f, t + i * .13, .5, 'triangle', .16)),
};
const ult = {};
export function toca(n) { if (!ac || !ligado) return; const t = ac.currentTime; if (t - (ult[n] || 0) < .035) return; ult[n] = t; FX[n](t); }
// A Primeira Cláusula, do jeito que a bomba canta: sete notas e a última em aberto.
export const CLAUSULA = [57, 60, 64, 62, 60, 67, 65];
const MODO = { cidade: [57, [0, 3, 7, 10, 12]], canal: [55, [0, 3, 7, 10, 12]], espinhal: [52, [0, 1, 5, 7, 12]], micelio: [60, [0, 2, 5, 7, 9]], mar: [53, [0, 4, 7, 9, 12]], ancoras: [53, [0, 4, 7, 9, 12]], fossa: [45, [0, 3, 6, 10, 12]], nucleo: [40, [0, 1, 6, 7, 12]], sal: [59, [0, 2, 3, 7, 12]], geleira: [64, [0, 2, 7, 9, 14]], prata: [62, [0, 4, 7, 11, 14]], ferro: [50, [0, 3, 5, 7, 10]], semnome: [56, [0, 0, 7, 7, 12]], subsolo: [48, [0, 3, 5, 7, 10]] };
export const ambiente = (b, ch) => { clima = b; chefe = ch; };
export function tocarMusica() {
  if (!ac || !ligado || ac.state !== 'running') return; if (prox < ac.currentTime - .5) prox = ac.currentTime + .05;
  while (prox < ac.currentTime + .25) {
    const [base, esc] = MODO[clima] || MODO.cidade, hz = n => 440 * 2 ** ((n - 69) / 12), p = passo++, dur = chefe ? .15 : .3;
    if (p % 8 === 0) nota(hz(base - 24 + (p % 32 >= 16 ? 5 : 0)), prox, dur * 7, 'triangle', .22, musica);
    if (chefe) { nota(hz(base - 12 + [0, 0, 3, 0, 6, 0, 5, 3][p % 8]), prox, .13, 'sawtooth', .07, musica); if (p % 4 === 2) chiado(prox, .06, .05, 5000); }
    if (Math.sin(p * 12.9898) * 43758.5 % 1 > (chefe ? -.2 : .1)) nota(hz(base + esc[Math.abs(Math.floor(Math.sin(p * 7.7) * 99)) % 5] + (p % 16 > 11 ? 12 : 0)), prox, dur * 2.2, chefe ? 'square' : 'sine', chefe ? .05 : .11, musica);
    if (p % 128 < 14 && p % 2 === 0) nota(hz(CLAUSULA[(p % 128) / 2] + (base - 57)), prox, dur * 3.5, 'triangle', .1, musica);
    prox += dur;
  }
}
