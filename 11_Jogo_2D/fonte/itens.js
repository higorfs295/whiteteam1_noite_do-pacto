// Itens, receitas e inventário. Nada de navegador aqui: os testes rodam no Node.
//   tipo  bloco | parede | ferramenta | corte | tiro | clausula | armadura | amuleto | usa | chama | material
//   el    elemento do golpe; o dobro de dano sai da fraqueza que o Bestiário descreve
//   i     ícone: [forma, cor, cor do brilho]
import { BLOCOS, PAREDES } from './blocos.js';
import MONSTROS from '../../09_Universo_Expandido/dados/monstros.json' with { type: 'json' };

export const ITENS = {};
const I = (id, nome, tipo, o = {}) => { ITENS[id] = { id, nome, tipo, pilha: ['ferramenta', 'corte', 'tiro', 'clausula', 'armadura', 'amuleto'].includes(tipo) ? 1 : 999, desc: '', ...o }; };

const descBloco = { lanterna: 'Queima uma frase de cada vez.', bancada: 'Fique perto dela pra montar o básico.', forja: 'Derrete minério. Precisa ficar por perto.', cartorio: 'Pra trabalhar prata, âmbar e papel importante.', bau: 'Guarda 20 coisas.', porta: 'Só abre pra você. Monstro fica do lado de fora.', cama: 'Use pra renascer aqui.', plataforma: 'Suba por baixo, desça com S.' };
for (const b of BLOCOS) if (b.cai === b.id) I(b.id, b.nome, 'bloco', { desc: descBloco[b.id] || (b.t.startsWith('minerio') || b.t === 'cristal' ? 'Leve pra forja.' : 'Dá pra construir com isso.') });
for (const p of PAREDES) if (['terra', 'pedra', 'tijolo', 'concreto', 'janela', 'madeira', 'marmore'].includes(p.id)) I('parede_' + p.id, 'Parede: ' + ({ terra: 'terra', pedra: 'pedra', tijolo: 'tijolo', concreto: 'concreto', janela: 'janela', madeira: 'tábua', marmore: 'mármore' })[p.id], 'parede', { par: p.id, desc: 'Vai no fundo. Monstro não nasce na frente dela.' });

// ferramentas: vel = multiplicador de velocidade
[['sucata', 'de sucata', 1, 1, 6, '#8a7c70'], ['cobre', 'de cobre', 2, 1.5, 9, '#d9813f'], ['ferro', 'de ferro', 3, 2.1, 13, '#b9c2cc'], ['vidro', 'de vidro-néon', 3, 2.1, 12, '#ff4fa3'], ['prata', 'de prata', 4, 2.9, 18, '#eef2fa'], ['ambar', 'de âmbar', 5, 4, 24, '#f0b44c']]
  .forEach(([k, n, nivel, vel, dano, cor]) => I('chave_' + k, 'Chave ' + n, 'ferramenta', { nivel, vel, dano, el: 'oficio', ferro: k === 'ferro', i: ['chave', cor], desc: `Quebra bloco, corta árvore. Nível ${nivel}.` + (k === 'ferro' ? ' É ferro.' : '') }));

