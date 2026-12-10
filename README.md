# Site cabinet-exki.com

Site vitrine de **Cabinet EXKI** — conseil, audit et formation pour les acteurs de la restauration.

Site **100 % statique** (HTML/CSS), généré par un script Node sans aucune dépendance, hébergé
sur **Vercel**. Même méthode que sodilame.com : le code de ce dépôt est la totalité du site.

Il remplace la partie vitrine du projet Lovable (dépôt `cabinet-exki`). Chaque page a désormais
son propre HTML côté serveur : titre, description, URL canonique, données structurées et fil
d'Ariane, ce que le site Lovable ne fournissait qu'après exécution du JavaScript.

---

## Organisation

| Dossier / fichier | Rôle |
|---|---|
| `data/site.mjs` | coordonnées, agences, menus, pied de page |
| `data/pages/*.json` | contenu des 140 pages françaises (repris du site Lovable) |
| `data/en/*.json` | les 6 pages anglaises (accueil, 3 pôles, cabinet, contact) |
| `data/seo-complements.json` | titres et descriptions écrits pour les pages qui n'en avaient pas |
| `data/retraits.mjs` | contenus volontairement non repris — **à lire** |
| `data/videos.json` | vidéos YouTube des pages label qualité et formation |
| `src/layout.mjs` | gabarit commun : `<head>`, en-tête, pied de page, Schema.org |
| `src/formulaire.mjs` | formulaire de contact |
| `static/` | feuille de style, police, images, icônes |
| `build.mjs` | génère le dossier `public/` |
| `check.mjs` | vérifie liens internes, titres, descriptions, H1 uniques |
| `api/contact.js` + `lib/antispam.mjs` | envoi du formulaire par e-mail (Resend), protection anti-spam de SODILAME |
| `outils/redirections.mjs` | génère `vercel.json` (301 des anciennes URL) |
| `outils/migration/` | scripts qui ont extrait le contenu du site Lovable, conservés pour mémoire |

## Travailler en local

```bash
node build.mjs          # génère public/
node check.mjs          # contrôle les liens et les balises SEO
npx serve public        # aperçu sur http://localhost:3000
```

Modifier un texte : éditer le fichier de la page dans `data/pages/`, relancer `node build.mjs`.
Après un ajout de page anglaise ou un retrait : `node outils/redirections.mjs`.

---

## Mise en ligne sur Vercel — la première fois

### 1. Importer le dépôt

1. [vercel.com](https://vercel.com) → **Add New… → Project** → dépôt `cabinet-exki-site` → **Import**.
2. Vercel lit `vercel.json`. Ne rien changer : Framework `Other`, Build `node build.mjs`, Output `public`.
3. **Deploy**. Le site est en ligne sur une adresse `cabinet-exki-site-xxxx.vercel.app` : la relire
   entièrement **avant** de toucher au domaine.

### 2. Variables d'environnement (formulaire de contact)

**Settings → Environment Variables**, cocher Production, Preview et Development :

| Nom | Valeur |
|---|---|
| `RESEND_API_KEY` | clé Resend (`re_…`) — **la seule variable indispensable** |
| `MAIL_DESTINATION` | facultatif — par défaut `e.portier@cabinet-exki.com` (plusieurs adresses : séparées par des virgules) |
| `MAIL_EXPEDITEUR` | facultatif — par défaut `Cabinet EXKI <site@cabinet-exki.com>` |
| `FORM_SECRET` | facultatif — sans elle, les jetons anti-spam sont signés avec la clé Resend |

Le domaine `cabinet-exki.com` doit être vérifié dans Resend (enregistrements SPF/DKIM chez le
registrar). Sans ces variables, le site fonctionne mais le formulaire répond « indisponible ».

### 3. Garder les outils Lovable en service — AVANT de basculer le domaine

L'espace client installateurs, TechAcademy, les QCM et le back-office restent sur Lovable pour
l'instant. Le nouveau site redirige leurs adresses vers **`app.cabinet-exki.com`** :

1. Dans Lovable : **Project → Settings → Domains → Connect Domain** → `app.cabinet-exki.com`.
2. Créer chez le registrar l'enregistrement demandé par Lovable pour ce sous-domaine.
3. Vérifier que `https://app.cabinet-exki.com/techacademy/login` répond.

Si cette étape est oubliée, les liens d'invitation TechAcademy et l'espace client cesseront de
fonctionner au moment de la bascule.

### 4. Brancher le domaine cabinet-exki.com

1. Vercel : **Settings → Domains → Add** → `cabinet-exki.com` (accepter aussi `www`).
2. Choisir `cabinet-exki.com` **sans www** comme domaine principal : c'est l'URL canonique
   déclarée dans toutes les pages et dans le sitemap.
3. Recopier **les valeurs affichées par Vercel** (A et CNAME, propres à chaque projet) chez le
   registrar, à la place des enregistrements qui pointent vers Lovable.
4. Dans Lovable, retirer `cabinet-exki.com` des domaines du projet (garder `app.`).

### 5. Après la bascule

1. Google Search Console : soumettre `https://cabinet-exki.com/sitemap.xml`.
2. Bing Webmaster Tools : le fichier `BingSiteAuth.xml` est conservé.
3. Vérifier quelques anciennes URL : `/en/services/formation-haccp` → page française,
   `/ru/...` → page française, `/references/brasserie-express` → `/references`.

---

## Choix éditoriaux à valider

Voir `data/retraits.mjs` : les références clients et témoignages fictifs du site Lovable n'ont
pas été repris. Les chiffres clés affichés sur les pages (audits réalisés, techniciens formés,
taux de satisfaction) sont repris tels quels mais **se contredisent d'une page à l'autre** — à
harmoniser avec des chiffres vérifiables.
