// ---------------------------------------------------------------------------
// Gabarit commun : <head>, en-tête, pied de page, données structurées
// ---------------------------------------------------------------------------
import { site, navigation, piedDePage, agences } from '../data/site.mjs';

export const esc = (s = '') => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
export const absolue = (chemin) => site.url + (chemin === '/' ? '' : chemin);

const VERSION = Date.now().toString(36);

function enTete(cheminCourant, langue, segment) {
  const nav = langue === 'en' ? NAV_EN : navigation;
  const liens = nav.map(({ libelle, chemin }) => {
    const actif = cheminCourant === chemin || cheminCourant.startsWith(chemin + '/') || (segment && nav === navigation && navigation.find((n) => n.chemin === chemin)?.segment === segment);
    return `<li><a href="${chemin}"${actif ? ' aria-current="page"' : ''}>${esc(libelle)}</a></li>`;
  }).join('');
  const contact = langue === 'en' ? ['/en/nous-contacter', 'Contact us'] : ['/nous-contacter', 'Nous contacter'];
  return `<header class="entete">
  <div class="entete__barre">
    <a class="marque" href="${langue === 'en' ? '/en' : '/'}" aria-label="Cabinet EXKI — accueil">
      <img src="/img/${segment === 'chr' || segment === 'installateurs' ? 'logo-exki-blanc-96.png' : 'logo-exki-96.png'}" alt="" width="45" height="48"><span>Cabinet EXKI</span>
    </a>
    <nav class="nav-large" aria-label="${langue === 'en' ? 'Main navigation' : 'Navigation principale'}">
      <ul>${liens}</ul>
      <a class="entete__contact" href="${contact[0]}">${contact[1]}</a>
    </nav>
    <details class="menu">
      <summary aria-label="Menu"><span></span></summary>
      <nav aria-label="Menu">
        <ul>${liens}</ul>
        <a class="entete__contact" href="${contact[0]}">${contact[1]}</a>
      </nav>
    </details>
  </div>
</header>`;
}

const NAV_EN = [
  { libelle: 'Consulting & audit', chemin: '/en/services/conseil-audit' },
  { libelle: 'Training', chemin: '/en/services/formation' },
  { libelle: 'Digital', chemin: '/en/services/digitalisation' },
  { libelle: 'The firm', chemin: '/en/equipe' },
];

function pied(langue) {
  const en = langue === 'en';
  const colonnes = en ? '' : piedDePage.map((c) => `<div><h2>${esc(c.titre)}</h2><ul>${c.liens.map(([l, h]) => `<li><a href="${h}">${esc(l)}</a></li>`).join('')}</ul></div>`).join('');
  const ag = agences.map((a) => `<li><a href="${a.chemin}">${esc(a.ville)}</a> <span>${esc(a.nom)}</span></li>`).join('');
  return `<footer class="pied">
  <div class="pied__grille">
    <div class="pied__cabinet">
      <p class="pied__nom">Cabinet EXKI</p>
      <p>${en ? 'Consulting, audit and training for the food service industry.' : esc(site.slogan) + '.'}</p>
      <p><a href="tel:${site.telephone.replace(/\s/g, '')}">${site.telephoneAffiche}</a><br><a href="mailto:${site.email}">${site.email}</a></p>
      <ul class="pied__agences">${ag}</ul>
    </div>
    ${colonnes}
  </div>
  <div class="pied__bas">
    <p>${esc(site.nom)} — ${esc(site.forme)} — ${esc(site.rcs)} — ${esc(site.adresse.rue)}, ${site.adresse.cp} ${esc(site.adresse.ville)}</p>
    <ul>
      <li><a href="/mentions-legales">${en ? 'Legal notice' : 'Mentions légales'}</a></li>
      <li><a href="/politique-confidentialite">${en ? 'Privacy' : 'Confidentialité'}</a></li>
      <li><a href="/cgv">CGV</a></li>
      <li><a href="/plan-du-site">${en ? 'Sitemap' : 'Plan du site'}</a></li>
      <li><a href="${site.app}/espace-client/installateurs/login" rel="nofollow">${en ? 'Client area' : 'Espace client'}</a></li>
      <li><a href="${en ? '/' : '/en'}" hreflang="${en ? 'fr' : 'en'}" lang="${en ? 'fr' : 'en'}">${en ? 'Français' : 'English'}</a></li>
    </ul>
  </div>
</footer>`;
}