const corte = (id, nome, dano, tempo, alc, el, cor, forma, desc, o) => I(id, nome, 'corte', { dano, tempo, alc, el, i: [forma, cor], desc, ferro: el === 'ferro', ...o });
corte('lamina_caco', 'Lâmina de caco', 10, 18, 34, '', '#a9c7d6', 'faca', 'Quebra fácil, corta melhor ainda.');
corte('bastao_ferro', 'Bastão de ferro', 13, 26, 38, 'ferro', '#9aa3ad', 'bastao', 'Feio, pesado e honesto.');
corte('chave_cano', 'Chave de cano', 13, 27, 36, 'oficio', '#5f97b8', 'cano', 'Conserta bomba e convence gente.');
corte('caderno_pesado', 'Caderno pesado', 9, 20, 30, '', '#8a4438', 'livro', 'Quatrocentas páginas de argumento.');
corte('lamina_cobre', 'Lâmina de cobre', 17, 20, 38, '', '#d9813f', 'espada', 'Do fio que sobrou de um poste.');
corte('espada_ferro', 'Espada de ferro', 25, 22, 42, 'ferro', '#c3ccd6', 'espada', 'Fada não segura sem luva.');
corte('espada_vidro', 'Espada de vidro-néon', 24, 20, 42, 'luz', '#ff4fa3', 'espada', 'Ilumina e não é ferro. A preferida das fadas.', { luz: [.8, .25, .55] });
corte('sabre_gelo', 'Sabre de gelo', 27, 19, 40, 'gelo', '#9fe0ff', 'espada', 'Guarda a lembrança do último corte.');
corte('espada_prata', 'Espada de prata', 37, 20, 46, 'luz', '#eef2fa', 'espada', 'Tudo o que ela corta fica registrado.');
corte('lamina_ambar', 'Lâmina de âmbar', 54, 19, 50, 'fogo', '#f0b44c', 'espada', 'Ainda está quente do ano 3.', { luz: [.9, .55, .2] });
const tiro = (id, nome, dano, tempo, el, cor, forma, desc, o) => I(id, nome, 'tiro', { dano, tempo, el, velo: 7, i: [forma, cor], desc, ...o });
tiro('funda_plasma', 'Funda de plasma', 9, 26, 'luz', '#5aa9ff', 'funda', 'O brinquedo do Lírio, com ajustes.');
tiro('revolver_rolha', 'Revólver de rolha', 10, 28, '', '#a5702f', 'pistola', 'Barulho que acorda o quarteirão.');
tiro('besta_bolso', 'Besta de bolso', 9, 25, '', '#8a5f3a', 'besta', 'Cabe na manga. O barulho não.');
tiro('arco_cabo', 'Arco de cabo', 16, 26, '', '#d9813f', 'arco', 'Corda de fibra roída. Funciona.');
tiro('agulheta', 'Agulheta da Casa Vésper', 15, 13, 'agua', '#4ba8ff', 'pistola', 'Jato contínuo. Salamandra e escorpião odeiam.', { velo: 8, forma: 'agua' });
tiro('arco_prata', 'Arco de prata', 32, 24, 'luz', '#eef2fa', 'arco', 'A flecha volta pro arquivo sozinha.', { velo: 9, fura: 2 });
tiro('canhao_ambar', 'Canhão da Brasa', 48, 34, 'fogo', '#f0b44c', 'pistola', 'Atira o que sobrou de uma corte.', { velo: 8, explode: 44 });
const clau = (id, nome, tinta, tempo, cor, desc, o) => I(id, nome, 'clausula', { tinta, tempo, i: ['pena', cor], desc, dano: 0, ...o });
clau('pena_prata', 'Pena: Agulha de luz', 3, 20, '#eef2fa', '"Que doa em quem me nega."', { dano: 12, el: 'luz', velo: 8 });
clau('caso_fortuito', 'Cláusula: Caso fortuito', 18, 40, '#ff7a2e', '"Que ninguém tenha culpa." Explode onde você apontar.', { dano: 55, el: 'fogo', efeito: 'explode' });
clau('corrente', 'Cláusula: Letra miúda', 12, 34, '#b28dff', '"Que não saia." Prende quem estiver perto do ponto.', { dano: 10, efeito: 'prende' });
clau('remendo', 'Cláusula: Remendo', 25, 40, '#5fd3a0', '"Que volte a ser inteiro." Cura 45.', { efeito: 'cura', cura: 45 });
clau('apito', 'Apito do Capataz', 8, 40, '#f0c060', 'Som agudo: empurra tudo em volta e atordoa ratos.', { dano: 14, el: 'som', efeito: 'som' });

