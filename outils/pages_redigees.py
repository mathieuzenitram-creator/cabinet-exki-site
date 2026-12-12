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
<a href="/services/formation-haccp"><h3>HACCP et hygiène alimentaire</h3><p>Pour les équipes de cuisine : hygiène de base, méthode HACCP, plan de maîtrise sanitaire, allergènes, traçabilité, jusqu'à la formation de formateurs internes. Modules de 1 à 3 jours.</p></a>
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
               ("Tarif", "4 000 € HT le module complet ; 1 000 € HT par sous-module d'une journée"),
               ("Évaluation", "QCM avant et après, exercices de diagnostic sur équipement"), ("Validation", "Attestation de fin de formation")],
    apres="Ce module ne délivre pas l'attestation d'aptitude à la manipulation des fluides frigorigènes, qui passe par un examen auprès d'un organisme évaluateur certifié. Il se complète avec les modules cuisson et laverie pour former un technicien polyvalent.",
    liens=[("/services/formation-techniciens/module-cuisson", "Module cuisson"), ("/services/formation-techniciens/module-laverie", "Module laverie"),
           ("/services/formation-techniciens/module-buanderie", "Module buanderie"), ("/services/formation-techniciens/conformite-electrique", "Conformité électrique")],
    questions=[("Peut-on suivre une seule journée ?", "Oui. Les quatre journées peuvent être prises séparément, à 1 000 € HT chacune, par exemple pour un technicien qui maîtrise déjà le groupe logé mais pas les chambres froides."),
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
               ("Tarif", "1 000 € HT le module"), ("Évaluation", "QCM avant et après, exercices sur site"), ("Validation", "Attestation de fin de formation")],
    apres="Le module fait partie du parcours maintenance multi-technique en onze modules. Il se combine utilement avec la ventilation et la thermique, qui partagent les mêmes principes.",
    liens=[("/services/formation-maintenance/electricite-appliquee", "Électricité appliquée"), ("/services/formation-maintenance/ventilation-extraction", "Ventilation et extraction"),
           ("/services/formation-maintenance/thermique-chauffage", "Thermique et chauffage"), ("/services/formation-techniciens/module-froid", "Module froid pour techniciens")],
    questions=[("Un agent formé peut-il manipuler les fluides ?", "Non. Toute intervention sur le circuit qui nécessite de manipuler le fluide est réservée aux personnes titulaires de l'attestation d'aptitude, dans une entreprise titulaire de l'attestation de capacité. La formation apprend à entretenir et à signaler."),
               ("Quelle différence avec le module froid pour techniciens ?", "Le module technicien (4 jours) forme au diagnostic et au dépannage des équipements de cuisine. Celui-ci (2 jours) forme à l'entretien de premier niveau et à la surveillance."),
               ("Peut-on regrouper plusieurs modules ?", "Oui. Les modules du parcours se combinent selon les installations de votre établissement ; nous construisons le programme avec vous.")])

fiche('services__formation-haccp__hygiene-alimentaire',
    retour='/services/formation-haccp', retour_lib='Formations HACCP', contexte='2 jours · 14 heures',
    h1="Hygiène alimentaire en restauration : la formation de base en 14 heures",
    titre="Formation hygiène alimentaire 14 heures restauration | Cabinet EXKI",
    description="Deux jours pour comprendre les dangers microbiologiques et appliquer les bonnes pratiques d'hygiène en cuisine : contaminations, températures, marche en avant, réception, stockage, nettoyage.",
    chapeau="La formation de base pour toute personne qui manipule des denrées en cuisine professionnelle : comprendre d'où viennent les contaminations et appliquer, au poste de travail, les gestes qui les évitent.",
    image=('service-formation-haccp.webp', 1600, 900), image_alt="Formation à l'hygiène alimentaire en cuisine professionnelle",
    pour_qui="Cuisiniers, commis, plongeurs, personnel de distribution, créateurs et repreneurs de restaurants. En restauration commerciale, au moins une personne de l'établissement doit avoir suivi une formation en hygiène alimentaire de 14 heures.",
    prerequis="aucun.",
    objectifs=["expliquer comment les micro-organismes se développent et contaminent les aliments", "distinguer dangers biologiques, physiques, chimiques et allergènes",
               "respecter les températures de conservation, de cuisson, de refroidissement et de remise en température", "appliquer la marche en avant et les règles de réception et de stockage",
               "tenir les enregistrements attendus lors d'un contrôle"],
    programme=[("Jour 1 · Comprendre les dangers", ["Micro-organismes en cuisine : conditions de développement", "Contaminations physiques, chimiques, biologiques ; allergènes", "Toxi-infections alimentaires collectives : causes et conséquences", "Températures et multiplication bactérienne"]),
               ("Jour 2 · Les bonnes pratiques au poste", ["Hygiène du personnel : tenue, lavage des mains, état de santé", "Marche en avant, séparation propre et sale", "Réception, stockage, étiquetage, traçabilité", "Nettoyage, déchets, nuisibles ; ce que vérifie l'inspecteur"])],
    methode="<p>Les exemples viennent de la cuisine des participants : quand la formation a lieu sur site, une partie de la seconde journée se passe en cuisine pour repérer les points à corriger. Les supports peuvent être adaptés aux équipes qui maîtrisent mal l'écrit.</p>",
    modalites=[("Durée", "2 jours, soit 14 heures"), ("Participants", "12 au maximum"), ("Lieu", "Dans votre établissement ou en salle"),
               ("Tarif", "490 € HT"), ("Évaluation", "QCM avant et après"), ("Validation", "Attestation de formation en hygiène alimentaire")],
    apres="Pour aller plus loin : la méthode HACCP en sept principes, puis le plan de maîtrise sanitaire, pour les responsables qui doivent écrire et faire vivre les procédures.",
    liens=[("/services/formation-haccp/methode-haccp-7-principes", "Méthode HACCP en 7 principes"), ("/services/formation-haccp/plan-maitrise-sanitaire", "Plan de maîtrise sanitaire"),
           ("/services/formation-haccp/gestion-allergenes", "Gestion des allergènes"), ("/services/formation-haccp/nettoyage-desinfection", "Nettoyage et désinfection")],
    questions=[("Cette formation est-elle obligatoire ?", "En restauration commerciale, au moins une personne de l'établissement doit justifier d'une formation en hygiène alimentaire de 14 heures (décret n° 2011-731). En restauration collective, la formation du personnel aux bonnes pratiques est exigée par le règlement (CE) n° 852/2004, sans durée fixée."),
               ("Qui doit la suivre ?", "Le texte impose une personne formée par établissement ; en pratique, former toute l'équipe de production évite qu'une absence laisse la cuisine sans personne formée et améliore les résultats des contrôles."),
               ("Peut-elle être financée ?", "Oui, par l'OPCO de l'entreprise. Pour un créateur qui n'a pas encore de salariés, d'autres financements peuvent exister selon le statut : nous vous orientons au moment du devis.")])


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
