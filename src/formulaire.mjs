// Formulaire de contact — fonctionne sans JavaScript (POST classique),
// le script /assets/form.js l'améliore (envoi sans rechargement, messages d'erreur).

const TXT = {
  fr: {
    titre: 'Votre demande', nom: 'Nom et prénom', societe: 'Établissement ou société', email: 'E-mail', tel: 'Téléphone',
    profil: 'Vous êtes', profils: [['installateurs', 'Installateur ou bureau d’études'], ['chr', 'Restaurant, hôtel ou traiteur'], ['collectivites', 'Collectivité ou établissement public'], ['autre', 'Autre']],
    sujet: 'Votre besoin', sujets: ['Audit de cuisine', 'Conception de cuisine', 'Bureau d’études externalisé', 'Formation', 'Création de marché public', 'Maintenance', 'GMAO ou logiciel SAV', 'Autre demande'],
    message: 'Votre projet en quelques lignes', aide: 'Type d’établissement, nombre de couverts ou de repas, équipements concernés, délai souhaité…', rgpd: 'J’accepte que mes coordonnées soient utilisées pour répondre à ma demande. Voir la <a href="/politique-confidentialite">politique de confidentialité</a>.',
    envoyer: 'Envoyer la demande', facultatif: 'facultatif',
  },
  en: {
    titre: 'Your enquiry', nom: 'Full name', societe: 'Company or establishment', email: 'Email', tel: 'Phone',
    profil: 'You are', profils: [['installateurs', 'Installer or design office'], ['chr', 'Restaurant, hotel or caterer'], ['collectivites', 'Public body or institution'], ['autre', 'Other']],
    sujet: 'What do you need?', sujets: ['Kitchen audit', 'Kitchen design', 'Outsourced design office', 'Training', 'Public tender', 'Maintenance', 'CMMS or service software', 'Other'],
    message: 'Your project in a few lines', aide: 'Type of establishment, covers or meals per day, equipment concerned, timing…', rgpd: 'I agree that my details may be used to answer my enquiry. See the <a href="/politique-confidentialite">privacy policy</a>.',
    envoyer: 'Send enquiry', facultatif: 'optional',
  },
};

export function formulaire(langue = 'fr') {
  const t = TXT[langue];
  return `<form class="formulaire" method="post" action="/api/contact" data-langue="${langue}">
  <h2>${t.titre}</h2>
  <p class="formulaire__champ"><label for="f-profil">${t.profil}</label><select id="f-profil" name="profil">${t.profils.map(([v, l]) => `<option value="${v}">${l}</option>`).join('')}</select></p>
  <p class="formulaire__champ"><label for="f-sujet">${t.sujet}</label><select id="f-sujet" name="sujet">${t.sujets.map((s) => `<option>${s}</option>`).join('')}</select></p>
  <p class="formulaire__champ"><label for="f-nom">${t.nom}</label><input id="f-nom" name="nom" autocomplete="name" required maxlength="120"></p>
  <p class="formulaire__champ"><label for="f-societe">${t.societe} <span>(${t.facultatif})</span></label><input id="f-societe" name="societe" autocomplete="organization" maxlength="160"></p>
  <p class="formulaire__champ"><label for="f-email">${t.email}</label><input id="f-email" name="email" type="email" autocomplete="email" required maxlength="160"></p>
  <p class="formulaire__champ"><label for="f-tel">${t.tel} <span>(${t.facultatif})</span></label><input id="f-tel" name="telephone" type="tel" autocomplete="tel" maxlength="40"></p>
  <p class="formulaire__champ"><label for="f-message">${t.message}</label><textarea id="f-message" name="message" rows="6" required maxlength="5000" placeholder="${t.aide}"></textarea></p>
  <p class="formulaire__piege" aria-hidden="true"><label for="f-site">Site web</label><input id="f-site" name="site" tabindex="-1" autocomplete="off"></p>
  <input type="hidden" name="langue" value="${langue}">
  <p class="formulaire__case"><input id="f-rgpd" name="rgpd" type="checkbox" required value="oui"><label for="f-rgpd">${t.rgpd}</label></p>
  <p><button class="action" type="submit">${t.envoyer}</button></p>
  <p class="formulaire__retour" role="status" aria-live="polite"></p>
</form>
<script src="/assets/form.js" defer></script>`;
}