const arm = (id, nome, def, cor, desc, o) => I(id, nome, 'armadura', { def, i: ['colete', cor], desc: desc + ` Defesa ${def}.`, ...o });
arm('capa_chuva', 'Capa de chuva reforçada', 2, '#d9b13f', 'Repele néon.');
arm('colete_cobre', 'Colete de cobre', 5, '#d9813f', 'Placas de poste costuradas.');
arm('colete_ferro', 'Colete de placas', 9, '#9aa3ad', 'Ferro de verdade.', { ferro: true });
arm('traje_vidro', 'Traje de vidro-néon', 9, '#ff4fa3', 'Faz o que o ferro faz e brilha.', { luz: [.35, .1, .25] });
arm('manto_prata', 'Manto de prata', 14, '#dfe6f2', 'Sua palavra pesa mais dentro dele.');
arm('couraca_ambar', 'Couraça de âmbar', 20, '#f0b44c', 'Brasa não te queima.', { brasa: 1 });
const amu = (id, nome, cor, forma, desc, o) => I(id, nome, 'amuleto', { i: [forma, cor], desc, ...o });
amu('botas_mola', 'Botas de mola', '#5fd3a0', 'botas', 'Um segundo pulo no ar.', { pulo2: 1 });
amu('guarda_chuva', 'Guarda-chuva furado', '#b33a4e', 'guarda', 'É pra quem gosta. Segure o pulo pra cair devagar.', { plana: 1 });
amu('lanterna_mina', 'Lanterna de mina', '#f0b44c', 'lampiao', 'Luz forte em volta de você.', { luz: [1, .8, .45] });
amu('botijao', 'Botijão de mergulho', '#4ba8ff', 'botijao', 'Respira embaixo da água e nada melhor.', { mergulho: 1 });
amu('luvas_couro', 'Luvas de couro grosso', '#8a5f3a', 'luvas', 'Ferro não queima mais.', { luvas: 1 });
amu('lente', 'Lente de realidade aumentada', '#5aa9ff', 'lente', 'Minério perto de você acende.', { lente: 1 });
amu('faixa_plantao', 'Faixa de plantão', '#2c74c9', 'fita', 'Vida volta mais rápido.', { regen: 2 });
amu('lacre_prata', 'Lacre de prata', '#dfe6f2', 'selo', 'Tinta volta duas vezes mais rápido.', { tinta: 2 });

