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
    retour='/services/formation-maintenance-generaliste', retour_lib='Maintenance multi-technique', contexte='Module 2 jours',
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


# ------------------------------------------------------------------ Parcours maintenance multi-technique : modules
def M(slug, h1, titre, description, chapeau, objectifs, j1, j2, apres, liens, image=None, alt="", pour_qui=None, prerequis="aucun ; les modules base technique et électricité appliquée sont un bon point de départ."):
    fiche(f'services__formation-maintenance__{slug}', retour='/services/formation-maintenance-generaliste', retour_lib='Maintenance multi-technique',
        contexte='Module 2 jours', h1=h1, titre=titre, description=description, chapeau=chapeau,
        image=image or IMG_CLIM, image_alt=alt or "Agent de maintenance dans un local technique",
        pour_qui=pour_qui or "Agents et techniciens de maintenance polyvalents des collectivités, établissements de santé, hôtels, grandes surfaces et cuisines centrales.",
        prerequis=prerequis, objectifs=objectifs, programme=[j1, j2],
        methode="<p>Les exercices se font sur les installations de votre établissement : relevés, mesures, observation des points d'entretien. Les participants repartent avec des fiches réutilisables.</p>",
        modalites=[("Durée", "2 jours, soit 14 heures"), ("Participants", "1 à 6"), ("Lieu", "Intra-entreprise, sur vos installations"),
                   ("Tarif", "1 000 € HT par participant"), ("Évaluation", "QCM avant et après, exercices sur site"), ("Validation", "Attestation de fin de formation")],
        apres=apres, liens=liens,
        questions=[("Peut-on combiner plusieurs modules ?", "Oui. Les onze modules du parcours se combinent selon vos installations ; nous construisons le programme avec vous."), OPCO_Q])

L_BASE = ("/services/formation-maintenance/base-technique-transversale", "Base technique transversale")
L_ELEC = ("/services/formation-maintenance/electricite-appliquee", "Électricité appliquée")
L_HYD = ("/services/formation-maintenance/hydraulique-pompes", "Hydraulique et pompes")
L_THER = ("/services/formation-maintenance/thermique-chauffage", "Thermique et chauffage")
L_VENT = ("/services/formation-maintenance/ventilation-extraction", "Ventilation et extraction")
L_MECA = ("/services/formation-maintenance/mecanique-transmission", "Mécanique et transmission")
L_CUIS = ("/services/formation-maintenance/materiel-cuisson", "Matériel de cuisson")
L_DIAG = ("/services/formation-maintenance/methodologie-diagnostic", "Méthode de diagnostic")
L_FROID = ("/services/formation-maintenance/froid-climatisation", "Froid et climatisation")
L_DEVIS = ("/services/formation-maintenance/analyse-devis-rapports", "Devis et rapports")
L_SYNT = ("/services/formation-maintenance/synthese-cas-reels", "Synthèse sur cas réels")

M('base-technique-transversale', "Les bases techniques de la maintenance multi-technique",
  "Formation maintenance multi-technique : bases électricité, schémas, sécurité | Cabinet EXKI",
  "Deux jours pour poser les bases d'un agent de maintenance polyvalent : électricité fondamentale, mesures, lecture de schémas, sécurité et réglementation.",
  "Le premier module du parcours : les notions sans lesquelles les autres ne tiennent pas. Électricité de base, lecture de schémas, mesures et règles de sécurité.",
  ["appliquer la loi d'Ohm et calculer une puissance", "utiliser multimètre et pince ampèremétrique en sécurité", "lire un schéma électrique, hydraulique ou frigorifique simple", "connaître les règles de sécurité et les limites de son habilitation"],
  ("Jour 1 · Électricité fondamentale", ["Tension, intensité, résistance, puissance", "Monophasé et triphasé", "Appareils de mesure et bonnes pratiques"]),
  ("Jour 2 · Schémas et sécurité", ["Lecture de schémas : symboles, repérage", "Consignation et sécurité électrique", "Normes et obligations de l'exploitant"]),
  "Il ouvre le parcours ; la suite logique est l'électricité appliquée puis les modules par type d'installation.", [L_ELEC, L_DIAG, L_HYD],
  prerequis="aucun.")
M('electricite-appliquee', "Électricité appliquée à la maintenance : puissance, automatismes, dépannage",
  "Formation électricité maintenance : moteurs, variateurs, automatismes | Cabinet EXKI",
  "Deux jours pour dépanner les circuits de puissance et de commande : démarrage moteur, variateurs, protections, logique câblée, automates, régulation.",
  "Après les bases, place aux circuits que l'on rencontre réellement : moteurs, variateurs, armoires de commande et régulation. Deux jours pour dépanner avec méthode et en sécurité.",
  ["lire et dépanner un circuit de démarrage moteur", "contrôler un variateur de vitesse et ses paramètres", "vérifier protections et sections de câbles", "comprendre une logique câblée et le rôle d'un automate"],
  ("Jour 1 · Circuits de puissance", ["Démarrage des moteurs", "Variateurs de vitesse", "Protections et dimensionnement des câbles"]),
  ("Jour 2 · Commande et régulation", ["Logique câblée, relais, contacteurs", "Automates et régulateurs", "Recherche de panne électrique sur cas réels"]),
  "Utile avant les modules froid, ventilation et cuisson, qui reposent tous sur des commandes électriques.", [L_BASE, L_FROID, L_VENT, L_CUIS],
  prerequis="module base technique ou connaissances équivalentes, habilitation électrique adaptée.")
M('hydraulique-pompes', "Hydraulique et pompes : comprendre et entretenir les réseaux",
  "Formation hydraulique et pompes pour agents de maintenance | Cabinet EXKI",
  "Deux jours sur les réseaux hydrauliques et les pompes : principes, pertes de charge, pompes centrifuges et volumétriques, surpresseurs, maintenance et diagnostic.",
  "Pompes de relevage, surpresseurs, circulateurs de chauffage : les réseaux d'eau sont partout dans un établissement. Deux jours pour les comprendre et les entretenir.",
  ["expliquer pression, débit et pertes de charge", "identifier un type de pompe et son usage", "réaliser l'entretien préventif d'une pompe", "diagnostiquer une perte de débit, un bruit ou une fuite"],
  ("Jour 1 · Principes", ["Lois de l'hydraulique, pertes de charge", "Dimensionnement d'un réseau simple", "Fluides et matériaux"]),
  ("Jour 2 · Pompes", ["Pompes centrifuges et volumétriques", "Surpresseurs et relevage", "Maintenance préventive et diagnostic"]),
  "À compléter par la thermique pour les circuits de chauffage et d'eau chaude.", [L_THER, L_BASE, ("/services/formation-techniciens/legionelles-ecs", "Légionelles et eau chaude")])
M('thermique-chauffage', "Thermique et chauffage : chaudières, régulation, eau chaude sanitaire",
  "Formation thermique et chauffage pour agents de maintenance | Cabinet EXKI",
  "Deux jours sur les installations de chauffage et d'eau chaude : chaudières et brûleurs, sécurités, régulation, loi d'eau, production d'eau chaude, efficacité énergétique.",
  "Le chauffage et l'eau chaude représentent une part importante des consommations d'un établissement. Deux jours pour les entretenir, les régler et repérer les dérives.",
  ["reconnaître les types de générateurs et leurs sécurités", "régler une régulation et une loi d'eau", "entretenir la production d'eau chaude sanitaire", "repérer les gisements d'économie d'énergie"],
  ("Jour 1 · Production de chaleur", ["Types de chaudières, combustion, rendement", "Brûleurs gaz et fioul", "Sécurités de fonctionnement"]),
  ("Jour 2 · Régulation et eau chaude", ["Sondes, régulateurs, loi d'eau", "Production et distribution d'eau chaude", "Efficacité énergétique"]),
  "La prévention du risque légionelles est traitée dans une journée dédiée.", [L_HYD, L_VENT, ("/services/formation-techniciens/legionelles-ecs", "Légionelles et eau chaude")])
M('ventilation-extraction', "Ventilation et extraction : CTA, VMC et hottes de cuisine",
  "Formation ventilation, CTA, VMC et extraction cuisine pour maintenance | Cabinet EXKI",
  "Deux jours sur le traitement d'air d'un établissement : centrales de traitement d'air, VMC simple et double flux, extraction de cuisine, filtration, équilibrage.",
  "Une ventilation mal entretenue use les moteurs, encrasse les réseaux et dégrade le confort. Deux jours pour maîtriser CTA, VMC et extraction de cuisine.",
  ["entretenir une centrale de traitement d'air et une VMC", "remplacer et choisir les filtres", "entretenir hottes et caissons d'extraction", "contrôler les débits et équilibrer un réseau"],
  ("Jour 1 · CTA et VMC", ["Centrales de traitement d'air", "VMC simple et double flux, récupération d'énergie", "Régulation des débits"]),
  ("Jour 2 · Extraction de cuisine", ["Hottes, caissons, réseaux de gaines", "Variateurs et asservissements", "Maintenance préventive et nettoyage"]),
  "Le module ventilation du parcours techniciens va plus loin sur le dimensionnement des hottes.", [L_THER, L_ELEC, ("/services/formation-techniciens/ventilation", "Ventilation (techniciens)")])
M('mecanique-transmission', "Mécanique et transmission : roulements, courroies, réducteurs",
  "Formation mécanique maintenance : roulements, courroies, alignement | Cabinet EXKI",
  "Deux jours de mécanique pour agents de maintenance : roulements et paliers, courroies et chaînes, réducteurs, lubrification, alignement.",
  "Ventilateurs, convoyeurs, laveuses, pompes : beaucoup de pannes sont mécaniques. Deux jours pour diagnostiquer et remplacer les pièces d'usure avant la casse.",
  ["diagnostiquer l'usure d'un roulement", "tendre et aligner une transmission par courroie", "entretenir un réducteur", "lubrifier selon les préconisations"],
  ("Jour 1 · Roulements et lubrification", ["Types de roulements et paliers", "Diagnostic d'usure, montage", "Lubrification"]),
  ("Jour 2 · Transmissions", ["Courroies et chaînes : tension, alignement", "Réducteurs et motoréducteurs", "Alignement et équilibrage"]),
  "Complète l'électricité appliquée pour les moteurs et entraînements.", [L_ELEC, L_HYD, L_DIAG])
M('materiel-cuisson', "Matériel de cuisson : maintenance de premier niveau en cuisine",
  "Formation maintenance matériel de cuisson pour agents techniques | Cabinet EXKI",
  "Deux jours pour les agents de maintenance qui ont une cuisine dans leur périmètre : fours et étuves, plaques et grills, friteuses, sécurité gaz et électrique.",
  "Dans un établissement, l'agent technique est souvent le premier appelé quand un four ne chauffe plus. Deux jours pour faire les bons contrôles et savoir quand appeler le spécialiste.",
  ["réaliser l'entretien courant des fours et étuves", "contrôler plaques, grills et friteuses", "appliquer les règles de sécurité gaz et électrique", "transmettre un signalement précis au technicien spécialisé"],
  ("Jour 1 · Fours et étuves", ["Fours à convection et fours mixtes", "Étuves de maintien", "Programmation et régulation"]),
  ("Jour 2 · Cuisson horizontale et friteuses", ["Plaques induction et gaz, grills, salamandres", "Friteuses professionnelles", "Sécurité gaz et électrique"]),
  "Le module cuisson du parcours techniciens forme au dépannage complet en 4 jours.", [L_ELEC, L_FROID, ("/services/formation-techniciens/module-cuisson", "Module cuisson (techniciens)")],
  image=('cuisson-inox.webp', 1000, 750), alt="Ligne de cuisson inox sous hotte")
M('methodologie-diagnostic', "Méthode de diagnostic : trouver la cause d'une panne",
  "Formation méthodologie de diagnostic de panne pour la maintenance | Cabinet EXKI",
  "Deux jours pour adopter une démarche de diagnostic structurée : observation, questionnement, hypothèses, mesures, arbres de décision.",
  "Changer des pièces au hasard coûte cher. Deux jours pour remonter méthodiquement d'un symptôme à sa cause, quel que soit l'équipement.",
  ["recueillir les bonnes informations auprès de l'utilisateur", "formuler et tester des hypothèses dans le bon ordre", "utiliser les mesures pour confirmer une cause", "construire un arbre de décision réutilisable"],
  ("Jour 1 · Analyser", ["Observation et questionnement", "Historique des interventions", "Indices et symptômes"]),
  ("Jour 2 · Rechercher et conclure", ["Méthode par hypothèses", "Mesures et outils de diagnostic", "Arbres de décision sur cas réels"]),
  "Le module synthèse applique cette méthode à des pannes complexes multi-techniques.", [L_SYNT, L_ELEC, L_DEVIS])
M('analyse-devis-rapports', "Rapports d'intervention et analyse de devis",
  "Formation rédaction de rapports et analyse de devis pour techniciens | Cabinet EXKI",
  "Deux jours pour rédiger des rapports d'intervention clairs, lire et chiffrer un devis technique et mieux communiquer avec le client ou la direction.",
  "Une intervention mal décrite est une intervention mal comprise et souvent contestée. Deux jours pour écrire des rapports utiles et lire un devis de prestataire d'un œil critique.",
  ["structurer un rapport d'intervention", "illustrer avec photos et schémas", "analyser un devis : quantités, temps, pièces, conditions", "présenter une recommandation à un décideur"],
  ("Jour 1 · Le rapport d'intervention", ["Structure d'un rapport", "Description précise, photos, schémas", "Recommandations techniques"]),
  ("Jour 2 · Les devis", ["Lecture critique d'un devis", "Chiffrage de travaux", "Présentation et argumentation"]),
  "Utile aux agents qui pilotent des prestataires extérieurs.", [L_SYNT, L_DIAG, ("/services/formation-techniciens/chiffrage-maintenance", "Chiffrage de contrats")])
M('synthese-cas-reels', "Synthèse sur cas réels : pannes complexes et chiffrage",
  "Formation maintenance : synthèse sur cas réels et études de devis | Cabinet EXKI",
  "Deux jours de mise en pratique pour clore le parcours : pannes multi-techniques, défaillances intermittentes, chiffrage et présentation de solutions.",
  "Le dernier module du parcours : des cas réels, où l'électricité, l'hydraulique et la mécanique se mélangent, pour consolider les acquis.",
  ["résoudre une panne intermittente ou multi-technique", "chiffrer des travaux de maintenance", "présenter et défendre une solution", "évaluer ses acquis sur l'ensemble du parcours"],
  ("Jour 1 · Études de cas", ["Cas réels multi-techniques", "Pannes intermittentes et défaillances multiples", "Travail en équipe et restitution"]),
  ("Jour 2 · Chiffrage et bilan", ["Chiffrage de travaux", "Présentation de solutions", "Évaluation finale du parcours"]),
  "Il clôt le parcours ; un nouvel audit des compétences permet de mesurer les progrès.", [L_DIAG, L_DEVIS, ("/services/formation-techniciens/audit-competences", "Audit des compétences")],
  prerequis="avoir suivi plusieurs modules du parcours.")

# ------------------------------------------------------------------ HACCP : modules
def H(slug, h1, titre, description, chapeau, duree, heures, prix, pour_qui, objectifs, programme, apres, liens, questions=(), prerequis="aucun."):
    fiche(f'services__formation-haccp__{slug}', retour='/services/formation-haccp', retour_lib='Formations HACCP', contexte=duree,
        h1=h1, titre=titre, description=description, chapeau=chapeau,
        image=('service-formation-haccp.webp', 1600, 900), image_alt="Formation hygiène et HACCP en cuisine professionnelle",
        pour_qui=pour_qui, prerequis=prerequis, objectifs=objectifs, programme=programme,
        methode="<p>Les exemples et exercices partent de votre établissement : documents existants, organisation de la cuisine, enregistrements. Sur site, une partie de la formation se déroule en cuisine.</p>",
        modalites=[("Durée", f"{duree}, soit {heures} heures"), ("Participants", "12 au maximum"), ("Lieu", "Dans votre établissement ou en salle"),
                   ("Tarif", f"{prix} € HT par participant"), ("Évaluation", "QCM avant et après, exercices"), ("Validation", "Attestation de fin de formation")],
        apres=apres, liens=liens, questions=list(questions) + [OPCO_Q])

LH_7 = ("/services/formation-haccp/methode-haccp-7-principes", "Méthode HACCP en 7 principes")
LH_PMS = ("/services/formation-haccp/plan-maitrise-sanitaire", "Plan de maîtrise sanitaire")
LH_ALL = ("/services/formation-haccp/gestion-allergenes", "Allergènes")
LH_TRA = ("/services/formation-haccp/tracabilite-alimentaire", "Traçabilité")
LH_NET = ("/services/formation-haccp/nettoyage-desinfection", "Nettoyage et désinfection")
LH_AUD = ("/services/formation-haccp/audit-interne-haccp", "Audit interne")
LH_COL = ("/services/formation-haccp/haccp-restauration-collective", "HACCP en restauration collective")
LH_CRI = ("/services/formation-haccp/gestion-crise-sanitaire", "Gestion de crise")
LH_FOR = ("/services/formation-haccp/formation-formateurs-haccp", "Formation de formateurs")

H('methode-haccp-7-principes', "La méthode HACCP en 7 principes, appliquée à votre cuisine",
  "Formation méthode HACCP 7 principes restauration | Cabinet EXKI",
  "Trois jours pour construire une analyse HACCP : équipe, diagrammes, analyse des dangers, points critiques, limites, surveillance, actions correctives, vérification, documentation.",
  "Trois jours pour passer de la théorie à une analyse HACCP réelle, construite sur les produits et les procédés de votre cuisine.", "3 jours", 21, 690,
  "Chefs de cuisine, responsables qualité, gérants et responsables de production qui doivent écrire ou mettre à jour l'analyse des dangers de leur établissement.",
  ["constituer l'équipe et décrire les produits", "construire et vérifier les diagrammes de fabrication", "analyser les dangers et identifier les points critiques",
   "fixer limites, surveillance et actions correctives", "organiser vérification et documentation"],
  [("Jour 1 · Préalables", ["Origine et cadre réglementaire de la méthode", "Équipe HACCP, description des produits", "Diagrammes de fabrication et vérification sur site"]),
   ("Jour 2 · Principes 1 à 4", ["Analyse des dangers", "Points critiques pour la maîtrise", "Limites critiques et surveillance"]),
   ("Jour 3 · Principes 5 à 7", ["Actions correctives", "Vérification", "Documentation et enregistrements"])],
  "Le plan de maîtrise sanitaire intègre ensuite l'analyse HACCP aux bonnes pratiques et à la traçabilité.", [LH_PMS, LH_AUD, LH_TRA],
  prerequis="connaître les bonnes pratiques d'hygiène en cuisine.")
H('plan-maitrise-sanitaire', "Écrire et faire vivre le plan de maîtrise sanitaire",
  "Formation plan de maîtrise sanitaire (PMS) restauration | Cabinet EXKI",
  "Deux jours pour structurer le plan de maîtrise sanitaire : bonnes pratiques, analyse HACCP, traçabilité, enregistrements, gestion des non-conformités.",
  "Le plan de maîtrise sanitaire est le document que demande l'inspecteur. Deux jours pour l'écrire, mais surtout pour qu'il corresponde à ce qui se fait vraiment en cuisine.", "2 jours", 14, 520,
  "Gérants, chefs de cuisine, responsables qualité et de production en restauration commerciale et collective.",
  ["connaître la structure et les exigences du plan de maîtrise sanitaire", "rédiger procédures et fiches d'enregistrement", "gérer les non-conformités", "tenir le plan à jour"],
  [("Jour 1 · Structure", ["Obligations réglementaires", "Bonnes pratiques, HACCP, traçabilité", "Documents attendus lors d'un contrôle"]),
   ("Jour 2 · Mise en œuvre", ["Rédaction des procédures", "Fiches d'enregistrement et autocontrôles", "Non-conformités et mise à jour"])],
  "Pour vérifier que le plan est appliqué, voir l'audit interne.", [LH_7, LH_AUD, LH_NET])
