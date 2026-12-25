// Entrada, laço de tempo fixo e gravação no navegador.
import { carregar, pintarBlocos } from './arte.js';
import { Jogo } from './jogo.js';
import { cam, preparar, ajustar, desenhar, mundoEm } from './desenho.js';
import * as UI from './painel.js';
import { ligar, ambiente, tocarMusica } from './som.js';
import { ESPECIES } from './especies.js';
import { LUGARES } from './mundo.js';

const CHAVE = 'noite-do-pacto-2d', { $ } = UI; let J = null, demo = null, acum = 0, antes = 0, mx = innerWidth / 2, my = innerHeight / 2, desdeSalvo = 0;
const ler = () => { try { const s = JSON.parse(localStorage.getItem(CHAVE)); return s?.versao ? s : null; } catch { return null; } };
function salvar(fala) { if (!J) return; try { localStorage.setItem(CHAVE, JSON.stringify(J.salvar())); if (fala) UI.aviso('Partida salva.'); } catch { UI.aviso('Não consegui salvar neste navegador. Use "Baixar a partida".'); } desdeSalvo = 0; }
function comecar(j, novo) { J = j; UI.tirarTitulo(); UI.ligarJogo(j); soltarTudo(); if (novo) { UI.faixa('Falta uma noite', 'Praça do Sino, Nova Aurora. O dia mal começou.'); salvar(); } }
UI.usarSinais({
  demo: q => { demo = new Jogo(q, 412); demo.t = 43200 * 19.6 / 24 | 0; demo.aparecer = () => {}; demo.eu.x = 442 * 16; demo.inp.x = demo.eu.cx; demo.inp.y = demo.eu.cy; },
  novo: q => { ligar(); if (ler() && !confirm('Começar de novo apaga a partida salva neste navegador. Tudo bem?')) return; comecar(new Jogo(q, Math.random() * 2 ** 32 >>> 0), true); },
  continuar: () => { ligar(); try { comecar(Jogo.abrir(ler())); } catch (e) { UI.titulo(null, e.message); } }, abrir: s => { ligar(); comecar(Jogo.abrir(s)); salvar(); }, salvar,
  arquivo: () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(J.salvar())], { type: 'application/json' })); a.download = `noite-do-pacto-${J.eu.id}-dia-${J.dia}.json`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); },
  titulo: () => UI.titulo(ler()),
  sair: () => { salvar(); J = null; UI.titulo(ler()); },
});

