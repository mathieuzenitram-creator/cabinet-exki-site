// ---------------------------------------------------------------------------
// Contenus du site Lovable volontairement NON repris (décembre 2026).
//
// Ces références et témoignages portent des noms génériques (« Restaurant Le
// Gourmet », « Brasserie Express », « Hôtel Le Palace »…) et des chiffres ronds
// sans source : tout indique des contenus de démonstration générés lors de la
// création du site. Les publier comme de vrais clients exposerait le cabinet
// (pratique commerciale trompeuse, art. L121-2 du Code de la consommation).
//
// Pour remettre un contenu réel : retirer sa ligne ci-dessous et relancer le build.
// ---------------------------------------------------------------------------

// Formations hôtellerie (réception, spa, night audit…) : hors du cœur de métier
// cuisine et buanderie professionnelles, retirées à la demande de Mathieu (12/2026).
// L'initiation à la cuisine professionnelle (programme scolaire) est conservée.
export const pagesHotellerie = [
  '/services/formation-hotellerie',
  '/services/formation-hotellerie/bar-mixologie',
  '/services/formation-hotellerie/catalogue',
  '/services/formation-hotellerie/conciergerie-services-premium',
  '/services/formation-hotellerie/evenementiel-banquets',
  '/services/formation-hotellerie/excellence-service-client',
  '/services/formation-hotellerie/gouvernance-housekeeping',
  '/services/formation-hotellerie/hygiene-securite-hoteliere',
  '/services/formation-hotellerie/management-hotelier',
  '/services/formation-hotellerie/night-audit',
  '/services/formation-hotellerie/reception-accueil',
  '/services/formation-hotellerie/revenue-management',
  '/services/formation-hotellerie/savoir-etre-elegance',
  '/services/formation-hotellerie/service-salle-restaurant',
  '/services/formation-hotellerie/spa-bien-etre',
  '/services/formation-hotellerie/technologies-hotelieres',
];

// Formation hygiène alimentaire 14 h : retirée en attendant de confirmer
// l'enregistrement de l'organisme auprès de la DRAAF (décision du 12/12/2026).
export const pagesFormationSuspendues = ['/services/formation-haccp/hygiene-alimentaire'];

// Simplification du site (décision du 12/12/2026) : pages doublons fusionnées
// dans une page plus complète ; l'ancienne adresse redirige (301) vers la cible.
export const fusions = {
  '/services/conseil-audit': '/services/audit-equipements',
  '/catalogue': '/services',
  '/secteurs-activites': '/services',
  '/services/audit-equipements/evolution-cuisine-collectivite': '/services/audit-equipements/evolution-cuisine',
  '/services/audit-equipements/cctp-collectivites': '/services/marches-publics',
  '/services/audit-equipements/conception-marche-public': '/services/marches-publics',
  '/services/audit-equipements/suivi-ouverture': '/services/audit-equipements/starter-pack',
  '/services/digitalisation-installateurs': '/services/digitalisation/presence-web',
  '/services/digitalisation/nouvelle-image': '/services/digitalisation/presence-web',
  '/services/digitalisation/boutique-en-ligne': '/services/digitalisation/presence-web',
  '/services/digitalisation/accompagnement-complet': '/services/digitalisation/presence-web',
  '/secteurs/entreprises-batiment': '/secteurs/architectes-bureaux-etude',
  '/secteurs/cabinet-recrutement': '/services/accompagnement-recrutement',
};

export const cibleRetrait = (chemin) => fusions[chemin] || (pagesHotellerie.includes(chemin) ? '/services/formation'
  : pagesFormationSuspendues.includes(chemin) ? '/services/formation-haccp' : '/references');

export const pagesRetirees = [
  ...Object.keys(fusions),
  ...pagesHotellerie,
  ...pagesFormationSuspendues,
  '/references/restaurant-le-gourmet',
  '/references/brasserie-express',
  '/references/hotel-le-palace',
  '/references/hotel-grand-confort',
  '/references/install-pro-services',
  '/references/cuisine-collective',
  '/references/equipements-pro-plus',
];