H('gestion-allergenes', "Allergènes en restauration : informer le client et éviter les contaminations",
  "Formation allergènes restauration INCO 14 allergènes | Cabinet EXKI",
  "Une journée sur les 14 allergènes à déclaration obligatoire : règlement INCO, information du client, prévention des contaminations croisées, conduite à tenir en cas de réaction.",
  "Le client doit pouvoir savoir, pour chaque plat, s'il contient l'un des 14 allergènes réglementaires. Une journée pour organiser cette information et éviter les contaminations en cuisine.", "1 jour", 7, 350,
  "Équipes de cuisine et de salle, responsables de restaurant et de restauration collective.",
  ["identifier les 14 allergènes à déclaration obligatoire", "appliquer le règlement (UE) n° 1169/2011 et l'information écrite du consommateur",
   "lire une fiche technique ou une étiquette fournisseur", "organiser les postes pour éviter les contaminations croisées", "réagir face à une réaction allergique"],
  [("Matin · Réglementation", ["Les 14 allergènes", "Règlement INCO et information du client", "Lecture d'étiquettes fournisseurs"]),
   ("Après-midi · En cuisine et en salle", ["Contaminations croisées", "Organisation des postes", "Communication avec le client, protocole d'urgence"])],
  "À compléter par la traçabilité, qui permet de remonter à l'origine d'un ingrédient.", [LH_TRA, LH_PMS, LH_COL])
H('tracabilite-alimentaire', "Traçabilité alimentaire : de la réception au retrait de produit",
  "Formation traçabilité alimentaire restauration | Cabinet EXKI",
  "Une journée sur la traçabilité en restauration : règlement (CE) n° 178/2002, lots, dates, étiquetage, procédures de retrait et de rappel.",
  "Quand un fournisseur rappelle un lot, il faut savoir en quelques minutes où il est passé. Une journée pour mettre en place une traçabilité simple et fiable.", "1 jour", 7, 350,
  "Responsables de cuisine, économes, responsables qualité.",
  ["connaître les obligations du règlement (CE) n° 178/2002", "organiser la traçabilité amont et aval", "gérer lots, DLC et DDM", "appliquer une procédure de retrait ou de rappel"],
  [("Matin · Obligations", ["Règlement (CE) n° 178/2002", "Traçabilité amont et aval", "Outils papier et numériques"]),
   ("Après-midi · Pratique", ["Réception et contrôle", "Étiquetage et stockage", "Simulation de retrait"])],
  "La traçabilité est l'un des piliers du plan de maîtrise sanitaire.", [LH_PMS, LH_CRI, LH_ALL])
H('nettoyage-desinfection', "Nettoyage et désinfection en cuisine professionnelle",
  "Formation nettoyage et désinfection cuisine professionnelle | Cabinet EXKI",
  "Deux jours sur le nettoyage et la désinfection : principes, produits et dosages, sécurité, plan de nettoyage, contrôles visuels et ATP-métrie.",
  "Un plan de nettoyage affiché ne suffit pas : il faut les bons produits, les bons dosages et des contrôles. Deux jours pour l'organiser.", "2 jours", 14, 490,
  "Équipes de cuisine et de plonge, agents d'entretien, responsables d'hygiène.",
  ["distinguer nettoyage et désinfection", "choisir produits et dosages", "travailler en sécurité avec les produits", "rédiger un plan de nettoyage par zone et par équipement", "contrôler l'efficacité"],
  [("Jour 1 · Principes et produits", ["Nettoyage et désinfection", "Cercle de Sinner", "Produits, dosages, équipements de protection"]),
   ("Jour 2 · Plan et contrôles", ["Plan de nettoyage-désinfection", "Protocoles par zone et par équipement", "Contrôles visuels et ATP-métrie, enregistrements"])],
  "Le plan de nettoyage fait partie du plan de maîtrise sanitaire.", [LH_PMS, LH_AUD, LH_COL])
H('haccp-restauration-collective', "HACCP en restauration collective : liaison chaude, liaison froide, plats témoins",
  "Formation HACCP restauration collective liaison froide | Cabinet EXKI",
  "Deux jours sur les spécificités de la restauration collective : arrêté du 21 décembre 2009, liaison chaude et froide, volumes, plats témoins, régimes, transport des repas.",
  "Grandes séries, liaison froide, transport de repas, publics sensibles : la restauration collective a ses propres points critiques. Deux jours pour les maîtriser.", "2 jours", 14, 520,
  "Équipes et responsables de cuisines scolaires, hospitalières, d'EHPAD, de cuisines centrales et de restaurants d'entreprise.",
  ["appliquer l'arrêté du 21 décembre 2009 en restauration collective", "maîtriser liaison chaude et liaison froide, refroidissement et remise en température",
   "gérer les plats témoins", "organiser régimes et allergènes", "sécuriser le transport des repas"],
  [("Jour 1 · Spécificités", ["Réglementation applicable", "Liaison chaude et liaison froide", "Volumes, flux, plats témoins"]),
   ("Jour 2 · Application", ["HACCP adapté aux menus collectifs", "Régimes et allergènes", "Transport et livraison ; exercices sur site"])],
  "Pour aller plus loin : l'audit interne et la gestion de crise.", [LH_AUD, LH_CRI, LH_ALL])
H('audit-interne-haccp', "Conduire un audit interne HACCP",
  "Formation audit interne HACCP restauration | Cabinet EXKI",
  "Deux jours pour préparer, conduire et restituer un audit interne d'hygiène : référentiel, check-lists, observation, constats, plan d'actions.",
  "Un audit interne régulier évite de découvrir les écarts le jour du contrôle. Deux jours pour savoir le préparer, le mener et en faire un plan d'actions.", "2 jours", 14, 590,
  "Responsables qualité, chefs de cuisine, responsables de sites multiples.",
  ["préparer un audit : référentiel, check-list, planning", "observer et mener des entretiens", "rédiger des constats et un rapport", "suivre les actions correctives"],
  [("Jour 1 · Préparer", ["Objectifs et types d'audits", "Référentiels applicables", "Check-list et techniques d'observation"]),
   ("Jour 2 · Réaliser et suivre", ["Audit sur le terrain", "Constats et non-conformités", "Rapport, restitution, suivi"])],
  "Les points de contrôle du label qualité EXKI peuvent servir de base à la check-list.", [("/label-qualite", "Label qualité"), LH_PMS, LH_7],
  prerequis="connaître la méthode HACCP.")
H('gestion-crise-sanitaire', "Gérer une crise sanitaire : alerte, rappel, communication",
  "Formation gestion de crise sanitaire restauration | Cabinet EXKI",
  "Deux jours pour se préparer à une crise sanitaire : cellule de crise, retrait et rappel, relations avec les autorités, communication, retour d'expérience.",
  "Suspicion d'intoxication, rappel fournisseur, article de presse : une crise sanitaire se gère mieux quand on s'y est préparé. Deux jours pour bâtir et tester votre plan.", "2 jours", 14, 590,
  "Dirigeants, responsables qualité et responsables de sites en restauration commerciale et collective.",
  ["identifier les situations de crise possibles", "constituer une cellule et une procédure de crise", "conduire un retrait ou un rappel", "communiquer avec les autorités, les clients et les médias"],
  [("Jour 1 · Anticiper", ["Risques de crise sanitaire", "Plan de gestion de crise", "Simulation de rappel ; relations avec la DDPP et l'ARS"]),
   ("Jour 2 · Gérer et communiquer", ["Gestion opérationnelle", "Communication interne et externe", "Retour d'expérience"])],
  "La traçabilité conditionne la rapidité d'un retrait.", [LH_TRA, LH_PMS, LH_COL])
H('formation-formateurs-haccp', "Former vos formateurs internes HACCP",
  "Formation de formateurs internes HACCP | Cabinet EXKI",
  "Trois jours pour devenir formateur interne en hygiène : contenus, pédagogie, animation, évaluation des compétences et suivi des équipes.",
  "Les groupes multi-sites gagnent à disposer de formateurs internes pour accueillir les nouveaux et entretenir les réflexes. Trois jours pour les former.", "3 jours", 21, 890,
  "Responsables qualité, chefs de cuisine expérimentés et managers chargés d'intégrer et de former les équipes.",
  ["adapter les contenus HACCP à un public de terrain", "animer une session et gérer un groupe", "concevoir QCM et évaluations pratiques", "suivre les équipes après la formation"],
  [("Jour 1 · Contenus", ["Fondamentaux HACCP et actualité réglementaire", "Adapter au public", "Supports et outils"]),
   ("Jour 2 · Pédagogie", ["Animation de groupe", "Profils d'apprenants", "Mises en situation"]),
   ("Jour 3 · Évaluation", ["QCM et évaluations terrain", "Suivi post-formation", "Animation d'une séquence filmée et débriefée"])],
  "Les formateurs internes forment à la culture d'hygiène de l'entreprise ; ils ne délivrent pas d'attestation réglementaire.", [LH_7, LH_AUD, LH_PMS],
  prerequis="bonne maîtrise de la méthode HACCP.")


# ------------------------------------------------------------------ Pages parcours
def carte_mod(u, t, d, info):
    return f'<a href="{u}"><h3>{t}</h3><p>{d}</p><p class="carte__info">{info}</p></a>'

_q = [("Faut-il suivre tout le parcours ?", "Non. Chaque module se suit seul. Pour une équipe, nous recommandons de commencer par un audit des compétences, puis d'assembler les modules utiles."),
      ("Les formations ont-elles lieu dans nos locaux ?", "Oui, en intra-entreprise, sur vos équipements ou chez un client qui accepte d'accueillir la session. Les exercices se font sur des appareils en fonctionnement."),
      ("Les prix sont-ils par participant ?", "Oui, les tarifs indiqués s'entendent hors taxes et par participant. Le devis précise les frais de déplacement éventuels."),
      ("La formation délivre-t-elle une certification ?", "Elle délivre une attestation de fin de formation. Les qualifications réglementaires (attestation d'aptitude aux fluides, habilitation électrique) relèvent de dispositifs spécifiques, que nos modules préparent sans s'y substituer."),
      OPCO_Q]
_fh, _fs = faq(_q)
PAGES['services__formation-techniciens'] = dict(
    h1="Formation des techniciens de cuisine professionnelle : froid, cuisson, laverie, buanderie",
    titre="Formation technicien cuisine professionnelle et froid commercial | Cabinet EXKI",
    description="Parcours de formation pour techniciens d'installation et de SAV en cuisine professionnelle : froid, cuisson, laverie, buanderie, gaz, électricité, ventilation, traitement de l'eau. Intra-entreprise, finançable OPCO.",
    ariane="Formation des techniciens", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/services/formation">Formation</a> · Installateurs et services après-vente</p>
<h1>Formation des techniciens de cuisine professionnelle : froid, cuisson, laverie, buanderie</h1>
<p>Les techniciens polyvalents sont rares et longs à former. Nous formons vos équipes sur les familles d'équipements qu'elles rencontrent, avec des formateurs venus du dépannage et de l'installation, et sur des appareils en fonctionnement.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Construire un programme</a> <a href="#modules">Voir les modules</a></p></div>
<img src="/img/cuisson-inox.webp" alt="Ligne de cuisson inox sous hotte" width="1000" height="750" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Pour qui</h2></div>
<p>Techniciens SAV qui élargissent leur périmètre, installateurs qui doivent garantir des mises en service conformes, frigoristes qui découvrent les équipements de cuisine, électriciens et plombiers qui rejoignent le métier. Les entreprises de maintenance multi-technique y trouvent aussi de quoi monter en compétences sur la cuisine.</p></section>

<section id="modules"><div class="titre-section"><h2>Les quatre familles d'équipements</h2></div>
<div class="grille">
{carte_mod('/services/formation-techniciens/module-froid', 'Froid commercial', 'Groupes logés, chambres froides, groupes à distance, cellules de refroidissement, pousse contrôlée.', '4 jours · 4 000 € HT')}
{carte_mod('/services/formation-techniciens/module-cuisson', 'Cuisson', 'Fours mixtes et à convection, cuisson horizontale électrique et gaz, friteuses, appareils spécifiques.', '4 jours · 4 000 € HT')}
{carte_mod('/services/formation-techniciens/module-laverie', 'Laverie', 'Lave-vaisselle frontaux et à capot, batterie et granules, machines à convoyeur.', '3 jours · 3 000 € HT')}
{carte_mod('/services/formation-techniciens/module-buanderie', 'Buanderie', 'Laveuses, séchoirs, matériel grande capacité, calandres et finition.', '3 jours · 3 000 € HT')}
</div><p>Chaque journée de ces modules peut être suivie séparément, à 1 000 € HT par participant.</p></section>

<section><div class="titre-section"><h2>Les journées transverses</h2></div>
<div class="grille">
{carte_mod('/services/formation-techniciens/securite-gaz', 'Sécurité gaz', 'Contrôles, ventilation, sécurités des appareils, conduite à tenir.', '1 jour · 500 € HT')}
{carte_mod('/services/formation-techniciens/conformite-electrique', 'Conformité électrique', 'NF C 15-100 en cuisine, protections, mise à la terre.', '1 jour · 500 € HT')}
{carte_mod('/services/formation-techniciens/ventilation', 'Ventilation et captation', 'Hottes, débits, compensation, désenfumage.', '1 jour · 500 € HT')}
{carte_mod('/services/formation-techniciens/traitement-eaux', "Traitement de l'eau", 'Dureté, adoucisseurs, osmoseurs, entretien.', '1 jour · 1 000 € HT')}
{carte_mod('/services/formation-techniciens/securite-incendie', 'Sécurité incendie ERP', 'Règles des cuisines en établissement recevant du public.', '1 jour · 1 000 € HT')}
{carte_mod('/services/formation-techniciens/legionelles-ecs', 'Légionelles et eau chaude', 'Températures, points critiques, carnet sanitaire.', '1 jour · 1 000 € HT')}
{carte_mod('/services/formation-techniciens/icpe-environnement', 'ICPE et rejets', 'Installations classées, rejets d’air, odeurs.', '1 jour · 500 € HT')}
{carte_mod('/services/formation-techniciens/hygiene-haccp', 'Hygiène pour techniciens', 'Intervenir en cuisine sans créer de risque sanitaire.', '2 jours · 500 € HT')}
</div></section>

<section><div class="titre-section"><h2>Pour les dirigeants</h2></div>
<div class="grille">
{carte_mod('/services/formation-techniciens/audit-competences', 'Audit des compétences', 'Évaluer chaque technicien avant de construire le programme.', '1 000 € HT par technicien')}
{carte_mod('/services/formation-techniciens/chiffrage-maintenance', 'Chiffrer un contrat de maintenance', 'Coûts, marges, présentation de l’offre, suivi.', '1 jour · 1 000 € HT')}
</div></section>

<section><div class="titre-section"><h2>Notre façon de former</h2></div>
<p>Les formateurs viennent du métier : ils ont installé, dépanné et entretenu les équipements dont ils parlent. Les journées alternent apports techniques et diagnostic sur appareils en état de marche, avec des pannes réelles recensées avec vous avant la session. Les acquis sont mesurés par des QCM avant et après, et suivis dans notre portail <a href="/services/techacademy">TechAcademy</a>.</p>
<p>Pour recruter de nouveaux techniciens, voir notre <a href="/services/accompagnement-recrutement">accompagnement au recrutement</a>.</p></section>
{_fh}
"""))

_q = [("Faut-il suivre les onze modules ?", "Non. Les modules se suivent à la carte. Les packs par secteur regroupent ceux qui correspondent aux installations les plus courantes de votre type d'établissement."),
      ("Quelle différence avec la formation des techniciens de cuisine ?", "Ce parcours forme des agents polyvalents à l'entretien et au premier diagnostic de toutes les installations d'un bâtiment. Le parcours techniciens forme des spécialistes du dépannage des équipements de cuisine."),
      ("Combien de participants ?", "Six au maximum par session, pour que chacun puisse manipuler. Le tarif est de 1 000 € HT par participant et par module."), OPCO_Q]
_fh, _fs = faq(_q)
PAGES['services__formation-maintenance-generaliste'] = dict(
    h1="Formation maintenance multi-technique pour les agents des établissements",
    titre="Formation technicien de maintenance multi-technique : électricité, hydraulique, froid | Cabinet EXKI",
    description="Onze modules de deux jours pour les agents de maintenance des collectivités, hôpitaux, hôtels et grandes surfaces : électricité, hydraulique, thermique, ventilation, froid, cuisson, mécanique, diagnostic.",
    ariane="Maintenance multi-technique", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/services/formation">Formation</a> · Collectivités, santé, hôtels, grandes surfaces</p>
<h1>Formation maintenance multi-technique pour les agents des établissements</h1>
<p>Un agent de maintenance passe dans la même journée d'un tableau électrique à une pompe de relevage, puis à un four qui ne chauffe plus. Onze modules de deux jours pour lui donner les bases de chaque installation et une méthode de diagnostic commune.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Construire un programme</a> <a href="#modules">Voir les modules</a></p></div>
<img src="/img/service-maintenance-training.webp" alt="Agent de maintenance dans un local technique" width="1024" height="576" fetchpriority="high"></section>

<section id="modules"><div class="titre-section"><h2>Les onze modules</h2></div>
<div class="grille">
{carte_mod('/services/formation-maintenance/base-technique-transversale', 'Base technique transversale', 'Électricité de base, mesures, schémas, sécurité.', '2 jours')}
{carte_mod('/services/formation-maintenance/methodologie-diagnostic', 'Méthode de diagnostic', 'Du symptôme à la cause, sans changer de pièces au hasard.', '2 jours')}
{carte_mod('/services/formation-maintenance/electricite-appliquee', 'Électricité appliquée', 'Moteurs, variateurs, automatismes, dépannage.', '2 jours')}
{carte_mod('/services/formation-maintenance/hydraulique-pompes', 'Hydraulique et pompes', 'Réseaux, pertes de charge, pompes, surpresseurs.', '2 jours')}
{carte_mod('/services/formation-maintenance/thermique-chauffage', 'Thermique et chauffage', 'Chaudières, régulation, eau chaude sanitaire.', '2 jours')}
{carte_mod('/services/formation-maintenance/ventilation-extraction', 'Ventilation et extraction', 'CTA, VMC, hottes de cuisine, filtration.', '2 jours')}
{carte_mod('/services/formation-maintenance/froid-climatisation', 'Froid et climatisation', 'Entretien de premier niveau, détection de fuites.', '2 jours')}
{carte_mod('/services/formation-maintenance/materiel-cuisson', 'Matériel de cuisson', 'Fours, plaques, friteuses : entretien et premiers contrôles.', '2 jours')}
{carte_mod('/services/formation-maintenance/mecanique-transmission', 'Mécanique et transmission', 'Roulements, courroies, réducteurs, alignement.', '2 jours')}
{carte_mod('/services/formation-maintenance/analyse-devis-rapports', 'Devis et rapports', 'Rapports d’intervention, lecture critique des devis.', '2 jours')}
{carte_mod('/services/formation-maintenance/synthese-cas-reels', 'Synthèse sur cas réels', 'Pannes complexes, chiffrage, bilan du parcours.', '2 jours')}
</div><p>1 000 € HT par participant et par module, six participants au maximum par session.</p></section>

<section><div class="titre-section"><h2>Des parcours par secteur</h2></div>
<p>Nous assemblons les modules selon les installations de votre établissement. Quelques exemples :</p>
<ul>
<li><strong>Hôtels</strong> : électricité, thermique et eau chaude, ventilation, froid et climatisation.</li>
<li><strong>Collectivités</strong> : base technique, électricité, hydraulique, matériel de cuisson, froid.</li>
<li><strong>Grandes surfaces</strong> : froid et climatisation, électricité, mécanique, ventilation, diagnostic.</li>
<li><strong>Cuisines centrales et grande production</strong> : l'ensemble du parcours, avec la synthèse sur cas réels.</li>
</ul>
<p>Un suivi à distance après la formation et une remise à niveau sur un équipement précis peuvent compléter le parcours.</p></section>

<section><div class="titre-section"><h2>Notre façon de former</h2></div>
<p>Chaque module se déroule sur vos installations : les agents apprennent sur les équipements qu'ils entretiennent. Les QCM avant et après mesurent les progrès, et les fiches de diagnostic remises servent ensuite au quotidien.</p></section>
{_fh}
"""))

