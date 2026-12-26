// Estado e regras do jogo. Não toca na tela: `desenho.js` lê daqui, `painel.js` conversa por eventos (J.avisa).
import { Mundo, LUGARES, LARG, ALT, NUCLEO, MAR } from './mundo.js';
import { B, P, BLOCOS, PAREDES } from './blocos.js';
import { ITENS, Inventario } from './itens.js';
import { GENTE, FALAS, PEDIDOS, CAMINHO } from './gente.js';
import { ESPECIES, candidatos, danoEm } from './especies.js';
import { Monstro, atualizarMonstro } from './monstros.js';
import { mover, livre, toca, ve, G } from './fisica.js';
import { toca as som } from './som.js';

const R = Math.random;
export const DIA = 43200, VERSAO = 1;                                       // 12 minutos por dia
export const horas = t => (t % DIA) / DIA * 24;
export const noite = t => { const h = horas(t); return h >= 19 || h < 5; };
export const CASA_DE = { corvina: 5, doc: 6, bene: 7, ysolde: 8, ivone: 9, tiao: 10, lirio: 3 };

class Jogador {
  constructor(id) {
    Object.assign(this, { id, g: GENTE[id], w: 12, h: 30, vx: 0, vy: 0, dir: 1, sobe: true, inv: new Inventario(), sel: 0, vidaMax: GENTE[id].vida, tintaMax: GENTE[id].tinta, imune: 0, usando: 0, espera: 0, ar: 600, semDor: 999, passo: 0, pulos: 0, degrau: 0, mina: null, pressa: 0, visao: 0, broca: 0, ferroT: 0, frio: 0, rastro: [], morto: 0, fome: 0 });
    this.vida = this.vidaMax; this.tinta = this.tintaMax;
  }
  get cx() { return this.x + this.w / 2; } get cy() { return this.y + this.h / 2; }
  get mao() { const c = this.inv.v[this.sel]; return c && ITENS[c[0]]; }
  get def() { return this.g.def + (this.inv.arm ? ITENS[this.inv.arm].def : 0); }
}

export class Jogo {
  constructor(id, semente) {
    this.m = new Mundo(semente); this.eu = new Jogador(id); this.monstros = []; this.projeteis = []; this.soltos = []; this.part = []; this.nums = [];
    this.t = DIA * 7 / 24 | 0; this.tick = 0; this.chefes = {}; this.marcos = {}; this.mortes = {}; this.pedidos = {}; this.casa = null; this.fim = null; this.congela = 0; this.treme = 0; this.noites = 0; this.evento = false; this.avisa = () => {};
    this.inp = { esq: 0, dir: 0, cima: 0, baixo: 0, pulo: 0, usa: 0, shift: 0, x: 0, y: 0 };
    const inv = this.eu.inv; for (const k of this.eu.g.kit) inv.por(k); inv.por('chave_sucata'); inv.por('lanterna', 12); inv.por('caldo', 3); inv.por('gotas', 30);
    this.povoar(); this.renasce();
  }
  get noite() { return noite(this.t); }
  get dia() { return Math.floor(this.t / DIA) + 1; }
  get fase() { return this.fim ? 4 : ['bomba', 'rainha', 'leviata'].filter(c => this.chefes[c]).length; }
  get chefe() { return this.monstros.find(m => m.e.chefe); }
  bioma() { return this.m.bioma(this.eu.cx / 16, this.eu.cy / 16); }
  povoar() {
    this.gente = Object.entries(CASA_DE).filter(([k]) => k !== this.eu.id).map(([id, c]) => { const k = this.m.casas[c]; return { id, x: k.cx * 16, y: (k.chao + 1) * 16 - 32, w: 12, h: 32, vx: 0, vy: 0, dir: 1, sobe: true, x0: (k.x0 + 2) * 16, x1: (k.x1 - 1) * 16, passo: 0, quer: 0, t: R() * 200 | 0 }; });
    if (this.fim?.qual === 'nome') this.gente.push({ id: 'oco', x: 452 * 16, y: 96 * 16 - 32, w: 12, h: 32, vx: 0, vy: 0, dir: 1, x0: 444 * 16, x1: 460 * 16, passo: 0, quer: 0, t: 0 });
  }
  renasce() { const e = this.eu, [x, y] = this.casa || LUGARES.praca; e.x = x * 16 + 2; e.y = (y + 1) * 16 - e.h; e.vx = e.vy = 0; e.vida = e.vidaMax; e.tinta = e.tintaMax; e.morto = 0; e.imune = 120; e.ar = 600; e.rastro = []; }

  // ------------------------------------------------------------- um quadro
  atualizar() {
    this.tick++; this.t++; if (this.congela) this.congela--; if (this.treme) this.treme--;
    this.relogio(); const e = this.eu;
    if (e.morto) { if (--e.morto === 0) this.renasce(); } else { this.andar(); this.agir(); }
    if (this.tick % 4 === 0) { const x = e.cx / 16 | 0, y = e.cy / 16 | 0; this.m.escorrer(x - 60, y - 40, x + 60, y + 40); }
    if (!e.morto) this.aparecer();
    for (const m of this.monstros) { atualizarMonstro(this, m); this.encostar(m); const d = Math.hypot(m.cx - e.cx, m.cy - e.cy); if (!m.e.chefe && (d > 1300 || (d > 700 && R() < .004))) m.fora = 1; if (m.e.chefe && (e.morto === 1 || d > 2600)) { m.fora = 1; this.avisa('aviso', `${m.e.nome} voltou pro lugar.`); } }
    this.voar(); this.catar(); this.vizinhos();
    this.monstros = this.monstros.filter(m => !m.fora && m.vida > 0);
    for (const p of this.part) { p.x += p.vx; p.y += p.vy; p.vy += p.g; p.v--; } this.part = this.part.filter(p => p.v > 0); if (this.part.length > 400) this.part.splice(0, this.part.length - 400);
    for (const n of this.nums) { n.y -= .5; n.v--; } this.nums = this.nums.filter(n => n.v > 0);
    if (this.tick % 30 === 0) this.missoes();
  }
  relogio() {
    const h = horas(this.t), a = horas(this.t - 1);
    if (a < 19 && h >= 19) { this.evento = this.dia % 3 === 0 && this.fim?.qual !== 'vencer'; if (this.evento) { som('sino'); this.avisa('faixa', ['Noite do Pacto', 'Doze badaladas. Fique de pé até amanhecer.']); } }
    if (a < 5 && h >= 5) { if (this.evento) { this.evento = false; this.noites++; this.dar('pagina', 3); this.dar('gotas', 60 + this.fase * 40); this.avisa('faixa', ['Amanheceu', 'A Corte de Prata registrou sua presença: 3 páginas do livro.']); som('vence'); } }
    if (this.evento && this.tick % 3600 === 0) som('sino');
  }

