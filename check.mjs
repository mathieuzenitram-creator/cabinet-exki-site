// Vérifie que chaque lien interne du site généré mène à une page existante
// (ou à une redirection déclarée dans vercel.json). Usage : node build.mjs && node check.mjs
import { readFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join } from 'node:path';

const vercel = JSON.parse(await readFile('vercel.json', 'utf8').catch(() => '{"redirects":[]}'));
const redirige = (c) => vercel.redirects.some((r) => new RegExp('^' + r.source.replace(/:\w+\*/g, '.*').replace(/:\w+/g, '[^/]+') + '$').test(c));
async function* fichiers(d) {
  for (const e of await readdir(d, { withFileTypes: true })) {
    const p = join(d, e.name);
    if (e.isDirectory()) yield* fichiers(p); else if (e.name.endsWith('.html')) yield p;
  }
}
const casses = new Map();
let n = 0;
for await (const f of fichiers('public')) {
  n++;
  const html = await readFile(f, 'utf8');
  for (const [, href] of html.matchAll(/href="(\/[^"#?]*)/g)) {
    const c = href.replace(/\/$/, '') || '/';
    const ok = existsSync(join('public', c, 'index.html')) || existsSync(join('public', c)) || c.startsWith('/api/') || redirige(c);
    if (!ok) casses.set(c, [...(casses.get(c) || []), f.replace('public', '').replace('/index.html', '') || '/']);
  }
  if (!/<title>[^<]{10,}<\/title>/.test(html)) console.log('titre manquant :', f);
  if (!/name="description" content="[^"]{50,}"/.test(html) && !/noindex/.test(html)) console.log('description manquante :', f);
  if ((html.match(/<h1[ >]/g) || []).length !== 1) console.log('h1 ≠ 1 :', f, (html.match(/<h1[ >]/g) || []).length);
}
for (const [c, pages] of casses) console.log(`lien cassé ${c}  ← ${pages.slice(0, 3).join(', ')}${pages.length > 3 ? ` (+${pages.length - 3})` : ''}`);
console.log(`${n} fichiers HTML vérifiés, ${casses.size} cible(s) cassée(s)`);
process.exitCode = casses.size ? 1 : 0;