_q = [("La formation HACCP est-elle obligatoire ?", "Le règlement (CE) n° 852/2004 impose que le personnel manipulant des denrées soit formé à l'hygiène en fonction de son activité. En restauration commerciale, au moins une personne de l'établissement doit en outre avoir suivi une formation spécifique de 14 heures."),
      ("Quel module choisir ?", "Pour écrire ou mettre à jour l'analyse des dangers : la méthode HACCP. Pour l'ensemble des documents demandés lors d'un contrôle : le plan de maîtrise sanitaire. En restauration collective : le module dédié."),
      ("Les formations ont-elles lieu sur site ?", "Oui, de préférence : une partie de chaque session se passe en cuisine, sur vos propres documents et votre organisation."), OPCO_Q]
_fh, _fs = faq(_q)
PAGES['services__formation-haccp'] = dict(
    h1="Formations HACCP et hygiène pour la restauration commerciale et collective",
    titre="Formation HACCP restauration : méthode, PMS, allergènes, collective | Cabinet EXKI",
    description="Formations HACCP en intra-entreprise pour restaurants, hôtels et restauration collective : méthode HACCP, plan de maîtrise sanitaire, allergènes, traçabilité, nettoyage, audit interne, gestion de crise. Finançables OPCO.",
    ariane="Formations HACCP", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/services/formation">Formation</a> · Restaurants, hôtels, collectivités</p>
<h1>Formations HACCP et hygiène pour la restauration commerciale et collective</h1>
<p>De la méthode HACCP au plan de maîtrise sanitaire, en passant par les allergènes et la traçabilité : des formations courtes, données dans votre établissement, qui partent de votre cuisine et de vos documents.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Demander un programme</a> <a href="#modules">Voir les modules</a></p></div>
<img src="/img/service-formation-haccp.webp" alt="Formation hygiène et HACCP en cuisine professionnelle" width="1600" height="900" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Ce que dit la réglementation</h2></div>
<p>Le règlement (CE) n° 852/2004 impose à tout exploitant du secteur alimentaire de mettre en place des procédures fondées sur les principes HACCP et de former son personnel à l'hygiène en fonction de son activité. L'arrêté du 21 décembre 2009 précise les règles applicables à la restauration, dont les températures et les plats témoins en restauration collective. Lors d'un contrôle, les services vétérinaires vérifient surtout que les procédures sont appliquées et enregistrées.</p></section>

<section id="modules"><div class="titre-section"><h2>Les modules</h2></div>
<div class="grille">
{carte_mod('/services/formation-haccp/methode-haccp-7-principes', 'Méthode HACCP en 7 principes', 'Construire l’analyse des dangers de votre cuisine.', '3 jours · 690 € HT')}
{carte_mod('/services/formation-haccp/plan-maitrise-sanitaire', 'Plan de maîtrise sanitaire', 'Écrire et faire vivre le document que demande l’inspecteur.', '2 jours · 520 € HT')}
{carte_mod('/services/formation-haccp/haccp-restauration-collective', 'HACCP en restauration collective', 'Liaison chaude et froide, plats témoins, transport.', '2 jours · 520 € HT')}
{carte_mod('/services/formation-haccp/gestion-allergenes', 'Allergènes', 'Les 14 allergènes, information du client, contaminations croisées.', '1 jour · 350 € HT')}
{carte_mod('/services/formation-haccp/tracabilite-alimentaire', 'Traçabilité', 'Lots, dates, retrait et rappel de produits.', '1 jour · 350 € HT')}
{carte_mod('/services/formation-haccp/nettoyage-desinfection', 'Nettoyage et désinfection', 'Produits, dosages, plan de nettoyage, contrôles.', '2 jours · 490 € HT')}
{carte_mod('/services/formation-haccp/audit-interne-haccp', 'Audit interne', 'Préparer, conduire et suivre un audit d’hygiène.', '2 jours · 590 € HT')}
{carte_mod('/services/formation-haccp/gestion-crise-sanitaire', 'Gestion de crise', 'Alerte, rappel, relations avec les autorités, communication.', '2 jours · 590 € HT')}
{carte_mod('/services/formation-haccp/formation-formateurs-haccp', 'Formation de formateurs', 'Former vos formateurs internes.', '3 jours · 890 € HT')}
</div><p>Tarifs hors taxes et par participant, douze participants au maximum par session.</p></section>

<section><div class="titre-section"><h2>Avec l'audit et le label</h2></div>
<p>La formation donne le plus de résultats quand elle s'appuie sur un état des lieux : notre <a href="/label-qualite">label qualité</a> et ses points de contrôle d'hygiène servent de grille commune à l'audit et à la formation des équipes.</p></section>
{_fh}
"""))


# ================================================================== Grandes pages services
_q = [("Travaillez-vous avec notre architecte ?", "Oui, c'est le cas le plus fréquent. Nous concevons la partie cuisine et laverie, et transmettons à l'architecte et aux bureaux d'études fluides les plans, les besoins en réservations et les puissances à prévoir."),
      ("Quels logiciels utilisez-vous ?", "Les plans d'implantation sont réalisés sous AutoCAD, au format DWG, réutilisable par l'architecte et les entreprises. Les vues 3D servent à valider l'aménagement avec les équipes avant les travaux."),
      ("Choisissez-vous les équipements ?", "Nous rédigeons les spécifications de chaque équipement à partir de vos besoins de production et nous comparons les offres des fournisseurs. Nous ne vendons pas de matériel : le choix final vous revient."),
      ("Intervenez-vous aussi pour les marchés publics ?", "Oui. Pour une collectivité, la conception débouche sur le cahier des clauses techniques et l'analyse des offres : voir notre page marchés publics."),
      ("Combien coûte une étude de conception ?", "Le prix dépend de la taille de la cuisine, du nombre de phases et du suivi demandé. Nous établissons un devis après un premier échange et, si possible, une visite.")]
_fh, _fs = faq(_q)
PAGES['services__conception-cuisine-professionnelle'] = dict(
    h1="Conception de cuisine professionnelle : plans, implantation et suivi",
    titre="Bureau d'études cuisine professionnelle : conception, plans 2D et 3D | Cabinet EXKI",
    description="Bureau d'études cuisine professionnelle pour restaurants, hôtels, collectivités et cuisines centrales : programme, plans d'implantation sous AutoCAD, vues 3D, spécifications des équipements, besoins en fluides, suivi jusqu'à la réception.",
    ariane="Conception de cuisine", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Bureau d'études cuisine et laverie</p>
<h1>Conception de cuisine professionnelle : plans, implantation et suivi</h1>
<p>Une cuisine bien conçue se voit à l'usage : des déplacements courts, des flux qui ne se croisent pas, un matériel dimensionné sur la production réelle. Nous concevons cuisines et laveries pour les restaurants, hôtels, collectivités et cuisines centrales, du programme à la réception des travaux.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a> <a href="#deroule">Voir le déroulé</a></p></div>
<img src="/img/conception-plan-implantation.webp" alt="Plan d'implantation repéré d'un espace de restauration avec corners et buffets" width="1407" height="695" fetchpriority="high"></section>

<section id="deroule"><div class="titre-section"><h2>Le déroulé d'une étude</h2></div>
<ol class="etapes">
<li><h3>Programme</h3><p>Carte ou menus, nombre de couverts ou de repas, mode de production et de liaison, organisation des équipes, contraintes du bâtiment et budget.</p></li>
<li><h3>Implantation</h3><p>Zonage et marche en avant, plans 2D cotés sous AutoCAD, positions des équipements, circulations du personnel, des denrées, de la vaisselle et des déchets.</p></li>
<li><h3>Validation</h3><p>Vues 3D pour faire valider l'aménagement par les utilisateurs, ajustements, puis plans de réservations et tableau des besoins en fluides.</p></li>
<li><h3>Consultation et suivi</h3><p>Spécifications des équipements, analyse des offres, réunions de chantier, réception et levée des réserves.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Votre projet</h2></div>
<div class="grille">
<a href="/services/conception-cuisine-professionnelle/restaurants"><h3>Restaurants et hôtels</h3><p>Une cuisine dessinée à partir de la carte et du coup de feu.</p></a>
<a href="/services/conception-cuisine-professionnelle/cuisine-centrale"><h3>Collectivités et cuisines centrales</h3><p>Programme, liaison chaude ou froide, marché public.</p></a>
</div></section>
<section><div class="titre-section"><h2>Ce que nous livrons</h2></div>
<ul>
<li>Le programme fonctionnel validé avec vous.</li>
<li>Les plans d'implantation au format DWG, cotés et repérés.</li>
<li>Des vues 3D de l'aménagement.</li>
<li>La liste des équipements avec leurs spécifications.</li>
<li>Le tableau des fluides : puissances électriques, gaz, eau froide et chaude, évacuations, extraction, pour l'architecte et les bureaux d'études.</li>
<li>Selon la mission : le cahier des charges des équipements, l'analyse des offres, les comptes rendus de chantier et le procès-verbal de réception.</li>
</ul>
<figure><img src="/img/conception-projet-3d.webp" alt="Vue 3D d'un espace de restauration avec salle, comptoirs et lignes de service" width="1600" height="1199" loading="lazy" decoding="async"><figcaption>Vue 3D produite pour valider l'aménagement d'un espace de restauration avec ses utilisateurs.</figcaption></figure></section>

<section><div class="titre-section"><h2>Restauration collective</h2></div>
<p>Cuisines scolaires, hospitalières, d'EHPAD, cuisines centrales et restaurants d'entreprise ont leurs propres contraintes : volumes, liaison chaude ou froide, nombre de satellites, refroidissement rapide, plats témoins, nettoyabilité des locaux et du matériel, budget public. Nous dimensionnons chaque zone (réception, stockage, préparation, cuisson, conditionnement, expédition, laverie) sur la production réelle et ses évolutions prévisibles, en pensant dès le départ à la maintenance.</p>
<p>Pour les maîtres d'ouvrage publics, l'étude se prolonge par la rédaction des pièces techniques du marché et l'analyse des offres. Voir <a href="/services/conception-cuisine-professionnelle/cuisine-centrale">conception de cuisine centrale et collective</a> et <a href="/services/marches-publics">marchés publics</a>.</p></section>

<section><div class="titre-section"><h2>Restaurants et hôtels</h2></div>
<p>En restauration commerciale, la surface est rare et chère. L'implantation part de la carte : chaque poste est placé pour limiter les pas, faciliter le coup de feu et garder la cuisine propre. En hôtellerie, il faut articuler cuisine principale, petit-déjeuner, banquets, room service et bar.</p>
<p>Nous intervenons aussi en salle : corners de cuisson, buffets, comptoirs, avec le même souci des flux et de l'entretien.</p>
<figure><img src="/img/realisation-corner-cuisson.webp" alt="Rendu 3D d'un corner de cuisson vitré avec rôtissoire et bacs gastronormes" width="1448" height="1086" loading="lazy" decoding="async"><figcaption>Corner de cuisson en salle : rendu réalisé pour valider matériaux et implantation.</figcaption></figure></section>

<section><div class="titre-section"><h2>Les erreurs que la conception évite</h2></div>
<div class="grille">
<div class="carte"><h3>Des flux qui se croisent</h3><p>Propre et sale, cru et cuit, livraisons et service : un croisement non prévu se paie à chaque service et lors des contrôles.</p></div>
<div class="carte"><h3>Un matériel mal dimensionné</h3><p>Trop petit, il bride la production ; trop grand, il coûte à l'achat, en énergie et en maintenance.</p></div>
<div class="carte"><h3>Des fluides oubliés</h3><p>Puissance électrique, évacuations, extraction : découverts en cours de chantier, ils retardent l'ouverture et font déraper le budget.</p></div>
<div class="carte"><h3>Une cuisine difficile à entretenir</h3><p>Recoins, matériel collé aux murs, accès impossibles aux groupes froids : la maintenance se prépare dès le plan.</p></div>
</div></section>
{_fh}
"""))

_q = [("Combien de temps dure un audit ?", "Une demi-journée à deux jours sur site selon la taille de la cuisine et le nombre d'équipements, puis une à deux semaines pour l'analyse et le rapport."),
      ("Faut-il fermer la cuisine pendant l'audit ?", "Non. Nous observons la cuisine en fonctionnement et programmons les vérifications plus poussées (locaux techniques, groupes froids, tableaux électriques) hors service."),
      ("Vendez-vous le matériel que vous recommandez ?", "Non. Le rapport chiffre les remplacements sur la base de prix de marché ; vous consultez ensuite les fournisseurs de votre choix, avec notre aide si vous le souhaitez."),
      ("Que coûte un audit ?", "Un premier diagnostic démarre à 490 € HT ; un audit complet avec rapport détaillé à partir de 1 490 € HT. Le devis précise le périmètre après un premier échange."),
      ("Le rapport sert-il à négocier une reprise ?", "Oui. Pour une reprise de fonds, l'état réel du matériel et le coût des remplacements à prévoir sont des arguments concrets dans la négociation du prix.")]
_fh, _fs = faq(_q)
PAGES['services__audit-equipements'] = dict(
    h1="Audit des équipements de cuisine professionnelle",
    titre="Audit équipements cuisine professionnelle : état, conformité, plan d'investissement | Cabinet EXKI",
    description="Audit des équipements de cuisine et de laverie pour restaurants, hôtels et collectivités : inventaire, état, conformité, consommation, maintenance, plan d'investissement chiffré sur trois à cinq ans.",
    ariane="Audit des équipements", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Conseil et audit</p>
<h1>Audit des équipements de cuisine professionnelle</h1>
<p>Pannes à répétition, contrat de maintenance qui coûte cher, matériel vieillissant, reprise d'un établissement, budget de renouvellement à préparer : l'audit vous dit ce qu'il faut réparer, remplacer ou garder, dans quel ordre et pour quel budget.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Programmer un audit</a> <a href="#offres">Voir les situations</a></p></div>
<img src="/img/cuisson-inox.webp" alt="Ligne de cuisson inox sous hotte" width="1000" height="750" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Votre audit</h2></div>
<div class="grille">
<a href="/services/audit-equipements/restaurants"><h3>Restaurants et hôtels</h3><p>Diagnostic à partir de 490 € HT, audit complet à partir de 1 490 € HT.</p></a>
<a href="/services/audit-equipements/collectivites"><h3>Collectivités</h3><p>Inventaire du parc, vétusté et plan pluriannuel d'investissement.</p></a>
</div></section>
<section><div class="titre-section"><h2>Ce que nous examinons</h2></div>
<table class="modalites"><tbody>
<tr><th scope="row">Inventaire</th><td>Chaque appareil : marque, modèle, numéro de série, année, puissance, emplacement</td></tr>
<tr><th scope="row">État</th><td>Usure, corrosion, joints, isolation, régulation, historique des pannes</td></tr>
<tr><th scope="row">Conformité</th><td>Sécurité électrique et gaz, extraction, hygiène des surfaces, fluides frigorigènes</td></tr>
<tr><th scope="row">Consommation</th><td>Puissances installées, temps de fonctionnement, postes qui dérivent</td></tr>
<tr><th scope="row">Organisation</th><td>Marche en avant, flux, adéquation du matériel au volume produit</td></tr>
<tr><th scope="row">Maintenance</th><td>Contrat en place, visites réalisées, délais d'intervention, pièces remplacées</td></tr>
</tbody></table></section>

<section><div class="titre-section"><h2>Ce que vous recevez</h2></div>
<ul>
<li>L'inventaire complet du parc, exploitable dans un tableur ou une GMAO.</li>
<li>Une fiche par équipement critique, avec photos et constats.</li>
<li>Les non-conformités classées par urgence.</li>
<li>Un plan d'investissement sur trois à cinq ans, chiffré année par année.</li>
<li>Des recommandations sur le contrat de maintenance.</li>
</ul></section>

<section id="offres"><div class="titre-section"><h2>Selon votre situation</h2></div>
<div class="grille">
<a href="/services/audit-equipements/starter-pack"><h3>Ouvrir un restaurant</h3><p>Vérifier un local avant de signer, dimensionner le matériel, accompagner jusqu'à l'ouverture.</p></a>
<a href="/services/audit-equipements/reprise-restaurant"><h3>Reprendre un établissement</h3><p>État réel du matériel, mises aux normes et remplacements à prévoir, avant la signature.</p></a>
<a href="/services/audit-equipements/evolution-cuisine"><h3>Faire évoluer une cuisine</h3><p>Nouvelle carte, hausse de production, extension ou mise aux normes, en restaurant comme en collectivité.</p></a>
<a href="/services/audit-equipements/renouvellement-equipements"><h3>Planifier le renouvellement</h3><p>Audit de vétusté et plan pluriannuel pour les collectivités et les groupes.</p></a>
<a href="/services/audit-equipements/bilan-energetique"><h3>Bilan énergétique</h3><p>Mesurer les consommations, repérer les dérives, chiffrer les actions.</p></a>
<a href="/services/audit-equipements/franchise"><h3>Développer une franchise</h3><p>Standardiser le parc d'équipements et le guide d'implantation du réseau.</p></a>
</div></section>

<section><div class="titre-section"><h2>Réparer ou remplacer</h2></div>
<p>Le prix d'achat n'est qu'une partie du coût d'un équipement : l'énergie, l'eau, la maintenance et les pannes pèsent souvent davantage sur sa durée de vie. Pour chaque appareil critique, nous comparons le coût de la réparation et des années d'exploitation restantes avec celui d'un appareil neuf, en tenant compte de l'âge, de la disponibilité des pièces, des réparations récentes, de la consommation et de la conformité.</p>
<p>Pour le détail de la méthode, voir notre <a href="/actualites/audit-equipements-cuisine-professionnelle-guide">guide de l'audit des équipements</a>.</p></section>

<!--niveaux-->
{_fh}
"""))


_q = [("Rédigez-vous aussi le règlement de consultation ?", "Nous rédigeons les pièces techniques (cahier des clauses techniques particulières, bordereau des prix, cadre de mémoire technique) et proposons les critères techniques et leur pondération. Les pièces administratives restent du ressort du service achats ou de votre conseil juridique, avec lesquels nous travaillons."),
      ("Citez-vous des marques dans le CCTP ?", "Non. Les spécifications sont fonctionnelles et neutres, comme l'exige le Code de la commande publique, pour permettre une mise en concurrence loyale. Une référence à une marque n'est possible qu'exceptionnellement, accompagnée de la mention « ou équivalent »."),
      ("Accompagnez-vous les entreprises qui répondent ?", "Oui, les installateurs et mainteneurs de cuisine professionnelle : veille, choix des consultations, mémoire technique. Nous n'intervenons jamais pour une entreprise sur un marché dont nous avons rédigé les pièces."),
      ("Quels établissements accompagnez-vous ?", "Communes et intercommunalités, départements et régions pour les collèges et lycées, hôpitaux, EHPAD publics, établissements pénitentiaires, ainsi que des maîtres d'ouvrage privés qui veulent la même rigueur.")]
_fh, _fs = faq(_q)
PAGES['services__marches-publics'] = dict(
    h1="Marchés publics de cuisine collective : CCTP, consultation et analyse des offres",
    titre="Assistance à maîtrise d'ouvrage cuisine collective : CCTP, DCE, analyse des offres | Cabinet EXKI",
    description="Assistance aux collectivités et établissements publics pour leurs marchés d'équipements de cuisine et de laverie : programme, CCTP neutre par lots, bordereau des prix, analyse des offres, suivi d'exécution et réception.",
    ariane="Marchés publics", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Collectivités et établissements publics</p>
<h1>Marchés publics de cuisine collective : CCTP, consultation et analyse des offres</h1>
<p>Un marché d'équipements de cuisine mal préparé donne des offres impossibles à comparer, du matériel qui ne correspond pas aux besoins et, parfois, un contentieux qui retarde l'ouverture. Nous préparons avec vous les pièces techniques, analysons les offres et suivons l'exécution jusqu'à la réception.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre opération</a> <a href="#mission">Voir la mission</a></p></div>
<img src="/img/porte-collectivites.webp" alt="Modélisation 3D d'une salle de restauration collective" width="1200" height="691" fetchpriority="high"></section>

<section id="mission"><div class="titre-section"><h2>Notre mission, étape par étape</h2></div>
<ol class="etapes">
<li><h3>Besoins</h3><p>Visite, audit de l'existant, échanges avec la cuisine et la direction : nombre de repas, mode de liaison, satellites, évolutions prévues, budget.</p></li>
<li><h3>Pièces techniques</h3><p>CCTP par lots, spécifications fonctionnelles sans marque, bordereau des prix, cadre de mémoire technique, critères techniques et pondération proposés.</p></li>
<li><h3>Analyse des offres</h3><p>Vérification de la conformité, comparaison ligne à ligne, rapport d'analyse argumenté, questions aux candidats si nécessaire.</p></li>
<li><h3>Exécution</h3><p>Suivi de la livraison et de l'installation, réception, levée des réserves, mise en service et formation des équipes.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Un CCTP qui protège l'acheteur</h2></div>
<p>Le CCTP est structuré par lots techniques : cuisson, froid positif et négatif, laverie, ventilation et extraction, mobilier inox. Chaque équipement est décrit par ses fonctions et ses performances (capacité, puissance, matériaux, régulation, nettoyabilité, maintenance), jamais par une référence commerciale. On y précise aussi ce que l'on attend autour du matériel : livraison, raccordement, mise en service, formation, garantie, disponibilité des pièces et conditions de maintenance.</p>
<p>Le bordereau des prix et le cadre de mémoire technique obligent les candidats à répondre sur la même base. C'est ce qui rend l'analyse des offres objective et défendable.</p></section>

<section><div class="titre-section"><h2>Les seuils à connaître</h2></div>
<p>En 2026 et 2027, les marchés de fournitures et de services des collectivités et des établissements de santé passent en procédure formalisée à partir de 216 000 € HT (140 000 € HT pour l'État). En dessous, la procédure adaptée laisse à l'acheteur plus de souplesse, avec une publicité obligatoire à partir de 90 000 € HT. Le besoin s'évalue dans sa globalité : on ne découpe pas un marché pour rester sous un seuil.</p>
<p>Pour le détail, voir notre article sur les <a href="/actualites/marches-publics-restauration-collective">marchés publics de restauration collective</a>.</p></section>

<section><div class="titre-section"><h2>Du côté des entreprises</h2></div>
<p>Nous accompagnons aussi les installateurs et mainteneurs de cuisine professionnelle qui répondent aux marchés : veille ciblée, choix des consultations, organisation de la candidature, rédaction du mémoire technique. Pour éviter tout conflit d'intérêts, nous n'accompagnons jamais une entreprise sur un marché dont nous avons rédigé les pièces.</p>
<p>Voir <a href="/secteurs/installateurs-cuisine">installateurs et bureaux d'études</a>.</p></section>
{_fh}
"""))

