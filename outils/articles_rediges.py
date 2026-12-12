# -*- coding: utf-8 -*-
"""Réécriture des articles d'actualités (ton concret, sans chiffres invérifiables).
Usage : python3 outils/articles_rediges.py  → met à jour data/pages/actualites__*.json
et les cartes de data/pages/actualites.json. Les fichiers réécrits portent "redige": true."""
import json, re, pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pages'

def cta(titre, texte, lien, libelle):
    return (f'<h3>{titre}</h3><p>{texte}</p>'
            f'<p class="cta-article"><a class="action" href="/nous-contacter">Nous contacter</a> <a href="{lien}">{libelle}</a></p>')

A = {}

# ------------------------------------------------------------------
A['audit-energetique-cuisine-economies'] = dict(
    cat='Audit', auteur='Eric PORTIER', lecture=7,
    h1="Audit énergétique en cuisine professionnelle : où partent vos kilowattheures",
    titre="Audit énergétique cuisine professionnelle : méthode et premières actions | Cabinet EXKI",
    description="Comment mesurer la consommation d'une cuisine professionnelle, repérer les postes qui dérivent et prioriser les actions : méthode d'audit, gestes sans investissement, aides à vérifier.",
    chapeau="Avant de changer un four ou un groupe froid, il faut savoir ce qu'il consomme réellement. Voici comment nous menons un audit énergétique en cuisine, et ce que vous pouvez vérifier vous-même dès cette semaine.",
    corps="""
<h2>Commencer par les factures, pas par le matériel</h2>
<p>La première étape tient sur un tableur : douze à vingt-quatre mois de factures d'électricité et de gaz, avec la puissance souscrite et, si votre compteur le permet, la courbe de charge. On y lit déjà beaucoup de choses : une consommation qui ne baisse pas les jours de fermeture, un pic à l'ouverture qui fait dépasser la puissance souscrite, un été nettement plus cher que l'hiver.</p>
<p>La consommation la nuit et le jour de fermeture est l'indicateur le plus parlant. Ce qui tourne quand personne ne cuisine, ce sont le froid, la production d'eau chaude, parfois une hotte oubliée ou un bain-marie resté en chauffe.</p>

<h2>Les postes à regarder en priorité</h2>
<table><thead><tr><th>Poste</th><th>Ce qui fait dériver la consommation</th><th>Ce qu'on vérifie sur place</th></tr></thead><tbody>
<tr><td>Froid (chambres, armoires, vitrines)</td><td>Condenseurs encrassés, joints usés, portes laissées ouvertes, groupe installé dans un local trop chaud</td><td>Température de l'air au condenseur, état des joints, temps de fonctionnement du compresseur, givre sur l'évaporateur</td></tr>
<tr><td>Cuisson</td><td>Appareils allumés dès l'arrivée et jusqu'à la fermeture, préchauffages trop longs, brûleurs mal réglés</td><td>Heures d'allumage réelles par rapport au service, réglage des brûleurs, état des thermostats</td></tr>
<tr><td>Laverie</td><td>Surchauffeur et cuve maintenus en température toute la journée, eau calcaire, cycles inadaptés</td><td>Températures de lavage et de rinçage, dureté de l'eau, entretien de l'adoucisseur</td></tr>
<tr><td>Extraction et compensation</td><td>Hotte à pleine vitesse du matin au soir, air neuf chauffé ou climatisé inutilement</td><td>Présence d'un variateur, horaires de marche, équilibre extraction / compensation</td></tr>
<tr><td>Eau chaude sanitaire</td><td>Ballon surdimensionné, bouclage mal isolé</td><td>Température de production et de retour de boucle, isolation des réseaux</td></tr>
</tbody></table>

<h2>Ce que vous pouvez faire sans investir</h2>
<ul>
<li>Établir un plan d'allumage par appareil : qui allume quoi, à quelle heure, et quand on l'éteint.</li>
<li>Nettoyer les condenseurs du froid et dégager l'air autour des groupes.</li>
<li>Remplacer les joints de porte qui ne tiennent plus une feuille de papier coincée dedans.</li>
<li>Faire régler les brûleurs gaz lors de la prochaine visite de maintenance.</li>
<li>Couper la hotte et la laverie entre les services quand l'organisation le permet.</li>
<li>Vérifier que la température du froid positif est juste ce qu'exige le produit stocké, sans marge excessive.</li>
</ul>

<h2>Le déroulé d'un audit avec le cabinet</h2>
<ol>
<li><strong>Collecte</strong> : factures, contrats, inventaire des équipements avec âge et puissance.</li>
<li><strong>Visite et mesures</strong> : relevés de températures, de temps de fonctionnement et de consommations sur les postes principaux, échanges avec l'équipe sur les usages.</li>
<li><strong>Analyse</strong> : répartition estimée de la consommation par poste et liste des écarts constatés.</li>
<li><strong>Chiffrage</strong> : pour chaque action, coût, économie attendue calculée sur vos propres consommations, et durée de retour.</li>
<li><strong>Plan d'action</strong> : ce qui relève de l'organisation, de la maintenance et de l'investissement, dans cet ordre.</li>
</ol>

<h2>Aides financières : à vérifier au cas par cas</h2>
<p>Certains équipements performants ouvrent droit à des primes au titre des Certificats d'économies d'énergie (CEE), versées par les fournisseurs d'énergie ou des délégataires. L'éligibilité dépend des fiches d'opérations standardisées en vigueur au moment de la commande et la demande doit être engagée avant la signature du devis. Les régions et Bpifrance proposent aussi des dispositifs pour la transition énergétique des TPE et PME, dont les conditions changent régulièrement. Nous vérifions ces points dans le plan d'action plutôt que de les promettre à l'avance.</p>
""",
    fin=cta("Faire le point sur votre consommation", "Envoyez-nous vos factures des douze derniers mois : nous vous dirons si un audit sur site se justifie.", "/services/audit-equipements/bilan-energetique", "Notre bilan énergétique"),
)

