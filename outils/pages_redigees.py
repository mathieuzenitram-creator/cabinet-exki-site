# -*- coding: utf-8 -*-
"""Pages réécrites à la main (hors articles). Chaque page porte "redige": true
pour que la ré-extraction depuis Lovable ne l'écrase pas.
Usage : python3 outils/pages_redigees.py [slug ...]"""
import json, re, sys, pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'pages'


def faq(questions):
    html = '<section><div class="titre-section"><h2>Questions fréquentes</h2></div>' + ''.join(
        f'<h3 class="question">{q}</h3><p>{r}</p>' for q, r in questions) + '</section>'
    schema = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': re.sub('<[^>]+>', '', q),
         'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', r)}} for q, r in questions]}
    return html, schema


def compact(h):
    return re.sub(r'\n\s*', '', h)


PAGES = {}

# ------------------------------------------------------------------ Starter pack
_q = [
    ("Combien coûte l'accompagnement ?",
     "Un premier diagnostic sur site démarre à 490 € HT. Un accompagnement complet, de l'étude du local à l'ouverture, se chiffre "
     "selon la taille du projet et le nombre de déplacements : nous vous remettons un devis précis après un premier échange, gratuit."),
    ("À quel moment faut-il vous contacter ?",
     "Le plus tôt possible, idéalement avant de signer le bail ou le compromis. C'est à ce moment qu'on peut encore renoncer à un local "
     "sans extraction possible ou négocier le prix d'un fonds dont le matériel est à remplacer. Nous intervenons aussi sur des projets déjà engagés."),
    ("Je reprends un restaurant existant, est-ce adapté ?",
     "Oui. Pour une reprise, nous inventorions le matériel en place, évaluons son état et sa conformité, et chiffrons les remplacements "
     "à prévoir. Ce rapport sert aussi dans la négociation du prix de cession."),
    ("Est-ce que vous vendez du matériel ?",
     "Non. Nous rédigeons le cahier des charges, consultons plusieurs fournisseurs et vous aidons à comparer les devis. Vous achetez "
     "directement auprès du fournisseur que vous choisissez."),
    ("Intervenez-vous partout en France ?",
     "Oui. Nos trois agences couvrent le Nord et l'Île-de-France, le Sud-Ouest et le Sud-Est. Une partie du travail se fait à distance "
     "(plans, analyse des devis), avec des déplacements aux étapes clés : visite du local, réunions de chantier, réception."),
    ("Quelles obligations pour ouvrir un commerce de bouche ?",
     "Déclaration d'activité auprès de la DDPP avant l'ouverture, au moins une personne formée à l'hygiène alimentaire (14 heures en "
     "restauration commerciale), règles des établissements recevant du public pour l'accessibilité et la sécurité incendie, extraction "
     "conforme, licence adaptée aux boissons servies. Nous vérifions que le projet technique permet de respecter ces obligations."),
    ("Existe-t-il des aides au financement ?",
     "Selon votre situation : prêt d'honneur des réseaux Initiative France ou Réseau Entreprendre, garanties Bpifrance, aides "
     "régionales à la création, ACRE pour les cotisations sociales, crédit-bail pour le matériel. Nous vous orientons vers les dispositifs "
     "adaptés ; le montage du dossier reste entre vous, votre banque et votre expert-comptable."),
]
_faq_html, _faq_schema = faq(_q)
PAGES['services__audit-equipements__starter-pack'] = dict(
    h1="Ouvrir ou reprendre un restaurant : un regard technique avant de vous engager",
    titre="Ouvrir ou reprendre un restaurant : accompagnement technique | Cabinet EXKI",
    description="Étude du local, dimensionnement des équipements, plans, mise en concurrence des fournisseurs, réception des travaux : l'accompagnement technique des porteurs de projet en restauration.",
    ariane="Ouvrir ou reprendre un restaurant",
    schemas=[_faq_schema],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Restaurant, boulangerie, traiteur, food truck</p>
<h1>Ouvrir ou reprendre un restaurant : un regard technique avant de vous engager</h1>
<p>Un local sans extraction possible, une puissance électrique insuffisante, un matériel surdimensionné pour la carte : ces erreurs coûtent cher et se découvrent souvent trop tard. Nous vérifions votre projet technique avant la signature, puis nous vous accompagnons jusqu'au premier service.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a> <a href="#deroule">Voir le déroulé</a></p></div>
<img src="/img/porte-chr.webp" alt="Passe chaude d’un restaurant" width="1000" height="750" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Pour qui</h2></div>
<p>Créateurs et repreneurs de restaurants, brasseries, boulangeries-pâtisseries, traiteurs, laboratoires et food trucks. Que vous partiez d'un local vide ou d'un fonds équipé, la question est la même : le lieu et le matériel permettent-ils de produire votre carte, dans les règles, avec le budget prévu ?</p>
<ul class="colonnes"><li>Restaurant traditionnel ou gastronomique</li><li>Brasserie, bistrot, restauration rapide</li><li>Boulangerie, pâtisserie</li><li>Traiteur, laboratoire de production</li><li>Food truck, dark kitchen</li><li>Reprise d'un fonds existant</li></ul></section>

<section id="deroule"><div class="titre-section"><h2>Le déroulé</h2></div>
<ol class="etapes">
<li><h3>Étude du local</h3><p>Visite avant signature : extraction, puissance électrique, gaz, évacuations, accès livraisons, contraintes de copropriété et d'ERP. Vous savez ce qui bloque et ce que coûteront les travaux.</p></li>
<li><h3>Conception</h3><p>Plan d'implantation respectant la marche en avant, liste des équipements dimensionnée sur votre carte et vos couverts, besoins en fluides pour les corps de métier.</p></li>
<li><h3>Consultation des fournisseurs</h3><p>Cahier des charges, demandes de devis auprès de plusieurs fournisseurs, comparaison ligne à ligne : matériel, installation, garantie, maintenance.</p></li>
<li><h3>Suivi et ouverture</h3><p>Coordination avec les entreprises de travaux, réception des installations, vérification des réglages et prise en main du matériel par l'équipe.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Les erreurs que nous voyons le plus souvent</h2></div>
<div class="grille">
<div class="carte"><h3>Signer avant d'avoir vérifié l'extraction</h3><p>Sans conduit possible jusqu'en toiture, beaucoup de cartes deviennent irréalisables. C'est le premier point que nous contrôlons.</p></div>
<div class="carte"><h3>Acheter le matériel avant d'avoir fixé la carte</h3><p>Le matériel se dimensionne sur ce que l'on produit et pour combien de couverts. Dans l'autre sens, on paie des appareils qui ne servent pas.</p></div>
<div class="carte"><h3>Oublier les fluides dans le budget</h3><p>Électricité, gaz, plomberie, extraction et compensation sont des lots à part entière, souvent absents des premiers budgets.</p></div>
<div class="carte"><h3>Comparer des devis qui ne comparent pas la même chose</h3><p>Livraison, raccordement, mise en service, garantie, contrat de maintenance : deux devis au même prix peuvent couvrir des prestations très différentes.</p></div>
<div class="carte"><h3>Négliger le flux de travail</h3><p>Un plan qui croise propre et sale ou impose des allers-retours se paie à chaque service, et peut poser problème lors d'un contrôle.</p></div>
<div class="carte"><h3>Ouvrir sans contrat de maintenance</h3><p>La première panne arrive souvent dans les premiers mois. Mieux vaut avoir choisi son prestataire avant.</p></div>
</div></section>

<section><div class="titre-section"><h2>Ce que vous recevez</h2></div>
<ul>
<li>Un rapport de visite du local, avec les points bloquants et les travaux à prévoir.</li>
<li>Le plan d'implantation de la cuisine et la liste des équipements dimensionnés.</li>
<li>Le cahier des charges envoyé aux fournisseurs et le tableau comparatif des devis.</li>
<li>Les besoins en fluides (électricité, gaz, eau, évacuations, extraction) pour les autres corps de métier.</li>
<li>Le procès-verbal de réception et la liste des réserves à lever.</li>
</ul>
<p>Pour la formation obligatoire en hygiène alimentaire et la formation du personnel de salle, voir nos <a href="/services/formation-haccp">formations HACCP</a> et <a href="/services/formation-hotellerie/service-salle-restaurant">service en salle</a>, finançables par votre OPCO.</p></section>

<!--niveaux-->

<section><div class="titre-section"><h2>Financer votre projet</h2></div>
<p>Nous vous orientons vers les dispositifs adaptés : prêts d'honneur, garanties Bpifrance, aides régionales, ACRE, crédit-bail pour le matériel. Le prévisionnel présenté à la banque doit intégrer l'ensemble du budget technique, y compris les fluides et le contrat de maintenance de la première année : notre chiffrage sert à le construire sur des bases réalistes.</p></section>
{_faq_html}
"""),
)

# ------------------------------------------------------------------ Formation (page centrale)
_q = [
    ("Où se déroulent les formations ?",
     "En intra-entreprise, dans vos locaux ou sur un site équipé que vous désignez. Les exercices se font sur vos propres équipements, "
     "ce qui permet de travailler sur les marques et les pannes que vos équipes rencontrent réellement."),
    ("Combien de participants par session ?",
     "Douze au maximum, pour que chacun puisse manipuler. Pour les modules techniques, des groupes de quatre à huit techniciens sont idéaux."),
    ("Les formations sont-elles finançables ?",
     "Oui, par l'OPCO de votre entreprise. Nous fournissons le programme, la convention et les documents de fin de formation demandés "
     "pour la prise en charge. Déposez la demande auprès de votre OPCO avant le début de la session."),
    ("Peut-on construire un programme sur mesure ?",
     "C'est même le cas le plus fréquent. Nous partons d'un audit des compétences ou d'un échange avec le responsable technique, "
     "puis nous assemblons les modules utiles et adaptons les cas pratiques à votre parc."),
    ("Comment les acquis sont-ils évalués ?",
     "Par des QCM avant et après la formation, des mises en situation sur équipement et, pour les techniciens, un suivi dans notre "
     "portail TechAcademy. Une attestation de fin de formation est remise à chaque participant."),
]
_faq_html, _faq_schema = faq(_q)
PAGES['services__formation'] = dict(
    h1="Formations techniques en cuisine et buanderie professionnelles",
    titre="Formation technicien cuisine professionnelle, maintenance et HACCP | Cabinet EXKI",
    description="Formations intra-entreprise pour techniciens de cuisine professionnelle (froid, cuisson, laverie, buanderie), agents de maintenance et équipes de cuisine (HACCP). Finançables par votre OPCO.",
    ariane="Formation",
    schemas=[_faq_schema],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Techniciens, agents de maintenance, équipes de cuisine</p>
<h1>Formations techniques en cuisine et buanderie professionnelles</h1>
<p>Des formations construites par des gens du métier, données sur vos équipements, pour les techniciens qui installent et dépannent, les agents qui entretiennent et les équipes qui produisent.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Demander un programme</a> <a href="#parcours">Voir les parcours</a></p></div>
<img src="/img/service-technician-training-enhanced.webp" alt="Technicien intervenant sur un four de cuisine professionnelle" width="1280" height="800" fetchpriority="high"></section>

<section id="parcours"><div class="titre-section"><h2>Les parcours</h2></div>
<div class="grille">
<a href="/services/formation-techniciens"><h3>Techniciens de cuisine professionnelle</h3><p>Pour les installateurs et services après-vente : froid, cuisson, laverie, buanderie, puis sécurité gaz, électricité, ventilation, traitement de l'eau. Modules de 1 à 4 jours.</p></a>
<a href="/services/formation-maintenance-generaliste"><h3>Maintenance multi-technique</h3><p>Pour les agents techniques des collectivités, hôpitaux, hôtels et grandes surfaces : électricité, hydraulique, thermique, froid, cuisson, méthode de diagnostic. Onze modules de 2 jours.</p></a>
<a href="/services/formation-haccp"><h3>HACCP et hygiène alimentaire</h3><p>Pour les équipes de cuisine : méthode HACCP, plan de maîtrise sanitaire, allergènes, traçabilité, jusqu'à la formation de formateurs internes. Modules de 1 à 3 jours.</p></a>
<a href="/services/formation-hotellerie/initiation-cuisine-pro"><h3>Initiation à la cuisine professionnelle</h3><p>Programme de quatre jours pour les élèves de lycée professionnel : poste de travail, hygiène, matériel, premières techniques.</p></a>
</div></section>

<section><div class="titre-section"><h2>Comment nous formons</h2></div>
<ol class="etapes">
<li><h3>Analyse du besoin</h3><p>Échange avec le responsable technique ou audit des compétences de l'équipe : ce que chacun sait faire, ce qui manque, sur quels équipements.</p></li>
<li><h3>Programme</h3><p>Choix des modules et adaptation des cas pratiques à vos marques et à vos pannes récurrentes.</p></li>
<li><h3>Session</h3><p>Apports techniques le matin, manipulation sur équipement l'après-midi. Douze participants au maximum.</p></li>
<li><h3>Évaluation</h3><p>QCM avant et après, mises en situation, attestation de fin de formation et suivi dans TechAcademy.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Pourquoi des formateurs de terrain</h2></div>
<p>Un technicien apprend vite ce qu'on lui montre sur une machine qui fonctionne, et beaucoup moins sur un diaporama. Nos formateurs viennent de l'installation, du dépannage et de la maintenance des cuisines professionnelles : ils connaissent les pannes qui reviennent, les réglages oubliés et les erreurs de diagnostic qui font changer trois pièces au lieu d'une.</p>
<p>Le même souci guide les formations HACCP : partir de ce qui se passe réellement dans la cuisine, au poste de travail, plutôt que de réciter la réglementation.</p></section>

<section><div class="titre-section"><h2>Recruter et évaluer</h2></div>
<p>Les entreprises d'installation peinent à recruter des techniciens polyvalents. Nous les aidons à <a href="/services/accompagnement-recrutement">définir le profil et évaluer les candidats</a>, puis à mesurer le niveau de l'équipe en place avec notre portail <a href="/services/techacademy">TechAcademy</a> : QCM par famille d'équipements et suivi de progression.</p></section>
{_faq_html}
"""),
)


