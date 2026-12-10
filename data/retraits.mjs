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

export const pagesRetirees = [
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