# ------------------------------------------------------------------
A['digitalisation-restauration-roi'] = dict(
    cat='Digitalisation', auteur='Mathieu MARTINEZ', lecture=6,
    h1="Digitalisation en restauration : comment calculer vous-même le retour sur investissement",
    titre="Digitalisation restauration : calculer le retour sur investissement | Cabinet EXKI",
    description="Méthode pour estimer le retour sur investissement d'une GMAO ou d'un outil de traçabilité en restauration : coûts à compter, gains mesurables, exemple de calcul à adapter.",
    chapeau="Un logiciel de maintenance ou de traçabilité ne se justifie pas par une promesse de pourcentage, mais par vos propres chiffres. Voici la méthode que nous utilisons avec nos clients, avec un exemple de calcul à reprendre.",
    corps="""
<h2>Lister tous les coûts, pas seulement l'abonnement</h2>
<ul>
<li>Abonnement ou licences, par site et par utilisateur.</li>
<li>Paramétrage initial : saisie du parc d'équipements, des plans de maintenance, des contrats.</li>
<li>Matériel : tablettes, sondes connectées, étiquettes ou QR codes sur les équipements.</li>
<li>Temps de formation des équipes et temps de saisie au quotidien.</li>
<li>Coût de sortie : récupération de vos données si vous changez d'outil.</li>
</ul>
<p>Le temps passé par l'équipe est le coût le plus souvent oublié. Un outil que personne ne renseigne ne rapporte rien.</p>

<h2>Ne compter que les gains que vous pourrez mesurer</h2>
<table><thead><tr><th>Gain attendu</th><th>Comment le mesurer</th><th>Où trouver la donnée de départ</th></tr></thead><tbody>
<tr><td>Moins de dépannages en urgence</td><td>Nombre et coût des interventions hors contrat</td><td>Factures du prestataire sur les 12 derniers mois</td></tr>
<tr><td>Moins de pertes de denrées</td><td>Valeur des produits jetés après une panne de froid</td><td>Fiches de non-conformité, bons de destruction</td></tr>
<tr><td>Temps administratif</td><td>Heures passées sur les relevés papier et la recherche de documents</td><td>Estimation avec les chefs et le responsable qualité</td></tr>
<tr><td>Achats mieux anticipés</td><td>Écart entre prix d'un remplacement planifié et d'un remplacement en urgence</td><td>Devis et factures des derniers remplacements</td></tr>
</tbody></table>

<h2>Un exemple de calcul</h2>
<p>Les chiffres ci-dessous sont une hypothèse de travail pour montrer la méthode ; remplacez-les par les vôtres.</p>
<ul>
<li>Coûts annuels : abonnement 1 800 €, matériel amorti 400 €, temps de saisie 60 heures à 25 € = 1 500 €. Total : 3 700 €.</li>
<li>Gains annuels : deux dépannages en urgence évités à 600 € = 1 200 €, une perte de stock évitée à 1 500 €, 40 heures de relevés papier supprimées à 25 € = 1 000 €. Total : 3 700 €.</li>
</ul>
<p>Dans cet exemple, l'outil s'équilibre la première année, sans plus. C'est souvent le cas sur un seul site : l'intérêt grandit avec le nombre d'équipements et de sites, et avec la qualité de l'historique au bout de deux ou trois ans.</p>

<h2>Les conditions pour que le calcul tienne</h2>
<ul>
<li>Un inventaire du parc à jour avant de démarrer.</li>
<li>Un référent par site, qui vérifie que les relevés sont faits.</li>
<li>Des indicateurs suivis tous les trimestres, comparés à l'année de départ.</li>
<li>Un outil adapté à la taille de l'établissement : une solution conçue pour un groupe de vingt sites est rarement rentable pour un restaurant seul.</li>
</ul>
""",
    fin=cta("Chiffrer votre projet", "Nous pouvons faire ce calcul avec vous à partir de vos factures de maintenance et de vos pertes réelles.", "/services/digitalisation", "Notre offre digitalisation"),
)

# ------------------------------------------------------------------
A['maintenance-preventive-cuisine-pro'] = dict(
    cat='Maintenance', auteur='Christophe SAÏS', lecture=7,
    h1="Maintenance préventive en cuisine professionnelle : les 10 points à suivre",
    titre="Maintenance préventive cuisine professionnelle : 10 points à suivre | Cabinet EXKI",
    description="Les opérations de maintenance préventive à prévoir en cuisine professionnelle : froid, cuisson, laverie, extraction, gaz. Ce que fait l'équipe, ce que fait le prestataire, et à quelle fréquence.",
    chapeau="La plupart des pannes que nous voyons en audit ont été précédées de signes visibles : un condenseur noir de poussière, un joint déchiré, du tartre dans la laverie. Voici les dix points à suivre, en séparant ce que fait votre équipe et ce qui revient au technicien.",
    corps="""
<h2>Ce que l'équipe peut faire chaque semaine</h2>
<ol>
<li><strong>Condenseurs du froid</strong> : dépoussiérer la grille à la brosse ou à l'aspirateur, plus souvent si le groupe est près de la cuisson ou de la friteuse.</li>
<li><strong>Joints de portes</strong> : nettoyer et contrôler. Un joint qui ne retient plus une feuille de papier coincée dans la porte est à remplacer.</li>
<li><strong>Filtres de hotte</strong> : nettoyer au lave-vaisselle ou en bac de trempage, à une fréquence adaptée au volume de friture et de grillade.</li>
<li><strong>Laverie</strong> : vider et nettoyer cuve, filtres et bras de lavage ; vérifier le niveau de sel de l'adoucisseur et les produits lessiviels.</li>
<li><strong>Relevés de température</strong> : noter les températures du froid et contrôler que l'afficheur correspond à un thermomètre de contrôle.</li>
</ol>

<h2>Ce qui revient au technicien</h2>
<ol start="6">
<li><strong>Circuit frigorifique</strong> : contrôle des pressions, du dégivrage et de la régulation. Les équipements contenant plus de 5 tonnes équivalent CO₂ de fluide frigorigène sont soumis à un contrôle d'étanchéité périodique par une entreprise titulaire de l'attestation de capacité.</li>
<li><strong>Appareils gaz</strong> : réglage et nettoyage des brûleurs, contrôle des thermocouples et des sécurités, étanchéité des raccordements.</li>
<li><strong>Fours mixtes</strong> : détartrage du générateur de vapeur selon la dureté de l'eau, contrôle des sondes et des joints de porte.</li>
<li><strong>Conduits d'extraction</strong> : dans les établissements recevant du public, le dégraissage des conduits est à faire au moins une fois par an par une entreprise qualifiée, avec un certificat à conserver.</li>
<li><strong>Laverie</strong> : contrôle des résistances, des pompes, des doseurs et du traitement d'eau.</li>
</ol>

<h2>Organiser le suivi</h2>
<p>Un plan de maintenance tient sur une page par équipement : ce qu'on fait, qui le fait, à quelle fréquence, et où on le note. Le support importe peu, cahier ou logiciel ; ce qui compte, c'est que l'historique existe. Il sert à négocier un contrat de maintenance sur des bases réelles, à prouver l'entretien en cas de sinistre et à décider le bon moment pour remplacer un appareil.</p>
<p>Demandez aussi à votre prestataire un compte rendu écrit à chaque passage, avec les pièces remplacées et les points à surveiller. Sans ce document, vous payez une visite dont vous ne pouvez rien vérifier.</p>
""",
    fin=cta("Mettre en place votre plan de maintenance", "Nous établissons l'inventaire de votre parc et le plan de maintenance associé, puis nous vérifions le contrat de votre prestataire.", "/services/maintenance-technique", "Notre accompagnement maintenance"),
)