const section = (motif) => new RegExp(`<section>(?:(?!</section>)[\\s\\S])*?${motif}[\\s\\S]*?</section>`, 'g');

export const nettoyages = {
  '/': (h) => h
    // témoignages signés et mur de logos
    .replace(/<div class="grille"><div class="carte"><p>"L'audit réalisé[\s\S]*?<\/div><\/div>(?=<p>Mission en cours)/, '')
    .replace(/<p>Nos clients nous recommandent<\/p>[\s\S]*?(?=<a href="\/references">Voir toutes nos références)/, '')
    .replace('<a href="/references">Nos références</a>', '')
    .replace('<h2>Des clients satisfaits</h2>', '<h2>Le cabinet en quelques repères</h2>')
    .replace('<p>Découvrez les témoignages de nos clients et les résultats concrets de nos accompagnements</p>', '')
    .replace('<p>Ils nous font confiance</p>', '<p>Repères</p>'),
  '/references': (h) => h
    .replace(section('Nos références en France'), '')
    .replace(section('Nos clients</h2>'), ''),
  '/secteurs/blanchisserie-professionnelle': (h) => h.replace(section('Cas Client : Hôtel Grand Confort'), ''),
};

// ---------------------------------------------------------------------------
// Chiffres sur l'activité du cabinet repris de Lovable, retirés en décembre 2026 :
// invérifiables et contradictoires d'une page à l'autre (20+ projets/an contre
// 500+ audits, 80+ contre 200+ personnes formées, 95 %, 98 % et 85 % de
// satisfaction…). À remettre une fois établis à partir de données réelles.
// ---------------------------------------------------------------------------
export const chiffresRetires = [
  ['20+', 'Projets par an'], ['80+', 'Professionnels formés'], ['95%', 'Satisfaction client'], ['95%', 'Taux de satisfaction'],
  ['500+', 'Audits réalisés'], ['+500', 'Projets'], ['98%', 'Clients satisfaits'], ['200+', 'Techniciens formés'],
  ['100%', 'Taux de réussite'], ['50+', 'Sites créés'], ['+40%', 'Croissance moyenne'], ['24/7', 'Support'],
  ['24h', 'Support réactif'], ['85%', 'clients satisfaits'], ['x2', 'taux de réussite'], ['25+', 'Années d&#39;expertise'], ['25+', "Années d'expertise"],
];

// Repères vérifiables, à la place des chiffres d'activité sur l'accueil et la page Références
export const reperes = '<div class="grille">'
  + '<div class="carte chiffre"><p class="chiffre__valeur">3</p><p>Agences : Rouen, Bergerac, Aix-en-Provence</p></div>'
  + '<div class="carte chiffre"><p class="chiffre__valeur">35 ans</p><p>D’expérience en équipement de cuisine professionnelle</p></div>'
  + '<div class="carte chiffre"><p class="chiffre__valeur">OPCO</p><p>Formations finançables par votre OPCO</p></div>'
  + '<div class="carte chiffre"><p class="chiffre__valeur">International</p><p>France, Afrique de l’Ouest, Asie centrale</p></div>'
  + '</div>';

export function retirerChiffres(h) {
  // Bloc de repères d'activité (accueil, références) → repères vérifiables
  h = h.replace(/<div class="grille">(?:<div class="carte[^"]*">(?:<p[^>]*>[^<]*<\/p>){1,2}<\/div>)+<\/div>/g,
    (m) => (m.includes('Projets par an') ? reperes : m));
  for (const [v, l] of chiffresRetires) {
    const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    h = h.replace(new RegExp(`<div class="carte chiffre"><p class="chiffre__valeur">${esc(v)}</p><p>${esc(l)}</p></div>`, 'g'), '');
  }
  return h.replace(/<div class="grille">\s*<\/div>/g, '');
}