  // ------------------------------------------------------------- movimento
  andar() {
    const e = this.eu, i = this.inp, m = this.m, g = e.g, pressa = (e.pressa ? 1.25 : 1) * (e.frio ? .6 : 1); if (e.pressa) e.pressa--; if (e.frio) e.frio--; if (e.imune) e.imune--; if (e.espera) e.espera--; if (e.visao) e.visao--; if (e.broca) e.broca--; if (e.degrau > 0) e.degrau = Math.max(0, e.degrau - 3);
    const alvo = (i.dir - i.esq) * 2.55 * g.vel * pressa * (e.agua ? (e.inv.efeito('mergulho') ? .95 : .62) : 1);
    e.vx += (alvo - e.vx) * (e.chao ? .28 : .16); if (Math.abs(e.vx) < .05) e.vx = 0; if (!e.usando && i.dir !== i.esq) e.dir = i.dir ? 1 : -1;
    e.desce = i.baixo; const fada = g.povo === 'fada', planador = fada ? 1.15 : g.povo === 'trocado' ? 2.1 : e.inv.efeito('plana') ? 1.7 : 0;
    if (e.agua) { e.vy = Math.min(e.vy + .13, 2.2); if (i.cima && this.tick % 3 === 0) e.vy = Math.max(e.vy - .85, e.inv.efeito('mergulho') ? -3.6 : -2.6); if (i.cima && !m.agua(e.cx / 16 | 0, (e.y - 6) / 16 | 0)) e.vy = Math.min(e.vy, -5.6); e.pulos = 0; e.queda = 0; }
    else {
      if (e.chao) { e.pulos = 0; e.coiote = 7; } else if (e.coiote) e.coiote--;
      if (i.pulo) { if (e.coiote) { e.vy = -7.7; e.coiote = 0; som('pulo'); } else if (!e.pulos && e.inv.efeito('pulo2')) { e.vy = -7.2; e.pulos = 1; som('pulo'); this.poeira(e.cx, e.y + e.h, '#e9e5dc', 6); } }
      if (e.vy < 0 && !i.cima) e.vy += .32; e.vy = Math.min(e.vy + G, 10.5);
      if (planador && i.cima && e.vy > planador) { e.vy += (planador - e.vy) * .3; e.planando = 1; e.queda = 0; } else e.planando = 0;
    }
    i.pulo = 0; const vyAntes = e.vy, noAr = !e.chao; if (e.vy > 0) e.queda = (e.queda || 0) + e.vy;
    mover(m, e); e.x = Math.max(16, Math.min(LARG * 16 - 32, e.x));
    if (e.chao) { if (noAr && e.queda > 16 * 13 && !fada && vyAntes > 8) this.machucar(Math.round((e.queda - 16 * 13) / 5), 'a queda', 0, true); e.queda = 0; }
    if (e.chao && Math.abs(e.vx) > .3) e.passo += Math.abs(e.vx) / 14; else if (e.chao) e.passo = 0;
    // fôlego, blocos que queimam, ferro na mão de fada, recuperação
    const boca = m.agua(e.cx / 16 | 0, (e.y + 7) / 16 | 0) > 4; if (boca && !e.inv.efeito('mergulho')) { if (e.ar > 0) e.ar--; else if (this.tick % 40 === 0) this.machucar(8, 'a água', 0, true); } else e.ar = Math.min(600, e.ar + 6);
    for (let y = e.y / 16 | 0; y <= (e.y + e.h + 1) / 16 | 0; y++) for (let x = e.x / 16 | 0; x <= (e.x + e.w) / 16 | 0; x++) { const d = m.def(x, y); if (d.dano && !(d.id === 'brasa' && e.inv.efeito('brasa')) && !e.imune) this.machucar(d.dano + 6, d.id === 'brasa' ? 'a tinta em brasa' : 'um espinho', 0, true); }
    const ferro = e.mao?.ferro || (e.inv.arm && ITENS[e.inv.arm].ferro); e.queima = fada && ferro && !e.inv.efeito('luvas'); if (e.queima && ++e.ferroT % 60 === 0) { this.machucar(2, 'o ferro', 0, true, true); if (e.ferroT % 600 === 60) this.avisa('aviso', 'Ferro queima fada. Procure luvas de couro, ou use vidro-néon.'); }
    e.semDor++; const reg = e.inv.valor('regen'); if (e.semDor > 300 && this.tick % Math.round(26 / reg) === 0) e.vida = Math.min(e.vidaMax, e.vida + 1); if (this.tick % Math.round(13 / e.inv.valor('tinta') / (this.fim?.qual === 'renovar' ? 1.5 : 1)) === 0) e.tinta = Math.min(e.tintaMax, e.tinta + 1);
    if (this.tick % 10 === 0) { e.rastro.push([e.x, e.y, e.vida]); if (e.rastro.length > 30) e.rastro.shift(); }
  }