# ------------------------------------------------------------------
A['certification-qualiopi'] = dict(
    cat='Formation', auteur='Christophe SAÏS', lecture=4,
    h1="Formations EXKI : comment les faire financer par votre OPCO",
    titre="Formations cuisine professionnelle finançables par les OPCO | Cabinet EXKI",
    description="Les formations techniques du Cabinet EXKI peuvent être prises en charge par l'OPCO de votre entreprise. Démarches, délais et documents à fournir.",
    chapeau="Nos formations techniques sont dispensées en partenariat avec LS Formation, organisme certifié Qualiopi. Elles peuvent donc être prises en charge par l'OPCO de votre entreprise. Voici comment procéder et quels délais prévoir.",
    corps="""
<h2>Pourquoi la certification Qualiopi compte</h2>
<p>Depuis 2022, seuls les organismes certifiés Qualiopi peuvent faire financer leurs actions de formation par des fonds publics ou mutualisés : OPCO, France Travail, Compte personnel de formation. La certification porte sur le processus de l'organisme (information du public, analyse du besoin, suivi des stagiaires, évaluation), pas sur le contenu technique d'une formation en particulier.</p>

<h2>Les formations concernées</h2>
<ul>
<li><a href="/services/formation-techniciens">Formation techniciens installateurs de cuisine professionnelle</a> : froid, cuisson, laverie, ventilation, électricité, gaz.</li>
<li><a href="/services/formation-maintenance-generaliste">Formation maintenance généraliste</a> pour les agents techniques des établissements et des collectivités.</li>
</ul>
<p>Les modules sont construits à partir du besoin de l'entreprise : nous ne proposons pas de catalogue figé.</p>

<h2>Les démarches, dans l'ordre</h2>
<ol>
<li><strong>Identifier votre OPCO</strong> : il dépend de la convention collective de l'entreprise. Il figure en général sur le site de votre OPCO ou auprès de votre expert-comptable.</li>
<li><strong>Nous demander un programme et un devis</strong> : nous fournissons le programme détaillé, les objectifs, la durée et la convention de formation.</li>
<li><strong>Déposer la demande de prise en charge</strong> sur l'espace en ligne de l'OPCO, avant le début de la formation. Comptez plusieurs semaines de délai de traitement selon les OPCO.</li>
<li><strong>Suivre la formation</strong> : feuilles d'émargement, évaluation des acquis et attestation de fin de formation sont transmises pour le remboursement.</li>
</ol>

<h2>Ce que l'OPCO prend en charge</h2>
<p>Le niveau de prise en charge dépend de la taille de l'entreprise, de la branche et du budget de l'OPCO pour l'année en cours. Il peut couvrir tout ou partie du coût pédagogique, et parfois une partie des salaires. Nous ne pouvons pas le garantir à l'avance : seul l'OPCO le confirme, d'où l'intérêt de déposer la demande tôt.</p>
""",
    fin=cta("Préparer votre demande de financement", "Dites-nous combien de techniciens sont concernés et sur quels équipements : nous vous envoyons un programme et un devis conformes aux exigences des OPCO.", "/services/formation", "Toutes nos formations"),
)

# ------------------------------------------------------------------
A['formation-technicien-cuisine-competences'] = dict(
    cat='Formation', auteur='Christophe SAÏS', lecture=6,
    h1="Technicien en cuisine professionnelle : les compétences attendues sur le terrain",
    titre="Technicien cuisine professionnelle : compétences et habilitations | Cabinet EXKI",
    description="Froid, cuisson, laverie, extraction, électricité, gaz : les compétences et habilitations attendues d'un technicien d'installation et de maintenance en cuisine professionnelle.",
    chapeau="Un technicien de cuisine professionnelle intervient sur des appareils très différents, souvent en plein service. Voici ce que les entreprises d'installation attendent de lui, et les habilitations sans lesquelles il ne peut pas intervenir.",
    corps="""
<h2>Les familles d'équipements</h2>
<table><thead><tr><th>Domaine</th><th>Ce que le technicien doit savoir faire</th></tr></thead><tbody>
<tr><td>Froid commercial</td><td>Lire un circuit frigorifique, diagnostiquer un défaut de régulation ou de dégivrage, intervenir sur chambres froides, armoires, vitrines et cellules de refroidissement</td></tr>
<tr><td>Cuisson</td><td>Dépanner les appareils gaz, électriques et à induction ; fours mixtes, friteuses, grillades, marmites, sauteuses</td></tr>
<tr><td>Laverie</td><td>Lave-vaisselle à capot et à convoyeur, traitement de l'eau, doseurs de produits</td></tr>
<tr><td>Extraction</td><td>Hottes, caissons d'extraction, compensation d'air, asservissements</td></tr>
<tr><td>Buanderie</td><td>Laveuses-essoreuses, séchoirs, sécheuses-repasseuses, surtout en hôtellerie et en établissements de santé</td></tr>
</tbody></table>

<h2>Les habilitations et attestations</h2>
<ul>
<li><strong>Habilitation électrique</strong> selon la norme NF C 18-510, délivrée par l'employeur après formation, au niveau correspondant aux travaux réalisés.</li>
<li><strong>Attestation d'aptitude à la manipulation des fluides frigorigènes</strong> pour le technicien, et attestation de capacité pour l'entreprise.</li>
<li><strong>Formation à l'intervention sur les appareils gaz</strong> : raccordement, contrôle d'étanchéité, réglage, sécurités.</li>
<li><strong>Sauveteur secouriste du travail</strong>, recommandé pour les équipes qui interviennent seules.</li>
</ul>

<h2>Les compétences qui font la différence</h2>
<p>Sur le terrain, les écarts entre techniciens se jouent rarement sur la technique pure. Ce qui compte : une méthode de diagnostic qui évite de changer des pièces au hasard, un compte rendu clair pour le client, la capacité à chiffrer une réparation et à expliquer pourquoi un appareil ne vaut plus la peine d'être réparé. Un technicien qui connaît les règles d'hygiène de la cuisine sait aussi où poser sa caisse à outils et quand il peut intervenir sans arrêter la production.</p>

<h2>Former en interne ou recruter formé</h2>
<p>Les profils polyvalents sont rares et les entreprises d'installation forment souvent elles-mêmes des électriciens, frigoristes ou plombiers venus d'autres secteurs. Une formation structurée par familles d'équipements, avec des cas pratiques tirés de pannes réelles, raccourcit nettement le temps pendant lequel un nouveau technicien doit être accompagné.</p>
""",
    fin=cta("Former vos techniciens", "Nos modules sont construits à partir des équipements que vos équipes rencontrent réellement.", "/services/formation-techniciens", "La formation techniciens cuisine pro"),
)

