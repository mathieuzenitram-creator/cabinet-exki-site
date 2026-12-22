// ---------------------------------------------------------------------------
// Générateur du site statique Cabinet EXKI
//   node build.mjs   →   génère le dossier /public prêt à déployer sur Vercel
// Aucune dépendance : Node ≥ 20 suffit.
// ---------------------------------------------------------------------------
import { mkdir, writeFile, readFile, readdir, cp, rm } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { site, segments, agences } from './data/site.mjs';
import { page, ariane, schemaAriane, organisation, esc, absolue } from './src/layout.mjs';
import { formulaire } from './src/formulaire.mjs';
import { pagesRetirees, cibleRetrait, nettoyages, retirerChiffres } from './data/retraits.mjs';
import { segmentDe } from './data/segments.mjs';

const OUT = 'public';
const sitemap = [];           // { chemin, maj, priorite, alternates }
const toutes = new Map();     // chemin → page source (FR)

const lireJson = async (f) => JSON.parse(await readFile(f, 'utf8'));
const sansEmoji = (s) => s.replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}]\s?/gu, '');

// Petites corrections de forme héritées de l'extraction
function harmoniser(h) {
  h = h.replace(/^<ol>(?:(?!<\/ol>)[\s\S])*?Accueil[\s\S]*?<\/ol>/, '');               // fil d'Ariane interne de Lovable
  if (!h.startsWith('<section')) {                                                      // ouverture hors section
    const i = h.indexOf('<section>');
    h = i < 0 ? `<section>${h}</section>` : `<section>${h.slice(0, i)}</section>${h.slice(i)}`;
  }
  const fin = h.lastIndexOf('</section>') + 10;                                          // contenu après la dernière section
  if (fin < h.length && h.slice(fin).replace(/<a href="[^"]*"><\/a>/g, '').trim()) h = `${h.slice(0, fin)}<section>${h.slice(fin)}</section>`;
  return h
    .replace(/<a href="[^"]*">\s*<\/a>/g, '')                                        // liens vides (icônes)
    .replace(/<div class="carte"><p>([^<]{2,60})<\/p><\/div>(?=<h2>)/g, '<p>$1</p>')   // pastille au-dessus d'un titre
    .replace(/<p>([A-Z])<\/p>(?=<p>)/g, '')                                             // initiales d'avatar
    .replace(/^<section><div class="carte"><p>([^<]{2,60})<\/p><\/div>/, '<section><p class="contexte">$1</p>') // pastille du hero
    .replace(/\s*(→|->)\s*(?=<)/g, '')                                                 // flèches décoratives
    .replace(/<section>((?:<p>[^<]{1,80}<\/p>)?<h2>(?:(?!<\/h2>).)*<\/h2>)/g, '<section><div class="titre-section">$1</div>')
    .replace(/<div class="carte"><p>([^<]{1,14})<\/p><p>([^<]{2,40})<\/p><\/div>/g, (m, v, l) =>       // chiffres clés
      /\d/.test(v) || v.length <= 14 ? `<div class="carte chiffre"><p class="chiffre__valeur">${v}</p><p>${l}</p></div>` : m)
    .replace(/\s+\.\s/g, '. ').replace(/ ,/g, ',');
}

// Questions de FAQ : on reprend les questions du schéma FAQPage pour les marquer comme titres
function questionsFaq(h, schemas = []) {
  for (const s of schemas.filter((x) => x['@type'] === 'FAQPage')) {
    for (const q of s.mainEntity || []) {
      const t = esc(q.name).replace(/&quot;/g, '"');
      h = h.replace(`<p>${t}</p>`, `<h3 class="question">${t}</h3>`).replace(`<h3><h4 class="question">${t}</h4></h3>`, `<h3 class="question">${t}</h3>`).replace(`<h4 class="question">${t}</h4>`, `<h3 class="question">${t}</h3>`);
      // Réponse absente de l'extraction (accordéon fermé côté Lovable) : on la reprend du schéma
      const q3 = `<h3 class="question">${t}</h3>`;
      const i = h.indexOf(q3);
      if (i >= 0 && !h.startsWith('<p>', i + q3.length)) h = h.slice(0, i + q3.length) + `<p>${esc(q.acceptedAnswer?.text || '')}</p>` + h.slice(i + q3.length);
    }
  }
  // Affichage en accordéon : question visible, réponse au clic
  return h.replace(/<h3 class="question">(.*?)<\/h3><p>(.*?)<\/p>/g, '<details class="faq"><summary>$1</summary><p>$2</p></details>');
}

// Niveaux d'accompagnement (remplace le curseur interactif de l'ancien site)
const NIVEAUX = [
  ['Découverte', 'À partir de 490 € HT', 'Premier diagnostic et recommandations essentielles', ['Visite diagnostic de 2 heures', 'Rapport synthétique', 'Liste des priorités', 'Estimation budgétaire indicative']],
  ['Accompagné', 'À partir de 1 490 € HT', 'Audit structuré avec suivi', ['Audit complet sur site', 'Rapport détaillé illustré', "Plan d'action priorisé", 'Deux points de suivi', 'Assistance téléphonique']],
  ['Guidé', 'À partir de 2 990 € HT', 'Accompagnement du projet', ['Audit multicritères', "Plan d'implantation", 'Consultation et comparaison des fournisseurs', 'Suivi de projet mensuel', 'Réception des travaux']],
  ['Expert', 'À partir de 4 990 € HT', 'Pilotage complet', ['Coordination des intervenants', 'Suivi hebdomadaire', 'Contrôle qualité des installations', 'Prise en main par les équipes']],
  ['Sur mesure', 'Sur devis', 'Projets multi-sites ou atypiques', ['Analyse des besoins spécifiques', 'Équipe dédiée', 'Planning et prestations à la carte']],
];
const blocNiveaux = `<section class="niveaux"><div class="titre-section"><h2>Niveaux d’accompagnement</h2></div>
<p>Les prix indiqués sont des points de départ ; le devis dépend de la taille du projet et des déplacements.</p>
<ul class="niveaux__liste">${NIVEAUX.map(([n, prix, d, l]) => `<li><h3>${n}</h3><p class="niveaux__prix">${prix}</p><p>${d}</p><ul>${l.map((x) => `<li>${x}</li>`).join('')}</ul></li>`).join('')}</ul>
</section>`;

async function ecrire(chemin, html) {
  const fichier = chemin === '/' ? join(OUT, 'index.html') : join(OUT, chemin, 'index.html');
  await mkdir(dirname(fichier), { recursive: true });
  await writeFile(fichier, html, 'utf8');
}

// --- Chargement des contenus ----------------------------------------------
const complements = await lireJson('data/seo-complements.json');
const videos = await lireJson('data/videos.json');
const blocVideo = (p) => (videos[p.chemin] || []).map((v) => `<figure class="video"><iframe src="https://www.youtube-nocookie.com/embed/${v.id}" title="${esc(v.titre === 'Vidéo' ? p.h1 : v.titre)}" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></figure>`).join('');
for (const f of (await readdir('data/pages')).filter((f) => f.endsWith('.json')).sort()) {
  const p = await lireJson(join('data/pages', f));
  if (pagesRetirees.includes(p.chemin)) continue;
  Object.assign(p, complements[p.chemin] || {});
  p.html = p.html.replace('<!--niveaux-->', '<section class="niveaux-ici"></section>');
  p.html = harmoniser(sansEmoji(p.html));
  p.html = p.html.replace(/<section><h3>Choisissez votre niveau d'accompagnement<\/h3>.*?<\/section>/s, blocNiveaux).replace(/<section class="niveaux-ici"><\/section>/, blocNiveaux);
  if (nettoyages[p.chemin]) p.html = nettoyages[p.chemin](p.html);
  p.html = retirerChiffres(p.html);
  p.html = questionsFaq(p.html, p.schemas);
  for (const r of pagesRetirees) p.html = p.html.replaceAll(`href="${r}"`, `href="${cibleRetrait(r)}"`);
  p.h1 = sansEmoji(p.h1);
  toutes.set(p.chemin, p);
}
const pagesEn = new Map();
if (existsSync('data/en')) {
  for (const f of (await readdir('data/en')).filter((f) => f.endsWith('.json'))) {
    const p = await lireJson(join('data/en', f));
    pagesEn.set(p.fr, p);
  }
}

// --- Fil d'Ariane -----------------------------------------------------------
const alias = { '/services/formation-maintenance': '/services/formation-maintenance-generaliste', '/secteurs': '/services' };
const court = (t) => (t.length > 48 ? t.slice(0, 46).replace(/\s+\S*$/, '') + '…' : t);
function miettes(chemin, h1) {
  const m = [{ nom: 'Accueil', chemin: '/' }];
  const parts = chemin.split('/').filter(Boolean);
  let acc = '';
  parts.forEach((seg, i) => {
    acc += '/' + seg;
    const cible = alias[acc] || acc;
    const dernier = i === parts.length - 1;
    if (!dernier && !toutes.has(cible)) return;
    const nom = dernier ? court(h1) : segments[seg] || court(toutes.get(cible)?.h1 || seg);
    if (m.at(-1).chemin !== cible) m.push({ nom, chemin: cible });
  });
  return m;
}

// --- Bloc de contact en fin de page ----------------------------------------
function blocContact(langue = 'fr') {
  if (langue === 'en') return `<section class="relais"><h2>Tell us about your project</h2><p>We answer within one working day. Missions in France, Africa and Central Asia.</p><p class="relais__actions"><a class="action" href="/en/nous-contacter">Contact us</a> <a href="tel:${site.telephone.replace(/\s/g, '')}">${site.telephone}</a></p></section>`;
  return `<section class="relais"><h2>Parlons de votre projet</h2><p>Nous répondons sous un jour ouvré, depuis nos agences de Rouen, Bergerac et Aix-en-Provence.</p><p class="relais__actions"><a class="action" href="/nous-contacter">Nous contacter</a> <a href="tel:${site.telephone.replace(/\s/g, '')}">${site.telephoneAffiche}</a></p></section>`;
}

// --- Schémas de page : on rattache les URL au domaine canonique --------------
function schemasDePage(p) {
  return (p.schemas || []).map((s) => {
    const c = JSON.parse(JSON.stringify(s).replaceAll('https://www.cabinet-exki.com', site.url));
    if (c['@type'] === 'Article') {
      c.mainEntityOfPage = absolue(p.chemin);
      c.publisher = { '@id': site.url + '/#cabinet' };
      if (!c.image && p.image) c.image = absolue(p.image);
    }
    if (c['@type'] === 'Service') c.provider = { '@id': site.url + '/#cabinet' };
    if (c.url) c.url = absolue(p.chemin);
    return c;
  });
}
const premiereImage = (html) => (html.match(/<img src="([^"]+)"/) || [])[1];

// --- Accueil : seul gabarit dessiné à part ----------------------------------
function contenuAccueil(p) {
  const sections = p.html.match(/<section>.*?<\/section>/gs) || [];
  // Repères (sans la mission de Cotonou, mise en avant plus haut), actualités, FAQ, présentation, implantations
  const reperes = (sections[2] || '').replace(/<p>Mission en cours[\s\S]*?(?=<a href="\/references">)/, '');
  // Quatre derniers articles, dans l'ordre de la page Actualités
  const liste = toutes.get('/actualites')?.html || '';
  const articles = [...liste.matchAll(/<a href="(\/actualites\/[^"]+)"><div class="carte">([^<]*)<\/div><h3>([^<]*)<\/h3><p>([^<]*)<\/p><p>[^<]*<\/p><p>([^<]*)<\/p>/g)]
    .filter(([, lien]) => toutes.has(lien)).slice(0, 4);
  const blocArticles = `<section class="bande bande--chaude"><div class="bande__inner">
  <div class="bande__tete"><h2>Conseils et réglementation</h2><a href="/actualites">Tous les articles</a></div>
  <ul class="articles">${articles.map(([, lien, cat, titre, resume, date]) => `<li data-segment="${segmentDe(lien) || ''}"><a href="${lien}"><span class="articles__cat">${cat}</span><h3>${titre}</h3><p>${resume}</p><span class="articles__date">${date}</span></a></li>`).join('')}</ul>
</div></section>`;
  // Questions fréquentes en accordéon (mêmes questions que le schéma FAQPage)
  const faq = (p.schemas || []).find((s) => s['@type'] === 'FAQPage');
  const blocFaq = faq ? `<section class="bloc-accueil faq-accueil">
  <h2>Questions fréquentes</h2>
  <div>${faq.mainEntity.map((q) => `<details><summary>${esc(q.name)}</summary><p>${esc(q.acceptedAnswer.text)}</p></details>`).join('')}</div>
</section>` : '';
  const blocCabinet = `<section class="bande bande--inox"><div class="bande__inner cabinet-accueil">
  <div>
    <h2>Le connecteur de tous les métiers</h2>
    <p>Cabinet EXKI a été fondé par Eric Portier, spécialiste des équipements de cuisine professionnelle depuis plus de trente-cinq ans, et Christophe Saïs, ingénieur en maintenance et optimisation des équipements.</p>
    <p>Cabinet EXKI fait le lien entre tous les métiers de la cuisine et de la buanderie professionnelles : exploitants, chefs, gestionnaires de collectivités, installateurs, frigoristes, techniciens SAV, bureaux d’études. Nos consultants et formateurs viennent de ces métiers.</p>
    <p>Nous ne vendons aucun matériel : nos recommandations partent de votre besoin, pas d’une gamme à placer.</p>
    <p><a href="/equipe">Découvrir l’équipe</a></p>
  </div>
  <ul class="equipe-accueil">
    <li><img src="/img/team-eric.webp" alt="Eric Portier" width="1024" height="1024" loading="lazy" decoding="async"><strong>Eric Portier</strong><span>Président, cofondateur</span></li>
    <li><img src="/img/team-christophe.webp" alt="Christophe Saïs" width="1024" height="1024" loading="lazy" decoding="async"><strong>Christophe Saïs</strong><span>Directeur technique, cofondateur</span></li>
  </ul>
</div></section>`;
  const blocAgences = `<section class="bloc-accueil agences-accueil">
  <h2>Trois agences, une intervention nationale</h2>
  <ul>
    <li><a href="/agences/normandie"><span class="agences-accueil__ville">Rouen</span><span>Agence Normandie — Île-de-France, Hauts-de-France</span></a></li>
    <li><a href="/agences/nouvelle-aquitaine"><span class="agences-accueil__ville">Bergerac</span><span>Sud-Ouest — Nouvelle-Aquitaine, Occitanie</span></a></li>
    <li><a href="/agences/paca"><span class="agences-accueil__ville">Aix-en-Provence</span><span>Sud-Est — PACA, Auvergne-Rhône-Alpes</span></a></li>
  </ul>
</section>`;
  const suite = [reperes.replace('<section>', '<section class="bloc-accueil reperes-accueil">'), blocArticles, blocFaq, blocCabinet, blocAgences].join('\n');
  const porte = (cls, lien, nom, texte, img, alt, w, h) => `<a class="porte porte--${cls}" href="${lien}">
    <h2>${nom}</h2>
    <p>${texte}</p>
    <span class="porte__photo"><img src="/img/${img}" alt="${alt}" width="${w}" height="${h}" loading="lazy" decoding="async"></span>
    <span class="porte__fleche" aria-hidden="true"><svg viewBox="0 0 32 16" width="32" height="16"><path d="M0 8h30M23 1l7 7-7 7" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></span>
  </a>`;
  return `<section class="ouverture">
  <h1>Conseil, audit et formation pour les cuisines professionnelles</h1>
  <p class="ouverture__chapeau">Le connecteur de tous les métiers de la cuisine et de la buanderie professionnelles. Nous auditons, concevons et formons, de l’ouverture d’un restaurant au marché public d’une cuisine centrale.</p>
</section>
<nav class="portes" aria-label="Nos trois publics">
  ${porte('installateurs', '/secteurs/installateurs-cuisine', 'Installateurs &amp; bureaux d’études', 'Formation des techniciens, réponse aux appels d’offres, GMAO et outils numériques.', 'porte-installateurs.webp', 'Vue 3D d’une cuisine professionnelle conçue par le cabinet', 1000, 748)}
  ${porte('chr', '/secteurs/restauration-commerciale', 'Restaurants &amp; hôtels', 'Audit des équipements, ouverture ou reprise d’établissement, conception de cuisine et HACCP.', 'porte-chr.webp', 'Passe chaude d’un restaurant', 1000, 750)}
  ${porte('collectivites', '/secteurs/restauration-collective', 'Collectivités', 'Cuisines centrales, écoles, EHPAD : CCTP, marchés publics, renouvellement des équipements.', 'porte-collectivites.webp', 'Modélisation 3D d’une ligne de self-service conçue par le cabinet', 1200, 691)}
</nav>
<section class="bloc-accueil metiers">
  <h2>Trois métiers, un même interlocuteur</h2>
  <ul>
    <li><a href="/services/audit-equipements"><h3>Conseil &amp; audit</h3><p>Audit des équipements, conception 2D/3D, CCTP et marchés publics, suivi de chantier.</p></a></li>
    <li><a href="/services/formation"><h3>Formation</h3><p>Techniciens de cuisine pro, maintenance multi-technique, HACCP. Finançables par votre OPCO.</p></a></li>
    <li><a href="/services/digitalisation"><h3>Digitalisation</h3><p>GMAO, logiciel SAV, présence web pour installateurs et exploitants.</p></a></li>
  </ul>
</section>
<section class="bloc-accueil mission">
  <figure>
    <img src="/img/conception-plan-zones.webp" alt="Plan de zonage d’une cuisine professionnelle : réception, stockage, préparations, cuisson, laverie" width="997" height="715" loading="lazy" decoding="async">
    <figcaption>Plan de zonage établi par le bureau d’études : la marche en avant, de la réception à la laverie.</figcaption>
  </figure>
  <div>
    <h2>Chaque projet commence par le zonage</h2>
    <p>Avant de choisir un seul équipement, nous découpons la cuisine en zones et traçons les flux : marchandises, personnel, vaisselle, déchets. C’est ce plan qui évite les croisements entre propre et sale et fixe la place de chaque poste.</p>
    <p><a href="/services/conception-cuisine-professionnelle">Notre méthode de conception</a></p>
  </div>
</section>
<section class="bande bande--inox"><div class="bande__inner realisations">
  <h2>Réalisations du bureau d’études</h2>
  <p>Plans et rendus 3D produits par le cabinet pour ses projets de cuisine et de restauration.</p>
  <ul>
    <li><figure><img src="/img/realisation-corner-cuisson.webp" alt="Rendu 3D d’un corner de cuisson vitré avec rôtissoire et bacs gastronormes" width="1448" height="1086" loading="lazy" decoding="async"><figcaption>Corner de cuisson en salle</figcaption></figure></li>
    <li><figure><img src="/img/conception-plan-implantation.webp" alt="Plan d’implantation repéré d’un espace de restauration avec corners et buffets" width="1407" height="695" loading="lazy" decoding="async"><figcaption>Plan d’implantation repéré</figcaption></figure></li>
    <li><figure><img src="/img/realisation-buffet.webp" alt="Rendu 3D d’une ligne de buffet en bois et pierre avec plaques chauffantes" width="1254" height="1254" loading="lazy" decoding="async"><figcaption>Ligne de buffet</figcaption></figure></li>
    <li><figure><img src="/img/realisation-self.webp" alt="Modélisation 3D d’une salle de self avec ses lignes de distribution" width="1200" height="899" loading="lazy" decoding="async"><figcaption>Salle de self et lignes de distribution</figcaption></figure></li>
  </ul>
  <p><a href="/services/conception-cuisine-professionnelle">Découvrir la conception de cuisine</a></p>
</div></section>
${suite}`;
}

// --- Signature des articles ---------------------------------------------------
const AUTEURS = {
  'eric portier': { nom: 'Eric Portier', role: 'Président et cofondateur, spécialiste des équipements de cuisine professionnelle', photo: '/img/team-eric.webp' },
  'mathieu martinez': { nom: 'Mathieu Martinez', role: 'Consultant digitalisation, logiciels de maintenance et marchés publics', photo: '/img/team-mathieu.webp' },
  'christophe saïs': { nom: 'Christophe Saïs', role: 'Directeur technique et cofondateur, ingénieur maintenance', photo: '/img/team-christophe.webp' },
};
const MOIS_FR = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
function infosArticle(p) {
  const m = p.html.match(/<\/h1>[\s\S]*?<p>([^<]{3,40})<\/p><p>(\d{1,2}) ([^<\d]+) (\d{4})<\/p>/);
  if (!m) return null;
  const mois = MOIS_FR.indexOf(m[3].trim().toLowerCase());
  return { auteur: AUTEURS[m[1].trim().toLowerCase()], date: mois >= 0 ? `${m[4]}-${String(mois + 1).padStart(2, '0')}-${m[2].padStart(2, '0')}` : null };
}
function signature(a) {
  return `<section class="bloc-signature"><div class="titre-section" aria-hidden="true"></div><aside class="signature" aria-label="Auteur de l’article"><img src="${a.photo}" alt="${a.nom}" width="160" height="160" loading="lazy" decoding="async"><div><p class="signature__intro">Article rédigé par</p><p class="signature__main" aria-hidden="true">${a.nom}</p><p class="signature__nom">${a.nom}</p><p class="signature__role">${a.role}</p><p><a href="/equipe">Découvrir l’équipe du cabinet</a></p></div></aside></section>`;
}

// --- Pages FR ----------------------------------------------------------------
for (const p of toutes.values()) {
  if (p.chemin === '/nous-contacter') continue; // gabarit dédié plus bas
  const m = miettes(p.chemin, p.ariane || p.h1);
  const en = pagesEn.get(p.chemin);
  const alternates = en ? [{ langue: 'fr', chemin: p.chemin }, { langue: 'en', chemin: en.chemin }, { langue: 'x-default', chemin: p.chemin }] : [];
  const vide = '<section><h2>Vidéo pédagogique</h2></section>';
  const html = p.html.includes(vide)
    ? p.html.replace(vide, videos[p.chemin] ? `<section><h2>Vidéo pédagogique</h2>${blocVideo(p)}</section>` : '')
    : videos[p.chemin] ? p.html.replace('</section>', blocVideo(p) + '</section>') : p.html;
  const info = p.famille === 'article' ? infosArticle(p) : null;
  if (info?.auteur && !(p.schemas || []).some((s) => s['@type'] === 'Article')) p.schemas = [...(p.schemas || []), { '@context': 'https://schema.org', '@type': 'Article', headline: p.h1, description: p.description }];
  for (const s of (p.schemas || []).filter((s) => s['@type'] === 'Article' && info)) {
    if (info.auteur) s.author = { '@type': 'Person', name: info.auteur.nom, url: absolue('/equipe') };
    if (info.date) s.datePublished = info.date;
  }
  const corps = info?.auteur ? html + signature(info.auteur) : html;
  let contenu = p.famille === 'accueil' ? contenuAccueil(p) : `${ariane(m)}\n<div class="corps">${corps}</div>`;
  if (!['legal'].includes(p.famille)) contenu += '\n' + blocContact();
  const image = p.famille === 'accueil' ? '/img/conception-plan-zones.webp' : premiereImage(p.html);
  const schemas = [organisation(), schemaAriane(m), ...schemasDePage({ ...p, image })];
  await ecrire(p.chemin, page({
    segment: segmentDe(p.chemin), chemin: p.chemin, famille: p.famille, titre: p.titre || `${p.h1} | Cabinet EXKI`, description: p.description,
    contenu, schemas, alternates, image, type: p.famille === 'article' ? 'article' : 'website',
  }));
  sitemap.push({ chemin: p.chemin, maj: p.maj || p.date || site.miseAJour, priorite: p.chemin === '/' ? 1 : p.chemin.split('/').length <= 3 ? 0.8 : 0.6, alternates });
}

// --- Contact -----------------------------------------------------------------
{
  const chemin = '/nous-contacter';
  const m = miettes(chemin, 'Contact');
  const ag = agences.map((a) => `<li><a href="${a.chemin}">${esc(a.ville)}</a><br><span>${esc(a.nom)} — ${esc(a.zone)}</span></li>`).join('');
  const contenu = `${ariane(m)}
<div class="corps"><section class="contact">
  <div class="contact__tete">
    <h1>Nous contacter</h1>
    <p>Un audit, une cuisine à concevoir, une formation, un marché à préparer : décrivez-nous votre besoin. Nous revenons vers vous sous un jour ouvré.</p>
    <p class="contact__direct"><a class="contact__tel" href="tel:${site.telephone.replace(/\s/g, '')}">${site.telephoneAffiche}</a> <a href="mailto:${site.email}">${site.email}</a><span>Du lundi au vendredi, de 9 h à 18 h</span></p>
  </div>
  <div class="contact__grille">
    <div class="contact__infos">
      <h2>Ce qui se passe ensuite</h2>
      <ol class="contact__etapes">
        <li><h3>Sous un jour ouvré</h3><p>Un consultant vous rappelle ou vous répond par e-mail.</p></li>
        <li><h3>Un premier échange</h3><p>Vingt minutes au téléphone pour comprendre votre établissement, votre besoin et votre délai.</p></li>
        <li><h3>Une proposition écrite</h3><p>Le périmètre, le déroulé et le prix, sans engagement.</p></li>
      </ol>
      <h2>Nos agences</h2>
      <ul class="liste-agences">${ag}</ul>
      <p class="contact__siege">Siège : ${esc(site.adresse.rue)}, ${site.adresse.cp} ${esc(site.adresse.ville)}</p>
    </div>
    ${formulaire('fr')}
  </div>
</section></div>`;
  await ecrire(chemin, page({
    chemin, famille: 'contact', titre: 'Contact — audit, formation, conception | Cabinet EXKI',
    description: "Contactez Cabinet EXKI pour un audit d'équipements, une formation ou un projet de cuisine professionnelle. Réponse sous un jour ouvré. Rouen, Bergerac, Aix-en-Provence.",
    contenu, schemas: [organisation(), schemaAriane(m), { '@context': 'https://schema.org', '@type': 'ContactPage', url: absolue(chemin), about: { '@id': site.url + '/#cabinet' } }],
    alternates: pagesEn.has(chemin) ? [{ langue: 'fr', chemin }, { langue: 'en', chemin: '/en/nous-contacter' }, { langue: 'x-default', chemin }] : [],
  }));
  sitemap.push({ chemin, maj: site.miseAJour, priorite: 0.8, alternates: pagesEn.has(chemin) ? [{ langue: 'fr', chemin }, { langue: 'en', chemin: '/en/nous-contacter' }] : [] });
  await ecrire('/nous-contacter/merci', page({
    chemin: '/nous-contacter/merci', famille: 'contact', titre: 'Message envoyé | Cabinet EXKI', robots: 'noindex',
    description: 'Votre message a bien été transmis à Cabinet EXKI.',
    contenu: `<div class="corps"><section class="contact"><h1>Message envoyé</h1><p>Merci. Nous revenons vers vous sous un jour ouvré. Pour une urgence, appelez le <a href="tel:${site.telephone.replace(/\s/g, '')}">${site.telephoneAffiche}</a>.</p><p><a href="/">Retour à l’accueil</a></p></section></div>`,
  }));
}

// --- Pages EN ------------------------------------------------------------------
for (const p of pagesEn.values()) {
  const alternates = [{ langue: 'fr', chemin: p.fr }, { langue: 'en', chemin: p.chemin }, { langue: 'x-default', chemin: p.fr }];
  const m = p.chemin === '/en' ? [] : [{ nom: 'Home', chemin: '/en' }, { nom: p.h1, chemin: p.chemin }];
  let contenu = p.chemin === '/en' ? p.html : ariane(m) + `\n<div class="corps">${p.html}</div>`;
  if (p.formulaire) contenu = contenu.replace('<!--formulaire-->', formulaire('en'));
  else contenu += '\n' + blocContact('en');
  await ecrire(p.chemin, page({
    segment: segmentDe(p.chemin), chemin: p.chemin, langue: 'en', famille: p.famille || 'page', titre: p.titre, description: p.description, contenu, alternates,
    image: p.chemin === '/en' ? '/img/conception-plan-zones.webp' : premiereImage(p.html),
    schemas: [organisation(), ...(m.length ? [schemaAriane(m)] : [])],
  }));
  sitemap.push({ chemin: p.chemin, maj: site.miseAJour, priorite: 0.6, alternates });
}

// --- Plan du site --------------------------------------------------------------
{
  const groupes = [
    ['Services', (c) => c.startsWith('/services')],
    ['Expertises métiers', (c) => c.startsWith('/secteurs')],
    ['Actualités', (c) => c.startsWith('/actualites')],
    ['Label qualité', (c) => c.startsWith('/label-qualite')],
    ['Références', (c) => c.startsWith('/references')],
    ['Agences', (c) => c.startsWith('/agences')],
  ];
  const fr = [...toutes.values()].sort((a, b) => a.chemin.localeCompare(b.chemin));
  const vus = new Set();
  let html = '';
  for (const [titre, f] of groupes) {
    const ps = fr.filter((p) => f(p.chemin)); ps.forEach((p) => vus.add(p.chemin));
    html += `<h2>${titre}</h2><ul class="plan">${ps.map((p) => `<li><a href="${p.chemin}">${esc(p.h1)}</a></li>`).join('')}</ul>`;
  }
  const autres = fr.filter((p) => !vus.has(p.chemin));
  html = `<h2>Le cabinet</h2><ul class="plan">${autres.map((p) => `<li><a href="${p.chemin}">${esc(p.h1)}</a></li>`).join('')}</ul>` + html;
  const m = [{ nom: 'Accueil', chemin: '/' }, { nom: 'Plan du site', chemin: '/plan-du-site' }];
  await ecrire('/plan-du-site', page({
    chemin: '/plan-du-site', titre: 'Plan du site | Cabinet EXKI', description: 'Toutes les pages du site de Cabinet EXKI : services, expertises métiers, actualités, références et agences.',
    contenu: `${ariane(m)}<div class="corps"><section><h1>Plan du site</h1>${html}</section></div>`, schemas: [schemaAriane(m)],
  }));
  sitemap.push({ chemin: '/plan-du-site', maj: site.miseAJour, priorite: 0.3, alternates: [] });
}

// --- 404, sitemap, robots, fichiers statiques ------------------------------
await writeFile(join(OUT, '404.html'), page({
  chemin: '/404', titre: 'Page introuvable | Cabinet EXKI', robots: 'noindex', description: 'Cette page n’existe pas ou a été déplacée.',
  contenu: `<div class="corps"><section><h1>Page introuvable</h1><p>Cette adresse ne correspond à aucune page du site. Elle a peut-être été déplacée lors de la refonte.</p><p><a class="action" href="/">Retour à l’accueil</a> <a href="/plan-du-site">Plan du site</a></p></section></div>`,
}), 'utf8');

const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${sitemap.sort((a, b) => a.chemin.localeCompare(b.chemin)).map((u) => `  <url><loc>${absolue(u.chemin)}</loc><lastmod>${u.maj}</lastmod><priority>${u.priorite.toFixed(1)}</priority>${u.alternates.filter((a) => a.langue !== 'x-default').map((a) => `<xhtml:link rel="alternate" hreflang="${a.langue}" href="${absolue(a.chemin)}"/>`).join('')}</url>`).join('\n')}
</urlset>
`;
await writeFile(join(OUT, 'sitemap.xml'), xml, 'utf8');
await writeFile(join(OUT, 'robots.txt'), `User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /nous-contacter/merci\n\nSitemap: ${site.url}/sitemap.xml\n`, 'utf8');
await cp('static', OUT, { recursive: true });

console.log(`✓ ${sitemap.length} pages indexables générées dans /${OUT}`);