I('caldo', 'Caldo da Baixa-Maré', 'usa', { cura: 50, i: ['tigela', '#e0873f'], desc: 'Cura 50. A receita é da avó do Lírio.' });
I('kit', 'Kit de primeiros socorros', 'usa', { cura: 120, i: ['kit', '#e9e5dc'], desc: 'Cura 120.' });
I('frasco_tinta', 'Frasco de tinta', 'usa', { tinta: 50, i: ['frasco', '#b28dff'], desc: 'Recupera 50 de Tinta.' });
I('cafe', 'Café do plantão', 'usa', { pressa: 3600, i: ['xicara', '#6b4a35'], desc: 'Um minuto mais rápido em tudo.' });
I('coracao', 'Selo de cera', 'usa', { maisVida: 20, i: ['selo', '#e0384c'], desc: 'Vida máxima +20, até 200. Pra sempre.' });
I('partitura', 'Partitura da bomba sete', 'chama', { chama: 'bomba', i: ['papel', '#5fd3a0'], desc: 'Use na frente da bomba sete, na casa de bombas velha.' });
I('pergunta', 'A pergunta certa', 'chama', { chama: 'rainha', i: ['papel', '#d2423e'], desc: 'Use na Pedra da primeira mentira, no meio do Espinhal.' });
I('oferta_fundo', 'Oferta ao fundo', 'chama', { chama: 'leviata', i: ['papel', '#4ba8ff'], desc: 'Use no Elo, no chão da Fossa das Marés.' });
I('convocacao', 'Convocação do Tabelião', 'chama', { chama: 'tabeliao', i: ['papel', '#b28dff'], desc: 'Use na Mesa das cinco cadeiras, no Núcleo.' });
I('nome_presente', 'Um nome de presente', 'material', { i: ['envelope', '#f0b44c'], desc: 'Escrito pelos seis. Não pede nada em troca.' });
I('gotas', 'Gotas', 'material', { pilha: 99999, i: ['gota', '#4ba8ff'], desc: 'Crédito de água da Casa Vésper. É dinheiro.' });
I('esporo', 'Esporo azul', 'material', { i: ['po', '#a9d4ff'], desc: 'Lembra de coisas que você não viveu.' });
I('pagina', 'Página do livro de prata', 'material', { i: ['papel', '#dfe6f2'], desc: 'Sobra de quem aguenta uma Noite do Pacto inteira.' });
for (const [k, n, c] of [['cobre', 'cobre', '#d9813f'], ['ferro', 'ferro', '#b9c2cc'], ['prata', 'prata', '#eef2fa'], ['ambar', 'âmbar', '#f0b44c']]) I('barra_' + k, 'Barra de ' + n, 'material', { i: ['barra', c] });
// um saque por espécie, com o nome que está no Bestiário
const cores = { rato: '#7a6a8c', lodo: '#5fd3a0', goteira: '#4ba8ff', pixel: '#e9e5dc', sapo: '#2f8a4c', espinheiro: '#3f6b38', recibo: '#5a7fff', viralata: '#d9813f', cobrador: '#e9e5dc', aranha: '#cfc6d8', cabocobra: '#f0c060', gargula: '#7d8b9c', caranguejo: '#d2553e', medusa: '#4bd0ff', enguia: '#d8e04b', afogado: '#6f9f8c', mineiro: '#f0b44c', golem: '#a8937f', morcego: '#6a50c0', escorpiao: '#f6f2ff', miragem: '#e6b58a', verme: '#3fd09a', cogumelo: '#a9d4ff', cupim: '#c08a5a', lobo: '#a9cfe6', arquivista: '#c9ecfa', salamandra: '#ff7a2e', semrosto: '#cfcfcf', mariposa: '#b28dff', quebrajura: '#a32c3c', bomba: '#3f8d86', rainha: '#e0384c', leviata: '#4b6f88', tabeliao: '#f0b44c' };
for (const m of MONSTROS) I('s_' + m.id, m.saque, 'material', { i: [m.chefe ? 'reliquia' : 'saque', cores[m.id] || '#aaa'], desc: `De ${m.nome}. Seu Tião compra.`, valor: 4 + m.nd * 5 });

