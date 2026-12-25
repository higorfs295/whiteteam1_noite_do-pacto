// Deixa os módulos que dependem do navegador rodarem no Node: imagem vira tamanho lido do PNG, som vira silêncio.
import { register } from 'node:module';
register('data:text/javascript,' + encodeURIComponent(`
export async function resolve(e, c, n) { return e === 'virtual:imagens' ? { url: 'virtual:imagens', shortCircuit: true } : n(e, c); }
export async function load(u, c, n) { return u === 'virtual:imagens' ? { format: 'module', source: 'export default {}', shortCircuit: true } : n(u, c); }`));
const { IMG } = await import('../fonte/arte.js'); const fs = await import('node:fs'); const d = new URL('../../09_Universo_Expandido/Arte/monstros/', import.meta.url);
for (const f of fs.readdirSync(d)) { const b = fs.readFileSync(new URL(f, d)); IMG['m_' + f.slice(0, -4)] = { width: b.readUInt32BE(16), height: b.readUInt32BE(20) }; }
export const { Jogo, DIA, noite, horas } = await import('../fonte/jogo.js');
