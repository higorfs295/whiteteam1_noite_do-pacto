// O Bestiário da pasta 09 cobre o mundo inteiro; este jogo se passa só nas Cortes.
// Entra quem tem o campo "jogo" (comportamento e velocidade), e só com as regiões que existem aqui.
import TODOS from '../../09_Universo_Expandido/dados/monstros.json' with { type: 'json' };
import REGIOES from '../../09_Universo_Expandido/dados/regioes.json' with { type: 'json' };
const DAQUI = new Set(REGIOES.filter(r => (r.terra ?? 'cortes') === 'cortes').map(r => r.id));
export const MONSTROS = TODOS.filter(m => m.jogo).map(m => ({ ...m, bioma: m.bioma.filter(b => DAQUI.has(b)) }));
