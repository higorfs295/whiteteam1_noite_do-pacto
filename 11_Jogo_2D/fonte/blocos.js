// Tudo que ocupa um quadradinho do mundo. O índice na lista é o número gravado no mapa:
// bloco novo entra sempre no FIM, senão os mundos salvos mudam de cara.
//   s  sólido            n  nível mínimo da ferramenta     d  dureza (ciclos de 60 Hz com ferramenta nível 1)
//   t  desenho           c  cores [base, sombra, brilho]   l  luz que emite [r,g,b] de 0 a 1
//   cai  item que solta  dano  machuca quem encosta
const L = (id, nome, o) => ({ id, nome, s: 1, n: 1, d: 24, t: 'grao', c: ['#888', '#666', '#aaa'], cai: id, ...o });

export const BLOCOS = [
  L('ar', 'Ar', { s: 0, d: 0, cai: null }),
  L('terra', 'Terra', { d: 14, c: ['#6b4a35', '#4f3527', '#86604a'] }),
  L('grama', 'Terra com mato', { d: 14, t: 'grama', c: ['#6b4a35', '#4f3527', '#2f8a4c'], cai: 'terra' }),
  L('pedra', 'Pedra', { d: 30, t: 'pedra', c: ['#5a6270', '#424a57', '#737d8c'] }),
  L('concreto', 'Concreto', { d: 30, t: 'laje', c: ['#4a505e', '#343947', '#646c7d'] }),
  L('tijolo', 'Tijolo', { d: 30, t: 'tijolo', c: ['#8a4438', '#5e2c27', '#a85c4c'] }),
  L('madeira', 'Tábua', { d: 16, t: 'tabua', c: ['#8a5f3a', '#634127', '#a97b50'] }),
  L('tronco', 'Tronco', { s: 0, d: 40, t: 'tronco', c: ['#4c3a30', '#33261f', '#6a5343'], cai: 'madeira' }),
  L('folha', 'Folhagem', { s: 0, d: 6, t: 'folha', c: ['#24704a', '#185237', '#3c9a62'], cai: null }),
  L('areia', 'Areia', { d: 12, c: ['#c8ad7c', '#a68b5e', '#e0ca9e'] }),
  L('sal', 'Sal-estático', { d: 18, t: 'cristalino', c: ['#d9d3e6', '#b3a9c9', '#f6f2ff'] }),
  L('gelo', 'Gelo de memória', { d: 24, t: 'cristalino', c: ['#8cc4e0', '#6399bd', '#c9ecfa'] }),
  L('m_cobre', 'Minério de cobre', { d: 36, t: 'minerio', c: ['#d9813f', '#424a57', '#ffb27a'] }),
  L('m_ferro', 'Minério de ferro', { n: 2, d: 46, t: 'minerio', c: ['#c9b8a8', '#424a57', '#f0e4d8'] }),
  L('vidro_neon', 'Vidro-néon', { n: 2, d: 40, t: 'cristal', c: ['#ff4fa3', '#8c2060', '#ffc4e2'], l: [.75, .2, .5] }),
  L('m_prata', 'Minério de prata', { n: 3, d: 56, t: 'minerio', c: ['#dfe6f2', '#424a57', '#ffffff'], l: [.12, .14, .18] }),
  L('m_ambar', 'Âmbar do Núcleo', { n: 4, d: 70, t: 'minerio', c: ['#f0b44c', '#3a2620', '#ffe1a0'], l: [.45, .28, .08] }),
  L('cano', 'Cano', { d: 28, t: 'cano', c: ['#3f7d6e', '#28554b', '#66ab99'] }),
  L('micelio', 'Chão de micélio', { d: 14, t: 'grama', c: ['#4a4358', '#352f42', '#5fb7e6'], l: [.05, .12, .18] }),
  L('cinza', 'Pedra da Brasa', { n: 4, d: 60, t: 'pedra', c: ['#40302e', '#2b1f1f', '#5c4642'] }),
  L('brasa', 'Tinta em brasa', { n: 4, d: 60, t: 'brasa', c: ['#ff7a2e', '#a32c14', '#ffd37a'], l: [1, .45, .12], dano: 12, cai: 'cinza' }),
  L('chapeu', 'Chapéu de cogumelo', { s: 0, d: 10, t: 'folha', c: ['#4a7fe0', '#2f55a8', '#a9d4ff'], l: [.15, .32, .6], cai: 'esporo' }),
  L('talo', 'Talo de cogumelo', { s: 0, d: 24, t: 'tronco', c: ['#cfc6b8', '#a39a8c', '#ece5da'], cai: 'madeira' }),
  L('lanterna', 'Lanterna de tinta', { s: 0, d: 4, t: 'lanterna', c: ['#f0b44c', '#7a4c12', '#fff0c8'], l: [1, .78, .42] }),
  L('bancada', 'Bancada', { s: 0, d: 16, t: 'bancada', c: ['#8a5f3a', '#634127', '#b9c2cc'], movel: 1 }),
  L('forja', 'Forja da Brasa', { s: 0, d: 24, t: 'forja', c: ['#5a6270', '#343947', '#ff9a3c'], l: [.8, .4, .12], movel: 1 }),
  L('cartorio', 'Mesa de cartório', { s: 0, d: 30, t: 'cartorio', c: ['#5b3f73', '#3d2950', '#efe7d6'], l: [.2, .15, .3], movel: 1 }),
  L('bau', 'Baú', { s: 0, d: 24, t: 'bau', c: ['#a5702f', '#6b4418', '#f0c060'], movel: 1 }),
  L('porta', 'Porta de contrato', { s: 0, d: 20, t: 'porta', c: ['#8a5f3a', '#54371f', '#f0c060'], barra: 1 }),
  L('plataforma', 'Plataforma', { s: 0, d: 6, t: 'plataforma', c: ['#a97b50', '#634127', '#c99c6c'], plat: 1 }),
  L('cama', 'Cama', { s: 0, d: 16, t: 'cama', c: ['#b33a4e', '#6b2230', '#f1ece2'], movel: 1 }),
  L('nada', 'Terra sem nome', { d: 14, c: ['#8f918f', '#747674', '#aaacaa'] }),
  L('marmore', 'Mármore de prata', { d: 34, t: 'laje', c: ['#aeb7c6', '#8590a3', '#d5dce8'] }),
  L('espinho', 'Espinho', { s: 0, d: 10, t: 'espinho', c: ['#3f6b38', '#274523', '#d8c9a0'], dano: 8, cai: null }),
  L('letreiro_r', 'Letreiro vermelho', { s: 0, d: 8, t: 'letreiro', c: ['#ff4b5c', '#7a1f2b', '#ffd0d4'], l: [1, .22, .3] }),
  L('letreiro_a', 'Letreiro azul', { s: 0, d: 8, t: 'letreiro', c: ['#4ba8ff', '#1f4a7a', '#d0e8ff'], l: [.22, .55, 1] }),
  L('letreiro_p', 'Letreiro branco', { s: 0, d: 8, t: 'letreiro', c: ['#eef2fa', '#7d8899', '#ffffff'], l: [.8, .85, .95] }),
  L('bomba7', 'Bomba sete', { s: 0, d: 1e9, t: 'bomba7', c: ['#3f8d86', '#25524f', '#5fd3a0'], l: [.2, .7, .5], cai: null, movel: 1 }),
  L('clareira', 'Pedra da primeira mentira', { s: 0, d: 1e9, t: 'altar', c: ['#8b2a48', '#4d1428', '#f0b44c'], l: [.6, .15, .25], cai: null, movel: 1 }),
  L('elo', 'Elo da corrente do fundo', { s: 0, d: 1e9, t: 'altar', c: ['#4b6f88', '#2a4254', '#f0b44c'], l: [.2, .4, .6], cai: null, movel: 1 }),
  L('mesa_oca', 'Mesa das cinco cadeiras', { s: 0, d: 1e9, t: 'altar', c: ['#2a2340', '#17122a', '#b28dff'], l: [.45, .3, .7], cai: null, movel: 1 }),
  L('selo', 'Selo de cera', { s: 0, n: 1, d: 30, t: 'selo', c: ['#e0384c', '#8c1a2b', '#ffb0b8'], l: [.6, .12, .16], cai: 'coracao' }),
  L('sucata', 'Sucata', { d: 24, t: 'sucata', c: ['#7a6a5c', '#54473d', '#a8937f'] }),
  L('aco', 'Chapa', { n: 2, d: 44, t: 'laje', c: ['#55606e', '#3a434f', '#7d8b9c'] }),
];
export const B = Object.fromEntries(BLOCOS.map((b, i) => [b.id, i]));