_q = [("Faites-vous la maintenance vous-mêmes ?", "Non. Nous organisons et pilotons votre maintenance : plan préventif, contrat avec votre prestataire, suivi des interventions. Les interventions sont réalisées par votre équipe technique ou votre prestataire."),
      ("Pouvez-vous nous aider à choisir un prestataire ?", "Oui. Nous rédigeons le cahier des charges du contrat de maintenance, consultons plusieurs prestataires et comparons leurs offres sur la même base : visites, délais d'intervention, pièces, astreintes."),
      ("Les packs sont-ils à durée déterminée ?", "Le pack Préventif est une mission ponctuelle. Les packs Suivi et Pilotage incluent un accompagnement dans la durée, jusqu'à douze mois pour le pack Pilotage. Le devis précise le périmètre et la fréquence des points de suivi.")]
_fh, _fs = faq(_q)
PAGES['services__maintenance-technique'] = dict(
    h1="Organiser la maintenance de vos équipements de cuisine et de buanderie",
    titre="Maintenance cuisine professionnelle : plan préventif, contrat, suivi | Cabinet EXKI",
    description="Nous organisons la maintenance des cuisines et buanderies professionnelles : audit des pratiques, plan de maintenance préventive, formation des équipes, cahier des charges et suivi du contrat de maintenance.",
    ariane="Maintenance technique", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Restaurants, hôtels, collectivités, blanchisseries</p>
<h1>Organiser la maintenance de vos équipements de cuisine et de buanderie</h1>
<p>Beaucoup d'établissements paient un contrat de maintenance sans savoir ce qu'il couvre, et appellent le dépanneur à chaque panne. Nous remettons de l'ordre : un inventaire, un plan préventif, un contrat lisible et un suivi qui permet de décider quand réparer et quand remplacer.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Faire le point sur votre maintenance</a> <a href="#packs">Voir les formules</a></p></div>
<img src="/img/service-maintenance-training.webp" alt="Agent de maintenance dans un local technique" width="1024" height="576" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Notre démarche</h2></div>
<ol class="etapes">
<li><h3>État des lieux</h3><p>Inventaire du parc, contrats en place, factures d'intervention, organisation interne.</p></li>
<li><h3>Plan préventif</h3><p>Pour chaque équipement : ce qu'on fait, qui le fait, à quelle fréquence, où on le note.</p></li>
<li><h3>Équipes et prestataire</h3><p>Formation aux gestes d'entretien, cahier des charges du contrat, choix ou renégociation du prestataire.</p></li>
<li><h3>Suivi</h3><p>Indicateurs simples : pannes, coûts par équipement, visites réalisées. Points réguliers et ajustements.</p></li>
</ol></section>

<section id="packs"><div class="titre-section"><h2>Les formules</h2></div>
<div class="grille">
<div class="carte"><h3>Préventif</h3><p class="niveaux__prix">À partir de 1 500 € HT</p><p>Audit des pratiques, plan de maintenance préventive, formation aux gestes d'entretien, suivi par courriel.</p></div>
<div class="carte"><h3>Suivi</h3><p class="niveaux__prix">À partir de 3 500 € HT</p><p>Le Préventif, plus un suivi technique régulier, un planning d'interventions et des indicateurs de suivi.</p></div>
<div class="carte"><h3>Pilotage</h3><p class="niveaux__prix">À partir de 6 500 € HT</p><p>Le Suivi, plus le choix et le pilotage des prestataires, l'optimisation énergétique et un accompagnement sur douze mois.</p></div>
<div class="carte"><h3>Sur mesure</h3><p class="niveaux__prix">Sur devis</p><p>Groupes multi-sites, cuisines centrales, établissements de santé.</p></div>
</div></section>

<section><div class="titre-section"><h2>Cuisine et buanderie</h2></div>
<p>Nous couvrons l'ensemble du parc : cuisson, froid, laverie, extraction, et le matériel de buanderie professionnelle (laveuses-essoreuses, séchoirs, calandres) des hôtels, EHPAD et établissements de santé. Pour un groupe, le suivi peut s'appuyer sur une <a href="/services/digitalisation/gestion-gmao">GMAO</a> paramétrée à partir de l'inventaire.</p>
<p>Pour aller plus loin : nos articles sur la <a href="/actualites/maintenance-preventive-cuisine-pro">maintenance préventive</a> et la <a href="/actualites/panne-equipement-chr-gestion-urgence">gestion des pannes</a>, et la <a href="/services/formation-maintenance-generaliste">formation des agents de maintenance</a>.</p></section>
{_fh}
"""))

_q = [("Les logiciels sont-ils loués ?", "Non. La GMAO comme le logiciel SAV vous sont vendus et vous appartiennent, sans abonnement mensuel. L'audit terrain vient toujours en premier, pour que l'outil soit paramétré sur votre organisation réelle."),
      ("À qui s'adressent ces services ?", "Aux installateurs et mainteneurs de cuisine professionnelle pour leur SAV et leur image, et aux gestionnaires de parcs (groupes de restauration, collectivités) pour le suivi de la maintenance."),
      ("Que deviennent nos données ?", "Elles vous appartiennent. Nous vérifions avant la mise en place que vous pourrez les exporter si vous changez d'outil.")]
_fh, _fs = faq(_q)
PAGES['services__digitalisation'] = dict(
    h1="Digitalisation de la maintenance et du SAV en cuisine professionnelle",
    titre="Digitalisation maintenance cuisine professionnelle : GMAO, logiciel SAV | Cabinet EXKI",
    description="GMAO pour les gestionnaires de parcs de cuisine professionnelle, logiciel SAV pour les installateurs, image et présence en ligne : des outils numériques mis en place après un audit terrain.",
    ariane="Digitalisation", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Installateurs, groupes de restauration, collectivités</p>
<h1>Digitalisation de la maintenance et du SAV en cuisine professionnelle</h1>
<p>Un logiciel ne règle rien s'il ne colle pas au terrain. Nous commençons par observer comment vous travaillez, puis nous mettons en place l'outil qui vous fera gagner du temps : suivi de maintenance, gestion du SAV, présence en ligne.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a> <a href="#offres">Voir les offres</a></p></div>
<img src="/img/gmao-cuisine-pro-enhanced.webp" alt="Suivi numérique de la maintenance d'équipements de cuisine professionnelle" width="1376" height="768" fetchpriority="high"></section>

<section id="offres"><div class="titre-section"><h2>Trois offres</h2></div>
<div class="grille">
<a href="/services/digitalisation/gestion-gmao"><h3>GMAO</h3><p>Pour les groupes et collectivités : inventaire du parc, plan préventif, suivi des interventions et des coûts, multi-sites. Audit terrain puis outil paramétré.</p><p class="carte__info">À partir de 2 500 € HT, logiciel vendu, sans abonnement</p></a>
<a href="/services/digitalisation/logiciel-sav"><h3>Logiciel SAV</h3><p>Pour les installateurs : demandes clients, planning des techniciens, historique par équipement, pièces, facturation.</p><p class="carte__info">À partir de 3 550 € HT, logiciel vendu, sans abonnement</p></a>
<a href="/services/digitalisation/presence-web"><h3>Image et présence en ligne</h3><p>Pour les installateurs : fiche Google, site vitrine, prise de rendez-vous, identité visuelle, boutique de pièces détachées.</p><p class="carte__info">À partir de 2 550 € HT</p></a>
</div></section>

<section><div class="titre-section"><h2>Notre méthode</h2></div>
<ol class="etapes">
<li><h3>Audit terrain</h3><p>Un consultant observe vos processus réels, sur site, avec vos équipes.</p></li>
<li><h3>Choix et paramétrage</h3><p>Outil configuré selon vos équipements, vos sites et vos circuits de décision.</p></li>
<li><h3>Mise en route</h3><p>Reprise des données, formation, accompagnement des premières semaines.</p></li>
<li><h3>Suivi</h3><p>Indicateurs, ajustements, vérification que l'outil est réellement utilisé.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Ce qu'il faut savoir avant de se lancer</h2></div>
<p>La plupart des outils abandonnés le sont pour les mêmes raisons : un inventaire absent au départ, une saisie trop lourde pour les équipes de terrain, personne pour vérifier que les relevés sont faits. Nous traitons ces trois points avant de parler de logiciel. Pour estimer le retour sur investissement à partir de vos propres chiffres, voir notre article sur la <a href="/actualites/digitalisation-restauration-roi">rentabilité de la digitalisation</a>.</p></section>
{_fh}
"""))

_q = [("Le site m'appartient-il ?", "Oui : le nom de domaine, le contenu et les fichiers sources vous appartiennent. L'hébergement de la première année est inclus dans la formule présence web."),
      ("Faites-vous la publicité en ligne ?", "Nous pouvons créer et suivre une campagne de liens sponsorisés limitée à votre zone et à vos métiers. Le budget publicitaire, versé à la plateforme, s'ajoute à notre prestation."),
      ("Peut-on prendre une seule formule ?", "Oui, chaque formule est indépendante.")]
_fh, _fs = faq(_q)
PAGES['services__digitalisation__presence-web'] = dict(
    h1="Image et présence en ligne pour les installateurs de cuisine professionnelle",
    titre="Site internet, fiche Google et identité visuelle pour installateurs de cuisine pro | Cabinet EXKI",
    description="Pour les installateurs et mainteneurs de cuisine professionnelle : fiche Google et site vitrine, identité visuelle (logo, véhicules, documents), boutique en ligne de pièces détachées.",
    ariane="Image et présence en ligne", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/services/digitalisation">Digitalisation</a> · Installateurs</p>
<h1>Image et présence en ligne pour les installateurs de cuisine professionnelle</h1>
<p>Un restaurateur qui cherche un dépanneur commence par Google. Une fiche à jour, un site clair et une image professionnelle sur les véhicules et les devis font souvent la différence. Trois formules, à prendre séparément.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Demander un devis</a></p></div>
<img src="/img/digital-web-presence.webp" alt="Site internet consulté sur ordinateur et téléphone" width="800" height="570" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Les formules</h2></div>
<div class="grille">
<div class="carte"><h3>Présence web</h3><p class="niveaux__prix">2 550 € HT</p><ul><li>État des lieux de votre présence actuelle</li><li>Fiche Google et annuaires professionnels</li><li>Site vitrine ou refonte du site existant</li><li>Prise de rendez-vous commercial et SAV en ligne</li><li>Formation, trois mois de support, hébergement la première année</li></ul></div>
<div class="carte"><h3>Identité visuelle</h3><p class="niveaux__prix">3 050 € HT</p><ul><li>Logo et charte graphique</li><li>Devis, factures, cartes de visite</li><li>Habillage des véhicules, textiles</li><li>Fichiers sources fournis</li></ul></div>
<div class="carte"><h3>Boutique en ligne</h3><p class="niveaux__prix">3 550 € HT</p><ul><li>Catalogue de pièces détachées et consommables</li><li>Paiement sécurisé, gestion des commandes</li><li>Suivi des ventes</li><li>Formation et six mois de support</li></ul></div>
</div></section>

<section><div class="titre-section"><h2>Pourquoi passer par nous</h2></div>
<p>Nous connaissons le métier d'installateur : ce que cherche un restaurateur en panne, ce qu'un gestionnaire de collectivité veut voir avant de consulter une entreprise, les qualifications et références qui rassurent. Le contenu du site est écrit en conséquence, et la fiche Google est pensée pour les recherches locales de dépannage.</p></section>
{_fh}
"""))


_q = [("Combien coûte la GMAO ?", "À partir de 2 500 € HT. Le logiciel vous est vendu : il n'y a pas d'abonnement mensuel, et il vous appartient. L'audit terrain, la reprise des données et l'accompagnement au déploiement sont chiffrés selon le nombre de sites et d'équipements."),
      ("Est-ce un abonnement ?", "Non. Contrairement aux logiciels en location, dont l'éditeur reste propriétaire et qui se paient chaque mois, la GMAO est achetée une fois et devient votre propriété, avec vos données."),
      ("À partir de combien de sites est-ce utile ?", "Dès qu'il y a plusieurs sites ou un parc important sur un seul site, par exemple une cuisine centrale. Pour un restaurant seul, un plan de maintenance tenu sur un tableur suffit souvent : nous vous le dirons."),
      ("Nos prestataires de maintenance pourront-ils l'utiliser ?", "Oui, c'est même recommandé : un accès limité leur permet de déposer leurs comptes rendus directement sur l'équipement concerné."),
      ("Nos données nous appartiennent-elles ?", "Oui, comme le logiciel lui-même. Elles restent exportables à tout moment.")]
_fh, _fs = faq(_q)
PAGES['services__digitalisation__gestion-gmao'] = dict(
    h1="GMAO pour la restauration multi-sites : audit terrain, puis outil paramétré",
    titre="GMAO restauration et cuisine professionnelle multi-sites | Cabinet EXKI",
    description="GMAO pour groupes de restauration, collectivités et cuisines centrales : logiciel vendu et non loué, inventaire terrain du parc, paramétrage par site, déploiement. À partir de 2 500 € HT, sans abonnement.",
    ariane="GMAO", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/services/digitalisation">Digitalisation</a> · Groupes, collectivités, cuisines centrales</p>
<h1>GMAO pour la restauration multi-sites : audit terrain, puis outil paramétré</h1>
<p>Quand on gère plusieurs cuisines, la maintenance se perd vite entre les sites, les prestataires et les factures. Une GMAO remet tout au même endroit, à condition de partir d'un inventaire fiable et d'un outil que les équipes utilisent vraiment. Le logiciel est vendu, pas loué : il vous appartient, sans abonnement.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre parc</a> <a href="#methode">Voir la méthode</a></p></div>
<img src="/img/gmao-cuisine-pro-enhanced.webp" alt="Suivi numérique de la maintenance d'équipements de cuisine professionnelle" width="1376" height="768" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Les signes qu'il est temps</h2></div>
<ul>
<li>Personne ne sait précisément combien d'équipements compte chaque site.</li>
<li>Les contrats de maintenance ne couvrent pas les mêmes choses d'un établissement à l'autre.</li>
<li>Les factures de dépannage arrivent au siège sans qu'on sache sur quel appareil elles portent.</li>
<li>Les décisions de remplacement se prennent dans l'urgence, après la panne.</li>
</ul></section>

<section id="methode"><div class="titre-section"><h2>Notre méthode</h2></div>
<ol class="etapes">
<li><h3>Inventaire terrain</h3><p>Passage sur chaque site : relevé de chaque équipement, photo de la plaque signalétique, état, criticité pour le service, intervenants.</p></li>
<li><h3>Paramétrage</h3><p>Arborescence par site et par zone, familles d'équipements, plans préventifs, circuits de demande et de validation.</p></li>
<li><h3>Déploiement</h3><p>Site par site, avec un référent formé dans chaque établissement et un accès pour les prestataires.</p></li>
<li><h3>Pilotage</h3><p>Point trimestriel sur quelques indicateurs : pannes par site, coût par équipement, visites préventives réalisées.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Ce que la GMAO permet</h2></div>
<div class="grille">
<div class="carte"><h3>Comparer les sites</h3><p>Coût de maintenance d'un même type d'appareil d'un établissement à l'autre, prestataires compris.</p></div>
<div class="carte"><h3>Anticiper les remplacements</h3><p>Repérer les appareils qui cumulent les interventions et les inscrire au budget suivant plutôt qu'en urgence.</p></div>
<div class="carte"><h3>Contrôler les contrats</h3><p>Vérifier que les visites préventives prévues ont eu lieu et que les délais d'intervention sont tenus.</p></div>
<div class="carte"><h3>Prouver l'entretien</h3><p>Historique complet par équipement pour les assureurs, les contrôles et les audits.</p></div>
</div></section>

<section><div class="titre-section"><h2>Pour qui</h2></div>
<p>Chaînes de restaurants et franchises, groupes hôteliers, sociétés de restauration collective, cuisines centrales, collectivités gestionnaires de plusieurs cuisines. Pour un installateur qui veut suivre le parc de ses clients, voir plutôt notre <a href="/services/digitalisation/logiciel-sav">logiciel SAV</a>.</p>
<p>Pour aller plus loin : <a href="/actualites/gmao-sur-mesure-restauration-multi-sites">du mode « pompier » au pilotage</a> et <a href="/actualites/digitalisation-restauration-roi">calculer le retour sur investissement</a>.</p></section>
{_fh}
"""))