export function organisation() {
  return {
    '@context': 'https://schema.org',
    '@type': 'ProfessionalService',
    '@id': site.url + '/#cabinet',
    name: site.nom,
    alternateName: 'EXKI',
    url: site.url,
    logo: site.url + '/img/logo-exki-192.png',
    image: site.url + '/img/icon-512.png',
    description: "Cabinet de conseil pour les acteurs de la restauration : audit d'équipements de cuisine professionnelle, conception, formation technique et HACCP, digitalisation.",
    email: site.email,
    telephone: site.telephone,
    address: { '@type': 'PostalAddress', streetAddress: site.adresse.rue, postalCode: site.adresse.cp, addressLocality: site.adresse.ville, addressRegion: site.adresse.region, addressCountry: 'FR' },
    areaServed: { '@type': 'Country', name: 'France' },
    sameAs: [site.linkedin],
  };
}

export function schemaAriane(miettes) {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: miettes.map((m, i) => ({ '@type': 'ListItem', position: i + 1, name: m.nom, item: absolue(m.chemin) })),
  };
}

export function ariane(miettes) {
  if (miettes.length < 2) return '';
  return `<nav class="ariane" aria-label="Fil d’Ariane"><ol>${miettes.map((m, i) =>
    i === miettes.length - 1 ? `<li aria-current="page">${esc(m.nom)}</li>` : `<li><a href="${m.chemin}">${esc(m.nom)}</a></li>`).join('')}</ol></nav>`;
}

/**
 * Page complète.
 * @param {object} p  { chemin, titre, description, contenu, schemas, langue, alternates, image, type, robots }
 */
export function page(p) {
  const langue = p.langue || 'fr';
  const canon = absolue(p.chemin);
  const alternates = (p.alternates || []).map((a) => `<link rel="alternate" hreflang="${a.langue}" href="${absolue(a.chemin)}">`).join('\n  ');
  const image = p.image ? absolue(p.image) : site.url + '/img/partage.jpg';
  const schemas = (p.schemas || []).map((s) => `<script type="application/ld+json">${JSON.stringify(s).replace(/</g, '\\u003c')}</script>`).join('\n  ');
  const html = `<!doctype html>
<html lang="${langue}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(p.titre)}</title>
  <meta name="description" content="${esc(p.description)}">
  <link rel="canonical" href="${canon}">
  ${alternates}
  ${p.robots ? `<meta name="robots" content="${p.robots}">` : ''}
  <meta property="og:type" content="${p.type === 'article' ? 'article' : 'website'}">
  <meta property="og:site_name" content="Cabinet EXKI">
  <meta property="og:locale" content="${langue === 'en' ? 'en_GB' : 'fr_FR'}">
  <meta property="og:title" content="${esc(p.titre)}">
  <meta property="og:description" content="${esc(p.description)}">
  <meta property="og:url" content="${canon}">
  <meta property="og:image" content="${image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#0f2a48">
  <link rel="icon" href="/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preload" href="/fonts/schibsted-grotesk.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/style.css?v=${VERSION}">
  ${schemas}
</head>
<body class="famille-${p.famille || 'page'}"${p.segment ? ` data-segment="${p.segment}"` : ''}>
<a class="evitement" href="#contenu">${langue === 'en' ? 'Skip to content' : 'Aller au contenu'}</a>
${enTete(p.chemin, langue, p.segment)}
<main id="contenu">
${p.contenu}
</main>
${pied(langue)}
</body>
</html>
`
  return p.segment && langue === 'fr' ? html.replace(/href="\/nous-contacter"/g, `href="/nous-contacter?profil=${p.segment}"`) : html;
}
