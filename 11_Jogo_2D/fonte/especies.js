// Traduz o Bestiário (pasta 09) pra números de jogo. Não há monstro escrito à mão aqui: só as contas.
import MONSTROS from '../../09_Universo_Expandido/dados/monstros.json' with { type: 'json' };
const PAPEL = { bruto: [1.3, 0, 1.15], agil: [.8, 0, 1], atirador: [.85, 0, 1], conjurador: [.75, 0, 1.05], enxame: [.7, 0, .85], guardiao: [1.1, 3, .9], chefe: [1, 2, 1] };
// Elemento que dobra o dano, lido do campo "fraqueza" de cada ficha. Quem não tem elemento usa outra regra (ver DECISOES.md).
export const FRACO = { rato: 'som', lodo: 'gelo', pixel: 'luz', espinheiro: 'fogo', aranha: 'fogo', escorpiao: 'agua', golem: 'oficio', bomba: 'oficio', cupim: 'fogo', lobo: 'fogo', salamandra: 'agua', mariposa: 'luz', rainha: 'ferro', goteira: 'oficio', caranguejo: 'oficio' };
export const NOME_EL = { som: 'som agudo', gelo: 'gelo', luz: 'luz', fogo: 'fogo', agua: 'água', oficio: 'ferramenta', ferro: 'ferro' };
export const VIDA_CHEFE = { bomba: 1000, rainha: 2300, leviata: 4200, tabeliao: 7000 };
export const ESPECIES = {};
for (const m of MONSTROS) for (const v of [m, ...m.var]) {
  const [pv, df, pd] = PAPEL[v.papel];
  ESPECIES[v.id] = { id: v.id, base: m.id, nome: v.nome, nd: v.nd, papel: v.papel, ia: m.jogo.ia, vel: m.jogo.vel * (v === m ? 1 : 1.12), bioma: m.bioma, promessa: m.promessa, desc: v === m ? m.desc : v.muda, fraq: m.fraq, fraco: FRACO[m.id] || '', variante: v !== m, chefe: !!m.chefe,
    vida: VIDA_CHEFE[v.id] || Math.round((14 + v.nd * 13) * pv), dano: Math.round((7 + v.nd * 4.6) * pd), def: Math.round(v.nd * 1.1) + df, var: v === m ? m.var.map(x => x.id) : [] };
}
export const COMUNS = Object.values(ESPECIES).filter(e => !e.chefe && !e.variante);
// Quem pode aparecer: bioma certo e ND até o teto; se o lugar só tem coisa pior, vem a mais fraca de lá.
export function candidatos(bioma, teto) { const l = COMUNS.filter(e => e.bioma.includes(bioma)), ok = l.filter(e => e.nd <= teto); return ok.length ? ok : l.sort((a, b) => a.nd - b.nd).slice(0, 1); }
export const danoEm = (dano, def) => Math.max(1, Math.round(dano - def * .5));