_q = [("Quel logiciel installez-vous ?", "Nous choisissons et paramétrons une solution adaptée à la taille de votre entreprise et à vos habitudes de travail, après avoir observé votre organisation. Nous ne sommes liés à aucun éditeur."),
      ("Les techniciens doivent-ils saisir beaucoup ?", "Le moins possible : depuis un téléphone, l'intervention se clôture en quelques champs, avec photos et signature du client."),
      ("Que comprend le prix ?", "3 550 € HT : le logiciel, son paramétrage, la reprise de votre base clients et équipements, la formation des équipes et six mois de support."),
      ("Est-ce un abonnement ?", "Non. Le logiciel SAV vous est vendu et vous appartient, avec vos données, sans abonnement mensuel.")]
_fh, _fs = faq(_q)
PAGES['services__digitalisation__logiciel-sav'] = dict(
    h1="Logiciel SAV pour installateurs de cuisine professionnelle",
    titre="Logiciel SAV installateur cuisine professionnelle : interventions, planning, facturation | Cabinet EXKI",
    description="Logiciel SAV vendu, sans abonnement, pour les installateurs et mainteneurs de cuisine professionnelle : demandes clients, planning des techniciens, historique par équipement, pièces, facturation. 3 550 € HT.",
    ariane="Logiciel SAV", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/services/digitalisation">Digitalisation</a> · Installateurs et mainteneurs</p>
<h1>Logiciel SAV pour installateurs de cuisine professionnelle</h1>
<p>Appels notés sur un carnet, planning sur un tableau blanc, bons d'intervention ressaisis au bureau, factures qui partent avec deux semaines de retard : un logiciel SAV bien paramétré fait gagner des heures chaque semaine et accélère l'encaissement. Le logiciel est vendu, pas loué : il vous appartient, sans abonnement.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Demander une démonstration</a></p></div>
<img src="/img/terrain-plaque-signaletique.webp" alt="Plaque signalétique d'un équipement professionnel photographiée en intervention" width="960" height="1280" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Ce que le logiciel gère</h2></div>
<ul class="colonnes">
<li>Demandes clients et urgences</li><li>Planning des techniciens</li><li>Base clients et équipements installés</li>
<li>Historique des interventions par appareil</li><li>Pièces détachées et stock véhicule</li><li>Bons d'intervention signés sur mobile</li>
<li>Contrats de maintenance et visites préventives</li><li>Facturation et relances</li><li>Indicateurs : délais, taux de retour, rentabilité</li>
</ul></section>

<section><div class="titre-section"><h2>La mise en place</h2></div>
<ol class="etapes">
<li><h3>Observation</h3><p>Une journée avec le bureau et les techniciens pour comprendre le circuit réel d'une demande.</p></li>
<li><h3>Paramétrage</h3><p>Types d'intervention, tarifs, modèles de bons et de factures, contrats.</p></li>
<li><h3>Reprise</h3><p>Import de vos clients, de leurs équipements et des contrats en cours.</p></li>
<li><h3>Formation et suivi</h3><p>Formation du bureau et des techniciens, six mois de support.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Le bon réflexe dès l'installation</h2></div>
<p>Chaque équipement installé ou dépanné est enregistré avec sa plaque signalétique : modèle, numéro de série, date. Au bout d'un an, vous savez quels appareils et quels clients génèrent le plus d'appels, ce qui sert à proposer des contrats de maintenance justes. Pour les chiffrer, voir notre formation <a href="/services/formation-techniciens/chiffrage-maintenance">chiffrer un contrat de maintenance</a>.</p></section>
{_fh}
"""))


# ================================================================== Sous-offres audit et accompagnement
def offre(slug, *, contexte, h1, titre, description, chapeau, image, image_alt, pour_qui, etapes, livrables, points, prix, liens, questions, retour=('/services/audit-equipements', 'Audit des équipements'), niveaux=True, ariane=None):
    fh, fs = faq(questions)
    et = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in etapes)
    pts = ''.join(f'<div class="carte"><h3>{t}</h3><p>{d}</p></div>' for t, d in points)
    PAGES[slug] = dict(h1=h1, titre=titre, description=description, ariane=ariane or h1, schemas=[fs], html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="{retour[0]}">{retour[1]}</a> · {contexte}</p>
<h1>{h1}</h1><p>{chapeau}</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a> <a href="#deroule">Voir le déroulé</a></p></div>
<img src="/img/{image[0]}" alt="{image_alt}" width="{image[1]}" height="{image[2]}" fetchpriority="high"></section>
<section><div class="titre-section"><h2>Pour qui</h2></div><p>{pour_qui}</p></section>
<section id="deroule"><div class="titre-section"><h2>Le déroulé</h2></div><ol class="etapes">{et}</ol></section>
<section><div class="titre-section"><h2>Ce que vous recevez</h2></div><ul>{''.join(f'<li>{l}</li>' for l in livrables)}</ul><p>{prix}</p></section>
<section><div class="titre-section"><h2>Points d'attention</h2></div><div class="grille">{pts}</div></section>
{'<!--niveaux-->' if niveaux else ''}
<section><div class="titre-section"><h2>Voir aussi</h2></div><ul class="colonnes">{''.join(f'<li><a href="{u}">{l}</a></li>' for u, l in liens)}</ul></section>
{fh}
"""))

IMG_CHR = ('porte-chr.webp', 1000, 750)

offre('services__audit-equipements__reprise-restaurant', contexte='Reprise de fonds',
    h1="Reprendre un restaurant : l'état réel du matériel avant de signer",
    titre="Reprise de restaurant : audit du matériel et des installations avant achat | Cabinet EXKI",
    description="Avant de racheter un fonds de restaurant : inventaire et état du matériel, conformité électrique, gaz et extraction, remplacements à prévoir et budget chiffré, utiles pour négocier le prix.",
    chapeau="Dans un fonds de commerce, le matériel est souvent valorisé sans que personne l'ait vraiment regardé. Nous vérifions ce qui fonctionne, ce qui est conforme et ce qu'il faudra remplacer, pour que vous négociiez en connaissance de cause.",
    image=IMG_CHR, image_alt="Passe chaude d'un restaurant", 
    pour_qui="Repreneurs de restaurants, brasseries, boulangeries, hôtels-restaurants, et leurs conseils (expert-comptable, avocat, banque) qui ont besoin d'une évaluation technique indépendante avant la signature du compromis.",
    etapes=[("Visite", "Inventaire du matériel cédé, essais de fonctionnement, relevé des plaques signalétiques."),
            ("Contrôles", "Installations électriques et gaz, extraction et compensation, froid, évacuations, état des locaux techniques."),
            ("Chiffrage", "Remplacements immédiats, remplacements à trois ans, mises aux normes, avec un budget par poste."),
            ("Après la reprise", "Si vous le souhaitez : réorganisation de la cuisine, consultation des fournisseurs, suivi des travaux.")],
    livrables=["L'inventaire du matériel avec l'âge et l'état de chaque appareil.", "La liste des non-conformités, classées par urgence.",
               "Le budget des remplacements et des mises aux normes, à court et moyen terme.", "Un avis sur l'organisation de la cuisine au regard de votre future carte."],
    prix="Un diagnostic de reprise démarre à 490 € HT ; un audit complet avec rapport détaillé à partir de 1 490 € HT.",
    points=[("L'extraction", "Un conduit non conforme ou sous-dimensionné peut imposer des travaux lourds, voire limiter la carte."),
            ("Le froid", "Groupes vieillissants et fluides frigorigènes en fin de vie pèsent vite sur le budget."),
            ("Le contrat de maintenance", "Vérifiez ce qui est transféré, et ce que valent les garanties restantes."),
            ("Les locaux techniques", "Un local froid mal ventilé ou un tableau électrique saturé se découvrent rarement lors d'une visite rapide.")],
    liens=[("/services/audit-equipements/starter-pack", "Ouvrir un restaurant"), ("/services/audit-equipements/evolution-cuisine", "Faire évoluer une cuisine"),
           ("/actualites/ouvrir-restaurant-guide-technique-financier", "Les points techniques avant de signer")],
    questions=[("Le rapport peut-il servir dans la négociation ?", "Oui. Un chiffrage précis des remplacements et des mises aux normes est un argument concret pour discuter le prix du fonds."),
               ("En combien de temps ?", "La visite se fait en une demi-journée à une journée ; le rapport suit sous une semaine, plus vite si votre calendrier de signature l'exige.")])

offre('services__audit-equipements__evolution-cuisine', contexte='Restaurants et collectivités',
    h1="Faire évoluer une cuisine existante : nouvelle carte, plus de couverts, mise aux normes",
    titre="Rénovation et extension de cuisine professionnelle existante | Cabinet EXKI",
    description="Nouvelle carte, hausse de production, extension, mise aux normes ou amélioration des conditions de travail : diagnostic de la cuisine existante, scénarios chiffrés et accompagnement des travaux, en restaurant comme en collectivité.",
    chapeau="Une cuisine conçue pour une autre carte ou un autre volume finit par freiner l'équipe. Avant d'acheter du matériel, il faut comprendre où se trouvent les blocages et choisir entre réorganiser, compléter ou transformer.",
    image=('realisation-self.webp', 1200, 899), image_alt="Modélisation 3D d'une salle de restauration et de ses lignes de distribution",
    pour_qui="Restaurants qui changent de carte ou augmentent leurs couverts, hôtels qui ajoutent un service, cuisines de collectivités dont le nombre de repas, le mode de liaison ou les règles ont changé, établissements qui veulent améliorer les conditions de travail des équipes.",
    etapes=[("Diagnostic", "Observation en service, flux, capacité réelle des équipements, conformité, conditions de travail."),
            ("Scénarios", "Deux ou trois options, de la réorganisation sans travaux à la restructuration, chacune chiffrée."),
            ("Conception", "Plan d'implantation du scénario retenu, équipements à remplacer ou ajouter, besoins en fluides."),
            ("Travaux", "Consultation des fournisseurs, phasage pour limiter l'arrêt de l'activité, réception.")],
    livrables=["Le diagnostic de la cuisine existante et de ses goulots d'étranglement.", "Des scénarios d'évolution comparés et chiffrés.",
               "Le plan d'implantation et la liste des équipements du scénario retenu.", "Le phasage des travaux et le suivi jusqu'à la réception."],
    prix="Sur devis selon la taille de la cuisine et l'ampleur du projet ; les niveaux d'accompagnement ci-dessous donnent les points de départ.",
    points=[("Garder la cuisine ouverte", "En collectivité surtout, le phasage des travaux est souvent la vraie contrainte."),
            ("Ne pas surdimensionner", "Le matériel se choisit sur la production réelle et ses évolutions prévisibles."),
            ("Penser aux fluides", "Un nouvel appareil peut exiger plus de puissance électrique ou d'extraction."),
            ("Associer les équipes", "Ceux qui travaillent dans la cuisine voient les blocages que le plan ne montre pas.")],
    liens=[("/services/conception-cuisine-professionnelle", "Conception de cuisine"), ("/services/audit-equipements/renouvellement-equipements", "Plan de renouvellement"),
           ("/services/marches-publics", "Marchés publics")],
    questions=[("Faut-il fermer la cuisine ?", "Pas forcément. Nous cherchons d'abord un phasage qui permette de continuer à produire, éventuellement avec des équipements provisoires."),
               ("Et pour une collectivité ?", "La démarche est la même ; elle débouche sur les pièces techniques du marché si les travaux sont soumis à la commande publique.")])

offre('services__audit-equipements__renouvellement-equipements', contexte='Collectivités et groupes',
    h1="Planifier le renouvellement des équipements de cuisine sur plusieurs années",
    titre="Plan pluriannuel de renouvellement des équipements de cuisine collective | Cabinet EXKI",
    description="Audit de vétusté du parc, priorisation des remplacements, plan pluriannuel d'investissement chiffré et accompagnement des achats pour les collectivités, établissements de santé et groupes de restauration.",
    chapeau="Remplacer un appareil le jour où il tombe en panne coûte toujours plus cher. Un plan de renouvellement sur trois à cinq ans permet d'inscrire les bonnes sommes au budget et d'acheter dans de bonnes conditions.",
    image=('porte-collectivites.webp', 1200, 691), image_alt="Modélisation 3D d'une salle de restauration collective",
    pour_qui="Collectivités gestionnaires d'une ou plusieurs cuisines, établissements de santé et médico-sociaux, groupes de restauration et sociétés de restauration collective qui préparent leurs budgets d'investissement.",
    etapes=[("Inventaire", "Chaque équipement : âge, état, historique de pannes, coût de maintenance, criticité pour le service."),
            ("Priorités", "Classement par risque de panne, coût de maintenance, consommation et conformité."),
            ("Plan pluriannuel", "Remplacements répartis sur trois à cinq ans, chiffrés année par année."),
            ("Achats", "Cahiers des charges, consultation ou marché, analyse des offres, suivi des livraisons.")],
    livrables=["L'inventaire du parc, réutilisable dans une GMAO.", "Une note de vétusté par équipement.",
               "Le plan pluriannuel d'investissement chiffré.", "Les cahiers des charges des premiers achats."],
    prix="À partir de 2 990 € HT pour un site ; devis pour un parc multi-sites.",
    points=[("Les appareils critiques d'abord", "Une cellule de refroidissement ou un lave-vaisselle à convoyeur en panne arrête la production."),
            ("Le coût sur la durée", "Énergie, eau et maintenance pèsent souvent plus que le prix d'achat."),
            ("Les fluides frigorigènes", "Les restrictions sur certains fluides orientent le calendrier de remplacement du froid."),
            ("Les règles d'achat", "Le plan doit tenir compte des seuils et des délais de la commande publique.")],
    liens=[("/services/marches-publics", "Marchés publics"), ("/services/digitalisation/gestion-gmao", "GMAO"),
           ("/actualites/cout-total-possession-materiel-cuisine-10-ans", "Le coût total sur dix ans")],
    questions=[("Le plan tient-il compte de nos budgets ?", "Oui. Nous le construisons à partir de vos enveloppes annuelles et proposons des arbitrages quand tout ne peut pas être financé."),
               ("Le mettez-vous à jour ?", "Sur demande, une mise à jour annuelle permet d'intégrer les pannes et les achats de l'année.")])

offre('services__audit-equipements__bilan-energetique', contexte='Énergie',
    h1="Bilan énergétique des équipements de cuisine professionnelle",
    titre="Bilan énergétique cuisine professionnelle : mesures et plan d'action | Cabinet EXKI",
    description="Mesure des consommations des équipements de cuisine (froid, cuisson, laverie, extraction), repérage des dérives, actions sans investissement et investissements chiffrés avec leur retour. À partir de 1 800 € HT.",
    chapeau="Le froid, la cuisson, la laverie et l'extraction représentent l'essentiel de la facture d'énergie d'une cuisine. Nous mesurons ce que chaque poste consomme réellement et chiffrons les actions, des plus simples aux investissements.",
    image=('cuisson-inox.webp', 1000, 750), image_alt="Ligne de cuisson inox sous hotte",
    pour_qui="Restaurants, hôtels, cuisines de collectivités et cuisines centrales qui voient leur facture d'énergie augmenter ou préparent un renouvellement d'équipements.",
    etapes=[("Factures", "Analyse de douze à vingt-quatre mois de consommations, puissance souscrite, courbe de charge si disponible."),
            ("Mesures", "Relevés sur les principaux postes, temps de fonctionnement, températures, usages réels en service."),
            ("Analyse", "Répartition de la consommation par poste et liste des écarts constatés."),
            ("Plan d'action", "Organisation, maintenance, investissement : chaque action chiffrée avec son économie et sa durée de retour.")],
    livrables=["Le rapport de mesures par poste.", "Le plan d'action chiffré et priorisé.", "La liste des aides à vérifier pour les investissements (certificats d'économies d'énergie, dispositifs régionaux)."],
    prix="À partir de 1 800 € HT pour une cuisine ; devis pour plusieurs sites.",
    points=[("La consommation hors service", "Ce qui consomme quand personne ne cuisine révèle souvent les premiers gisements."),
            ("Le froid", "Condenseurs encrassés et joints usés font tourner les compresseurs plus longtemps."),
            ("Les horaires d'allumage", "Un plan d'allumage par appareil ne coûte rien et se voit sur la facture."),
            ("Les aides", "Elles s'engagent avant la commande : on les vérifie dans le plan, on ne les promet pas d'avance.")],
    liens=[("/actualites/audit-energetique-cuisine-economies", "Où partent vos kilowattheures"), ("/actualites/economie-energie-restauration-collective", "10 leviers en restauration collective"),
           ("/services/maintenance-technique", "Maintenance")],
    questions=[("Combien peut-on économiser ?", "Cela dépend entièrement de l'état de départ : nous ne promettons pas de pourcentage. Le rapport calcule les économies sur vos propres consommations."),
               ("Faut-il installer des compteurs ?", "Pas nécessairement : des mesures ponctuelles suffisent pour la plupart des postes. Des sous-compteurs peuvent être recommandés pour suivre les résultats.")], niveaux=False)

offre('services__audit-equipements__franchise', contexte='Réseaux et franchises',
    h1="Franchise de restauration : standardiser les équipements du concept",
    titre="Franchise restauration : cahier des charges équipements et guide d'implantation | Cabinet EXKI",
    description="Pour les têtes de réseau : parc d'équipements standardisé, cahier des charges technique, guide d'implantation, contrôle des nouvelles ouvertures et maintenance standardisée.",
    chapeau="Un concept qui se duplique doit produire la même chose partout. Cela passe par un parc d'équipements défini, un guide d'implantation clair et un contrôle des ouvertures.",
    image=IMG_CHR, image_alt="Passe chaude d'un restaurant",
    pour_qui="Têtes de réseau et franchiseurs en restauration rapide, boulangerie, restauration à thème ; concepts qui préparent leurs premières ouvertures en franchise.",
    etapes=[("Analyse du concept", "Carte, procédés, cadences, contraintes des locaux types."),
            ("Standard d'équipements", "Liste des équipements clés, spécifications, alternatives acceptées, critères de choix des fournisseurs."),
            ("Documentation", "Cahier des charges technique, guide d'implantation, procédures d'installation et de maintenance."),
            ("Réseau", "Audit des nouvelles ouvertures, accompagnement des franchisés, mise à jour du standard.")],
    livrables=["Le cahier des charges technique du concept.", "Le guide d'implantation avec plans types.",
               "Le plan de maintenance standard.", "La grille d'audit des ouvertures."],
    prix="Sur devis selon la taille du réseau et le nombre d'ouvertures prévues.",
    points=[("Des alternatives", "Imposer une seule référence fragilise le réseau en cas de rupture ou d'évolution du produit."),
            ("Des locaux différents", "Le guide doit prévoir plusieurs configurations de surface et de fluides."),
            ("La maintenance", "Un parc homogène permet de négocier un contrat de maintenance réseau."),
            ("La formation", "Les équipes des franchisés doivent maîtriser les équipements clés dès l'ouverture.")],
    liens=[("/services/conception-cuisine-professionnelle", "Conception de cuisine"), ("/services/digitalisation/gestion-gmao", "GMAO multi-sites"),
           ("/services/audit-equipements/starter-pack", "Ouvrir un restaurant")],
    questions=[("Négociez-vous avec les fournisseurs ?", "Nous préparons les cahiers des charges et organisons la consultation ; la tête de réseau choisit et contracte avec les fournisseurs."),
               ("Contrôlez-vous les ouvertures ?", "Oui, avec une grille d'audit commune, sur site avant l'ouverture.")])