# ================================================================== Fiches formation
def fiche(slug, *, retour, retour_lib, contexte, h1, titre, description, chapeau, image, image_alt,
          pour_qui, prerequis, objectifs, programme, methode, modalites, apres, liens, questions, ariane=None):
    """Gabarit commun des fiches de formation : mêmes rubriques, contenu propre à chaque module."""
    fh, fs = faq(questions)
    lignes = ''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in modalites)
    jours = ''.join(f'<li><h3>{t}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in pts) + '</ul></li>' for t, pts in programme)
    cours = {'@context': 'https://schema.org', '@type': 'Course', 'name': h1, 'description': description,
             'inLanguage': 'fr', 'provider': {'@type': 'Organization', 'name': 'Cabinet EXKI', 'sameAs': 'https://cabinet-exki.com'}}
    img = (f'<img src="/img/{image[0]}" alt="{image_alt}" width="{image[1]}" height="{image[2]}" fetchpriority="high">' if image else '')
    PAGES[slug] = dict(h1=h1, titre=titre, description=description, ariane=ariane or h1, schemas=[cours, fs], html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="{retour}">{retour_lib}</a> · {contexte}</p>
<h1>{h1}</h1><p>{chapeau}</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Demander le programme et un devis</a> <a href="#programme">Voir le programme</a></p></div>{img}</section>
<section><div class="titre-section"><h2>Pour qui</h2></div><p>{pour_qui}</p><p><strong>Prérequis :</strong> {prerequis}</p></section>
<section><div class="titre-section"><h2>Objectifs</h2></div><p>À l'issue de la formation, les participants savent :</p><ul>{''.join(f'<li>{o}</li>' for o in objectifs)}</ul></section>
<section id="programme"><div class="titre-section"><h2>Programme</h2></div><ol class="programme">{jours}</ol></section>
<section><div class="titre-section"><h2>Méthode</h2></div>{methode}</section>
<section><div class="titre-section"><h2>Modalités</h2></div><table class="modalites"><tbody>{lignes}</tbody></table>
<p>Formation finançable par l'OPCO de votre entreprise : nous fournissons programme, convention et documents de fin de formation. Pensez à déposer la demande avant la session.</p></section>
<section><div class="titre-section"><h2>Et ensuite</h2></div><p>{apres}</p><ul class="colonnes">{''.join(f'<li><a href="{u}">{l}</a></li>' for u, l in liens)}</ul></section>
{fh}
"""))


fiche('services__formation-techniciens__module-froid',
    retour='/services/formation-techniciens', retour_lib='Formation techniciens', contexte='Module 4 jours',
    h1="Formation froid commercial pour techniciens de cuisine professionnelle",
    titre="Formation froid commercial technicien : groupes logés, chambres froides, cellules | Cabinet EXKI",
    description="Module de 4 jours pour techniciens de cuisine professionnelle : armoires et tables réfrigérées, chambres froides et groupes à distance, cellules de refroidissement, pousse contrôlée. Diagnostic et maintenance sur équipement.",
    chapeau="Quatre jours pour diagnostiquer et entretenir tout le froid d'une cuisine professionnelle, de l'armoire à groupe logé à la chambre froide raccordée à une centrale, en passant par les cellules de refroidissement et la pousse contrôlée.",
    image=('porte-installateurs.webp', 1000, 750), image_alt="Technicien intervenant en cuisine professionnelle",
    pour_qui="Techniciens d'installation et de service après-vente des entreprises de cuisine professionnelle, électrotechniciens ou plombiers qui prennent en charge le froid, frigoristes venant du froid industriel ou de la climatisation qui découvrent les équipements de cuisine.",
    prerequis="bases d'électricité (lecture de schéma, mesures au multimètre). Les manipulations de fluide frigorigène pendant les exercices sont réservées aux participants titulaires de l'attestation d'aptitude ; les autres travaillent sur le diagnostic, l'électricité et la régulation.",
    objectifs=["lire un circuit frigorifique et identifier le rôle de chaque composant",
               "diagnostiquer un défaut de température : régulation, dégivrage, ventilation, charge, condensation",
               "entretenir armoires, tables et vitrines à groupe logé",
               "intervenir sur une chambre froide raccordée à un groupe à distance ou à une centrale",
               "contrôler le fonctionnement d'une cellule de refroidissement et d'une armoire de pousse",
               "rédiger un compte rendu d'intervention utile au client et au service"],
    programme=[("Jour 1 · Les bases du froid", ["Cycle frigorifique, pressions et températures", "Fluides frigorigènes en cuisine professionnelle et obligations réglementaires", "Composants : compresseur, condenseur, détendeur, évaporateur, organes de sécurité"]),
               ("Jour 2 · Froid à groupe logé", ["Armoires, tables, saladettes et vitrines réfrigérées", "Régulateurs électroniques : paramètres, sondes, alarmes", "Pannes fréquentes : condenseur encrassé, ventilateur, joint, dégivrage"]),
               ("Jour 3 · Groupes à distance et chambres froides", ["Chambres froides positives et négatives : panneaux, portes, évaporateurs", "Groupes extérieurs et centrales : raccordement, régulation, automatismes", "Diagnostic d'une chambre qui ne tient pas sa température"]),
               ("Jour 4 · Refroidissement rapide et pousse", ["Cellules de refroidissement et de surgélation : cycles, sondes à cœur", "Armoires de pousse contrôlée et fermenteurs", "Cas pratiques de synthèse et QCM final"])],
    methode="<p>Chaque journée alterne apports techniques et exercices sur des équipements en fonctionnement, dans vos locaux ou sur un site équipé. Les pannes travaillées sont celles que vos techniciens rencontrent : nous les recensons avec vous avant la session. Le module peut aussi être pris par sous-module d'une journée.</p>",
    modalites=[("Durée", "4 jours, soit 28 heures"), ("Participants", "6 au maximum"), ("Lieu", "Intra-entreprise, sur vos équipements ou sur un site équipé"),
               ("Tarif", "4 000 € HT par participant pour le module complet ; 1 000 € HT par participant et par sous-module d'une journée"),
               ("Évaluation", "QCM avant et après, exercices de diagnostic sur équipement"), ("Validation", "Attestation de fin de formation")],
    apres="Ce module ne délivre pas l'attestation d'aptitude à la manipulation des fluides frigorigènes, qui passe par un examen auprès d'un organisme évaluateur certifié. Il se complète avec les modules cuisson et laverie pour former un technicien polyvalent.",
    liens=[("/services/formation-techniciens/module-cuisson", "Module cuisson"), ("/services/formation-techniciens/module-laverie", "Module laverie"),
           ("/services/formation-techniciens/module-buanderie", "Module buanderie"), ("/services/formation-techniciens/conformite-electrique", "Conformité électrique")],
    questions=[("Peut-on suivre une seule journée ?", "Oui. Les quatre journées peuvent être prises séparément, à 1 000 € HT par participant et par journée, par exemple pour un technicien qui maîtrise déjà le groupe logé mais pas les chambres froides."),
               ("La formation donne-t-elle l'attestation fluides ?", "Non. L'attestation d'aptitude s'obtient par un examen auprès d'un organisme évaluateur certifié. Notre module prépare au métier ; il peut précéder ou suivre cet examen."),
               ("Faut-il fournir les équipements ?", "Idéalement, oui : la formation se fait sur vos équipements ou ceux d'un client qui accepte d'accueillir la session. À défaut, nous organisons la session sur un site équipé.")])


fiche('services__formation-maintenance__froid-climatisation',
    retour='/services/formation-maintenance-generaliste', retour_lib='Maintenance multi-technique', contexte='Module 9 · 2 jours',
    h1="Froid et climatisation : la maintenance de premier niveau pour agents techniques",
    titre="Formation froid et climatisation maintenance premier niveau | Cabinet EXKI",
    description="Deux jours pour que les agents de maintenance comprennent le cycle frigorifique, entretiennent chambres froides, meubles et climatisations, repèrent une fuite et sachent quand appeler le frigoriste.",
    chapeau="Un agent de maintenance n'a pas vocation à recharger un circuit frigorifique, mais il doit savoir entretenir, observer et alerter à temps. Ces deux jours lui donnent les repères pour le faire, sur les chambres froides, les meubles frigorifiques et les climatisations.",
    image=('service-maintenance-training.webp', 1024, 576), image_alt="Agent de maintenance devant des unités de climatisation",
    pour_qui="Agents et techniciens de maintenance polyvalents des collectivités, établissements de santé, hôtels, grandes surfaces et cuisines centrales, qui ont des équipements frigorifiques et de climatisation dans leur périmètre sans être frigoristes.",
    prerequis="aucun en froid ; des bases en électricité sont utiles (module électricité appliquée du même parcours).",
    objectifs=["expliquer le cycle frigorifique et le rôle de chaque composant", "réaliser l'entretien courant d'une chambre froide, d'un meuble frigorifique et d'une climatisation",
               "repérer les signes d'une fuite ou d'un dysfonctionnement", "connaître les obligations liées aux fluides frigorigènes et les limites de leur intervention",
               "transmettre au frigoriste un signalement précis"],
    programme=[("Jour 1 · Le froid en cuisine et en stockage", ["Cycle frigorifique, pressions, températures", "Chambres froides et meubles : évaporateurs, condenseurs, dégivrage", "Entretien courant : nettoyage des condenseurs, joints, écoulements"]),
               ("Jour 2 · Climatisation et fuites", ["Climatisation réversible : split, multisplit, gainable, pompe à chaleur", "Repérer une fuite : symptômes, outils de détection", "Fluides frigorigènes : ce que dit la réglementation, ce qui revient au frigoriste"])],
    methode="<p>Les participants travaillent sur les installations de leur établissement : relevé des équipements, observation des points d'entretien, rédaction d'une fiche de suivi. Ils repartent avec des fiches de diagnostic réutilisables.</p>",
    modalites=[("Durée", "2 jours, soit 14 heures"), ("Participants", "1 à 6"), ("Lieu", "Intra-entreprise, sur vos installations"),
               ("Tarif", "1 000 € HT par participant"), ("Évaluation", "QCM avant et après, exercices sur site"), ("Validation", "Attestation de fin de formation")],
    apres="Le module fait partie du parcours maintenance multi-technique en onze modules. Il se combine utilement avec la ventilation et la thermique, qui partagent les mêmes principes.",
    liens=[("/services/formation-maintenance/electricite-appliquee", "Électricité appliquée"), ("/services/formation-maintenance/ventilation-extraction", "Ventilation et extraction"),
           ("/services/formation-maintenance/thermique-chauffage", "Thermique et chauffage"), ("/services/formation-techniciens/module-froid", "Module froid pour techniciens")],
    questions=[("Un agent formé peut-il manipuler les fluides ?", "Non. Toute intervention sur le circuit qui nécessite de manipuler le fluide est réservée aux personnes titulaires de l'attestation d'aptitude, dans une entreprise titulaire de l'attestation de capacité. La formation apprend à entretenir et à signaler."),
               ("Quelle différence avec le module froid pour techniciens ?", "Le module technicien (4 jours) forme au diagnostic et au dépannage des équipements de cuisine. Celui-ci (2 jours) forme à l'entretien de premier niveau et à la surveillance."),
               ("Peut-on regrouper plusieurs modules ?", "Oui. Les modules du parcours se combinent selon les installations de votre établissement ; nous construisons le programme avec vous.")])


# ------------------------------------------------------------------ Parcours techniciens : autres modules
T = dict(retour='/services/formation-techniciens', retour_lib='Formation techniciens')
IMG_FOUR = ('service-technician-training-enhanced.webp', 1280, 800)
IMG_CLIM = ('service-maintenance-training.webp', 1024, 576)
OPCO_Q = ("La formation est-elle finançable ?", "Oui, par l'OPCO de votre entreprise. Nous fournissons le programme, la convention et les documents de fin de formation.")

fiche('services__formation-techniciens__module-cuisson', **T, contexte='Module 4 jours',
    h1="Formation cuisson pour techniciens : fours, pianos, friteuses, électrique et gaz",
    titre="Formation technicien cuisson professionnelle : four mixte, gaz, électrique | Cabinet EXKI",
    description="Module de 4 jours pour techniciens de cuisine professionnelle : fours mixtes et à convection, cuisson horizontale électrique et gaz, friteuses, sauteuses et marmites. Installation, mise en service, diagnostic.",
    chapeau="Les appareils de cuisson concentrent une bonne part des appels en dépannage. Quatre jours pour maîtriser l'installation, la mise en service et le diagnostic des fours, de la cuisson horizontale et des appareils spécifiques, en électrique comme en gaz.",
    image=('cuisson-inox.webp', 1000, 750), image_alt="Ligne de cuisson inox avec pianos, plaques et friteuse sous hotte",
    pour_qui="Techniciens d'installation et de SAV des entreprises de cuisine professionnelle, électriciens et chauffagistes qui rejoignent le métier.",
    prerequis="bases d'électricité ; pour les exercices sur appareils gaz, une première expérience des raccordements gaz est souhaitable.",
    objectifs=["expliquer les modes de transfert de chaleur et les technologies de chauffe", "installer et mettre en service un four mixte, électrique ou gaz",
               "régler et contrôler un brûleur et ses sécurités", "diagnostiquer les pannes fréquentes : sondes, thermostats, résistances, générateur de vapeur, allumage",
               "intervenir sur friteuses, sauteuses, marmites et appareils spécifiques"],
    programme=[("Jour 1 · Les bases", ["Transfert thermique et technologies de chauffe", "Sécurité électrique et gaz à l'intervention", "Lecture de schémas et de notices constructeurs"]),
               ("Jour 2 · Cuisson verticale", ["Fours à convection et fours mixtes, électriques et gaz", "Générateur de vapeur, détartrage, sondes à cœur", "Steamers et étuves"]),
               ("Jour 3 · Cuisson horizontale", ["Pianos, plaques coup de feu, induction", "Grills, planchas, friteuses", "Brûleurs gaz : réglage, thermocouples, veilleuses"]),
               ("Jour 4 · Appareils spécifiques et synthèse", ["Sauteuses et marmites, fours à pression, appareils multifonctions", "Diagnostic sur pannes réelles", "QCM final"])],
    methode="<p>Les exercices se font sur des appareils en état de marche, avec des pannes provoquées puis recherchées. Le module peut être suivi par sous-module : cuisson verticale électrique, verticale gaz, horizontale électrique, horizontale gaz, appareils spécifiques.</p>",
    modalites=[("Durée", "4 jours, soit 28 heures"), ("Participants", "6 au maximum"), ("Lieu", "Intra-entreprise ou site équipé"),
               ("Tarif", "4 000 € HT par participant pour le module complet ; 1 000 € HT par participant et par sous-module"),
               ("Évaluation", "QCM avant et après, diagnostics sur équipement"), ("Validation", "Attestation de fin de formation")],
    apres="Pour les interventions gaz, le module sécurité gaz complète la formation. Avec les modules froid et laverie, il forme le socle d'un technicien polyvalent.",
    liens=[("/services/formation-techniciens/securite-gaz", "Sécurité gaz"), ("/services/formation-techniciens/module-froid", "Module froid"),
           ("/services/formation-techniciens/module-laverie", "Module laverie"), ("/services/formation-techniciens/ventilation", "Ventilation et captation")],
    questions=[("Peut-on ne suivre que la partie gaz ?", "Oui : les sous-modules cuisson verticale gaz et cuisson horizontale gaz se suivent séparément, à 1 000 € HT par participant chacun."),
               ("Travaillez-vous sur une marque en particulier ?", "Non. Nous travaillons sur les appareils présents dans votre parc ou chez vos clients, quelle que soit la marque, en nous appuyant sur les notices des fabricants."), OPCO_Q])

fiche('services__formation-techniciens__module-laverie', **T, contexte='Module 3 jours',
    h1="Formation laverie pour techniciens : lave-vaisselle frontaux, à capot et à convoyeur",
    titre="Formation technicien lave-vaisselle professionnel et laverie | Cabinet EXKI",
    description="Module de 3 jours pour techniciens : lave-vaisselle frontaux et à capot, laveuses de batterie et à granules, machines à avancement automatique et convoyeur. Lavage, dosage, traitement d'eau, diagnostic.",
    chapeau="Une laverie en panne arrête un service aussi sûrement qu'un four. Trois jours pour comprendre le lavage professionnel, du lave-vaisselle frontal au tunnel à convoyeur, et pour diagnostiquer vite.",
    image=('realisation-self.webp', 1200, 899), image_alt="Modélisation 3D d'une salle de self",
    pour_qui="Techniciens d'installation et de SAV, techniciens de maintenance des cuisines centrales et des grandes structures de restauration collective.",
    prerequis="bases d'électricité et d'hydraulique.",
    objectifs=["expliquer les paramètres d'un lavage réussi : température, action mécanique, produit, temps", "régler dosage des produits et température de rinçage",
               "entretenir et dépanner lave-vaisselle frontaux et à capot", "intervenir sur les laveuses de batterie et les machines à granules",
               "diagnostiquer une machine à avancement automatique ou à convoyeur"],
    programme=[("Jour 1 · Principes et machines frontales", ["Principes du lavage professionnel", "Machines frontales : cycle, surchauffeur, pompes", "Doseurs et produits lessiviels"]),
               ("Jour 2 · Machines à capot et batterie", ["Lave-vaisselle à capot", "Laveuses de batterie et à granules", "Traitement de l'eau et maintenance préventive"]),
               ("Jour 3 · Machines automatiques", ["Avancement automatique et convoyeurs", "Automatismes, sécurités, capteurs", "Diagnostic et dépannage sur cas réels"])],
    methode="<p>Les participants démontent, contrôlent et remontent les organes principaux sur machine. Trois sous-modules d'une journée peuvent être suivis séparément : frontales et capot, batterie et granules, avancement automatique et convoyeur.</p>",
    modalites=[("Durée", "3 jours, soit 21 heures"), ("Participants", "6 au maximum"), ("Lieu", "Intra-entreprise ou site équipé"),
               ("Tarif", "3 000 € HT par participant pour le module complet ; 1 000 € HT par participant et par sous-module"),
               ("Évaluation", "QCM avant et après, exercices sur machine"), ("Validation", "Attestation de fin de formation")],
    apres="Le module traitement des eaux approfondit l'adoucissement et l'osmose, déterminants pour la durée de vie des laveries.",
    liens=[("/services/formation-techniciens/traitement-eaux", "Traitement des eaux"), ("/services/formation-techniciens/module-froid", "Module froid"),
           ("/services/formation-techniciens/module-cuisson", "Module cuisson"), ("/services/formation-techniciens/module-buanderie", "Module buanderie")],
    questions=[("Les tunnels de lavage sont-ils couverts ?", "Oui, dans le sous-module avancement automatique et convoyeur, consacré aux machines des cuisines centrales et des grandes collectivités."), OPCO_Q])

fiche('services__formation-techniciens__module-buanderie', **T, contexte='Module 3 jours',
    h1="Formation buanderie pour techniciens : laveuses, séchoirs, repassage",
    titre="Formation technicien buanderie professionnelle : lave-linge, séchoir, calandre | Cabinet EXKI",
    description="Module de 3 jours pour techniciens : laveuses-essoreuses et séchoirs jusqu'à 15 kg, matériel grande capacité, calandres et sécheuses-repasseuses. Programmation, réglages, diagnostic.",
    chapeau="Hôtels, EHPAD, hôpitaux, blanchisseries : le matériel de buanderie professionnelle demande des compétences propres, de la programmation des laveuses à l'entretien des calandres. Trois jours pour les acquérir.",
    image=('secteur-blanchisserie-pro.webp', 1024, 640), image_alt="Laveuses-essoreuses alignées dans une buanderie professionnelle",
    pour_qui="Techniciens de SAV qui interviennent en hôtellerie, santé et blanchisserie ; techniciens de maintenance d'établissements équipés d'une buanderie.",
    prerequis="bases d'électricité ; connaissances en hydraulique utiles.",
    objectifs=["programmer et régler une laveuse-essoreuse professionnelle", "entretenir et dépanner séchoirs électriques, gaz ou vapeur",
               "intervenir sur le matériel de grande capacité", "régler et entretenir calandres et sécheuses-repasseuses"],
    programme=[("Jour 1 · Matériel jusqu'à 15 kg", ["Laveuses-essoreuses : cycle, essorage, programmation", "Séchoirs : chauffage, ventilation, sécurités", "Réglages et pannes courantes"]),
               ("Jour 2 · Grande capacité", ["Laveuses de plus de 15 kg et matériel industriel", "Suspensions, roulements, variateurs", "Automatismes et dosage"]),
               ("Jour 3 · Repassage et finition", ["Calandres et sécheuses-repasseuses", "Mannequins de finition", "Diagnostic et maintenance préventive"])],
    methode="<p>Les exercices portent sur le matériel présent chez vous ou chez vos clients. Trois sous-modules d'une journée peuvent être suivis séparément : jusqu'à 15 kg, grande capacité, repassage.</p>",
    modalites=[("Durée", "3 jours, soit 21 heures"), ("Participants", "6 au maximum"), ("Lieu", "Intra-entreprise ou site équipé"),
               ("Tarif", "3 000 € HT par participant pour le module complet ; 1 000 € HT par participant et par sous-module"),
               ("Évaluation", "QCM avant et après, exercices sur machine"), ("Validation", "Attestation de fin de formation")],
    apres="Les techniciens qui interviennent en établissement de santé gagnent à suivre aussi le module traitement des eaux.",
    liens=[("/secteurs/blanchisserie-professionnelle", "Blanchisserie professionnelle"), ("/services/formation-techniciens/traitement-eaux", "Traitement des eaux"),
           ("/services/formation-techniciens/module-laverie", "Module laverie"), ("/services/formation-techniciens/conformite-electrique", "Conformité électrique")], questions=[OPCO_Q])

fiche('services__formation-techniciens__securite-gaz', **T, contexte='1 jour',
    h1="Sécurité gaz en cuisine professionnelle : règles et contrôles pour les techniciens",
    titre="Formation sécurité gaz cuisine professionnelle pour techniciens | Cabinet EXKI",
    description="Une journée sur les règles applicables aux installations gaz des cuisines professionnelles : raccordements, étanchéité, ventilation, dispositifs de sécurité, mise en service et mise hors service.",
    chapeau="Une intervention sur un appareil gaz engage la responsabilité du technicien et de son entreprise. Une journée pour revoir les règles, les contrôles et les bons réflexes avant, pendant et après l'intervention.",
    image=('cuisson-inox.webp', 1000, 750), image_alt="Ligne de cuisson inox avec appareils gaz sous hotte",
    pour_qui="Techniciens qui installent, mettent en service ou dépannent des appareils de cuisson gaz dans les restaurants et les collectivités.",
    prerequis="pratique des appareils de cuisson ; le module cuisson est recommandé.",
    objectifs=["situer les textes applicables aux installations gaz dans les établissements recevant du public", "réaliser un contrôle d'étanchéité et les essais avant mise en service",
               "vérifier la ventilation du local et l'évacuation des produits de combustion", "contrôler les dispositifs de sécurité des appareils", "appliquer la conduite à tenir en cas de fuite"],
    programme=[("Matin · Cadre et contrôles", ["Règles applicables aux installations gaz en ERP", "Responsabilités de l'installateur et de l'exploitant", "Contrôle d'étanchéité, essais, mise en service et mise hors service"]),
               ("Après-midi · Sécurité au quotidien", ["Ventilation des locaux et amenée d'air", "Sécurités des appareils : thermocouples, électrovannes, coupure générale", "Détection de fuite et procédure d'urgence"])],
    methode="<p>Démonstrations et exercices de contrôle sur une installation réelle ou un banc d'essai, à partir de cas d'intervention rapportés par les participants.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "8 au maximum"), ("Lieu", "Intra-entreprise ou site équipé"),
               ("Tarif", "500 € HT par participant"), ("Évaluation", "QCM"), ("Validation", "Attestation de fin de formation")],
    apres="Cette journée ne vaut pas qualification professionnelle gaz ; elle prépare les techniciens aux exigences de terrain et aux contrôles.",
    liens=[("/services/formation-techniciens/module-cuisson", "Module cuisson"), ("/services/formation-techniciens/ventilation", "Ventilation et captation"),
           ("/services/formation-techniciens/securite-incendie", "Sécurité incendie ERP")], questions=[OPCO_Q])

fiche('services__formation-techniciens__conformite-electrique', **T, contexte='1 jour',
    h1="Installation électrique en cuisine professionnelle : conformité et contrôles",
    titre="Formation conformité électrique cuisine professionnelle NF C 15-100 | Cabinet EXKI",
    description="Une journée sur l'installation électrique des cuisines professionnelles : NF C 15-100, protections, mise à la terre, indices de protection, contrôle d'une installation existante.",
    chapeau="Puissances élevées, eau, graisse, chaleur : la cuisine professionnelle met l'installation électrique à rude épreuve. Une journée pour raccorder juste et repérer ce qui ne l'est pas.",
    image=IMG_FOUR, image_alt="Technicien intervenant en cuisine professionnelle",
    pour_qui="Techniciens d'installation et de SAV qui raccordent des équipements de cuisine, chargés d'affaires qui valident les besoins électriques d'un projet.",
    prerequis="bases d'électricité et habilitation électrique adaptée aux travaux réalisés (norme NF C 18-510).",
    objectifs=["appliquer les règles de la NF C 15-100 à une cuisine professionnelle", "dimensionner circuits et protections d'un équipement",
               "vérifier mise à la terre et liaisons équipotentielles", "choisir le matériel selon les indices de protection des zones humides", "contrôler une installation existante avant raccordement"],
    programme=[("Matin · Règles et dimensionnement", ["NF C 15-100 appliquée aux cuisines", "Protections, sections, sélectivité", "Indices de protection et zones de lavage"]),
               ("Après-midi · Contrôle et cas pratiques", ["Mise à la terre, liaisons équipotentielles", "Lecture de schémas", "Contrôle d'une installation existante, cas pratiques"])],
    methode="<p>Exercices de dimensionnement à partir de projets réels et contrôle d'installation sur site.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "8 au maximum"), ("Lieu", "Intra-entreprise"),
               ("Tarif", "500 € HT par participant"), ("Évaluation", "QCM et cas pratiques"), ("Validation", "Attestation de fin de formation")],
    apres="Cette journée ne remplace pas la formation à l'habilitation électrique, qui reste délivrée par l'employeur après une formation dédiée.",
    liens=[("/services/formation-techniciens/module-cuisson", "Module cuisson"), ("/services/formation-techniciens/module-froid", "Module froid"),
           ("/services/formation-maintenance/electricite-appliquee", "Électricité appliquée (maintenance)")], questions=[OPCO_Q])

fiche('services__formation-techniciens__ventilation', **T, contexte='1 jour',
    h1="Ventilation et extraction en cuisine professionnelle : hottes, compensation, désenfumage",
    titre="Formation ventilation cuisine professionnelle : hotte, extraction, compensation | Cabinet EXKI",
    description="Une journée sur l'aéraulique des cuisines professionnelles : débits, hottes et captation, compensation d'air, désenfumage, filtration, entretien des réseaux.",
    chapeau="Une hotte qui aspire mal, une cuisine en dépression, des odeurs dans la salle : la ventilation est souvent la cause de problèmes qu'on attribue à autre chose. Une journée pour comprendre et régler.",
    image=IMG_CLIM, image_alt="Gaines et unités de ventilation",
    pour_qui="Techniciens d'installation et de maintenance, chargés d'affaires qui dimensionnent des hottes.",
    prerequis="aucun.",
    objectifs=["calculer un débit d'extraction selon les appareils de cuisson", "choisir et régler une hotte", "équilibrer extraction et compensation",
               "situer les obligations de désenfumage et de nettoyage des conduits", "planifier l'entretien d'un réseau d'extraction"],
    programme=[("Matin · Aéraulique et captation", ["Débits, vitesses, pertes de charge", "Hottes murales, centrales, plafonds filtrants", "Filtration des graisses"]),
               ("Après-midi · Équilibre et réglementation", ["Compensation et équilibrage", "Désenfumage et obligations des ERP", "Nettoyage et maintenance des réseaux"])],
    methode="<p>Mesures de débit et observation d'installations réelles, exercices de dimensionnement.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "8 au maximum"), ("Lieu", "Intra-entreprise"),
               ("Tarif", "500 € HT par participant"), ("Évaluation", "QCM et exercices"), ("Validation", "Attestation de fin de formation")],
    apres="À compléter par la journée sécurité incendie pour les obligations des établissements recevant du public.",
    liens=[("/services/formation-techniciens/securite-incendie", "Sécurité incendie ERP"), ("/services/formation-techniciens/securite-gaz", "Sécurité gaz"),
           ("/services/formation-maintenance/ventilation-extraction", "Ventilation (maintenance)")], questions=[OPCO_Q])

fiche('services__formation-techniciens__securite-incendie', **T, contexte='1 jour',
    h1="Sécurité incendie et ERP : ce que doit savoir un technicien de cuisine",
    titre="Formation sécurité incendie ERP pour techniciens de cuisine professionnelle | Cabinet EXKI",
    description="Une journée sur le règlement de sécurité des ERP appliqué aux cuisines : classement, grandes cuisines, extraction, désenfumage, registre de sécurité, vérifications périodiques.",
    chapeau="Les cuisines des établissements recevant du public sont encadrées par le règlement de sécurité incendie. Un technicien qui en connaît les grandes lignes évite des non-conformités et sait répondre à une commission de sécurité.",
    image=('realisation-corner-cuisson.webp', 1448, 1086), image_alt="Corner de cuisson en salle de restaurant",
    pour_qui="Techniciens d'installation et chargés d'affaires des entreprises de cuisine professionnelle, responsables techniques d'établissements.",
    prerequis="aucun.",
    objectifs=["situer un établissement dans la classification des ERP", "identifier les règles propres aux grandes cuisines",
               "connaître les obligations sur l'extraction, le désenfumage et le compartimentage", "renseigner le registre de sécurité après une intervention"],
    programme=[("Matin · Le cadre", ["Types et catégories d'ERP", "Règles applicables aux cuisines et aux grandes cuisines", "Rôle de la commission de sécurité"]),
               ("Après-midi · Sur le terrain", ["Extraction, désenfumage, compartimentage", "Moyens de secours et coupures d'urgence", "Registre de sécurité et vérifications périodiques"])],
    methode="<p>Étude de cas à partir de plans et de rapports de commission, visite commentée d'une cuisine quand la session a lieu sur site.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "10 au maximum"), ("Lieu", "Intra-entreprise ou en salle"),
               ("Tarif", "1 000 € HT par participant"), ("Évaluation", "QCM"), ("Validation", "Attestation de fin de formation")],
    apres="Cette journée ne remplace pas les formations d'équipier de première intervention ou d'agent SSIAP.",
    liens=[("/services/formation-techniciens/ventilation", "Ventilation et captation"), ("/services/formation-techniciens/securite-gaz", "Sécurité gaz"),
           ("/services/conception-cuisine-professionnelle", "Conception de cuisine")], questions=[OPCO_Q])

fiche('services__formation-techniciens__traitement-eaux', **T, contexte='1 jour',
    h1="Traitement de l'eau en cuisine professionnelle : adoucisseurs, osmoseurs, filtration",
    titre="Formation traitement de l'eau cuisine professionnelle : adoucisseur, osmose | Cabinet EXKI",
    description="Une journée sur la qualité de l'eau en cuisine professionnelle : dureté, adoucisseurs, osmoseurs, filtration, dimensionnement, entretien et prévention du tartre.",
    chapeau="Le tartre est l'une des premières causes de panne des fours mixtes, des laveries et des machines à café. Une journée pour choisir, régler et entretenir le traitement d'eau qui les protège.",
    image=IMG_FOUR, image_alt="Technicien intervenant en cuisine professionnelle",
    pour_qui="Techniciens d'installation et de SAV, techniciens de maintenance d'établissements.",
    prerequis="aucun.",
    objectifs=["mesurer la dureté de l'eau et interpréter le résultat", "dimensionner et régler un adoucisseur", "comprendre l'osmose et ses usages",
               "planifier l'entretien : sel, régénération, cartouches", "vérifier la qualité de l'eau traitée"],
    programme=[("Matin · Comprendre", ["Qualité de l'eau et effets sur les équipements", "Adoucisseurs : fonctionnement, résines, régénération", "Osmoseurs et filtration"]),
               ("Après-midi · Pratiquer", ["Mesure de dureté, réglages", "Installation et mise en service", "Maintenance préventive et contrôle de l'eau traitée"])],
    methode="<p>Mesures de dureté et réglage d'un adoucisseur sur site, exercices de dimensionnement.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "6 au maximum"), ("Lieu", "Intra-entreprise ou site équipé"),
               ("Tarif", "1 000 € HT par participant"), ("Évaluation", "QCM et exercices"), ("Validation", "Attestation de fin de formation")],
    apres="Complément naturel des modules laverie et cuisson.",
    liens=[("/services/formation-techniciens/module-laverie", "Module laverie"), ("/services/formation-techniciens/module-cuisson", "Module cuisson"),
           ("/services/formation-techniciens/legionelles-ecs", "Légionelles et eau chaude")], questions=[OPCO_Q])

fiche('services__formation-techniciens__legionelles-ecs', **T, contexte='1 jour',
    h1="Risque légionelles et eau chaude sanitaire : prévention et suivi",
    titre="Formation légionelles et eau chaude sanitaire pour techniciens | Cabinet EXKI",
    description="Une journée sur la prévention du risque légionelles dans les réseaux d'eau chaude sanitaire : températures, bras morts, désinfection, carnet sanitaire, surveillance en ERP.",
    chapeau="Hôtels, établissements de santé, EHPAD : les réseaux d'eau chaude sanitaire sont soumis à une surveillance du risque légionelles. Une journée pour comprendre les règles et intervenir sans créer de risque.",
    image=IMG_CLIM, image_alt="Réseaux techniques d'un bâtiment",
    pour_qui="Techniciens de maintenance et de plomberie, responsables techniques d'établissements recevant du public.",
    prerequis="notions de plomberie et de production d'eau chaude.",
    objectifs=["expliquer les conditions de développement des légionelles", "connaître les températures à respecter en production et en distribution",
               "repérer les points critiques d'un réseau : bras morts, stagnation, entartrage", "appliquer un protocole de désinfection", "tenir le carnet sanitaire"],
    programme=[("Matin · Risque et réglementation", ["Légionelles : biologie, contamination", "Arrêtés du 30 novembre 2005 et du 1er février 2010 : températures et surveillance", "Obligations selon le type d'établissement"]),
               ("Après-midi · Réseau et suivi", ["Conception des réseaux, bouclage, points critiques", "Désinfection thermique et chimique", "Prélèvements, analyses, carnet sanitaire"])],
    methode="<p>Lecture de schémas de réseaux réels et étude du carnet sanitaire de l'établissement quand la session a lieu sur site.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "8 au maximum"), ("Lieu", "Intra-entreprise"),
               ("Tarif", "1 000 € HT par participant"), ("Évaluation", "QCM"), ("Validation", "Attestation de fin de formation")],
    apres="À rapprocher du module traitement des eaux pour la prévention du tartre.",
    liens=[("/services/formation-techniciens/traitement-eaux", "Traitement des eaux"), ("/services/formation-maintenance/hydraulique-pompes", "Hydraulique et pompes"),
           ("/services/formation-maintenance/thermique-chauffage", "Thermique et chauffage")], questions=[OPCO_Q])

fiche('services__formation-techniciens__icpe-environnement', **T, contexte='1 jour',
    h1="ICPE et rejets atmosphériques : les obligations des grandes cuisines",
    titre="Formation ICPE et rejets d'air pour cuisines centrales | Cabinet EXKI",
    description="Une journée sur la réglementation des installations classées appliquée aux cuisines centrales et aux unités de production : classement, rejets, odeurs, filtration, contrôles.",
    chapeau="Une cuisine centrale ou une unité de production alimentaire peut relever des installations classées pour la protection de l'environnement. Une journée pour savoir si c'est le cas, et ce que cela implique.",
    image=('realisation-self.webp', 1200, 899), image_alt="Modélisation 3D d'une salle de restauration collective",
    pour_qui="Responsables techniques et chargés d'affaires intervenant sur des cuisines centrales, des unités de production et des laboratoires.",
    prerequis="aucun.",
    objectifs=["situer une activité dans la nomenclature des installations classées", "distinguer déclaration, enregistrement et autorisation",
               "connaître les exigences sur les rejets d'air et les odeurs", "choisir des solutions de filtration et de traitement", "organiser les contrôles périodiques"],
    programme=[("Matin · Le cadre", ["Nomenclature et seuils de classement", "Régimes de déclaration, enregistrement, autorisation", "Obligations de l'exploitant"]),
               ("Après-midi · Rejets et solutions", ["Rejets atmosphériques et nuisances olfactives", "Filtration, abattement, traitement des fumées", "Mesures, contrôles, déclarations"])],
    methode="<p>Études de cas de cuisines centrales et d'unités de production.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "8 au maximum"), ("Lieu", "Intra-entreprise ou en salle"),
               ("Tarif", "500 € HT par participant"), ("Évaluation", "QCM"), ("Validation", "Attestation de fin de formation")],
    apres="Utile aussi en amont d'un projet de cuisine centrale, en lien avec notre bureau d'études.",
    liens=[("/services/conception-cuisine-professionnelle", "Conception de cuisine"), ("/services/formation-techniciens/ventilation", "Ventilation et captation")], questions=[OPCO_Q])

fiche('services__formation-techniciens__hygiene-haccp', **T, contexte='2 jours',
    h1="Hygiène et HACCP pour les techniciens qui interviennent en cuisine",
    titre="Formation hygiène HACCP pour installateurs et techniciens de maintenance | Cabinet EXKI",
    description="Deux jours pour que les techniciens d'installation et de maintenance interviennent en cuisine sans créer de risque sanitaire : bonnes pratiques, HACCP, traçabilité des interventions.",
    chapeau="Un technicien qui pose sa caisse à outils sur un plan de travail ou laisse des copeaux dans une chambre froide crée un risque pour son client. Deux jours pour intervenir en cuisine selon les règles d'hygiène.",
    image=IMG_FOUR, image_alt="Technicien intervenant en cuisine professionnelle",
    pour_qui="Techniciens d'installation, de SAV et de maintenance qui interviennent dans des cuisines en activité.",
    prerequis="aucun.",
    objectifs=["comprendre les dangers microbiologiques et la logique HACCP", "appliquer les règles d'hygiène pendant une intervention",
               "intervenir sur un équipement de froid sans rompre la chaîne du froid", "laisser l'équipement et la zone propres et documenter l'intervention"],
    programme=[("Jour 1 · Les bases de l'hygiène", ["Micro-organismes et contaminations", "Réglementation sanitaire en restauration", "Bonnes pratiques d'hygiène"]),
               ("Jour 2 · L'intervention technique", ["Les 7 principes HACCP", "Préparer, réaliser et clôturer une intervention en cuisine", "Documentation et traçabilité"])],
    methode="<p>Mises en situation d'intervention dans une cuisine, analyse des risques créés par les gestes techniques.</p>",
    modalites=[("Durée", "2 jours, soit 14 heures"), ("Participants", "10 au maximum"), ("Lieu", "Intra-entreprise"),
               ("Tarif", "500 € HT par participant"), ("Évaluation", "QCM"), ("Validation", "Attestation de fin de formation")],
    apres="Recommandée pour toute nouvelle recrue qui vient d'un autre secteur que la restauration.",
    liens=[("/services/formation-haccp", "Formations HACCP"), ("/services/formation-techniciens/module-froid", "Module froid")], questions=[OPCO_Q])

fiche('services__formation-techniciens__chiffrage-maintenance', **T, contexte='1 jour',
    h1="Proposer et chiffrer un contrat de maintenance en cuisine professionnelle",
    titre="Formation chiffrage contrat de maintenance cuisine professionnelle | Cabinet EXKI",
    description="Une journée pour les installateurs : analyser un parc, choisir le type de contrat, calculer coûts et marges, présenter l'offre et suivre le contrat.",
    chapeau="Un contrat de maintenance mal chiffré coûte de l'argent à chaque visite. Une journée pour construire des offres rentables que le client comprend et accepte.",
    image=('porte-installateurs.webp', 1000, 750), image_alt="Plan de cuisine professionnelle",
    pour_qui="Dirigeants, chargés d'affaires et responsables SAV des entreprises d'installation de cuisine professionnelle.",
    prerequis="connaissance du métier d'installateur.",
    objectifs=["inventorier un parc et estimer les besoins de maintenance", "choisir entre préventif, curatif et contrat complet",
               "calculer temps, déplacements, pièces et marge", "rédiger une offre claire et la défendre", "suivre le contrat et le renouveler"],
    programme=[("Matin · Construire l'offre", ["Analyse du parc du client", "Types de contrats et ce qu'ils couvrent", "Calcul des coûts et des marges"]),
               ("Après-midi · Vendre et suivre", ["Présentation et argumentation", "Négociation", "Suivi, indicateurs, renouvellement"])],
    methode="<p>Chiffrage de contrats réels à partir de parcs fournis par les participants ; modèles de documents remis.</p>",
    modalites=[("Durée", "1 jour, soit 7 heures"), ("Participants", "6 au maximum"), ("Lieu", "Intra-entreprise"),
               ("Tarif", "1 000 € HT par participant"), ("Évaluation", "Cas pratiques"), ("Validation", "Attestation de fin de formation")],
    apres="Les outils de suivi des contrats peuvent ensuite être mis en place avec notre offre de logiciel SAV et GMAO.",
    liens=[("/services/digitalisation/logiciel-sav", "Logiciel SAV"), ("/services/digitalisation/gestion-gmao", "GMAO"), ("/secteurs/installateurs-cuisine", "Installateurs et BET")], questions=[OPCO_Q])

fiche('services__formation-techniciens__audit-competences', **T, contexte='1 jour par technicien',
    h1="Audit des compétences de vos techniciens avant formation",
    titre="Audit des compétences des techniciens de cuisine professionnelle | Cabinet EXKI",
    description="Évaluation individuelle de chaque technicien (entretien, tests pratiques, QCM) pour construire un plan de formation ciblé et mesurer les progrès.",
    chapeau="Former tout le monde au même programme fait perdre du temps aux techniciens expérimentés et en laisse d'autres décrocher. L'audit des compétences permet de former chacun là où il en a besoin.",
    image=IMG_FOUR, image_alt="Technicien intervenant sur un équipement",
    pour_qui="Entreprises d'installation et services techniques qui veulent former une équipe de techniciens de niveaux différents.",
    prerequis="aucun.",
    objectifs=["établir le niveau réel de chaque technicien par famille d'équipements", "identifier les besoins prioritaires de l'équipe",
               "construire un plan de formation individualisé", "fixer des indicateurs de progression"],
    programme=[("Pour chaque technicien", ["Entretien individuel sur le parcours et les interventions", "Tests pratiques sur équipements courants", "QCM par famille : froid, cuisson, laverie, électricité"]),
               ("Pour l'entreprise", ["Rapport individuel", "Cartographie des compétences de l'équipe", "Plan de formation recommandé et indicateurs de suivi"])],
    methode="<p>Les QCM utilisés sont ceux de notre portail TechAcademy, ce qui permet de mesurer les progrès après la formation avec les mêmes outils.</p>",
    modalites=[("Durée", "1 journée par technicien évalué"), ("Lieu", "Dans votre entreprise"),
               ("Tarif", "1 000 € HT par technicien évalué"), ("Livrables", "Rapport individuel, cartographie de l'équipe, plan de formation")],
    apres="L'audit débouche sur un programme assemblé à partir des modules du parcours techniciens.",
    liens=[("/services/techacademy", "TechAcademy"), ("/services/formation-techniciens", "Parcours techniciens"), ("/services/accompagnement-recrutement", "Recrutement de techniciens")],
    questions=[("L'audit est-il obligatoire avant une formation ?", "Non, mais il est recommandé pour une équipe de plus de trois techniciens ou de niveaux très différents.")])


def main():
    choix = sys.argv[1:] or list(PAGES)
    for slug in choix:
        d = PAGES[slug]
        f = RACINE / f'{slug}.json'
        p = json.loads(f.read_text())
        for k in ('h1', 'titre', 'description', 'html', 'schemas', 'ariane'):
            if k in d:
                p[k] = d[k]
        p['redige'] = True
        f.write_text(json.dumps(p, ensure_ascii=False, indent=1))
        print('ok', slug)


if __name__ == '__main__':
    main()