  // ------------------------------------------------------- usar o que segura
  get alvo() { return [Math.floor(this.inp.x / 16), Math.floor(this.inp.y / 16)]; }
  alcance(x, y) { return Math.hypot(x * 16 + 8 - this.eu.cx, y * 16 + 8 - this.eu.cy) < 92; }
  agir() {
    const e = this.eu, i = this.inp, it = e.mao; if (e.usando) { e.usando--; if (e.golpe) this.golpear(); }
    if (!i.usa) { e.mina = null; e.solta = 1; return; } if (!it) return;
    if (e.usando <= 0 || it.tipo === 'bloco') e.dir = i.x >= e.cx ? 1 : -1;
    const pressa = e.pressa ? .8 : 1;
    switch (it.tipo) {
      case 'ferramenta': if (!e.usando) { this.balanco(it, 18, 30); som('corte'); } this.minerar(it); break;
      case 'corte': if (!e.usando) { this.balanco(it, it.tempo * pressa | 0, it.alc); som('corte'); } break;
      case 'tiro': if (!e.usando) { e.usando = e.total = it.tempo * pressa | 0; const a = Math.atan2(i.y - e.cy, i.x - e.cx); this.projeteis.push({ x: e.cx + Math.cos(a) * 12, y: e.cy - 3 + Math.sin(a) * 12, vx: Math.cos(a) * it.velo, vy: Math.sin(a) * it.velo, g: it.forma === 'agua' ? .1 : .035, r: 4, dano: it.dano * (e.g.tiro || 1), el: it.el, de: 'eu', vida: 110, cor: it.i[1], fura: it.fura || 0, explode: it.explode }); som('tiro'); } break;
      case 'clausula': if (!e.usando) this.clausula(it); break;
      case 'bloco': if (this.tick % 6 === 0 || e.solta) this.construir(it); break;
      case 'parede': { const [x, y] = this.alvo; const n = P[it.par]; if (this.alcance(x, y) && this.m.dentro(x, y) && !this.m.solido(x, y) && this.m.parede(x, y) !== n && this.apoio(x, y)) { this.m.p[this.m.i(x, y)] = n; this.m.acharTopo(x); e.inv.tira(it.id); som('poe'); } break; }
      default: if (e.solta && !e.usando) this.consumir(it);
    } e.solta = 0;
  }
  balanco(it, tempo, alc) { const e = this.eu; e.usando = e.total = Math.max(8, tempo); e.golpe = { it, alc, foi: new Set() }; }
  golpear() {
    const e = this.eu, { it, alc, foi } = e.golpe; if (e.usando <= 0) { e.golpe = null; return; }
    const cx = { x: e.dir > 0 ? e.cx - 4 : e.cx - alc, y: e.y - 14, w: alc + 4, h: e.h + 22 };
    for (const m of this.monstros) if (!foi.has(m)) { const onde = this.pega(m, cx); if (onde) { foi.add(m); this.ferir(m, it.dano, it.el, e.dir * 3.4, false, onde); } }
    if (it.tipo === 'corte') for (const p of this.projeteis) if (p.de === 'mon' && !p.parede && toca({ x: p.x - 4, y: p.y - 4, w: 8, h: 8 }, cx) && p.papel) p.vida = 0;
  }
  pega(m, r) { if (toca(m, r)) return 'corpo'; if (m.seg) for (let k = 0; k < m.seg.length; k++) { const s = m.seg[k]; if (toca({ x: s[0] - 9, y: s[1] - 9, w: 18, h: 18 }, r)) return k === m.seg.length - 1 ? 'cauda' : 'corpo'; } return ''; }
  ferir(m, dano, el, kb = 0, cru = false, onde = 'corpo') {
    if (m.vida <= 0) return; const e = this.eu; let v = dano * (cru ? 1 : e.g.dano * (.9 + R() * .2)), forte = false;
    if (!cru) { if (el && m.e.fraco === el) { v *= 2; forte = true; } else if (el === 'ferro' && ['recibo', 'mariposa', 'quebrajura', 'semrosto'].includes(m.e.base)) { v *= 1.4; forte = true; } if (onde === 'cauda' && m.e.base === 'verme') { v *= 2; forte = true; } if (R() < .05 * (e.g.sorte || 1)) { v *= 1.8; forte = true; } v = danoEm(v, m.e.def); if (el === 'som' && m.e.base === 'rato') m.tonto = 60; }
    v = Math.round(v); m.vida -= v; m.pisca = 7; m.visto = 240; this.nums.push({ x: m.cx + R() * 12 - 6, y: m.y - 4, v: 45, s: v, c: cru ? '#9fb0bd' : forte ? '#ffd37a' : '#ffffff' }); som('acerto');
    if (kb && !m.e.chefe && !m.seg && m.e.papel !== 'guardiao') { m.vx = kb; m.vy = Math.min(m.vy, -2.4); m.tonto = Math.max(m.tonto, 8); }
    if (m.e.ia === 'teto') m.caindo = 1; if (m.vida <= 0) this.matar(m);
  }
  matar(m) {
    const e = m.e, sorte = this.eu.g.sorte || 1; this.mortes[m.id] = (this.mortes[m.id] || 0) + 1; this.poeira(m.cx, m.cy, '#d5d9dd', e.chefe ? 70 : 14); som(e.chefe ? 'vence' : 'morre'); if (this.mortes[m.id] === 1) this.avisa('aviso', `Bestiário: ${e.nome}`);
    const q = 's_' + e.base; if (e.chefe) { this.soltar(q, 2, m.cx, m.cy); this.soltar('coracao', 1, m.cx, m.cy); this.soltar('gotas', 150 + e.nd * 30, m.cx, m.cy); }
    else { const n = (e.variante ? 2 : 0) + (R() < .62 * sorte ? 1 : 0) + (R() < .2 * sorte ? 1 : 0); if (n) this.soltar(q, n, m.cx, m.cy); this.soltar('gotas', Math.ceil(e.nd * (1.5 + R() * 2) * (e.variante ? 3 : 1)), m.cx, m.cy); if (R() < .05 * sorte) this.soltar('caldo', 1, m.cx, m.cy); if (e.variante && R() < .12 * sorte) this.soltar('coracao', 1, m.cx, m.cy); }
    if (m.id === 'rato_rei') for (let k = 0; k < 3; k++) this.nascer('rato', m.cx + k * 10 - 10, m.y); if (e.base === 'goteira' && this.m.dentro(m.cx / 16 | 0, m.cy / 16 | 0) && !this.m.solido(m.cx / 16 | 0, m.cy / 16 | 0)) this.m.a[this.m.i(m.cx / 16 | 0, m.cy / 16 | 0)] = 2;
    if (e.chefe) { const novo = !this.chefes[e.id]; this.chefes[e.id] = (this.chefes[e.id] || 0) + 1; this.monstros.forEach(x => { if (x !== m) x.vida = Math.min(x.vida, 1); }); this.projeteis = this.projeteis.filter(p => p.de === 'eu'); if (e.id === 'tabeliao') { if (!this.fim) this.avisa('final', false); } else if (novo) this.avisa('faixa', ({ bomba: ['A bomba sete calou', 'A música era o texto de alguma coisa. Fale com quem mora na cidade.'], rainha: ['A Mãe-Espinho respondeu', '"Ninguém. Assinou um cargo." A mata se abre.'], leviata: ['O fundo está seguro', 'Agora existe caminho pra baixo. Use a rosa pra fazer a chave de prata.'] })[e.id]); }
  }
  clausula(it) {
    const e = this.eu, i = this.inp, custo = it.tinta; e.usando = e.total = it.tempo; if (e.tinta < custo) { this.avisa('aviso', 'Falta Tinta.'); return; } e.tinta -= custo; som('magia'); const f = e.g.magia || 1, a = Math.atan2(i.y - e.cy, i.x - e.cx);
    if (it.velo) this.projeteis.push({ x: e.cx + Math.cos(a) * 12, y: e.cy + Math.sin(a) * 12, vx: Math.cos(a) * it.velo, vy: Math.sin(a) * it.velo, g: 0, r: 5, dano: it.dano * f, el: it.el, de: 'eu', vida: 90, cor: '#eef2fa', fura: 1 });
    else if (it.efeito === 'explode') this.explodir(i.x, i.y, 58, it.dano * f, it.el);
    else if (it.efeito === 'prende') { for (const m of this.monstros) if (Math.hypot(m.cx - i.x, m.cy - i.y) < 80) { m.preso = m.e.chefe ? 50 : 200; this.ferir(m, it.dano * f, '', 0); } for (let k = 0; k < 24; k++) this.poeira(i.x + Math.cos(k) * 70, i.y + Math.sin(k) * 70, '#b28dff', 1); }
    else if (it.efeito === 'cura') { this.curar(it.cura * f); }
    else if (it.efeito === 'som') { for (const m of this.monstros) { const d = Math.hypot(m.cx - e.cx, m.cy - e.cy); if (d < 110) this.ferir(m, it.dano * f, 'som', Math.sign(m.cx - e.cx) * 6); } this.onda = { x: e.cx, y: e.cy, r: 0, max: 110, c: '#f0c060' }; }
  }
  explodir(x, y, raio, dano, el) { this.treme = 8; som('explode'); for (let k = 0; k < 30; k++) this.part.push({ x, y, vx: (R() - .5) * 6, vy: (R() - .5) * 6, g: .05, v: 26, c: ['#ff7a2e', '#ffd37a', '#a32c14'][k % 3], s: 3 }); for (const m of this.monstros) if (Math.hypot(m.cx - x, m.cy - y) < raio + m.w / 2) this.ferir(m, dano, el, Math.sign(m.cx - x) * 4); }
  consumir(it) {
    const e = this.eu; let ok = false; e.usando = e.total = 24;
    if (it.cura) { if (e.vida >= e.vidaMax) return; if (e.caldoT > this.tick) return this.avisa('aviso', 'Calma. Ainda está descendo.'); this.curar(it.cura); e.caldoT = this.tick + 900; ok = true; }
    if (it.id === 'frasco_tinta') { e.tinta = Math.min(e.tintaMax, e.tinta + 50); ok = true; som('cura'); } if (it.pressa) { e.pressa = it.pressa; ok = true; som('cura'); }
    if (it.maisVida) { const teto = Math.max(200, e.g.vida + 80); if (e.vidaMax >= teto) return this.avisa('aviso', 'Vida no máximo.'); e.vidaMax = Math.min(teto, e.vidaMax + it.maisVida); e.vida += it.maisVida; ok = true; som('faz'); }
    if (it.tipo === 'chama') return this.chamar(it.chama); if (['armadura', 'amuleto'].includes(it.tipo)) { e.inv.veste(e.sel); som('faz'); this.avisa('inv'); return; }
    if (ok) { e.inv.tira(it.id); this.avisa('inv'); }
  }
  curar(n) { const e = this.eu; if (e.queima) n *= .5; n = Math.min(Math.round(n), e.vidaMax - e.vida); e.vida += n; som('cura'); this.nums.push({ x: e.cx, y: e.y - 6, v: 50, s: '+' + n, c: '#7fe0a8' }); }