offre('services__suivi-chantier', contexte='Installation et réception', retour=('/services/conception-cuisine-professionnelle', 'Conception de cuisine'),
    h1="Suivi de chantier et réception des équipements de cuisine",
    titre="Suivi de chantier cuisine professionnelle et réception des équipements | Cabinet EXKI",
    description="Coordination des intervenants, contrôle des installations et des raccordements, vérification des réglages, réception, levée des réserves et prise en main des équipements par les équipes.",
    chapeau="Un bon matériel mal installé tombe en panne. Nous suivons le chantier côté cuisine : raccordements, réglages, essais et réception, pour que les équipements tiennent dans le temps.",
    image=('conception-plan-implantation.webp', 1407, 695), image_alt="Plan d'implantation repéré d'un espace de restauration",
    pour_qui="Maîtres d'ouvrage publics et privés, restaurateurs et hôteliers qui font installer une cuisine, architectes qui veulent un spécialiste cuisine sur le chantier.",
    etapes=[("Préparation", "Vérification des réservations et des fluides avant l'arrivée du matériel."),
            ("Suivi", "Réunions de chantier, coordination entre installateur cuisine, électricien, plombier et ventilation."),
            ("Contrôles", "Raccordements, évacuations, extraction, réglages, essais en charge."),
            ("Réception", "Procès-verbal, liste des réserves, suivi de leur levée, formation des équipes.")],
    livrables=["Les comptes rendus de visite.", "Les fiches de contrôle par équipement.", "Le procès-verbal de réception et la liste des réserves.", "Le dossier des ouvrages exécutés côté cuisine (notices, garanties)."],
    prix="Sur devis selon la durée du chantier et le nombre de visites.",
    points=[("Les réservations", "Une évacuation ou une alimentation mal placée se corrige facilement avant la pose, beaucoup plus difficilement après."),
            ("Les réglages", "Brûleurs, régulations, dosages : un appareil livré n'est pas un appareil réglé."),
            ("Les garanties", "Elles démarrent souvent à la livraison : la réception doit être faite et tracée."),
            ("La prise en main", "Une équipe qui ne connaît pas ses appareils les utilise mal et les use plus vite.")],
    liens=[("/services/conception-cuisine-professionnelle", "Conception de cuisine"), ("/services/marches-publics", "Marchés publics"), ("/services/maintenance-technique", "Maintenance")],
    questions=[("Intervenez-vous si vous n'avez pas conçu la cuisine ?", "Oui. Nous reprenons les plans existants et vérifions leur cohérence avant le début du suivi."),
               ("Combien de visites prévoir ?", "Selon l'ampleur du chantier, de quelques visites aux étapes clés jusqu'à une présence hebdomadaire.")], niveaux=False)


# ================================================================== Page Services (synthèse de l'offre)
def lien_carte(u, t, d):
    return f'<a href="{u}"><h3>{t}</h3><p>{d}</p></a>'

_q = [("Le cabinet vend-il du matériel ?", "Non. Nous conseillons, concevons, formons et outillons ; le matériel s'achète auprès des fournisseurs et installateurs de votre choix."),
      ("Où intervenez-vous ?", "Dans toute la France depuis nos agences de Rouen, Bergerac et Aix-en-Provence, et à l'international sur des projets de conception et de formation."),
      ("Par où commencer ?", "Par un échange gratuit : vous décrivez votre situation, nous vous disons quelle prestation y répond, ou si vous n'en avez pas besoin.")]
_fh, _fs = faq(_q)
PAGES['services'] = dict(
    h1="Ce que fait le Cabinet EXKI",
    titre="Prestations : conseil, conception, formation et digitalisation en cuisine professionnelle | Cabinet EXKI",
    description="Toutes les prestations du Cabinet EXKI : audit et conception de cuisines et buanderies professionnelles, marchés publics, maintenance, formation des techniciens et des équipes, outils numériques, label qualité.",
    ariane="Toutes nos prestations", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Toutes nos prestations</p>
<h1>Ce que fait le Cabinet EXKI</h1>
<p>Le cabinet relie les métiers de la cuisine et de la buanderie professionnelles : exploitants, collectivités, installateurs, bureaux d'études. Nous intervenons sur quatre volets, toujours à partir du terrain.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Décrire votre situation</a></p></div>
<img src="/img/realisation-corner-cuisson.webp" alt="Rendu 3D d'un corner de cuisson en salle" width="1448" height="1086" fetchpriority="high"></section>

<section><div class="titre-section"><h2>1. Conseil et conception</h2></div>
<p>Comprendre une cuisine existante, en concevoir une nouvelle, faire les bons achats.</p>
<div class="grille">
{lien_carte('/services/audit-equipements', 'Audit des équipements', 'État, conformité, consommation et plan d’investissement chiffré.')}
{lien_carte('/services/conception-cuisine-professionnelle', 'Conception de cuisine', 'Programme, plans d’implantation, vues 3D, besoins en fluides.')}
{lien_carte('/services/suivi-chantier', 'Suivi de chantier', 'Raccordements, réglages, réception et levée des réserves.')}
{lien_carte('/services/marches-publics', 'Marchés publics', 'CCTP neutres, analyse des offres, suivi d’exécution pour les collectivités.')}
{lien_carte('/services/bureau-etudes-externalise', 'Bureau d’études externalisé', 'Pour les installateurs : plans, bilans de puissance, plans d’exécution, à votre nom.')}
{lien_carte('/services/maintenance-technique', 'Maintenance', 'Plan préventif, contrat de maintenance, suivi des interventions.')}
{lien_carte('/services/audit-equipements/starter-pack', 'Ouvrir ou reprendre', 'Vérifier un local ou un fonds avant de signer, jusqu’au premier service.')}
</div></section>

<section><div class="titre-section"><h2>2. Formation</h2></div>
<p>Des formations données sur vos équipements, par des gens du métier, finançables par votre OPCO.</p>
<div class="grille">
{lien_carte('/services/formation-techniciens', 'Techniciens de cuisine professionnelle', 'Froid, cuisson, laverie, buanderie et journées transverses.')}
{lien_carte('/services/formation-maintenance-generaliste', 'Maintenance multi-technique', 'Onze modules pour les agents techniques des établissements.')}
{lien_carte('/services/formation-haccp', 'HACCP et hygiène', 'Méthode HACCP, plan de maîtrise sanitaire, allergènes, collectivités.')}
{lien_carte('/services/accompagnement-recrutement', 'Recruter des techniciens', 'Définir le profil, évaluer les candidats, former les nouvelles recrues.')}
</div></section>

<section><div class="titre-section"><h2>3. Outils numériques</h2></div>
<div class="grille">
{lien_carte('/services/digitalisation/gestion-gmao', 'GMAO', 'Pour les parcs multi-sites ; logiciel vendu, sans abonnement.')}
{lien_carte('/services/digitalisation/logiciel-sav', 'Logiciel SAV', 'Pour les installateurs : demandes, planning, interventions, facturation ; logiciel vendu, sans abonnement.')}
{lien_carte('/services/digitalisation/presence-web', 'Image et présence en ligne', 'Fiche Google, site, identité visuelle pour les installateurs.')}
</div></section>

<section><div class="titre-section"><h2>4. Label qualité</h2></div>
<p>Une grille de points de contrôle d'hygiène et d'équipement, utilisée pour auditer une cuisine et former ses équipes. <a href="/label-qualite">Découvrir le label</a>.</p></section>

<section><div class="titre-section"><h2>Pour qui</h2></div>
<ul class="colonnes">
<li><a href="/secteurs/restauration-commerciale">Restaurants et hôtels</a></li>
<li><a href="/secteurs/restauration-collective">Collectivités et restauration collective</a></li>
<li><a href="/secteurs/installateurs-cuisine">Installateurs et bureaux d'études</a></li>
<li><a href="/secteurs/architectes-bureaux-etude">Architectes et entreprises du bâtiment</a></li>
<li><a href="/secteurs/blanchisserie-professionnelle">Blanchisseries et buanderies</a></li>
<li><a href="/secteurs/gms-production">Grande distribution et production</a></li>
</ul></section>
{_fh}
"""))

# ================================================================== Recrutement (fusion cabinet de recrutement)
_q = [("Combien de temps pour former un électricien ou un plombier ?", "Cela dépend du profil et des équipements de votre parc. Un parcours type associe le module de la famille la plus fréquente chez vous (froid ou cuisson) et les journées gaz et électricité, puis un suivi en situation."),
      ("Travaillez-vous avec les cabinets de recrutement ?", "Oui. Nous les aidons à rédiger le profil technique, nous participons aux entretiens et nous évaluons les finalistes par QCM et mise en situation."),
      ("Garantissez-vous le recrutement ?", "Non : le choix vous revient. Nous vous donnons une évaluation technique objective de chaque candidat et un plan de formation pour celui que vous retenez.")]
_fh, _fs = faq(_q)
PAGES['services__accompagnement-recrutement'] = dict(
    h1="Recruter des techniciens de cuisine professionnelle",
    titre="Recrutement technicien cuisine professionnelle : profil, évaluation, formation | Cabinet EXKI",
    description="Pour les installateurs et les cabinets de recrutement : définition du profil, évaluation technique des candidats (QCM, mise en situation), et formation des recrues venues de l'électricité ou de la plomberie.",
    ariane="Recrutement", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/services/formation">Formation</a> · Installateurs et cabinets de recrutement</p>
<h1>Recruter des techniciens de cuisine professionnelle</h1>
<p>Les techniciens déjà formés à la cuisine professionnelle sont rares et très sollicités. Deux voies : bien évaluer les candidats expérimentés, ou recruter un bon électricien, plombier ou frigoriste et le former au métier.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre recrutement</a></p></div>
<img src="/img/service-technician-training-enhanced.webp" alt="Technicien intervenant sur un four de cuisine professionnelle" width="1280" height="800" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Évaluer les candidats</h2></div>
<ol class="etapes">
<li><h3>Profil</h3><p>Fiche de poste technique : familles d'équipements, habilitations, autonomie attendue.</p></li>
<li><h3>Présélection</h3><p>Lecture technique des candidatures avec vous ou avec votre cabinet de recrutement.</p></li>
<li><h3>Entretien</h3><p>Un consultant du cabinet participe à l'entretien pour évaluer le niveau technique.</p></li>
<li><h3>Évaluation</h3><p>QCM par famille d'équipements et mise en situation sur appareil, avec un rapport par candidat.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Former une recrue venue d'un autre métier</h2></div>
<p>Un électricien, un plombier-chauffagiste ou un frigoriste possède déjà une bonne partie des bases. Nous construisons son parcours à partir d'un <a href="/services/formation-techniciens/audit-competences">audit de ses compétences</a> et des équipements de votre parc : modules froid, cuisson, laverie ou buanderie, journées gaz et électricité, hygiène pour les interventions en cuisine. Ses progrès sont suivis dans <a href="/services/techacademy">TechAcademy</a>.</p></section>

<section><div class="titre-section"><h2>Pour les cabinets de recrutement</h2></div>
<p>Pour les postes de technicien, responsable SAV, chargé de chantier ou responsable technique en cuisine professionnelle, nous apportons l'œil technique qui manque souvent à l'entretien : définition du profil, participation aux entretiens, évaluation des finalistes et suivi d'intégration.</p></section>
{_fh}
"""))

# ================================================================== Secteurs annexes
def secteur(slug, *, h1, titre, description, chapeau, image, image_alt, enjeux, cartes, texte, questions, ariane):
    fh, fs = faq(questions)
    PAGES[slug] = dict(h1=h1, titre=titre, description=description, ariane=ariane, schemas=[fs], html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Secteurs</p><h1>{h1}</h1><p>{chapeau}</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a></p></div>
<img src="/img/{image[0]}" alt="{image_alt}" width="{image[1]}" height="{image[2]}" fetchpriority="high"></section>
<section><div class="titre-section"><h2>Les enjeux</h2></div><ul>{''.join(f'<li>{e}</li>' for e in enjeux)}</ul></section>
<section><div class="titre-section"><h2>Ce que nous faisons pour vous</h2></div><div class="grille">{''.join(lien_carte(*c) for c in cartes)}</div></section>
<section><div class="titre-section"><h2>Notre façon de travailler</h2></div>{texte}</section>
{fh}
"""))

secteur('secteurs__architectes-bureaux-etude', ariane="Architectes et entreprises du bâtiment",
    h1="Architectes, maîtres d'œuvre et entreprises du bâtiment : le spécialiste cuisine de votre projet",
    titre="Bureau d'études cuisine professionnelle pour architectes et entreprises du bâtiment | Cabinet EXKI",
    description="Pour les architectes, maîtres d'œuvre, économistes et entreprises générales : conception de la partie cuisine et laverie, besoins en fluides, CCTP du lot cuisine, suivi de chantier et réception.",
    chapeau="Une cuisine professionnelle est un lot à part, avec ses propres règles. Nous prenons en charge la partie cuisine et laverie de votre projet et vous transmettons ce dont les autres lots ont besoin.",
    image=('conception-plan-implantation.webp', 1407, 695), image_alt="Plan d'implantation repéré d'un espace de restauration",
    enjeux=["Intégrer tôt les contraintes de la cuisine : extraction, puissances, évacuations, charges au sol.", "Décrire le lot cuisine sans marque, de façon que les offres soient comparables.",
            "Coordonner l'installateur cuisine avec l'électricien, le plombier et le ventiliste.", "Réceptionner des équipements réglés, avec une équipe formée."],
    cartes=[("/services/conception-cuisine-professionnelle", "Conception du lot cuisine", "Programme, plans d'implantation DWG, vues 3D, tableau des fluides."),
            ("/services/marches-publics", "Pièces du marché", "CCTP du lot cuisine, bordereau des prix, analyse des offres."),
            ("/services/suivi-chantier", "Suivi de chantier", "Réservations, raccordements, réglages, réception.")],
    texte="<p>Nous travaillons en sous-traitance de l'architecte ou du maître d'œuvre, ou directement pour le maître d'ouvrage, selon l'organisation de l'opération. Les plans sont livrés au format DWG pour être intégrés aux vôtres, et le tableau des fluides sert de base aux bureaux d'études électricité, plomberie et ventilation.</p>",
    questions=[("Intervenez-vous dès l'esquisse ?", "C'est le plus efficace : les contraintes de la cuisine (extraction, surfaces, accès) pèsent sur le parti architectural."),
               ("Travaillez-vous avec les entreprises générales ?", "Oui, pour l'interface entre le lot cuisine et les autres corps d'état, le suivi de l'installation et la réception.")])

secteur('secteurs__blanchisserie-professionnelle', ariane="Blanchisserie et buanderie",
    h1="Blanchisseries et buanderies professionnelles",
    titre="Buanderie professionnelle : audit, renouvellement, maintenance et formation | Cabinet EXKI",
    description="Pour les hôtels, EHPAD, établissements de santé et blanchisseries : audit du parc de laveuses, séchoirs et calandres, plan de renouvellement, organisation de la maintenance et formation des techniciens.",
    chapeau="Laveuses, séchoirs et calandres tournent souvent sans arrêt, et une panne désorganise tout l'établissement. Nous appliquons à la buanderie la même démarche qu'à la cuisine : état des lieux, plan, maintenance et formation.",
    image=('secteur-blanchisserie-pro.webp', 1024, 640), image_alt="Laveuses-essoreuses alignées dans une buanderie professionnelle",
    enjeux=["Dimensionner le parc sur le volume de linge réel et ses pointes.", "Organiser le circuit du linge sale et du linge propre, en particulier en établissement de santé.",
            "Maîtriser les consommations d'eau, d'énergie et de produits.", "Anticiper le renouvellement des machines les plus sollicitées."],
    cartes=[("/services/audit-equipements", "Audit du parc", "État, consommation, capacité, plan de renouvellement chiffré."),
            ("/services/maintenance-technique", "Maintenance", "Plan préventif et contrat avec le prestataire."),
            ("/services/formation-techniciens/module-buanderie", "Formation buanderie", "Trois jours pour les techniciens : laveuses, séchoirs, calandres.")],
    texte="<p>Hôtellerie, EHPAD, hôpitaux, cliniques et blanchisseries : nous intervenons sur le matériel de toutes capacités, des laveuses de 10 kg aux calandres de grande largeur, avec la même indépendance vis-à-vis des marques que pour la cuisine.</p>",
    questions=[("Concevez-vous des buanderies ?", "Oui : implantation, circuits du linge, besoins en eau, énergie et évacuations, en même temps que la cuisine ou séparément."),
               ("Formez-vous les agents de lingerie ?", "Nos formations visent surtout les techniciens. Pour l'utilisation quotidienne des machines, nous pouvons organiser une prise en main lors de la réception.")])

secteur('secteurs__gms-production', ariane="Grande distribution et production",
    h1="Grande distribution et production alimentaire : laboratoires et rayons traditionnels",
    titre="Laboratoires GMS et production alimentaire : conception, maintenance, formation | Cabinet EXKI",
    description="Pour les magasins de la grande distribution et les ateliers de production : conception et audit des laboratoires de boucherie, boulangerie, traiteur et poissonnerie, froid, maintenance et formation des équipes techniques.",
    chapeau="Laboratoires de boucherie, de boulangerie ou de traiteur, chambres froides et meubles de vente : en magasin, le froid et la production travaillent sans pause. Nous aidons à concevoir, entretenir et faire durer ces installations.",
    image=('porte-installateurs.webp', 1000, 750), image_alt="Plan d'une installation de production alimentaire",
    enjeux=["Des laboratoires conformes et pratiques, intégrés aux contraintes du magasin.", "Un froid fiable : chambres, cellules, meubles de vente.",
            "Une maintenance qui évite les pertes de marchandises.", "Des équipes techniques capables de faire le premier diagnostic."],
    cartes=[("/services/conception-cuisine-professionnelle", "Conception de laboratoires", "Implantation, flux, équipements, besoins en fluides."),
            ("/services/maintenance-technique", "Maintenance", "Plan préventif, contrat, suivi des interventions."),
            ("/services/formation-maintenance-generaliste", "Formation des agents techniques", "Froid, électricité, mécanique, méthode de diagnostic.")],
    texte="<p>Nous intervenons pour des magasins indépendants comme pour des enseignes, sur un laboratoire ou sur un parc de plusieurs sites, en lien avec les services techniques et les responsables qualité.</p>",
    questions=[("Intervenez-vous sur le froid commercial des rayons ?", "Oui, pour l'audit, l'organisation de la maintenance et la formation ; les interventions sur les circuits frigorifiques restent réalisées par des frigoristes habilités."),
               ("Et pour un atelier de production hors magasin ?", "Oui : traiteurs, ateliers de transformation et cuisines centrales relèvent de la même démarche.")])


# ================================================================== Le cabinet
def membre(img, nom, role, texte):
    return f'<li><img src="/img/{img}" alt="{nom}" width="400" height="400" loading="lazy" decoding="async"><h3>{nom}</h3><p class="equipe__role">{role}</p><p>{texte}</p></li>'

PAGES['equipe'] = dict(
    h1="L'équipe du Cabinet EXKI",
    titre="L'équipe : consultants et formateurs en cuisine professionnelle | Cabinet EXKI",
    description="Les consultants et formateurs du Cabinet EXKI : équipements de cuisine et de buanderie professionnelles, maintenance, digitalisation, marchés publics et hygiène alimentaire.",
    ariane="L'équipe", schemas=[],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Le cabinet</p>
<h1>L'équipe du Cabinet EXKI</h1>
<p>Un cabinet de praticiens : chacun vient d'un métier de la cuisine professionnelle, de l'installation, de la maintenance, de la formation ou de l'hygiène. C'est ce qui permet au cabinet de faire le lien entre exploitants, collectivités, installateurs et bureaux d'études.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Nous contacter</a></p></div>
<img src="/img/realisation-buffet.webp" alt="Rendu 3D d'une ligne de buffet conçue par le cabinet" width="1254" height="1254" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Les associés</h2></div>
<ul class="equipe">
{membre('team-eric.webp', 'Eric Portier', 'Président, cofondateur', "Plus de trente-cinq ans dans les équipements de cuisine professionnelle. Conception, audit, marchés publics et projets internationaux.")}
{membre('team-christophe.webp', 'Christophe Saïs', 'Directeur technique, cofondateur', "Ingénieur maintenance. Formation des techniciens, organisation de la maintenance, méthodes de diagnostic.")}
</ul></section>

<section><div class="titre-section"><h2>Les consultants</h2></div>
<ul class="equipe">
{membre('team-mathieu.webp', 'Mathieu Martinez', 'Consultant digitalisation et marchés publics', "GMAO et logiciels SAV, développement des installateurs, réponses aux appels d'offres.")}
{membre('team-laurent.webp', 'Laurent Lemetteil', 'Consultant hygiène et HACCP', "Audits d'hygiène, plans de maîtrise sanitaire, formation des équipes de cuisine.")}
</ul></section>

<section><div class="titre-section"><h2>Ce qui nous guide</h2></div>
<div class="grille">
<div class="carte"><h3>Le terrain d'abord</h3><p>Pas de recommandation sans être venu voir la cuisine, le local technique ou l'équipe au travail.</p></div>
<div class="carte"><h3>Aucun matériel à vendre</h3><p>Nos conseils partent de votre besoin, pas d'une gamme à placer.</p></div>
<div class="carte"><h3>Des livrables utilisables</h3><p>Plans au bon format, inventaires réutilisables, rapports que l'on peut transmettre tels quels.</p></div>
</div></section>

<section><div class="titre-section"><h2>Nos implantations</h2></div>
<p>Le siège est en Normandie, à Mesnières-en-Bray (Seine-Maritime), avec des agences à Bergerac et Aix-en-Provence. Voir <a href="/agences/normandie">Normandie et Nord</a>, <a href="/agences/nouvelle-aquitaine">Sud-Ouest</a> et <a href="/agences/paca">Sud-Est</a>.</p>
<p>Pour proposer une candidature, écrivez-nous depuis la page <a href="/nous-contacter">contact</a>.</p></section>
"""))

