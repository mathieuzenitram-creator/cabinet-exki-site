// ---------------------------------------------------------------------------
// Données générales du site — tout ce qui change rarement se modifie ici.
// ---------------------------------------------------------------------------

export const site = {
  nom: 'Cabinet EXKI',
  url: 'https://cabinet-exki.com',
  slogan: 'Conseil, audit et formation pour les acteurs de la restauration',
  email: 'e.portier@cabinet-exki.com',
  telephone: '+33 6 41 83 02 78',
  telephoneAffiche: '06 41 83 02 78',
  forme: 'SAS au capital de 5 000 €',
  rcs: 'RCS Dieppe 102 488 350',
  adresse: { rue: "23 Grand'Rue", cp: '76270', ville: 'Mesnières-en-Bray', region: 'Normandie' },
  linkedin: 'https://www.linkedin.com/company/cabinet-exki',
  // Outils (espace client, TechAcademy, QCM, back-office) : restent sur Lovable
  // jusqu'à leur migration. Brancher ce sous-domaine dans Lovable avant de basculer les DNS.
  app: 'https://app.cabinet-exki.com',
  miseAJour: '2026-12-10',
};

export const agences = [
  { chemin: '/agences/normandie', nom: 'Siège — Normandie', ville: 'Rouen', zone: 'Île-de-France, Normandie, Hauts-de-France' },
  { chemin: '/agences/nouvelle-aquitaine', nom: 'Agence Sud-Ouest', ville: 'Bergerac', zone: 'Nouvelle-Aquitaine, Occitanie' },
  { chemin: '/agences/paca', nom: 'Agence Sud-Est', ville: 'Aix-en-Provence', zone: 'PACA, Auvergne-Rhône-Alpes' },
];

// Navigation principale
export const navigation = [
  { libelle: 'Installateurs & BET', chemin: '/secteurs/installateurs-cuisine', segment: 'installateurs' },
  { libelle: 'Restaurants & hôtels', chemin: '/secteurs/restauration-commerciale', segment: 'chr' },
  { libelle: 'Collectivités', chemin: '/secteurs/restauration-collective', segment: 'collectivites' },
  { libelle: 'Formation', chemin: '/services/formation' },
  { libelle: 'Le cabinet', chemin: '/equipe' },
];

// Pied de page
export const piedDePage = [
  {
    titre: 'Conseil & audit',
    liens: [
      ['Audit des équipements', '/services/audit-equipements'],
      ['Conception de cuisine', '/services/conception-cuisine-professionnelle'],
      ['Suivi de chantier', '/services/suivi-chantier'],
      ['Marchés publics', '/services/marches-publics'],
      ['Maintenance technique', '/services/maintenance-technique'],
      ['Label qualité', '/label-qualite'],
    ],
  },
  {
    titre: 'Formation',
    liens: [
      ['Techniciens cuisine pro', '/services/formation-techniciens'],
      ['Maintenance généraliste', '/services/formation-maintenance-generaliste'],
      ['HACCP', '/services/formation-haccp'],
      ['Métiers de l’hôtellerie', '/services/formation-hotellerie'],
      ['TechAcademy', '/services/techacademy'],
    ],
  },
  {
    titre: 'Le cabinet',
    liens: [
      ['L’équipe', '/equipe'],
      ['Références', '/references'],
      ['Actualités', '/actualites'],
      ['Catalogue des prestations', '/catalogue'],
      ['Expertises métiers', '/secteurs-activites'],
      ['Nous contacter', '/nous-contacter'],
    ],
  },
];

// Libellés des segments d'URL pour le fil d'Ariane
export const segments = {
  services: 'Services', secteurs: 'Expertises métiers', 'secteurs-activites': 'Expertises métiers',
  actualites: 'Actualités', references: 'Références', agences: 'Agences', 'label-qualite': 'Label qualité',
  'hygiene-cuisine': 'Hygiène en cuisine', equipe: 'Le cabinet', 'nous-contacter': 'Contact', catalogue: 'Catalogue',
  'conseil-audit': 'Conseil & audit', formation: 'Formation', digitalisation: 'Digitalisation',
  'audit-equipements': 'Audit des équipements', 'formation-techniciens': 'Formation des techniciens',
  'formation-maintenance': 'Formation maintenance', 'formation-haccp': 'Formation HACCP',
  'formation-hotellerie': 'Formation hôtellerie', 'mentions-legales': 'Mentions légales', cgv: 'CGV',
  'politique-confidentialite': 'Confidentialité',
};

// Anciennes URL de l'outil Lovable qui partent vers l'application
export const cheminsApplication = [
  '/espace-client/:chemin*', '/techacademy/:chemin*', '/admin/:chemin*', '/qcm', '/qcm/:chemin*', '/qcm-confirmation',
  '/unsubscribe', '/brochure-:nom', '/catalogue-brochure', '/catalogue-brochure-kz', '/download-banner',
];
