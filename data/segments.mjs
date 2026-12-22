// ---------------------------------------------------------------------------
// Code couleur par public — « 1 client · 1 couleur · 1 parcours »
//   CHR (cafés, hôtels, restaurants)   → brun
//   Collectivités                       → sable
//   Installateurs, BET, maintenance     → bleu
// Une page sans public dominant garde la couleur du cabinet (neutre).
// ---------------------------------------------------------------------------

export const segments = {
  chr: { nom: 'Restaurants & hôtels', lien: '/secteurs/restauration-commerciale' },
  collectivites: { nom: 'Collectivités', lien: '/secteurs/restauration-collective' },
  installateurs: { nom: 'Installateurs & bureaux d’études', lien: '/secteurs/installateurs-cuisine' },
};

const regles = [
  ['collectivites', [
    /^\/secteurs\/restauration-collective/, /^\/services\/marches-publics/, /^\/services\/conception-cuisine-professionnelle\/cuisine-centrale/, /^\/label-qualite/,
    /^\/services\/audit-equipements\/(collectivites|cctp-collectivites|evolution-cuisine-collectivite|renouvellement-equipements|conception-marche-public)/,
    /^\/services\/formation-haccp\/haccp-restauration-collective/,
    /^\/actualites\/.*(collective|marches-publics|cuisine-centrale)/,
  ]],
  ['installateurs', [
    /^\/secteurs\/(installateurs-cuisine|architectes-bureaux-etude|entreprises-batiment|gms-production|blanchisserie-professionnelle|cabinet-recrutement)/,
    /^\/services\/(formation-techniciens|formation-maintenance|digitalisation|techacademy|accompagnement-recrutement|suivi-chantier|maintenance-technique|bureau-etudes-externalise)/,
    /^\/actualites\/(gmao-sur-mesure|formation-technicien)/,
    /^\/en\/services\/digitalisation/,
  ]],
  ['chr', [
    /^\/secteurs\/restauration-commerciale/, /^\/services\/conception-cuisine-professionnelle\/restaurants/,
    /^\/services\/audit-equipements\/(restaurants|starter-pack|reprise-restaurant|evolution-cuisine|franchise|suivi-ouverture|bilan-energetique)$/,
    /^\/services\/(formation-hotellerie|formation-haccp|conception-cuisine-professionnelle)/,
    /^\/actualites\/(ouvrir-restaurant|panne-equipement-chr|maintenance-preventive-cuisine-pro|normes-haccp|quest-ce-que-le-haccp|audit-energetique|digitalisation-restauration-roi|cout-total)/,
  ]],
];

export function segmentDe(chemin) {
  for (const [s, motifs] of regles) if (motifs.some((m) => m.test(chemin))) return s;
  return null;
}