PAGES['references'] = dict(
    h1="Projets et missions du cabinet",
    titre="Projets et références : conception, audit et formation en France et à l'international | Cabinet EXKI",
    description="Exemples de missions du Cabinet EXKI : conception d'espaces de restauration, cuisines pédagogiques en Afrique de l'Ouest et en Asie centrale, audits et formations en France.",
    ariane="Projets", schemas=[],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Le cabinet</p>
<h1>Projets et missions du cabinet</h1>
<p>Nos clients ne sont jamais nommés : nous décrivons les projets, pas les établissements.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a></p></div>
<img src="/img/realisation-corner-cuisson.webp" alt="Rendu 3D d'un corner de cuisson en salle" width="1448" height="1086" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Espace de restauration avec corners et buffets</h2></div>
<p>Conception d'un espace de restauration en salle : corner de cuisson vitré, lignes de buffet chaudes et froides, comptoirs. Le cabinet a réalisé le plan d'implantation repéré, les vues 3D de validation et les spécifications des équipements.</p>
<figure><img src="/img/conception-plan-implantation.webp" alt="Plan d'implantation repéré avec corners de cuisson et buffets" width="1407" height="695" loading="lazy" decoding="async"><figcaption>Plan d'implantation repéré : chaque équipement est numéroté et renvoie à sa fiche de spécifications.</figcaption></figure>
<figure><img src="/img/realisation-buffet.webp" alt="Rendu 3D d'une ligne de buffet en bois et pierre" width="1254" height="1254" loading="lazy" decoding="async"><figcaption>Ligne de buffet : rendu de validation des matériaux et des hauteurs.</figcaption></figure></section>

<section><div class="titre-section"><h2>Lycée hôtelier en Afrique de l'Ouest</h2></div>
<p>Conception des cuisines pédagogiques et de la restauration d'un lycée hôtelier : programme, implantation, tableau des fluides et cahier des clauses techniques des équipements, avec une attention particulière à la maintenance dans un contexte où les pièces détachées sont difficiles à obtenir.</p></section>

<section><div class="titre-section"><h2>École culinaire en Asie centrale</h2></div>
<p>Conception des espaces de production et d'enseignement d'une école culinaire de tradition française. Le projet devait satisfaire à la fois les règles européennes d'hygiène et les normes sanitaires du pays, notamment la séparation physique des préparations de viande, de poisson et de légumes. Documents remis en français et en russe.</p></section>

<section><div class="titre-section"><h2>En France, ce que nous faisons le plus souvent</h2></div>
<ul>
<li>Audits d'équipements et plans de renouvellement pour des cuisines de collectivités.</li>
<li>Pièces techniques et analyse des offres de marchés d'équipement de cuisine.</li>
<li>Vérification de locaux et accompagnement d'ouvertures de restaurants.</li>
<li>Formation de techniciens pour des entreprises d'installation et de maintenance.</li>
<li>Mise en place d'outils de suivi de maintenance et de SAV.</li>
</ul></section>
"""))

# ================================================================== Agences
def agence(slug, *, ville, h1, titre, description, chapeau, adresse, departements, texte, questions):
    fh, fs = faq(questions)
    deps = ''.join(f'<li><strong>{r}</strong> : {d}</li>' for r, d in departements)
    PAGES[slug] = dict(h1=h1, titre=titre, description=description, ariane=ville, schemas=[fs], html=compact(f"""
<section class="ouv-deux"><div><p class="contexte">Nos implantations</p><h1>{h1}</h1><p>{chapeau}</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Nous contacter</a> <a href="tel:+33641830278">06 41 83 02 78</a></p></div>
<img src="/img/porte-chr.webp" alt="Passe chaude d'un restaurant" width="1000" height="750" fetchpriority="high"></section>
<section><div class="titre-section"><h2>Coordonnées</h2></div><table class="modalites"><tbody>
<tr><th scope="row">Adresse</th><td>{adresse}</td></tr><tr><th scope="row">Téléphone</th><td><a href="tel:+33641830278">06 41 83 02 78</a></td></tr>
<tr><th scope="row">Courriel</th><td><a href="mailto:e.portier@cabinet-exki.com">e.portier@cabinet-exki.com</a></td></tr><tr><th scope="row">Horaires</th><td>Du lundi au vendredi, 8 h 30 – 18 h</td></tr></tbody></table></section>
<section><div class="titre-section"><h2>Zone d'intervention</h2></div><ul>{deps}</ul></section>
<section><div class="titre-section"><h2>Nos missions dans la région</h2></div>{texte}
<div class="grille">
<a href="/secteurs/restauration-commerciale"><h3>Restaurants et hôtels</h3><p>Ouverture, reprise, conception, maintenance, HACCP.</p></a>
<a href="/secteurs/restauration-collective"><h3>Collectivités</h3><p>Audit, plan de renouvellement, marchés publics, suivi de chantier.</p></a>
<a href="/secteurs/installateurs-cuisine"><h3>Installateurs</h3><p>Formation des techniciens, recrutement, logiciel SAV, appels d'offres.</p></a>
</div></section>
{fh}
"""))

_qa = lambda v: [("Intervenez-vous en dehors de la région ?", f"Oui. L'agence de {v} couvre en priorité les départements ci-dessus, mais le cabinet intervient partout en France et à l'international."),
                 ("Le premier échange est-il payant ?", "Non. Un premier échange téléphonique ou une visio permet de cadrer votre besoin et de vous proposer la bonne prestation.")]

agence('agences__normandie', ville="Normandie et Nord",
    h1="Cabinet EXKI en Normandie, Île-de-France et Hauts-de-France",
    titre="Bureau d'études et conseil cuisine professionnelle en Normandie et Île-de-France | Cabinet EXKI",
    description="Siège du Cabinet EXKI à Mesnières-en-Bray (Seine-Maritime) : audit, conception de cuisine, marchés publics, maintenance et formation en Normandie, Île-de-France et Hauts-de-France.",
    chapeau="Notre siège, en Seine-Maritime, couvre le quart nord de la France : de la côte normande à l'Île-de-France et aux Hauts-de-France.",
    adresse="23 Grand'Rue, 76270 Mesnières-en-Bray",
    departements=[("Normandie", "Seine-Maritime, Eure, Calvados, Manche, Orne"), ("Île-de-France", "Paris et les sept départements franciliens"), ("Hauts-de-France", "Nord, Pas-de-Calais, Somme, Aisne, Oise")],
    texte="<p>Restaurants de Rouen et du littoral, hôtellerie de la côte normande, cuisines centrales et cantines des collectivités, restauration d'entreprise francilienne, entreprises d'installation : c'est depuis le siège que sont suivis la plupart des projets de conception et des marchés publics du nord de la France.</p>",
    questions=_qa('Normandie'))

agence('agences__nouvelle-aquitaine', ville="Sud-Ouest",
    h1="Cabinet EXKI en Nouvelle-Aquitaine et en Occitanie",
    titre="Conseil et formation cuisine professionnelle en Nouvelle-Aquitaine et Occitanie | Cabinet EXKI",
    description="Agence Sud-Ouest du Cabinet EXKI à Bergerac : audit, conception de cuisine, maintenance et formation des techniciens en Nouvelle-Aquitaine et en Occitanie.",
    chapeau="Depuis Bergerac, en Dordogne, nous intervenons dans tout le Sud-Ouest, de Bordeaux à Toulouse.",
    adresse="Bergerac (Dordogne)",
    departements=[("Nouvelle-Aquitaine", "Gironde, Dordogne, Lot-et-Garonne, Landes, Pyrénées-Atlantiques, Charente, Charente-Maritime, Corrèze, Creuse, Deux-Sèvres, Vienne, Haute-Vienne"), ("Occitanie", "Haute-Garonne, Tarn, Tarn-et-Garonne, Lot, Gers, Aveyron et départements voisins")],
    texte="<p>Restauration traditionnelle et gastronomique, hôtellerie et tourisme, cuisines de collectivités rurales, établissements de santé : l'agence accompagne aussi les entreprises d'installation de la région dans la formation de leurs techniciens.</p>",
    questions=_qa('Bergerac'))

agence('agences__paca', ville="Sud-Est",
    h1="Cabinet EXKI en Provence-Alpes-Côte d'Azur et Auvergne-Rhône-Alpes",
    titre="Bureau d'études et conseil cuisine professionnelle en PACA et Rhône-Alpes | Cabinet EXKI",
    description="Agence Sud-Est du Cabinet EXKI à Aix-en-Provence : audit, conception de cuisine, maintenance et formation en Provence-Alpes-Côte d'Azur et Auvergne-Rhône-Alpes.",
    chapeau="Depuis Aix-en-Provence, nous couvrons le Sud-Est, de Marseille à Nice et jusqu'à Lyon et Grenoble.",
    adresse="Aix-en-Provence (Bouches-du-Rhône)",
    departements=[("Provence-Alpes-Côte d'Azur", "Bouches-du-Rhône, Var, Alpes-Maritimes, Vaucluse, Alpes-de-Haute-Provence, Hautes-Alpes"), ("Auvergne-Rhône-Alpes", "Rhône, Isère, Savoie, Haute-Savoie, Drôme, Ardèche et départements voisins")],
    texte="<p>Restauration commerciale et hôtellerie de la côte, établissements saisonniers, collectivités, cuisines centrales et entreprises d'installation : l'agence suit des projets de conception, d'audit et de formation dans tout le quart sud-est.</p>",
    questions=_qa('Aix-en-Provence'))


# ================================================================== Bureau d'études externalisé (installateurs)
_q = [("Pourquoi externaliser plutôt qu'embaucher un dessinateur ?", "Un dessinateur salarié représente un salaire de 2 000 à 3 000 € par mois, charges en plus, souvent pour un profil peu expérimenté qu'il faut former à la cuisine professionnelle. Avec le Cabinet EXKI, vous travaillez avec des spécialistes expérimentés, à partir de 1 000 € HT par mois."),
      ("Les plans sont-ils à notre nom ?", "Oui. Les plans et documents sont livrés avec votre cartouche et vos coordonnées : pour votre client, c'est votre bureau d'études. Nous ne contactons pas vos clients sans votre accord."),
      ("Quels formats livrez-vous ?", "Les plans au format DWG (AutoCAD) et PDF, les tableaux de puissance et de fluides sous Excel, les vues 3D en images. Vous pouvez reprendre et modifier les fichiers."),
      ("En combien de temps ?", "Selon la taille du projet, de quelques jours pour un plan d'implantation à deux ou trois semaines pour un dossier d'exécution complet. Pour une réponse à un appel d'offres, nous calons le planning sur la date limite."),
      ("Comment est-ce facturé ?", "Par un abonnement annuel réglé chaque mois, à partir de 1 000 € HT par mois selon votre volume ; le contenu exact est fixé dans le contrat. Un dossier ponctuel peut aussi être réalisé sur devis.")]
_fh, _fs = faq(_q)
PAGES['services__bureau-etudes-externalise'] = dict(
    h1="Votre bureau d'études externalisé : plans, bilans de puissance, plans d'exécution",
    titre="Bureau d'études externalisé pour installateurs de cuisine professionnelle | Cabinet EXKI",
    description="Bureau d'études externalisé pour installateurs de cuisine professionnelle : plans d'implantation, bilans de puissance, plans d'exécution et vues 3D, livrés à votre nom. Abonnement à partir de 1 000 € HT par mois.",
    ariane="Bureau d'études externalisé", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/secteurs/installateurs-cuisine">Installateurs et BET</a> · Bureau d'études</p>
<h1>Votre bureau d'études externalisé : plans, bilans de puissance, plans d'exécution</h1>
<p>La plupart des installateurs n'ont pas de bureau d'études, ou un seul dessinateur débordé au moment des appels d'offres. Le Cabinet EXKI joue ce rôle pour vous : des spécialistes expérimentés de la cuisine professionnelle, pour moins cher qu'un poste salarié.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Demander un devis</a> <a href="#formules">Voir les formules</a></p></div>
<img src="/img/conception-plan-implantation.webp" alt="Plan d'implantation repéré d'une cuisine professionnelle" width="1407" height="695" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Pourquoi externaliser</h2></div>
<div class="grille">
<div class="carte"><h3>Moins cher qu'un poste salarié</h3><p>Un dessinateur salarié coûte 2 000 à 3 000 € de salaire par mois, charges en plus, souvent sans grande expérience. Notre abonnement démarre à 1 000 € HT par mois, sans logiciel de CAO à acheter ni formation à financer.</p></div>
<div class="carte"><h3>Une expertise du métier</h3><p>Nos plans sont faits par des gens qui connaissent la cuisine professionnelle : marche en avant, puissances, extraction, contraintes des fabricants.</p></div>
<div class="carte"><h3>De la capacité quand il le faut</h3><p>Pic d'appels d'offres, gros chantier, absence d'un collaborateur : vous absorbez la charge sans recruter.</p></div>
<div class="carte"><h3>Des dossiers qui gagnent</h3><p>Des plans clairs et des pièces techniques solides pèsent dans la note technique d'un appel d'offres et rassurent un maître d'ouvrage.</p></div>
</div></section>

<section id="prestations"><div class="titre-section"><h2>Ce que nous réalisons pour vous</h2></div>
<table class="modalites"><tbody>
<tr><th scope="row">Plans d'implantation</th><td>Plans 2D cotés et repérés, zonage, marche en avant, à partir du relevé ou des plans de l'architecte</td></tr>
<tr><th scope="row">Bilans de puissance</th><td>Puissances électriques par équipement et par zone, foisonnement, puissance à souscrire, besoins en gaz</td></tr>
<tr><th scope="row">Tableaux des fluides</th><td>Électricité, gaz, eau froide et chaude, évacuations, extraction et compensation, pour l'électricien, le plombier et le ventiliste</td></tr>
<tr><th scope="row">Plans d'exécution</th><td>Plans de réservations et d'attentes, plans de raccordement, détails de pose pour le chantier</td></tr>
<tr><th scope="row">Vues 3D</th><td>Rendus de l'aménagement pour convaincre le client ou valider avec les utilisateurs</td></tr>
<tr><th scope="row">Pièces d'appel d'offres</th><td>Plans, descriptifs et nomenclatures pour vos réponses aux marchés publics et privés</td></tr>
</tbody></table></section>

<section id="formules"><div class="titre-section"><h2>Les formules</h2></div>
<div class="grille">
<div class="carte"><h3>Abonnement annuel</h3><p class="niveaux__prix">À partir de 1 000 € HT par mois</p><p>Contrat d'un an réglé mensuellement, dimensionné sur votre volume de dossiers. Le nombre de plans et les conditions sont précisés dans le contrat.</p></div>
<div class="carte"><h3>Dossier ponctuel</h3><p class="niveaux__prix">Sur devis</p><p>Un plan d'implantation, un bilan de puissance, un dossier d'exécution ou les pièces d'un appel d'offres, chiffrés au dossier.</p></div>
</div></section>
<section><div class="titre-section"><h2>Comment ça marche</h2></div>
<ol class="etapes">
<li><h3>Vous nous envoyez le dossier</h3><p>Plans du local, relevé, liste du matériel envisagé, cahier des charges ou règlement de consultation.</p></li>
<li><h3>Nous chiffrons</h3><p>Devis au dossier et délai, calé sur votre date de remise ou de chantier.</p></li>
<li><h3>Nous réalisons</h3><p>Échanges avec votre chargé d'affaires pendant l'étude ; une version intermédiaire pour validation.</p></li>
<li><h3>Vous livrez à votre client</h3><p>Fichiers DWG, PDF et Excel à votre nom, modifiables par vos équipes.</p></li>
</ol></section>

<section><div class="titre-section"><h2>En toute discrétion</h2></div>
<p>Les documents portent votre cartouche et vos coordonnées. Pour votre client, c'est votre bureau d'études. Le Cabinet EXKI ne vend pas de matériel et ne démarche pas vos clients : nous travaillons pour vous, pas en concurrence avec vous.</p>
<p>Pour aller plus loin : <a href="/services/conception-cuisine-professionnelle">notre méthode de conception</a>, <a href="/services/marches-publics">les marchés publics</a> et la <a href="/services/formation-techniciens/chiffrage-maintenance">formation au chiffrage des contrats de maintenance</a>.</p></section>
{_fh}
"""))