# ------------------------------------------------------------------
A['marches-publics-restauration-collective'] = dict(
    cat='Marchés publics', auteur='Eric PORTIER', lecture=8,
    h1="Marchés publics de restauration collective : répondre sans se disperser",
    titre="Marchés publics restauration collective : seuils 2026 et méthode de réponse | Cabinet EXKI",
    description="Seuils 2026-2027, choix des consultations, pièces de candidature, mémoire technique : méthode pour les installateurs et mainteneurs de cuisine professionnelle qui répondent aux marchés publics.",
    chapeau="Cuisines scolaires, hôpitaux, EHPAD : les marchés publics d'équipement et de maintenance de cuisine sont accessibles aux PME, à condition de choisir les bonnes consultations et de soigner le mémoire technique.",
    corps="""
<h2>Les seuils applicables en 2026 et 2027</h2>
<table><thead><tr><th>Marché de fournitures ou de services</th><th>Procédure</th></tr></thead><tbody>
<tr><td>Moins de 60 000 € HT</td><td>Possible sans publicité ni mise en concurrence préalables, avec obligation de bon usage des deniers publics</td></tr>
<tr><td>De 60 000 € HT au seuil européen</td><td>Procédure adaptée (MAPA), règles fixées par l'acheteur ; publicité au BOAMP ou dans un journal d'annonces légales à partir de 90 000 € HT</td></tr>
<tr><td>À partir de 216 000 € HT (collectivités, hôpitaux) ou 140 000 € HT (État)</td><td>Procédure formalisée : appel d'offres ouvert ou restreint, procédure avec négociation</td></tr>
</tbody></table>
<p>Ces seuils européens sont révisés tous les deux ans. L'acheteur doit évaluer son besoin dans sa globalité : il ne peut pas découper un marché pour rester sous un seuil.</p>

<h2>Choisir les consultations</h2>
<p>Répondre à tout épuise une petite structure. Avant de télécharger un dossier, trois questions : la zone d'intervention est-elle compatible avec vos délais de dépannage ? Le volume correspond-il à votre capacité ? Les équipements sont-ils de marques que vous connaissez et pour lesquelles vous avez accès aux pièces ? Une veille ciblée sur les profils d'acheteurs de votre secteur vaut mieux qu'une alerte nationale sur le mot « cuisine ».</p>

<h2>La candidature</h2>
<ul>
<li>Lettre de candidature et déclaration du candidat (formulaires DC1 et DC2, ou DUME).</li>
<li>Attestations de régularité fiscale et sociale, extrait Kbis.</li>
<li>Attestation d'assurance responsabilité civile professionnelle et décennale si des travaux sont prévus.</li>
<li>Références de prestations comparables, avec un contact chez l'acheteur.</li>
<li>Qualifications et habilitations des équipes : fluides frigorigènes, électricité, gaz.</li>
</ul>

<h2>Le mémoire technique</h2>
<p>Le règlement de consultation fixe les critères et leur pondération. La valeur technique pèse souvent autant ou plus que le prix. Un bon mémoire répond point par point au cahier des clauses techniques, dans le même ordre, avec des éléments propres au marché :</p>
<ol>
<li>Ce que vous avez compris du site : nombre de repas, équipements, contraintes d'accès et d'horaires, après la visite.</li>
<li>L'organisation proposée : qui intervient, depuis quelle agence, avec quels délais d'intervention.</li>
<li>La gestion des pièces détachées et des équipements de remplacement.</li>
<li>Le suivi : comptes rendus, historique, indicateurs transmis à l'acheteur.</li>
</ol>
<p>Les motifs d'élimination les plus fréquents restent simples : une pièce manquante, un dépôt après l'heure limite, une offre anormalement basse non justifiée, un mémoire visiblement repris d'un autre marché.</p>
""",
    fin=cta("Préparer vos réponses", "Nous accompagnons les installateurs de cuisine professionnelle dans la veille, le choix des consultations et la rédaction des mémoires techniques.", "/services/marches-publics", "Notre accompagnement marchés publics"),
)

