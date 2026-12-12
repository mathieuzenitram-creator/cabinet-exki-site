// ---------------------------------------------------------------------------
// Génère vercel.json : en-têtes de sécurité et redirections 301 des anciennes
// URL du site Lovable. À relancer après tout ajout de page anglaise ou retrait.
//   node outils/redirections.mjs
// ---------------------------------------------------------------------------
import { readFile, writeFile, readdir } from 'node:fs/promises';
import { site, cheminsApplication } from '../data/site.mjs';
import { pagesRetirees, cibleRetrait } from '../data/retraits.mjs';

const fr = new Set();
for (const f of await readdir('data/pages')) {
  const p = JSON.parse(await readFile(`data/pages/${f}`, 'utf8'));
  if (!pagesRetirees.includes(p.chemin)) fr.add(p.chemin);
}
fr.add('/nous-contacter'); fr.add('/plan-du-site');
const en = new Set();
for (const f of await readdir('data/en')) en.add(JSON.parse(await readFile(`data/en/${f}`, 'utf8')).chemin);

const redirects = [];
const speciales = { '/configurateur': '/nous-contacter', '/simulateur': '/nous-contacter', '/secteurs': '/secteurs-activites' };
const r = (source, destination, permanent = true) => redirects.push({ source, destination, permanent });

r('/index.html', '/');
for (const c of pagesRetirees) r(c, cibleRetrait(c));
r('/configurateur', '/nous-contacter');
r('/simulateur', '/nous-contacter');
r('/secteurs', '/secteurs-activites');
r('/services/formation-maintenance', '/services/formation-maintenance-generaliste');
// Outils restés sur Lovable (espace client, TechAcademy, QCM, back-office) : redirection temporaire
for (const c of cheminsApplication) r(c, site.app + c, false);

// Anciennes URL anglaises et russes : la version anglaise si elle existe, sinon la page française
const ancien = await readFile('outils/migration/ancien-sitemap.xml', 'utf8');
const vues = new Set();
for (const [, loc] of ancien.matchAll(/<loc>https?:\/\/[^/]+([^<]*)<\/loc>/g)) {
  const m = loc.match(/^\/(en|ru)(\/.*)?$/);
  if (!m) continue;
  const reste = m[2] || '/';
  if (m[1] === 'en' && en.has(loc)) continue;
  let cible = pagesRetirees.includes(reste) ? cibleRetrait(reste) : speciales[reste] || reste;
  if (!fr.has(cible) && cible !== '/') cible = '/';
  if (vues.has(loc)) continue; vues.add(loc);
  r(loc, cible);
}
r('/ru', '/');
r('/ru/:chemin*', '/:chemin*');

const securite = [
  { key: 'X-Content-Type-Options', value: 'nosniff' },
  { key: 'X-Frame-Options', value: 'SAMEORIGIN' },
  { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
  { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=(), interest-cohort=()' },
  { key: 'Strict-Transport-Security', value: 'max-age=63072000; includeSubDomains; preload' },
  { key: 'Content-Security-Policy', value: "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; font-src 'self'; connect-src 'self'; frame-src https://www.youtube-nocookie.com; form-action 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'self'" },
];
const vercel = {
  $schema: 'https://openapi.vercel.sh/vercel.json',
  buildCommand: 'node build.mjs',
  outputDirectory: 'public',
  framework: null,
  cleanUrls: true,
  trailingSlash: false,
  headers: [
    { source: '/(.*)', headers: securite },
    { source: '/(assets|fonts|img)/(.*)', headers: [{ key: 'Cache-Control', value: 'public, max-age=31536000, immutable' }] },
    { source: '/sitemap.xml', headers: [{ key: 'Cache-Control', value: 'public, max-age=3600' }] },
  ],
  redirects,
};
await writeFile('vercel.json', JSON.stringify(vercel, null, 2) + '\n');
console.log(`vercel.json : ${redirects.length} redirections`);