  // ------------------------------------------------------- blocos
  apoio(x, y) { return [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => this.m.bloco(x + a, y + b)) || this.m.parede(x, y) > 0; }
  construir(it) {
    const [x, y] = this.alvo, m = this.m, n = B[it.id], d = BLOCOS[n]; if (!this.alcance(x, y) || !m.dentro(x, y)) return; const at = m.bloco(x, y); if (at && at !== B.folha && at !== B.espinho) return; if (!this.apoio(x, y)) return;
    if (d.movel && !m.solido(x, y + 1) && !BLOCOS[m.bloco(x, y + 1)].plat) return this.avisa('aviso', 'Isso precisa de chão.'); const c = { x: x * 16, y: y * 16, w: 16, h: 16 }; if (d.s && (toca(this.eu, c) || this.monstros.some(q => toca(q, c)) || this.gente.some(q => toca(q, c)))) return;
    m.mudar(x, y, n); this.eu.inv.tira(it.id); som('poe'); this.avisa('inv'); if (it.id === 'bau') m.baus.set(m.i(x, y), []); this.marcos[it.id] = 1;
  }
  minerar(it) {
    const e = this.eu, [x, y] = this.alvo, m = this.m; if (!this.alcance(x, y) || !m.dentro(x, y)) { e.mina = null; return; } const b = m.bloco(x, y);
    if (!b) { if (this.inp.shift && m.parede(x, y) && this.tick % Math.max(3, 9 / it.vel | 0) === 0 && [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, c]) => !m.parede(x + a, y + c))) { const p = PAREDES[m.parede(x, y)]; m.p[m.i(x, y)] = 0; m.acharTopo(x); som('quebra'); if (ITENS['parede_' + p.id]) this.soltar('parede_' + p.id, 1, x * 16 + 8, y * 16 + 8); } e.mina = null; return; }
    const d = BLOCOS[b]; if (it.nivel < d.n) { if (this.tick % 40 === 0) { this.avisa('aviso', d.d > 1e6 ? 'Isso não sai daqui.' : `Precisa de ferramenta nível ${d.n}.`); som('bate'); } return; } if (d.d > 1e6) return;
    if (!e.mina || e.mina.x !== x || e.mina.y !== y) e.mina = { x, y, p: 0 }; e.mina.p += it.vel * e.g.mina * (e.pressa ? 1.25 : 1) / d.d; if (this.tick % 9 === 0) { som('bate'); this.poeira(x * 16 + 8, y * 16 + 8, d.c[0], 2); }
    if (e.mina.p >= 1) { if (e.broca) { for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) this.quebrar(x + i, y + j, it.nivel); } else this.quebrar(x, y, it.nivel); e.mina = null; }
  }
  quebrar(x, y, nivel) {
    const m = this.m, b = m.bloco(x, y), d = BLOCOS[b]; if (!b || !m.dentro(x, y) || d.n > nivel || d.d > 1e6) return;
    if (d.id === 'bau') { const l = m.baus.get(m.i(x, y)) || []; for (const c of l) if (c) this.soltar(c[0], c[1], x * 16 + 8, y * 16); m.baus.delete(m.i(x, y)); }
    m.mudar(x, y, 0); som('quebra'); this.poeira(x * 16 + 8, y * 16 + 8, d.c[0], 7); if (d.cai) this.soltar(d.cai, 1, x * 16 + 8, y * 16 + 8);
    if (d.id === 'tronco' || d.id === 'talo') this.derrubar(x, y - 1); const c = m.bloco(x, y - 1); if (BLOCOS[c].movel && BLOCOS[c].d < 1e6 || c === B.espinho || c === B.selo) this.quebrar(x, y - 1, 9);
    if (this.casa && this.casa[0] === x && this.casa[1] === y) this.casa = null;
  }
  derrubar(x, y) { const vai = new Set([B.tronco, B.talo, B.folha, B.chapeu]), fila = [[x, y]]; let n = 0; const m = this.m, y0 = y; while (fila.length && n < 140) { const [a, b] = fila.pop(), k = m.bloco(a, b); if (!vai.has(k) || b > y0 || Math.abs(a - x) > 4) continue; m.mudar(a, b, 0); n++; const d = BLOCOS[k]; if (d.cai) this.soltar(d.cai, 1, a * 16 + 8, b * 16 + 8); this.poeira(a * 16 + 8, b * 16 + 8, d.c[0], 1); fila.push([a, b - 1], [a - 1, b], [a + 1, b], [a, b + 1]); } }

  // ------------------------------------------------------- coisas no ar e no chão
  dar(id, n = 1) { const s = this.eu.inv.por(id, n); if (s) this.soltar(id, s, this.eu.cx, this.eu.cy); this.avisa('inv'); }
  soltar(id, n, x, y) { if (n > 0) this.soltos.push({ id, n, x: x - 4, y: y - 4, w: 8, h: 8, vx: (R() - .5) * 2.4, vy: -2 - R(), t: 0 }); }
  catar() {
    const e = this.eu; for (const s of this.soltos) { s.t++; const d = Math.hypot(e.cx - s.x, e.cy - s.y); if (!e.morto && s.t > 24 && d < 60) { s.vx += (e.cx - s.x) / d * .7; s.vy += (e.cy - s.y) / d * .7; s.x += s.vx; s.y += s.vy; s.vx *= .88; s.vy *= .88; if (d < 18) { const q = e.inv.por(s.id, s.n); if (q < s.n) { som('pega'); this.avisa('pegou', [s.id, s.n - q]); if (!this.marcos[s.id]) this.marcos[s.id] = 1; } s.n = q; if (q) s.t = -120; } } else { s.vy = Math.min(s.vy + .3, 6); s.vx *= .93; mover(this.m, s); if (s.agua) s.vy = Math.min(s.vy, .8); } }
    this.soltos = this.soltos.filter(s => s.n > 0 && s.t < 18000);
  }
  voar() {
    const e = this.eu; if (this.onda && (this.onda.r += 6) > this.onda.max) this.onda = null;
    for (const p of this.projeteis) {
      if (this.congela && p.de === 'mon') continue; p.vida--; p.vy += p.g || 0; if (p.persegue && !e.morto) { const a = Math.atan2(e.cy - p.y, e.cx - p.x); p.vx += Math.cos(a) * p.persegue * 3; p.vy += Math.sin(a) * p.persegue * 3; const n = Math.hypot(p.vx, p.vy); if (n > 3.6) { p.vx *= 3.6 / n; p.vy *= 3.6 / n; } } p.x += p.vx; p.y += p.vy; const c = { x: p.x - p.r, y: p.y - p.r, w: p.r * 2, h: p.r * 2 };
      if (!p.parede && this.m.solido(p.x / 16 | 0, p.y / 16 | 0)) { p.vida = 0; this.poeira(p.x, p.y, p.cor, 3); }
      if (p.de === 'mon') { if (!e.morto && !e.imune && toca(e, c)) { p.vida = 0; if (p.frio) e.frio = p.frio; this.machucar(p.dano, p.nome || 'um tiro', Math.sign(p.vx) * 2); } }
      else for (const m of this.monstros) if (m.vida > 0 && !(p.foi ||= new Set()).has(m)) { const o = this.pega(m, c); if (o) { p.foi.add(m); this.ferir(m, p.dano, p.el, Math.sign(p.vx) * 2.2, false, o); if (!p.fura--) { p.vida = 0; break; } } }
      if (p.vida <= 0 && p.explode) this.explodir(p.x, p.y, p.explode, p.dano * .6, p.el);
    }
    this.projeteis = this.projeteis.filter(p => p.vida > 0);
  }
  encostar(m) { const e = this.eu; if (e.morto || e.imune || this.congela || m.some || m.vida <= 0 || m.preso) return; if (this.pega(m, e)) { this.machucar(m.e.dano, m.e.nome, Math.sign(e.cx - m.cx) * 4); if (m.e.base === 'lobo' || m.e.base === 'cupim') e.frio = 50; } }
  machucar(d, quem, kb = 0, cru = false, leve = false) {
    const e = this.eu; if (e.morto) return; d = Math.max(1, Math.round(cru ? d : d - e.def * .7)); e.vida -= d; e.semDor = 0; this.nums.push({ x: e.cx, y: e.y - 4, v: 45, s: d, c: '#ff6b6b' });
    if (!leve) { e.imune = 45; e.vx = kb; if (kb) e.vy = -3; som('dor'); if (d > 20) this.treme = 6; }
    if (e.vida <= 0) { e.vida = 0; e.morto = 200; e.usando = 0; this.congela = 0; const g = Math.floor(e.inv.conta('gotas') * .15); if (g) { e.inv.tira('gotas', g); this.soltar('gotas', g, e.cx, e.cy); } this.poeira(e.cx, e.cy, e.g.cor, 40); som('morre'); this.avisa('morreu', [quem, g]); }
  }
  poeira(x, y, c, n) { for (let i = 0; i < n; i++) this.part.push({ x: x + R() * 8 - 4, y: y + R() * 8 - 4, vx: R() * 2 - 1, vy: -R() * 2, g: .1, v: 18 + R() * 16 | 0, c, s: 1 + (R() * 2 | 0) }); }

  // ------------------------------------------------------- monstros aparecendo
  nascer(id, x, y) { const m = new Monstro(id, x, y); this.monstros.push(m); return m; }
  tetoND() { const y = this.eu.cy / 16; return 2 + this.fase * 2 + (this.noite ? 1 : 0) + (y > 130 ? 1 : 0) + (y > 185 ? 1 : 0) + (y > NUCLEO ? 2 : 0); }
  aparecer() {
    if (this.fim?.qual === 'vencer' || this.chefe || this.congela) return; const e = this.eu, m = this.m, fundo = e.cy / 16 > m.sup[Math.min(LARG - 1, e.cx / 16 | 0)] + 8, b0 = this.bioma();
    const calmo = (b0 === 'cidade' || b0 === 'canal') && !this.noite && !fundo, max = this.evento ? 11 : fundo ? 7 : this.noite ? 6 : 3; if (this.monstros.length >= max || R() > (this.evento ? .02 : fundo ? .009 : this.noite ? .008 : calmo ? .0012 : .004)) return;
    for (let k = 0; k < 30; k++) {
      const x = (e.cx / 16 | 0) + (R() < .5 ? -1 : 1) * (24 + R() * 22 | 0), y = (e.cy / 16 | 0) + (R() * 34 - 17 | 0); if (x < 4 || x > LARG - 5 || y < 4 || y > ALT - 9 || m.solido(x, y) || m.solido(x, y - 1) || PAREDES[m.parede(x, y)].casa || m.def(x, y).l) continue;
      const bio = m.bioma(x, y), ag = m.agua(x, y) > 3, l = candidatos(bio, this.tetoND()); let s = l[R() * l.length | 0]; if (!s) continue; const luz = [-1, 0, 1].some(d => [-3, 0, 3].some(q => m.bloco(x + d * 4, y + q) === B.lanterna)); if (luz && R() < .8) continue;
      const nada = s.ia === 'nadador'; if (nada !== ag && !(s.base === 'afogado' || (s.base === 'sapo' || s.base === 'caranguejo') && ag)) continue;
      if (s.ia === 'teto') { let q = y; while (q > y - 12 && !m.solido(x, q - 1)) q--; if (!m.solido(x, q - 1)) continue; const t = this.nascer(s.id, x * 16 + 8, q * 16); t.y = q * 16; return; }
      if (!nada && !s.ia.startsWith('voador') && s.ia !== 'escavador' && !m.solido(x, y + 1)) continue;
      if (s.var.length && R() < (this.evento ? .3 : .07 + this.fase * .02)) { const v = ESPECIES[s.var[R() * s.var.length | 0]]; if (v.nd <= this.tetoND() + 2) s = v; }
      const n = s.papel === 'enxame' && !s.variante ? 2 + (R() * 2 | 0) : 1; for (let z = 0; z < n; z++) { const t = this.nascer(s.id, x * 16 + 8 + z * 9, (y + 1) * 16); if (!livre(m, t, t.x, t.y) && s.ia !== 'escavador') { this.monstros.pop(); } } return;
    }
  }

  // ------------------------------------------------------- gente, altares e história
  vizinhos() { for (const n of this.gente) { n.t++; if (n.t % 160 === 0) n.quer = R() < .5 ? 0 : R() < .5 ? -1 : 1; if (n.fala && n.fala > this.tick) { n.quer = 0; n.dir = Math.sign(this.eu.cx - n.x) || 1; } if (n.quer) { n.dir = n.quer; if ((n.x < n.x0 && n.quer < 0) || (n.x > n.x1 && n.quer > 0)) n.quer = 0; } n.vx = n.quer * .6; n.passo = n.quer ? n.passo + .05 : 0; n.vy = Math.min(n.vy + G, 8); mover(this.m, n); } }
  perto() {
    const e = this.eu, n = this.gente.find(n => Math.hypot(n.x - e.x, n.y - e.y) < 42); if (n) return { tipo: 'gente', n };
    let melhor = null, dm = 58; for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++) { const x = (e.cx / 16 | 0) + i, y = (e.cy / 16 | 0) + j, b = BLOCOS[this.m.bloco(x, y)]; if (['bau', 'cama', 'bomba7', 'clareira', 'elo', 'mesa_oca'].includes(b.id)) { const d = Math.hypot(x * 16 + 8 - e.cx, y * 16 + 8 - e.cy); if (d < dm) { dm = d; melhor = { tipo: b.id, x, y }; } } } return melhor;
  }
  estacoes() { const s = new Set(['']), e = this.eu; for (let j = -4; j <= 4; j++) for (let i = -5; i <= 5; i++) { const b = BLOCOS[this.m.bloco((e.cx / 16 | 0) + i, (e.cy / 16 | 0) + j)].id; if (['bancada', 'forja', 'cartorio'].includes(b)) s.add(b); } return s; }
  interagir() {
    const p = this.perto(); if (!p || this.eu.morto) return; const inv = this.eu.inv;
    if (p.tipo === 'gente') { p.n.fala = this.tick + 600; som('fala'); return this.avisa('conversa', p.n.id); }
    if (p.tipo === 'bau') { som('poe'); return this.avisa('bau', this.m.i(p.x, p.y)); }
    if (p.tipo === 'cama') { this.casa = [p.x, p.y]; som('faz'); return this.avisa('aviso', 'Se cair, você acorda aqui.'); }
    if (this.chefe) return; const usa = { bomba7: ['bomba', 'partitura'], clareira: ['rainha', 'pergunta'], elo: ['leviata', 'oferta_fundo'], mesa_oca: ['tabeliao', 'convocacao'] }[p.tipo];
    if (p.tipo === 'mesa_oca' && !this.fim && (inv.conta('convocacao') || this.chefes.tabeliao)) return this.avisa('mesa');
    if (inv.conta(usa[1])) return this.chamar(usa[0]);
    this.avisa('faixa', { bomba7: ['Bomba sete', this.chefes.bomba ? 'Agora ela só cantarola. A última nota fica aberta.' : 'Ela canta baixinho. Sete notas. Com a partitura dava pra responder.'], clareira: ['Pedra da primeira mentira', 'Nada cresce aqui. A mata espera uma pergunta bem feita.'], elo: ['Elo da corrente do fundo', 'A corrente está esticada. Do outro lado, alguém segura sozinho.'], mesa_oca: ['Mesa das cinco cadeiras', 'Uma xícara ainda quente. Ninguém. Falta uma convocação.'] }[p.tipo]);
  }
  chamar(id) {
    const onde = { bomba: LUGARES.bomba7, rainha: LUGARES.clareira, leviata: LUGARES.elo, tabeliao: LUGARES.mesa_oca }[id], e = this.eu, item = { bomba: 'partitura', rainha: 'pergunta', leviata: 'oferta_fundo', tabeliao: 'convocacao' }[id]; if (this.chefe) return;
    if (Math.hypot(onde[0] * 16 - e.cx, onde[1] * 16 - e.cy) > 160) return this.avisa('aviso', ITENS[item].desc); if (id === 'tabeliao' && !this.fim) return this.avisa('mesa'); this.lutar(id);
  }
  lutar(id) {
    const item = { bomba: 'partitura', rainha: 'pergunta', leviata: 'oferta_fundo', tabeliao: 'convocacao' }[id]; if (!this.eu.inv.tira(item)) return; this.avisa('inv');
    const [x, y] = { bomba: [452, 164], rainha: [232, 94], leviata: [66, LUGARES.elo[1] - 24], tabeliao: [452, 256] }[id]; this.monstros = []; const m = this.nascer(id, x * 16 + 8, (y + 1) * 16); m.t = 0; if (id === 'bomba') m.x = Math.max(m.x, this.eu.cx < 452 * 16 ? 456 * 16 : 0) || m.x; this.eu.imune = 90; som('chefe'); this.treme = 14;
    this.avisa('faixa', [m.e.nome, m.e.promessa]);
  }
  conversa(id) {
    const f = FALAS[id]?.[this.fase] || ['Ele olha pra placa com o próprio nome. Ainda sorri toda vez que lê.'], t = f[(this.papos ||= {})[id] = ((this.papos[id] ?? -1) + 1) % f.length], ped = PEDIDOS[id], est = this.pedidos[id] || 0, r = { id, texto: t, op: [] };
    if (ped && est < 2) { const tem = this.eu.inv.conta(ped.pede[0]); if (!est) r.op.push(['pedido', 'Precisa de ajuda?']); else if (tem >= ped.pede[1]) r.op.push(['entrega', `Entregar ${ped.pede[1]} × ${ITENS[ped.pede[0]].nome}`]); else r.op.push(['pedido', `Sobre o pedido (${tem} de ${ped.pede[1]})`]); }
    if (id === 'tiao') r.op.push(['loja', 'Ver o que tem no barco'], ['vender', 'Vender saque de monstro']); return r;
  }
  pedido(id) { this.pedidos[id] ||= 1; return PEDIDOS[id].antes + ` (${PEDIDOS[id].pede[1]} × ${ITENS[PEDIDOS[id].pede[0]].nome})`; }
  entrega(id) { const p = PEDIDOS[id]; if (!this.eu.inv.tira(...p.pede)) return p.antes; this.pedidos[id] = 2; for (const d of p.da) this.dar(...d); som('faz'); const todos = Object.keys(PEDIDOS).filter(k => k !== this.eu.id).every(k => this.pedidos[k] === 2); if (todos && !this.marcos.nome_presente) { this.marcos.nome_presente = 1; this.dar('nome_presente'); this.avisa('faixa', ['Um nome de presente', 'Os seis escreveram um nome num envelope. "Pra quem precisar", disse Bené.']); } return p.depois; }
  venderTudo() { let g = 0; const inv = this.eu.inv; for (let i = 0; i < inv.v.length; i++) { const c = inv.v[i]; if (c && c[0].startsWith('s_') && !ESPECIES[c[0].slice(2)].chefe) { const guarda = Object.entries(PEDIDOS).some(([k, p]) => k !== this.eu.id && this.pedidos[k] !== 2 && p.pede[0] === c[0]) ? 6 : 0, n = Math.max(0, inv.conta(c[0]) - guarda), q = Math.min(n, c[1]); if (q) { g += q * ITENS[c[0]].valor; inv.tira(c[0], q); } } } if (g) { this.dar('gotas', g); som('faz'); } return g; }
  preco(p) { return Math.ceil(p * (this.eu.id === 'bene' ? .8 : 1)); }
  comprar(id, p) { p = this.preco(p); if (!this.eu.inv.tira('gotas', p)) return false; this.dar(id); som('pega'); return true; }
  missoes() { const k = CAMINHO.findIndex(c => !c[2](this)); if (k !== this.missao) { if (this.missao !== undefined && k > this.missao) som('faz'); this.missao = k; this.avisa('missao'); } }
  encerrar(qual, texto) { this.fim = { qual, texto: (texto || '').slice(0, 160), dia: this.dia }; this.povoar(); if (qual === 'vencer') this.monstros = []; som('vence'); }

  habilidade() {
    const e = this.eu; if (e.morto || e.espera) return; const ok = () => { e.espera = e.g.espera * 60; som('magia'); };
    if (e.id === 'corvina') { const d = this.inp.x >= e.cx ? 1 : -1; let k = 1, achou = 0; for (; k <= 88; k += 4) if (livre(this.m, e, e.x + d * k, e.y)) achou = k; if (!achou) return; const cx = { x: d > 0 ? e.x : e.x - achou, y: e.y, w: achou + e.w, h: e.h }; for (let q = 0; q < achou; q += 8) this.poeira(e.cx + d * q, e.cy, '#ff4b5c', 2); e.x += d * achou; e.vx = d * 3; e.dir = d; e.imune = Math.max(e.imune, 25); for (const m of this.monstros) if (this.pega(m, cx)) this.ferir(m, (e.mao?.dano || 10) * 1.8, e.mao?.el, d * 3); ok(); }
    if (e.id === 'doc') { this.onda = { x: e.cx, y: e.cy, r: 0, max: 130, c: '#c3ccd6' }; this.projeteis = this.projeteis.filter(p => p.de === 'eu'); for (const m of this.monstros) if (Math.hypot(m.cx - e.cx, m.cy - e.cy) < 130) this.ferir(m, 16 + this.fase * 12, 'ferro', Math.sign(m.cx - e.cx) * 7); ok(); }
    if (e.id === 'lirio') { e.visao = 720; ok(); } if (e.id === 'ivone') { e.broca = 480; ok(); } if (e.id === 'ysolde') { this.congela = 240; som('sino'); ok(); }
    if (e.id === 'bene') { const r = e.rastro[0]; if (!r) return; this.poeira(e.cx, e.cy, '#b28dff', 14);[e.x, e.y] = r; e.vida = Math.max(e.vida, r[2]); e.vx = e.vy = 0; e.queda = 0; e.imune = 40; e.rastro = []; this.poeira(e.cx, e.cy, '#b28dff', 14); ok(); }
  }

  // ------------------------------------------------------- gravação
  salvar() { const e = this.eu, i = e.inv; return { versao: VERSAO, id: e.id, semente: this.m.semente, t: this.t, x: e.x, y: e.y, vida: e.vida, vidaMax: e.vidaMax, tinta: e.tinta, inv: i.v, arm: i.arm, amu: i.amu, casa: this.casa, chefes: this.chefes, marcos: this.marcos, mortes: this.mortes, pedidos: this.pedidos, fim: this.fim, noites: this.noites, evento: this.evento, mundo: this.m.diferenca() }; }
  static abrir(s) {
    if (s?.versao !== VERSAO || !GENTE[s.id] || !s.mundo) throw new Error('Este arquivo não é uma partida que esta versão entenda.');
    const j = new Jogo(s.id, s.semente), e = j.eu; j.m.aplicar(s.mundo); Object.assign(j, { t: s.t, casa: s.casa, chefes: s.chefes, marcos: s.marcos, mortes: s.mortes, pedidos: s.pedidos, fim: s.fim, noites: s.noites, evento: s.evento });
    Object.assign(e, { vida: s.vida || 1, vidaMax: s.vidaMax, tinta: s.tinta }); if (s.vida > 0) { e.x = s.x; e.y = s.y; } e.inv.v = s.inv.map(c => c && ITENS[c[0]] ? c : null); e.inv.arm = s.arm; e.inv.amu = s.amu; j.povoar(); return j;
  }
}
export { MAR, ve };
