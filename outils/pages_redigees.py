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