# ------------------------------------------------------------------
A['normes-haccp-2025-guide-complet'] = dict(
    cat='Réglementation', auteur='Eric PORTIER', lecture=7,
    h1="HACCP en restauration : ce que vérifie un contrôle sanitaire",
    titre="HACCP restauration : textes applicables et points de contrôle | Cabinet EXKI",
    description="Règlement CE 852/2004, arrêté du 21 décembre 2009, formation obligatoire de 14 heures : les textes HACCP en restauration et les points que vérifient les inspecteurs.",
    chapeau="Le cadre de l'hygiène en restauration n'a pas fondamentalement changé depuis le « paquet hygiène ». Ce qui fait la différence lors d'un contrôle, c'est la capacité à montrer que les règles sont appliquées, preuves à l'appui.",
    corps="""
<h2>Les textes de référence</h2>
<ul>
<li><strong>Règlement (CE) n° 852/2004</strong> : obligation pour tout exploitant de mettre en place des procédures fondées sur les principes HACCP.</li>
<li><strong>Arrêté du 21 décembre 2009</strong> : règles sanitaires applicables au commerce de détail et à la restauration, dont les températures de conservation et les plats témoins en restauration collective.</li>
<li><strong>Décret n° 2011-731 et arrêté du 5 octobre 2011</strong> : en restauration commerciale, au moins une personne de l'établissement doit avoir suivi une formation en hygiène alimentaire de 14 heures.</li>
<li><strong>Guides de bonnes pratiques d'hygiène</strong> (GBPH) validés pour la restauration : ils peuvent servir de base au plan de maîtrise sanitaire.</li>
</ul>

<h2>Ce que l'inspecteur regarde</h2>
<p>Les contrôles sont réalisés par les services vétérinaires (DDPP ou DDETSPP). Le résultat est publié sur le site Alim'confiance avec l'un des quatre niveaux d'hygiène. Les points examinés reviennent toujours :</p>
<table><thead><tr><th>Point</th><th>Ce qu'on vous demandera</th></tr></thead><tbody>
<tr><td>Plan de maîtrise sanitaire</td><td>Le document, mais surtout la preuve qu'il est appliqué</td></tr>
<tr><td>Températures</td><td>Relevés du froid, de la remise en température et du refroidissement rapide, avec les mesures prises en cas d'écart</td></tr>
<tr><td>Traçabilité</td><td>Étiquettes des produits, dates d'ouverture, identification des préparations maison</td></tr>
<tr><td>Nettoyage</td><td>Plan de nettoyage, produits utilisés, enregistrements</td></tr>
<tr><td>Locaux et équipements</td><td>État des sols, murs, joints de portes, évaporateurs, plans de travail ; marche en avant</td></tr>
<tr><td>Personnel</td><td>Tenues, lavage des mains, attestation de formation</td></tr>
</tbody></table>

<h2>Les écarts liés aux équipements</h2>
<p>Une partie des non-conformités relevées concerne le matériel plutôt que les pratiques : chambre froide qui ne tient pas sa température aux heures chaudes, cellule de refroidissement sous-dimensionnée pour la production, joints déchirés, évaporateur oxydé, lave-mains sans commande non manuelle. Ces points se corrigent par la maintenance ou l'investissement, et c'est sur eux que l'audit d'équipements apporte le plus.</p>

<h2>Se préparer</h2>
<ul>
<li>Faire relire le plan de maîtrise sanitaire par quelqu'un qui ne l'a pas écrit.</li>
<li>Vérifier que chaque relevé a une action corrective prévue en cas d'écart, et qu'elle est notée.</li>
<li>Contrôler les thermomètres et sondes au moins une fois par an.</li>
<li>Garder à portée de main les attestations de formation, les contrats de maintenance et le dernier rapport d'inspection.</li>
</ul>
""",
    fin=cta("Préparer un contrôle", "Nous réalisons des diagnostics hygiène et des formations HACCP pour la restauration commerciale et collective.", "/services/formation-haccp", "La formation HACCP"),
)

# ------------------------------------------------------------------
A['panne-equipement-chr-gestion-urgence'] = dict(
    cat='Maintenance', auteur='Christophe SAÏS', lecture=6,
    h1="Panne d'équipement en plein service : comment limiter les dégâts",
    titre="Panne d'équipement en restaurant : que faire et comment s'y préparer | Cabinet EXKI",
    description="Panne de froid, de four ou de lave-vaisselle en plein service : les bons réflexes, les informations à donner au technicien et le plan de continuité à préparer à l'avance.",
    chapeau="Une panne de chambre froide un samedi soir ne se gère pas en cherchant un numéro de dépanneur. Voici les réflexes à avoir sur le moment, et ce qu'il faut préparer avant que cela arrive.",
    corps="""
<h2>Sur le moment</h2>
<ol>
<li><strong>Sécuriser</strong> : couper l'alimentation de l'appareil en défaut, fermer le gaz s'il y a une odeur ou une flamme anormale.</li>
<li><strong>Protéger les denrées</strong> pour une panne de froid : noter l'heure et la température, garder les portes fermées, transférer les produits les plus sensibles vers un autre équipement. Les produits restés hors température trop longtemps doivent être écartés et la décision notée.</li>
<li><strong>Vérifier les causes simples</strong> : disjoncteur, arrêt d'urgence, porte mal fermée, filtre ou condenseur obstrué, alarme d'eau sur un lave-vaisselle.</li>
<li><strong>Appeler le prestataire avec les bonnes informations</strong> : marque, modèle et numéro de série (photo de la plaque signalétique), code défaut affiché, ce qui s'est passé juste avant.</li>
<li><strong>Adapter la carte</strong> plutôt que de forcer un appareil de secours inadapté.</li>
</ol>
<figure><img src="/img/terrain-plaque-signaletique.webp" alt="Plaque signalétique d'une laveuse professionnelle : modèle, numéro de série, tension et puissance" width="960" height="1280" loading="lazy" decoding="async"><figcaption>La plaque signalétique donne au technicien le modèle, le numéro de série, la tension et la puissance : une photo suffit pour qu'il arrive avec les bonnes pièces.</figcaption></figure>

<h2>Avant la panne : le plan de continuité</h2>
<p>Il tient sur une page affichée en cuisine :</p>
<ul>
<li>Les numéros du prestataire de maintenance et d'un dépanneur de secours, avec les horaires d'astreinte prévus au contrat.</li>
<li>Pour chaque équipement critique, la solution de repli : autre chambre froide, armoire mobile, location d'un groupe froid, vaisselle jetable, cuisson sur un autre poste.</li>
<li>La liste des équipements avec marque, modèle, numéro de série et date d'installation.</li>
<li>La personne qui décide de jeter ou de conserver des denrées, et comment c'est enregistré.</li>
</ul>

<h2>Après la panne</h2>
<p>Chaque panne doit laisser une trace : date, appareil, cause, durée d'arrêt, coût de l'intervention et des pertes. Trois pannes sur le même appareil en un an posent la question de son remplacement ; trois pannes de froid en été posent celle de la ventilation du local technique. Sans cet historique, on répare au coup par coup sans jamais traiter la cause.</p>
<p>Vérifiez aussi votre contrat d'assurance : la perte de marchandises et la perte d'exploitation après bris de machine ne sont pas toujours couvertes, et l'assureur demandera la preuve de l'entretien.</p>
""",
    fin=cta("Préparer votre plan de continuité", "Nous identifions vos équipements critiques, vérifions votre contrat de maintenance et rédigeons avec vous le plan à afficher en cuisine.", "/services/maintenance-technique", "Notre accompagnement maintenance"),
)