// Paredes de fundo: não têm colisão, seguram monstro de nascer e impedem a luz do céu de entrar.
export const PAREDES = [
  { id: 'nada' },
  { id: 'terra', c: ['#33241c', '#271a14', '#3e2d24'], t: 'grao' },
  { id: 'pedra', c: ['#262b35', '#1c2029', '#303643'], t: 'pedra' },
  { id: 'tijolo', c: ['#43232a', '#2f181d', '#533038'], t: 'tijolo', casa: 1 },
  { id: 'concreto', c: ['#262a37', '#1b1e29', '#313646'], t: 'laje', casa: 1 },
  { id: 'janela', c: ['#26415c', '#152638', '#f0c878'], t: 'janela', l: [.34, .26, .14], casa: 1 },
  { id: 'madeira', c: ['#4a3524', '#352518', '#5b432f'], t: 'tabua', casa: 1 },
  { id: 'micelio', c: ['#25243a', '#1a1a2b', '#33355a'], t: 'grao' },
  { id: 'gelo', c: ['#2c4c63', '#203a4d', '#3b627d'], t: 'cristalino' },
  { id: 'cinza', c: ['#251816', '#1a100f', '#3a2420'], t: 'pedra' },
  { id: 'marmore', c: ['#515a6b', '#3f4757', '#626c7f'], t: 'laje', casa: 1 },
  { id: 'cano', c: ['#1d2b2b', '#141e1f', '#2c4443'], t: 'cano' },
];
export const P = Object.fromEntries(PAREDES.map((b, i) => [b.id, i]));
