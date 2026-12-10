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