# ------------------------------------------------------------------
A['ouvrir-restaurant-guide-technique-financier'] = dict(
    cat='Conseil', auteur='Eric PORTIER', lecture=8,
    h1="Ouvrir un restaurant : les points techniques à vérifier avant de signer",
    titre="Ouvrir un restaurant : points techniques et démarches à anticiper | Cabinet EXKI",
    description="Local, extraction, puissance électrique, gaz, sécurité incendie, démarches sanitaires : les points techniques à vérifier avant de signer un bail ou d'acheter un fonds de restaurant.",
    chapeau="Les mauvaises surprises d'une ouverture de restaurant sont rarement culinaires. Elles viennent d'un conduit d'extraction impossible à créer, d'une puissance électrique insuffisante ou d'une mise en sécurité non prévue au budget. Voici ce que nous vérifions avant la signature.",
    corps="""
<h2>Avant de signer le bail ou le compromis</h2>
<ul>
<li><strong>Destination du local</strong> : le bail et le règlement de copropriété doivent autoriser la restauration, et pas seulement le commerce.</li>
<li><strong>Extraction</strong> : existe-t-il un conduit qui monte en toiture ? Sinon, peut-on en créer un avec l'accord de la copropriété ? C'est le point qui bloque le plus de projets.</li>
<li><strong>Puissance électrique</strong> : la puissance disponible permet-elle les appareils prévus ? Un renforcement de branchement prend du temps et peut coûter cher.</li>
<li><strong>Gaz</strong> : arrivée existante, possibilité d'installation, contraintes de ventilation.</li>
<li><strong>Évacuations</strong> : diamètre, pente, possibilité de poser un séparateur de graisses si la collectivité l'exige.</li>
<li><strong>Accessibilité et sécurité incendie</strong> : le local est un établissement recevant du public ; les travaux d'aménagement sont soumis à autorisation.</li>
</ul>

<h2>Dimensionner la cuisine sur la carte</h2>
<p>La surface et le matériel se calculent à partir de la carte et du nombre de couverts par service, pas l'inverse. Une carte courte avec peu de cuissons différentes permet une cuisine plus petite et moins équipée. Le plan doit respecter la marche en avant : réception, stockage, préparation, cuisson, distribution, plonge, sans croisement entre propre et sale.</p>

<h2>Les démarches administratives</h2>
<ul>
<li>Déclaration d'activité auprès de la direction départementale chargée de la protection des populations (formulaire Cerfa 13984), avant l'ouverture.</li>
<li>Formation en hygiène alimentaire de 14 heures pour au moins une personne de l'établissement.</li>
<li>Licence adaptée aux boissons servies, et permis d'exploitation pour la personne qui l'exploite.</li>
<li>Demande d'autorisation de travaux au titre de l'accessibilité et de la sécurité incendie pour l'aménagement du local.</li>
<li>Affichages obligatoires : prix, origine des viandes, allergènes, interdiction de fumer.</li>
</ul>

<h2>Le budget technique</h2>
<p>Le poste équipement ne se limite pas au matériel de cuisine : il faut ajouter l'extraction et la compensation, la mise aux normes électriques, la plomberie, le froid avec son local, les revêtements et les honoraires de conception. Demandez des devis séparés pour chaque lot, et gardez une réserve pour les imprévus découverts pendant les travaux. Le prévisionnel présenté à la banque doit intégrer ces montants, et le contrat de maintenance dès la première année.</p>
""",
    fin=cta("Faire vérifier un local", "Nous visitons le local avec vous avant la signature et vous remettons la liste des points bloquants et des travaux à prévoir.", "/services/conception-cuisine-professionnelle", "Notre bureau d'études"),
)