// ------------------------------------------------------------------ receitas
// [resultado, quantidade, {ingredientes}, estação]   estação: '' (na mão), bancada, forja, cartorio
export const RECEITAS = [
  ['bancada', 1, { madeira: 10 }, ''], ['lanterna', 4, { madeira: 1, s_lodo: 1 }, ''], ['lanterna', 3, { madeira: 2 }, ''], ['plataforma', 2, { madeira: 1 }, ''], ['chave_sucata', 1, { madeira: 6 }, ''],
  ['forja', 1, { pedra: 20, madeira: 5, lanterna: 2 }, 'bancada'], ['porta', 1, { madeira: 4 }, 'bancada'], ['bau', 1, { madeira: 12 }, 'bancada'], ['cama', 1, { madeira: 12, s_rato: 2 }, 'bancada'],
  ['parede_madeira', 4, { madeira: 1 }, 'bancada'], ['parede_pedra', 4, { pedra: 1 }, 'bancada'], ['parede_terra', 4, { terra: 1 }, 'bancada'], ['parede_tijolo', 4, { tijolo: 1 }, 'bancada'], ['parede_concreto', 4, { concreto: 1 }, 'bancada'], ['parede_janela', 4, { areia: 2 }, 'bancada'], ['parede_marmore', 4, { marmore: 1 }, 'bancada'],
  ['capa_chuva', 1, { s_lodo: 4, s_goteira: 1 }, 'bancada'], ['lamina_caco', 1, { s_pixel: 2, madeira: 3 }, 'bancada'], ['caldo', 2, { esporo: 1, s_goteira: 1 }, 'bancada'], ['caldo', 1, { gotas: 12 }, 'bancada'], ['cafe', 1, { esporo: 3 }, 'bancada'], ['guarda_chuva', 1, { s_rato: 3, madeira: 6 }, 'bancada'], ['arco_cabo', 1, { barra_cobre: 6, s_rato: 3 }, 'bancada'],
  ['tijolo', 2, { terra: 2 }, 'forja'], ['concreto', 2, { pedra: 1, areia: 1 }, 'forja'],
  ['barra_cobre', 1, { m_cobre: 3 }, 'forja'], ['barra_ferro', 1, { m_ferro: 3 }, 'forja'], ['barra_prata', 1, { m_prata: 4 }, 'forja'], ['barra_ambar', 1, { m_ambar: 4 }, 'forja'],
  ['chave_cobre', 1, { barra_cobre: 7, madeira: 3 }, 'forja'], ['lamina_cobre', 1, { barra_cobre: 6 }, 'forja'], ['colete_cobre', 1, { barra_cobre: 14 }, 'forja'], ['lanterna_mina', 1, { barra_cobre: 4, lanterna: 5 }, 'forja'], ['botas_mola', 1, { barra_cobre: 8, s_sapo: 3 }, 'forja'], ['partitura', 1, { barra_cobre: 5, s_goteira: 3, s_rato: 3 }, 'forja'],
  ['letreiro_r', 4, { vidro_neon: 1 }, 'forja'], ['letreiro_a', 4, { vidro_neon: 1 }, 'forja'], ['letreiro_p', 4, { vidro_neon: 1 }, 'forja'],
  ['chave_ferro', 1, { barra_ferro: 8, madeira: 3 }, 'forja'], ['chave_vidro', 1, { vidro_neon: 18, barra_cobre: 3 }, 'forja'], ['espada_ferro', 1, { barra_ferro: 8 }, 'forja'], ['espada_vidro', 1, { vidro_neon: 20 }, 'forja'], ['colete_ferro', 1, { barra_ferro: 18 }, 'forja'], ['traje_vidro', 1, { vidro_neon: 34, barra_cobre: 4 }, 'forja'], ['agulheta', 1, { barra_ferro: 6, cano: 6 }, 'forja'], ['botijao', 1, { barra_ferro: 8, vidro_neon: 4 }, 'forja'], ['luvas_couro', 1, { s_viralata: 2, s_morcego: 2 }, 'bancada'], ['aco', 2, { barra_ferro: 1 }, 'forja'], ['kit', 1, { caldo: 2, s_aranha: 1 }, 'bancada'],
  ['cartorio', 1, { madeira: 12, barra_ferro: 5 }, 'forja'],
  ['pergunta', 1, { s_espinheiro: 5, vidro_neon: 8, s_recibo: 2 }, 'cartorio'], ['sabre_gelo', 1, { gelo: 30, barra_ferro: 6 }, 'cartorio'], ['frasco_tinta', 2, { vidro_neon: 1, s_lodo: 1 }, 'bancada'], ['pena_prata', 1, { vidro_neon: 10, s_recibo: 2 }, 'cartorio'], ['corrente', 1, { s_cobrador: 3, vidro_neon: 10 }, 'cartorio'], ['caso_fortuito', 1, { s_recibo: 4, vidro_neon: 14 }, 'cartorio'], ['remendo', 1, { s_cogumelo: 4, vidro_neon: 10 }, 'cartorio'], ['faixa_plantao', 1, { s_aranha: 4, barra_ferro: 4 }, 'cartorio'],
  ['chave_prata', 1, { barra_prata: 9, s_rainha: 1 }, 'cartorio'], ['espada_prata', 1, { barra_prata: 10 }, 'cartorio'], ['arco_prata', 1, { barra_prata: 9, s_enguia: 2 }, 'cartorio'], ['manto_prata', 1, { barra_prata: 20 }, 'cartorio'], ['lacre_prata', 1, { barra_prata: 5, s_arquivista: 1 }, 'cartorio'], ['oferta_fundo', 1, { barra_prata: 6, s_medusa: 3, s_afogado: 2 }, 'cartorio'],
  ['chave_ambar', 1, { barra_ambar: 10 }, 'cartorio'], ['lamina_ambar', 1, { barra_ambar: 12, s_salamandra: 2 }, 'cartorio'], ['canhao_ambar', 1, { barra_ambar: 12, s_quebrajura: 1 }, 'cartorio'], ['couraca_ambar', 1, { barra_ambar: 22 }, 'cartorio'],
  ['coracao', 1, { pagina: 3 }, 'cartorio'],
  ['convocacao', 1, { s_bomba: 1, s_rainha: 1, s_leviata: 1 }, 'cartorio'],
].map(([id, n, ing, est]) => ({ id, n, ing: Object.fromEntries(Object.entries(ing).filter(e => e[1])), est }));