// ------------------------------------------------------------- teclado, mouse e toque
const MAPA = { KeyA: 'esq', ArrowLeft: 'esq', KeyD: 'dir', ArrowRight: 'dir', KeyS: 'baixo', ArrowDown: 'baixo', KeyW: 'cima', ArrowUp: 'cima', Space: 'cima' };
const soltarTudo = () => { if (J) for (const k of ['esq', 'dir', 'cima', 'baixo', 'usa', 'shift']) J.inp[k] = 0; };
const PAINEIS = { KeyE: 'inv', Tab: 'inv', KeyI: 'inv', KeyJ: 'mis', KeyB: 'bes', KeyM: 'map', Escape: 'pausa', KeyP: 'pausa' };
addEventListener('keydown', e => {
  if (!J || /INPUT|TEXTAREA/.test(e.target.tagName) && e.target.type !== 'checkbox') return; ligar();
  if (UI.aberto) { if (e.code === 'Escape' || (PAINEIS[e.code] === UI.aberto && e.code !== 'Tab') || (UI.aberto === 'fala' && e.code === 'KeyF')) { e.preventDefault(); UI.fechar(); } else if (PAINEIS[e.code] && e.code !== 'Tab' && UI.aberto !== 'final' && UI.aberto !== 'fala') { UI.fechar(); UI.abrir(PAINEIS[e.code]); } return; }
  if (PAINEIS[e.code]) { e.preventDefault(); if (!e.repeat) { soltarTudo(); UI.abrir(PAINEIS[e.code]); } return; }
  const k = MAPA[e.code]; if (k) { e.preventDefault(); if (k === 'cima' && !e.repeat) J.inp.pulo = 1; J.inp[k] = 1; return; } if (e.key === 'Shift') J.inp.shift = 1; if (e.repeat) return;
  if (e.code === 'KeyF') J.interagir(); if (e.code === 'KeyQ') J.habilidade(); if (/^Digit\d$/.test(e.code)) J.eu.sel = (+e.code[5] + 9) % 10;
});
addEventListener('keyup', e => { if (!J) return; const k = MAPA[e.code]; if (k) J.inp[k] = 0; if (e.key === 'Shift') J.inp.shift = 0; });
addEventListener('blur', () => { soltarTudo(); salvar(); }); document.addEventListener('visibilitychange', () => { if (document.hidden) { soltarTudo(); salvar(); } });
const tela = $('#tela'); tela.addEventListener('pointermove', e => { mx = e.clientX; my = e.clientY; });
tela.addEventListener('pointerdown', e => { ligar(); mx = e.clientX; my = e.clientY; if (e.pointerType === 'touch') $('#toque').hidden = false; if (!J || UI.aberto) return; if (e.button === 2) return J.interagir(); if (e.button === 0) { mirar(); J.inp.usa = 1; tela.setPointerCapture(e.pointerId); } });
for (const v of ['pointerup', 'pointercancel']) tela.addEventListener(v, () => { if (J) J.inp.usa = 0; }); tela.addEventListener('contextmenu', e => e.preventDefault());
addEventListener('wheel', e => { if (J && !UI.aberto) J.eu.sel = (J.eu.sel + (e.deltaY > 0 ? 1 : 9)) % 10; }, { passive: true });
$('#cinto').addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (b) { J.eu.sel = +b.dataset.c; b.blur(); } }); $('#menu').addEventListener('click', e => { const p = e.target.dataset.p; if (p) { ligar(); soltarTudo(); UI.abrir(p); } }); $('#hab').addEventListener('click', e => { J?.habilidade(); e.currentTarget.blur(); });
if (matchMedia('(pointer:coarse)').matches) $('#toque').hidden = false;
for (const b of document.querySelectorAll('[data-t]')) { const k = b.dataset.t; b.addEventListener('pointerdown', e => { e.preventDefault(); ligar(); if (!J || UI.aberto) return; if (k === 'f') J.interagir(); else if (k === 'q') J.habilidade(); else if (k === 'pulo') { J.inp.pulo = J.inp.cima = 1; } else J.inp[k] = 1; }); for (const v of ['pointerup', 'pointerleave', 'pointercancel']) b.addEventListener(v, () => { if (J) J.inp[k === 'pulo' ? 'cima' : k] = 0; }); }
addEventListener('resize', ajustar);
const mirar = () => { [J.inp.x, J.inp.y] = mundoEm(mx, my); };

// ------------------------------------------------------------- laço: regras a 60 por segundo, desenho quando der
function quadro(t) {
  requestAnimationFrame(quadro); const dt = Math.min(100, t - antes); antes = t; const j = J || demo; if (!j) return;
  if (!UI.aberto || (!J && demo)) { acum += dt; let n = 0; while (acum >= 1000 / 60 && n++ < 6) { acum -= 1000 / 60; if (J) mirar(); j.atualizar(); if (UI.aberto && J) { acum = 0; break; } } if (n > 6) acum = 0; if (J && (desdeSalvo += dt) > 60000) salvar(); }
  $('#toque').style.visibility = UI.aberto || !J ? 'hidden' : 'visible'; desenhar(j); if (J) { UI.hud(); ambiente(J.bioma(), !!J.chefe); if (!UI.aberto) tocarMusica(); }
}
carregar().then(() => Promise.all(['16px Pixelify', '12px Silkscreen', '16px Atkinson'].map(f => document.fonts.load(f)))).then(() => { pintarBlocos(); preparar(tela); UI.titulo(ler()); requestAnimationFrame(quadro); }).catch(e => { document.body.textContent = 'Não deu pra abrir o jogo: ' + e.message; });
// Porta dos testes de navegador (testes/navegador.cjs). Não muda nada pra quem joga.
Object.defineProperty(window, '__jogo', { get: () => ({ J, demo, UI, cam, Jogo, ESPECIES, LUGARES, comecar, salvar }) });