# ------------------------------------------------------------------
A['gmao-sur-mesure-restauration-multi-sites'] = dict(
    cat='Digitalisation', auteur='Mathieu MARTINEZ', lecture=7,
    h1="Maintenance cuisine : du mode « pompier » au pilotage",
    titre="GMAO restauration multi-sites : passer du dépannage au pilotage | Cabinet EXKI",
    description="Pourquoi les GMAO génériques échouent souvent en restauration, et comment un audit terrain du parc permet de construire un suivi de maintenance utile pour un groupe multi-sites.",
    chapeau="Dans beaucoup de groupes de restauration, la maintenance se résume à des appels au dépanneur quand un appareil s'arrête. Une GMAO peut changer cela, à condition de partir du terrain et pas du logiciel.",
    corps="""
<h2>Le mode « pompier »</h2>
<p>On le reconnaît facilement : personne ne sait précisément combien d'équipements compte chaque site, les contrats de maintenance ne couvrent pas les mêmes choses d'un établissement à l'autre, les factures de dépannage arrivent au siège sans qu'on sache sur quel appareil elles portent. Chaque panne est traitée comme un événement isolé.</p>

<h2>Pourquoi les GMAO génériques échouent souvent</h2>
<ul>
<li>Elles sont conçues pour l'industrie : vocabulaire, arborescences et indicateurs ne parlent pas aux chefs de cuisine.</li>
<li>Elles supposent un inventaire fiable, qui n'existe pas au démarrage.</li>
<li>La saisie repose sur des équipes de cuisine qui n'ont ni le temps ni l'habitude de remplir un logiciel.</li>
<li>Les prestataires de maintenance n'y ont pas accès et continuent d'envoyer leurs comptes rendus par courriel.</li>
</ul>

<h2>Partir de l'audit terrain</h2>
<p>Nous commençons par un passage sur chaque site : relevé de chaque équipement (marque, modèle, numéro de série, âge, état), photos des plaques signalétiques, identification des appareils critiques pour le service. Cet inventaire devient la base de la GMAO. Sans lui, l'outil n'est qu'un tableau vide.</p>

<h2>Ce qu'un suivi bien construit permet</h2>
<ul>
<li>Comparer le coût de maintenance d'un même type d'appareil d'un site à l'autre.</li>
<li>Repérer les appareils qui cumulent les interventions et préparer leur remplacement au budget suivant plutôt qu'en urgence.</li>
<li>Vérifier que les visites préventives prévues au contrat ont bien eu lieu.</li>
<li>Remplacer une pièce d'usure bon marché avant qu'elle n'entraîne une panne plus lourde, par exemple un joint de porte de chambre froide avant que le compresseur ne force.</li>
<li>Fournir aux assureurs et aux contrôleurs l'historique d'entretien demandé.</li>
</ul>

<h2>Les conditions de réussite</h2>
<p>Un référent par site, des saisies limitées au strict nécessaire (souvent un QR code sur l'appareil et trois champs à remplir), un accès pour les prestataires, et un point trimestriel au siège sur quelques indicateurs simples : nombre de pannes par site, coût par équipement, visites préventives réalisées. Mieux vaut un outil sobre utilisé partout qu'un outil complet abandonné au bout de trois mois.</p>
""",
    fin=cta("Structurer la maintenance de vos sites", "Nous réalisons l'inventaire de votre parc et paramétrons un suivi adapté au nombre de sites et à vos équipes.", "/services/digitalisation", "Notre offre digitalisation"),
)

# ------------------------------------------------------------------
A['audit-equipements-cuisine-professionnelle-guide'] = dict(
    cat='Audit', auteur='Christophe SAÏS', lecture=9,
    h1="Audit des équipements de cuisine professionnelle : méthode et livrables",
    titre="Audit équipements cuisine professionnelle : méthode et livrables | Cabinet EXKI",
    description="Comment se déroule un audit des équipements de cuisine professionnelle : inventaire, état, conformité, consommation, organisation, et plan d'investissement priorisé.",
    chapeau="Pannes à répétition, factures d'énergie qui montent, matériel qui vieillit : un audit d'équipements permet de décider quoi réparer, quoi remplacer et dans quel ordre. Voici comment nous le menons et ce que vous recevez à la fin.",
    corps="""
<h2>Quand faire un audit</h2>
<ul>
<li>Avant de renégocier ou de relancer un contrat de maintenance.</li>
<li>Avant un plan d'investissement pluriannuel ou un budget de renouvellement.</li>
<li>À la reprise d'un établissement ou d'une délégation de service public.</li>
<li>Après une série de pannes ou un contrôle sanitaire défavorable.</li>
</ul>

<h2>Ce que nous examinons</h2>
<table><thead><tr><th>Axe</th><th>Contenu</th></tr></thead><tbody>
<tr><td>Inventaire</td><td>Chaque appareil : marque, modèle, numéro de série, année, puissance, emplacement</td></tr>
<tr><td>État</td><td>Usure, corrosion, joints, isolation, régulation, historique de pannes quand il existe</td></tr>
<tr><td>Conformité</td><td>Sécurité électrique et gaz, extraction, hygiène des surfaces, fluides frigorigènes</td></tr>
<tr><td>Consommation</td><td>Puissances installées, temps de fonctionnement, postes qui dérivent</td></tr>
<tr><td>Organisation</td><td>Marche en avant, flux, distances, adéquation du matériel au volume produit</td></tr>
<tr><td>Maintenance</td><td>Contrat en place, visites réellement réalisées, pièces remplacées, délais d'intervention</td></tr>
</tbody></table>

<h2>Réparer ou remplacer</h2>
<p>Le prix d'achat n'est qu'une partie du coût d'un équipement sur sa durée de vie : l'énergie, l'eau, la maintenance et les pannes pèsent souvent davantage. Nous comparons donc, appareil par appareil, le coût de la réparation et des années d'exploitation restantes avec celui d'un appareil neuf. Les critères : âge, disponibilité des pièces, montant des réparations récentes, consommation, conformité.</p>

<h2>Les livrables</h2>
<ol>
<li>L'inventaire complet du parc, exploitable dans un tableur ou une GMAO.</li>
<li>Une fiche par équipement critique, avec photos et constats.</li>
<li>La liste des non-conformités classées par urgence.</li>
<li>Un plan d'investissement sur trois à cinq ans, avec estimation budgétaire par année.</li>
<li>Des recommandations sur le contrat de maintenance.</li>
</ol>

<h2>Préparer la visite</h2>
<p>Pour gagner du temps, rassemblez avant notre passage le contrat de maintenance, les factures d'intervention des deux dernières années, les plans de la cuisine si vous les avez, et les factures d'énergie. Prévoyez aussi un créneau hors service pour accéder aux locaux techniques et aux groupes froids.</p>
""",
    fin=cta("Programmer un audit", "Décrivez-nous votre établissement et vos difficultés : nous vous proposons un périmètre et un devis.", "/services/audit-equipements", "Notre offre d'audit"),
)