// O que o Seu Tião vende
export const LOJA = [['caldo', 15], ['frasco_tinta', 18], ['lanterna', 3], ['cafe', 25], ['madeira', 2], ['kit', 60], ['guarda_chuva', 120], ['luvas_couro', 220], ['botas_mola', 300], ['botijao', 380]];

// ---------------------------------------------------------------- inventário
export class Inventario {
  constructor(n = 40) { this.v = Array(n).fill(null); this.arm = null; this.amu = [null, null]; }
  conta(id) { return this.v.reduce((s, c) => s + (c && c[0] === id ? c[1] : 0), 0); }
  por(id, n = 1) {                                          // devolve o que não coube
    const max = ITENS[id].pilha;
    for (const c of this.v) if (c && c[0] === id && c[1] < max && n) { const m = Math.min(n, max - c[1]); c[1] += m; n -= m; }
    for (let i = 0; i < this.v.length && n; i++) if (!this.v[i]) { const m = Math.min(n, max); this.v[i] = [id, m]; n -= m; }
    return n;
  }
  tira(id, n = 1) { if (this.conta(id) < n) return false; for (let i = this.v.length - 1; i >= 0 && n; i--) { const c = this.v[i]; if (c && c[0] === id) { const m = Math.min(n, c[1]); c[1] -= m; n -= m; if (!c[1]) this.v[i] = null; } } return true; }
  tem(ing) { return Object.entries(ing).every(([k, n]) => this.conta(k) >= n); }
  faz(r) { if (!this.tem(r.ing)) return false; const copia = JSON.stringify(this.v); for (const [k, n] of Object.entries(r.ing)) this.tira(k, n); if (this.por(r.id, r.n)) { this.v = JSON.parse(copia); return false; } return true; }
  veste(i) {
    const c = this.v[i], it = c && ITENS[c[0]]; if (!it) return false;
    if (it.tipo === 'armadura') { this.v[i] = this.arm && [this.arm, 1]; this.arm = it.id; return true; }
    if (it.tipo === 'amuleto') { if (this.amu.includes(it.id)) return false; const k = this.amu[0] ? 1 : 0; this.v[i] = this.amu[k] && [this.amu[k], 1]; this.amu[k] = it.id; return true; }
    return false;
  }
  despe(onde) { const id = onde === 'arm' ? this.arm : this.amu[onde]; if (!id || this.por(id)) return false; if (onde === 'arm') this.arm = null; else this.amu[onde] = null; return true; }
  efeito(k) { return this.amu.some(a => a && ITENS[a][k]) || !!(this.arm && ITENS[this.arm][k]); }
  valor(k, base = 1) { return this.amu.reduce((s, a) => s * (a && ITENS[a][k] || 1), base); }
}