# ================================================================== Audit par public
_q = [("Combien coûte un audit de cuisine ?", "Un diagnostic de deux heures sur site démarre à 490 € HT, avec un rapport synthétique et la liste des priorités. Un audit complet, avec rapport détaillé et plan d'action chiffré, démarre à 1 490 € HT."),
      ("Faut-il fermer pendant l'audit ?", "Non. Nous observons la cuisine en service, puis nous vérifions les locaux techniques et les groupes froids en dehors du coup de feu."),
      ("Que faire du rapport ?", "Il sert à décider : réparer ou remplacer, renégocier le contrat de maintenance, préparer un contrôle sanitaire, ou discuter le prix d'un fonds lors d'une reprise."),
      ("Vendez-vous le matériel recommandé ?", "Non. Les remplacements sont chiffrés à prix de marché ; vous achetez auprès du fournisseur de votre choix.")]
_fh, _fs = faq(_q)
PAGES['services__audit-equipements__restaurants'] = dict(
    h1="Audit de cuisine pour restaurants et hôtels",
    titre="Audit cuisine restaurant et hôtel : matériel, conformité, énergie | Cabinet EXKI",
    description="Audit de la cuisine d'un restaurant, d'une brasserie ou d'un hôtel : état du matériel, conformité, hygiène, consommation, organisation. Diagnostic à partir de 490 € HT, audit complet à partir de 1 490 € HT.",
    ariane="Audit restaurants et hôtels", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/secteurs/restauration-commerciale">Restaurants et hôtels</a> · Audit</p>
<h1>Audit de cuisine pour restaurants et hôtels</h1>
<p>Pannes à répétition, facture d'énergie qui grimpe, matériel fatigué, contrôle sanitaire qui approche : en une visite, nous faisons le point sur votre cuisine et vous disons quoi réparer, quoi remplacer et quoi garder, avec un budget.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Demander un diagnostic</a> <a href="#formules">Voir les formules</a></p></div>
<img src="/img/cuisson-inox.webp" alt="Ligne de cuisson inox d'un restaurant sous hotte" width="1000" height="750" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Quand faire auditer sa cuisine</h2></div>
<div class="grille">
<div class="carte"><h3>Les pannes se répètent</h3><p>Le même appareil revient en dépannage, ou chaque été le froid lâche : il faut trouver la cause plutôt que réparer au coup par coup.</p></div>
<div class="carte"><h3>Avant un contrôle sanitaire</h3><p>Joints, températures, lave-mains, état des surfaces : beaucoup d'écarts relevés par les inspecteurs viennent du matériel.</p></div>
<div class="carte"><h3>Avant d'investir</h3><p>Nouvelle carte, plus de couverts, appareil à remplacer : savoir ce qui peut encore servir évite des achats inutiles.</p></div>
<div class="carte"><h3>Avant de reprendre un fonds</h3><p>L'état réel du matériel et des installations pèse dans la négociation du prix.</p></div>
</div></section>

<section><div class="titre-section"><h2>Ce que nous vérifions</h2></div>
<ul class="colonnes">
<li>Froid : chambres, armoires, groupes, joints, températures</li><li>Cuisson : fours, pianos, friteuses, brûleurs, sécurités</li><li>Laverie : lave-vaisselle, adoucisseur, dosage</li>
<li>Extraction : hotte, filtres, conduit, compensation</li><li>Électricité et gaz : état apparent, protections, coupures</li><li>Hygiène : surfaces, lave-mains, marche en avant</li>
<li>Énergie : appareils qui tournent pour rien, horaires d'allumage</li><li>Maintenance : contrat, visites réalisées, factures de dépannage</li><li>Organisation : postes, circulations, adéquation à la carte</li>
</ul></section>

<section id="formules"><div class="titre-section"><h2>Les formules</h2></div>
<div class="grille">
<div class="carte"><h3>Diagnostic</h3><p class="niveaux__prix">À partir de 490 € HT</p><p>Visite de deux heures, rapport synthétique, liste des priorités et estimation budgétaire indicative.</p></div>
<div class="carte"><h3>Audit complet</h3><p class="niveaux__prix">À partir de 1 490 € HT</p><p>Audit de tout le matériel, rapport détaillé illustré, plan d'action chiffré, deux points de suivi.</p></div>
<div class="carte"><h3>Audit et accompagnement</h3><p class="niveaux__prix">À partir de 2 990 € HT</p><p>L'audit complet, puis la consultation des fournisseurs, le suivi des travaux et la réception.</p></div>
</div></section>

<section><div class="titre-section"><h2>Et ensuite</h2></div>
<p>Selon ce que l'audit révèle : <a href="/services/audit-equipements/evolution-cuisine">faire évoluer la cuisine</a>, <a href="/services/maintenance-technique">réorganiser la maintenance</a>, <a href="/services/audit-equipements/bilan-energetique">réduire la consommation</a> ou <a href="/services/formation-haccp">former l'équipe à l'hygiène</a>.</p></section>
{_fh}
"""))

_q = [("L'audit peut-il couvrir plusieurs cuisines ?", "Oui : cuisine centrale et satellites, groupe scolaire, plusieurs EHPAD d'un même gestionnaire. Le rapport compare les sites et consolide le plan d'investissement."),
      ("Le rapport est-il utilisable pour un marché public ?", "Oui. L'inventaire et les besoins identifiés servent de base au programme et au CCTP si les remplacements passent par un marché."),
      ("Combien coûte un audit en collectivité ?", "À partir de 2 990 € HT pour une cuisine avec plan pluriannuel ; devis selon le nombre de sites et d'équipements."),
      ("Intervenez-vous pendant le service ?", "Oui, sans perturber la production : observation en service, puis vérifications techniques aux heures creuses.")]
_fh, _fs = faq(_q)
PAGES['services__audit-equipements__collectivites'] = dict(
    h1="Audit des cuisines de collectivités : état du parc et plan d'investissement",
    titre="Audit cuisine collective : vétusté, conformité, plan pluriannuel | Cabinet EXKI",
    description="Audit des cuisines scolaires, hospitalières, d'EHPAD et des cuisines centrales : inventaire et vétusté du parc, conformité, consommation, plan pluriannuel d'investissement et préparation des marchés.",
    ariane="Audit collectivités", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/secteurs/restauration-collective">Collectivités</a> · Audit</p>
<h1>Audit des cuisines de collectivités : état du parc et plan d'investissement</h1>
<p>Une élue ou un directeur a besoin de savoir ce que valent les équipements de ses cuisines, ce qu'il faudra remplacer et quand, et combien inscrire au budget. L'audit répond à ces trois questions, avec des chiffres défendables.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de vos cuisines</a> <a href="#deroule">Voir le déroulé</a></p></div>
<img src="/img/porte-collectivites.webp" alt="Modélisation 3D d'une salle de restauration collective" width="1200" height="691" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Pour qui</h2></div>
<p>Communes et intercommunalités (cuisines scolaires, cuisines centrales), départements et régions pour les collèges et lycées, établissements de santé, EHPAD, restaurants administratifs et d'entreprise, sociétés de restauration collective.</p></section>

<section id="deroule"><div class="titre-section"><h2>Le déroulé</h2></div>
<ol class="etapes">
<li><h3>Inventaire</h3><p>Chaque équipement relevé : âge, état, historique de pannes, coût de maintenance, criticité pour la production.</p></li>
<li><h3>Conformité et usages</h3><p>Hygiène et marche en avant, refroidissement rapide, plats témoins, sécurité électrique et gaz, extraction, conditions de travail.</p></li>
<li><h3>Analyse</h3><p>Classement des équipements par urgence, consommation, coût sur la durée ; comparaison entre sites si plusieurs cuisines.</p></li>
<li><h3>Plan pluriannuel</h3><p>Remplacements répartis sur trois à cinq ans, chiffrés année par année, avec les procédures d'achat à prévoir.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Ce que vous recevez</h2></div>
<ul>
<li>L'inventaire complet du parc, réutilisable dans une GMAO.</li>
<li>Une fiche par équipement critique, avec photos et constats.</li>
<li>Les non-conformités classées par urgence.</li>
<li>Le plan pluriannuel d'investissement, présentable en commission ou en conseil.</li>
<li>Les recommandations sur le contrat de maintenance et l'organisation.</li>
</ul></section>

<section><div class="titre-section"><h2>Et ensuite</h2></div>
<div class="grille">
<a href="/services/marches-publics"><h3>Marchés publics</h3><p>CCTP neutres, analyse des offres, suivi d'exécution pour les remplacements.</p></a>
<a href="/services/audit-equipements/evolution-cuisine"><h3>Faire évoluer la cuisine</h3><p>Hausse du nombre de repas, liaison froide, mise aux normes.</p></a>
<a href="/services/digitalisation/gestion-gmao"><h3>GMAO</h3><p>Suivre la maintenance de toutes vos cuisines à partir de l'inventaire.</p></a>
</div></section>
{_fh}
"""))


# ================================================================== Conception cuisine centrale / collectivités
_q = [("Liaison chaude ou liaison froide ?", "Cela dépend du nombre de satellites, des distances, des horaires de livraison et des effectifs. La liaison froide découple production et service mais impose cellules de refroidissement, conditionnement et remise en température ; nous comparons les deux scénarios dans le programme."),
      ("Intervenez-vous avant l'architecte ?", "Idéalement oui : le programme fonctionnel fixe les surfaces, les flux et les besoins en fluides, que l'architecte intègre ensuite. Nous travaillons aussi avec une maîtrise d'œuvre déjà désignée."),
      ("Rédigez-vous le marché des équipements ?", "Oui. L'étude se prolonge par le CCTP, le bordereau de prix, l'analyse des offres et le suivi jusqu'à la réception."),
      ("Gardez-vous une cuisine en fonctionnement pendant les travaux ?", "C'est souvent la contrainte principale. Nous phasons les travaux ou prévoyons une solution provisoire pour que les repas continuent d'être servis.")]
_fh, _fs = faq(_q)
PAGES['services__conception-cuisine-professionnelle__cuisine-centrale'] = dict(
    h1="Conception de cuisine centrale et de cuisine collective",
    titre="Conception cuisine centrale et cuisine collective : programme, plans, marché | Cabinet EXKI",
    description="Conception de cuisines centrales, scolaires, hospitalières et d'EHPAD : programme fonctionnel, liaison chaude ou froide, zonage et marche en avant, plans, tableau des fluides, CCTP et suivi jusqu'à la réception.",
    ariane="Cuisine centrale et collective", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/secteurs/restauration-collective">Collectivités</a> · Conception</p>
<h1>Conception de cuisine centrale et de cuisine collective</h1>
<p>Construire, agrandir ou restructurer une cuisine qui produit des centaines ou des milliers de repas par jour : nous fixons le programme, dessinons l'implantation, chiffrons les équipements et préparons le marché, pour que la cuisine fonctionne dès le premier service et pour les vingt ans qui suivent.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a> <a href="#deroule">Voir le déroulé</a></p></div>
<img src="/img/conception-plan-zones.webp" alt="Plan de zonage d'une cuisine collective avec marche en avant" width="997" height="715" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Les projets que nous accompagnons</h2></div>
<div class="grille">
<div class="carte"><h3>Cuisine centrale</h3><p>Création ou extension d'une unité de production qui livre écoles, crèches, foyers ou portage à domicile.</p></div>
<div class="carte"><h3>Cuisine scolaire sur place</h3><p>Restructuration d'une cuisine de groupe scolaire, de collège ou de lycée, souvent pendant l'année scolaire.</p></div>
<div class="carte"><h3>Santé et EHPAD</h3><p>Textures modifiées, régimes, horaires décalés, distribution en chambre ou en salle à manger.</p></div>
<div class="carte"><h3>Restaurant administratif ou d'entreprise</h3><p>Self, distribution en îlots, laverie, gestion des pics de fréquentation.</p></div>
</div></section>

<section id="deroule"><div class="titre-section"><h2>Le déroulé</h2></div>
<ol class="etapes">
<li><h3>Programme fonctionnel</h3><p>Nombre de repas aujourd'hui et demain, mode de liaison, satellites, effectifs, horaires, contraintes du site, budget. Comparaison des scénarios si besoin.</p></li>
<li><h3>Zonage et implantation</h3><p>Réception, stockages, légumerie, préparations, cuisson, refroidissement, conditionnement, expédition, laverie, déchets : chaque zone dimensionnée et placée dans la marche en avant.</p></li>
<li><h3>Équipements et fluides</h3><p>Liste et spécifications du matériel, tableau des fluides (électricité, gaz, eau, évacuations, extraction, froid) pour l'architecte et les bureaux d'études.</p></li>
<li><h3>Marché et chantier</h3><p>CCTP et bordereau de prix, analyse des offres, réunions de chantier, essais, réception et levée des réserves.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Ce que la conception doit régler</h2></div>
<ul class="colonnes">
<li>Le refroidissement rapide et les volumes de cellules</li><li>Le conditionnement et l'allotissement par satellite</li><li>Les plats témoins et la traçabilité</li>
<li>Les allergènes et les régimes</li><li>La séparation du propre et du sale</li><li>Les quais et les horaires de livraison</li>
<li>La nettoyabilité des sols, murs et matériels</li><li>Les postes de travail et la pénibilité</li><li>L'accès au matériel pour la maintenance</li>
</ul>
<figure><img src="/img/conception-3d-vue-ensemble.webp" alt="Vue 3D d'ensemble d'une cuisine de production" width="1020" height="763" loading="lazy" decoding="async"><figcaption>Vue 3D d'ensemble utilisée pour faire valider l'implantation par les équipes de cuisine.</figcaption></figure></section>

<section><div class="titre-section"><h2>À lire aussi</h2></div>
<div class="grille">
<a href="/services/audit-equipements/collectivites"><h3>Audit des cuisines</h3><p>Partir de l'état réel du parc existant avant de concevoir.</p></a>
<a href="/services/marches-publics"><h3>Accompagnement pour la création de marché</h3><p>CCTP neutres, analyse des offres, suivi d'exécution.</p></a>
<a href="/actualites/conception-cuisine-centrale-erreurs"><h3>Les erreurs de conception d'une cuisine centrale</h3><p>Ce que nous voyons le plus souvent sur les projets.</p></a>
</div></section>
{_fh}
"""))


# ================================================================== Conception restaurants et hôtels
_q = [("Combien coûte une étude de conception ?", "Le devis dépend de la surface, du nombre de zones et de la mission (plans seuls ou suivi jusqu'à l'ouverture). Il est établi après une visite ou l'envoi des plans du local."),
      ("Pouvez-vous partir d'un local existant ?", "Oui, c'est le cas le plus fréquent : nous relevons le local, ses arrivées et ses évacuations, puis implantons la cuisine dans ces contraintes."),
      ("Vendez-vous le matériel ?", "Non. Nous spécifions le matériel et vous l'achetez auprès du fournisseur de votre choix ; nous pouvons analyser les devis."),
      ("Travaillez-vous avec mon architecte ?", "Oui. Nous lui fournissons les plans d'implantation et le tableau des fluides pour qu'il les intègre au projet.")]
_fh, _fs = faq(_q)
PAGES['services__conception-cuisine-professionnelle__restaurants'] = dict(
    h1="Conception de cuisine pour restaurants et hôtels",
    titre="Conception cuisine restaurant et hôtel : implantation, plans 2D et 3D | Cabinet EXKI",
    description="Conception de la cuisine d'un restaurant, d'une brasserie ou d'un hôtel : implantation à partir de la carte, plans 2D et 3D, choix du matériel, tableau des fluides, suivi des travaux jusqu'au premier service.",
    ariane="Conception restaurants et hôtels", schemas=[_fs],
    html=compact(f"""
<section class="ouv-deux"><div><p class="contexte"><a href="/secteurs/restauration-commerciale">Restaurants et hôtels</a> · Conception</p>
<h1>Conception de cuisine pour restaurants et hôtels</h1>
<p>En restauration commerciale, chaque mètre carré coûte et chaque pas compte au coup de feu. Nous dessinons votre cuisine à partir de votre carte et de votre façon de travailler, choisissons le matériel juste nécessaire et suivons les travaux jusqu'au premier service.</p>
<p class="ouv-actions"><a class="action" href="/nous-contacter">Parler de votre projet</a> <a href="#deroule">Voir le déroulé</a></p></div>
<img src="/img/realisation-corner-cuisson.webp" alt="Rendu 3D d'un corner de cuisson vitré avec rôtissoire" width="1448" height="1086" fetchpriority="high"></section>

<section><div class="titre-section"><h2>Les projets que nous accompagnons</h2></div>
<div class="grille">
<div class="carte"><h3>Ouverture</h3><p>Un local nu ou une ancienne boutique à transformer en restaurant.</p></div>
<div class="carte"><h3>Nouvelle carte, nouveau concept</h3><p>La cuisine doit suivre : nouveaux postes, autres appareils, autre organisation.</p></div>
<div class="carte"><h3>Hôtel</h3><p>Cuisine principale, petit-déjeuner, banquets, room service et bar à articuler.</p></div>
<div class="carte"><h3>Cuisine en salle</h3><p>Corners de cuisson, buffets, comptoirs et cuisines ouvertes, visibles des clients.</p></div>
</div></section>

<section id="deroule"><div class="titre-section"><h2>Le déroulé</h2></div>
<ol class="etapes">
<li><h3>La carte et le service</h3><p>Plats, couverts, rythme du service, nombre de cuisiniers : tout part de là.</p></li>
<li><h3>Implantation</h3><p>Postes placés pour limiter les déplacements, marche en avant, plonge et réserves ; plans 2D cotés.</p></li>
<li><h3>Validation en 3D</h3><p>Le chef voit sa cuisine avant les travaux et la corrige tant qu'elle n'existe que sur plan.</p></li>
<li><h3>Matériel et travaux</h3><p>Liste du matériel, tableau des fluides, analyse des devis, suivi du chantier et réception.</p></li>
</ol></section>

<section><div class="titre-section"><h2>Ce que la conception doit régler</h2></div>
<ul class="colonnes">
<li>La place de chaque poste au coup de feu</li><li>La capacité du froid et des réserves</li><li>La puissance électrique disponible</li>
<li>L'extraction et la compensation</li><li>La plonge et le retour de vaisselle</li><li>Les livraisons et les déchets</li>
<li>Les règles d'hygiène et le contrôle sanitaire</li><li>L'entretien et l'accès au matériel</li><li>Le budget, appareil par appareil</li>
</ul></section>

<section><div class="titre-section"><h2>À lire aussi</h2></div>
<div class="grille">
<a href="/services/audit-equipements/restaurants"><h3>Audit de cuisine</h3><p>Faire le point sur le matériel existant avant de concevoir.</p></a>
<a href="/services/audit-equipements/starter-pack"><h3>Ouvrir un restaurant</h3><p>L'accompagnement complet jusqu'au premier service.</p></a>
<a href="/services/audit-equipements/evolution-cuisine"><h3>Faire évoluer la cuisine</h3><p>Plus de couverts, nouvelle carte, mise aux normes.</p></a>
</div></section>
{_fh}
"""))


def main():
    choix = sys.argv[1:] or list(PAGES)
    for slug in choix:
        d = PAGES[slug]
        f = RACINE / f'{slug}.json'
        p = json.loads(f.read_text()) if f.exists() else {'chemin': '/' + slug.replace('__', '/'), 'famille': 'service'}
        for k in ('h1', 'titre', 'description', 'html', 'schemas', 'ariane'):
            if k in d:
                p[k] = d[k]
        p['redige'] = True
        f.write_text(json.dumps(p, ensure_ascii=False, indent=1))
        print('ok', slug)


if __name__ == '__main__':
    main()