# ------------------------------------------------------------------
A['aides-carsat-2026-prevention-tms'] = dict(
    cat='Financement', auteur='Eric PORTIER', lecture=6,
    h1="Subvention CARSAT pour prévenir les TMS en restauration : conditions et démarches",
    titre="Subvention CARSAT prévention des TMS en restauration : conditions 2026 | Cabinet EXKI",
    description="La subvention Prévention des risques ergonomiques de l'Assurance Maladie finance 70 % de certains équipements, dans la limite de 25 000 €. Conditions, équipements, démarches pour la restauration.",
    chapeau="Les troubles musculosquelettiques sont la première cause de maladie professionnelle reconnue. En restauration, ils touchent la plonge, la réception des marchandises et la manutention des bacs. L'Assurance Maladie finance une partie des équipements qui réduisent ces contraintes.",
    corps="""
<h2>Le dispositif</h2>
<p>La subvention « Prévention des risques ergonomiques », versée par les caisses régionales (Carsat, Cramif en Île-de-France, CGSS outre-mer), finance 70 % des investissements éligibles, dans la limite de 25 000 €. Elle s'adresse aux entreprises de moins de 50 salariés relevant du régime général. Les conditions détaillées et les budgets disponibles varient d'une caisse à l'autre et d'une année à l'autre : vérifiez toujours la fiche de votre caisse avant de commander.</p>

<h2>Les conditions habituelles</h2>
<ul>
<li>Document unique d'évaluation des risques à jour, mentionnant les risques de TMS concernés.</li>
<li>Entreprise à jour de ses cotisations sociales.</li>
<li>Pas de contrat de prévention en cours avec la caisse, ni dans les deux années précédentes.</li>
<li>Équipements neufs, conformes au cahier des charges technique de la subvention.</li>
<li>Demande déposée en ligne depuis le compte AT/MP de l'entreprise sur net-entreprises.fr, dans le délai prévu.</li>
</ul>

<h2>Exemples d'équipements concernés en restauration</h2>
<ul>
<li>Monte-charges pour la restauration et les métiers de bouche.</li>
<li>Équipements roulants motorisés : transpalettes électriques, tracteurs pousseurs.</li>
<li>Chariots et bacs à niveau constant pour la plonge et la distribution.</li>
<li>Tables et plans de travail à hauteur réglable motorisés.</li>
</ul>
<p>La liste exacte figure dans les conditions d'attribution en vigueur. Un équipement de cuisson ou de froid standard n'est pas éligible du seul fait qu'il remplace un ancien modèle : il doit répondre à une situation de travail identifiée dans l'évaluation des risques.</p>

<h2>Comment s'y prendre</h2>
<ol>
<li>Observer les postes où les salariés portent, se penchent ou répètent les mêmes gestes : réception, plonge, stockage en hauteur, sortie des bacs gastronormes.</li>
<li>Mettre à jour le document unique avec ces situations.</li>
<li>Choisir l'équipement qui supprime la contrainte, et vérifier qu'il figure dans le cahier des charges.</li>
<li>Déposer la demande, puis commander dans le respect du calendrier de la caisse.</li>
<li>Transmettre factures et justificatifs pour le versement.</li>
</ol>
""",
    fin=cta("Identifier les postes à améliorer", "Lors d'un audit, nous repérons les situations de manutention et vous indiquons les équipements adaptés à votre cuisine.", "/services/audit-equipements", "Notre offre d'audit"),
)


def construire(slug, d):
    entete = (f'<section><a href="/actualites">Retour aux actualités</a><div class="carte">{d["cat"]}</div>'
              f'<h1>{d["h1"]}</h1><p>{d["chapeau"]}</p><p>{d["auteur"]}</p><p>{d["date"]}</p>'
              f'<p>{d["lecture"]} min de lecture</p></section>')
    corps = re.sub(r'\n\s*', '', d['corps'])
    return entete + '<section>' + corps + d['fin'] + '</section>'


def main():
    liste_f = RACINE / 'actualites.json'
    liste = json.loads(liste_f.read_text())
    for slug, d in A.items():
        f = RACINE / f'actualites__{slug}.json'
        p = json.loads(f.read_text())
        m = re.search(r'<p>[^<]{3,40}</p><p>(\d{1,2} [^<]+ \d{4})</p>', p['html'])
        d['date'] = m.group(1)
        p['html'] = construire(slug, d)
        p['h1'], p['titre'], p['description'] = d['h1'], d['titre'], d['description']
        p['redige'] = True
        for s in p.get('schemas', []):
            if s.get('@type') == 'Article':
                s['headline'] = d['h1']; s['description'] = d['description']
                if 'author' in s: s['author'] = {'@type': 'Organization', 'name': 'Cabinet EXKI'} if d['auteur'] == 'Cabinet EXKI' else {'@type': 'Person', 'name': d['auteur'].title()}
        f.write_text(json.dumps(p, ensure_ascii=False, indent=1))
        print(slug)
    liste['html'] = page_liste()
    liste['redige'] = True
    liste['titre'] = "Actualités et guides pour la restauration professionnelle | Cabinet EXKI"
    liste_f.write_text(json.dumps(liste, ensure_ascii=False, indent=1))


MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
COURT = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.']


def page_liste():
    """Liste complète des articles, du plus récent au plus ancien."""
    cartes = []
    for f in RACINE.glob('actualites__*.json'):
        a = json.loads(f.read_text())
        h = a['html']
        m = re.search(r'<div class="carte">([^<]*)</div><h1>[^<]*</h1>(?:<p>([^<]*)</p>)?<p>([^<]{3,40})</p><p>(\d{1,2}) ([^<\d]+) (\d{4})</p>', h)
        if not m:
            m2 = re.search(r'<div class="carte">([^<]*)</div><h1>[^<]*</h1>.*?<p>([^<]{3,40})</p><p>(\d{1,2}) ([^<\d]+) (\d{4})</p>', h)
            cat, resume, auteur, j, mois, an = m2.group(1), a['description'], m2.group(2), m2.group(3), m2.group(4), m2.group(5)
        else:
            cat, resume, auteur, j, mois, an = m.groups()
            resume = resume or a['description']
        if len(resume) > 220:
            resume = a['description']
        i = MOIS.index(mois.strip().lower())
        cle = (int(an), i, int(j))
        cartes.append((cle, f'<a href="{a["chemin"]}"><div class="carte">{cat}</div><h3>{a["h1"]}</h3><p>{resume}</p><p>{auteur.strip()}</p><p>{int(j)} {COURT[i]} {an}</p></a>'))
    cartes.sort(reverse=True)
    return ('<section><h1>Actualités et guides</h1><p>Réglementation, maintenance, conception, achats : des articles pratiques '
            'écrits par les consultants du cabinet pour les restaurants, les collectivités et les installateurs de cuisine professionnelle.</p></section>'
            f'<section><h2>Tous les articles ({len(cartes)})</h2><div class="grille">' + ''.join(c for _, c in cartes) + '</div></section>')


if __name__ == '__main__':
    main()
