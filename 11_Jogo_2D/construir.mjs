// Junta tudo num HTML só, que abre com dois cliques e sem internet.   Uso: node construir.mjs [--olhar]
import { build, context } from 'esbuild';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const AQUI = path.dirname(fileURLToPath(import.meta.url)), RAIZ = path.join(AQUI, '..'), ARTE = path.join(RAIZ, '09_Universo_Expandido/Arte'), PAG = path.join(RAIZ, '06_Historia_Noite_do_Pacto/Pagina_interativa/img');
const FERAS = JSON.parse(fs.readFileSync(path.join(RAIZ, '09_Universo_Expandido/dados/monstros.json'), 'utf8')).filter(m => m.jogo).flatMap(m => [m.id, ...m.var.map(v => v.id)]);   // só a arte de quem aparece no jogo
const b64 = f => fs.readFileSync(f).toString('base64');
function imagens() {
  const o = {}, poe = (pasta, pre, so) => { for (const f of fs.readdirSync(pasta).sort()) if (f.endsWith('.png') && (!so || so.includes(f.slice(0, -4)))) o[pre + f.slice(0, -4)] = 'data:image/png;base64,' + b64(path.join(pasta, f)); };
  poe(path.join(ARTE, 'personagens'), 'p_'); poe(path.join(ARTE, 'povos'), 'povo_', ['capivano']); poe(path.join(ARTE, 'monstros'), 'm_', FERAS);
  poe(PAG, '', ['cidade_1', 'cidade_2', 'cidade_3', 'bombas', 'mare', 'sp_corvina', 'sp_doc', 'sp_lirio', 'sp_ivone', 'sp_ysolde', 'sp_bene']); return o;
}
const virtual = { name: 'imagens', setup(b) { b.onResolve({ filter: /^virtual:imagens$/ }, () => ({ path: 'imagens', namespace: 'v' })); b.onLoad({ filter: /.*/, namespace: 'v' }, () => ({ contents: 'export default ' + JSON.stringify(imagens()), loader: 'js' })); } };
const montar = { name: 'montar', setup(b) { b.onEnd(r => {
  if (r.errors.length) return; const js = r.outputFiles[0].text.replaceAll('</script', '<\\/script'), fonte = (n, a, p = 400) => `@font-face{font-family:${n};font-weight:${p};src:url(data:font/woff2;base64,${b64(path.join(AQUI, 'fonte/fontes', a))})}`;
  const css = [fonte('Pixelify', 'pixelify-sans-latin-400-normal.woff2'), fonte('Silkscreen', 'silkscreen-latin-400-normal.woff2'), fonte('Atkinson', 'atkinson-hyperlegible-latin-400-normal.woff2'), fonte('Atkinson', 'atkinson-hyperlegible-latin-700-normal.woff2', 700), fs.readFileSync(path.join(AQUI, 'fonte/estilo.css'), 'utf8')].join('\n');
  const html = fs.readFileSync(path.join(AQUI, 'fonte/index.html'), 'utf8').replace('/*CSS*/', () => css).replace('/*JS*/', () => js), sai = path.join(AQUI, 'jogar/Noite_do_Pacto_2D.html');
  fs.mkdirSync(path.dirname(sai), { recursive: true }); fs.writeFileSync(sai, html); console.log(path.relative(RAIZ, sai), (html.length / 1024).toFixed(0), 'KB'); }); } };
const op = { entryPoints: [path.join(AQUI, 'fonte/principal.js')], bundle: true, minify: true, write: false, format: 'iife', target: 'es2021', charset: 'utf8', plugins: [virtual, montar], logLevel: 'warning' };
if (process.argv.includes('--olhar')) { const c = await context(op); await c.watch(); console.log('olhando a pasta fonte/ (Ctrl+C sai)'); } else await build(op);
