// Formulaire de contact — fonctionne sans JavaScript (POST classique),
// le script /assets/form.js l'améliore (envoi sans rechargement, messages d'erreur).

const TXT = {
  fr: {
    titre: 'Votre demande', nom: 'Nom et prénom', societe: 'Établissement ou société', email: 'E-mail', tel: 'Téléphone',
    sujet: 'Votre besoin', sujets: ['Audit d’équipements', 'Conception de cuisine', 'Formation', 'Marchés publics / CCTP', 'Digitalisation', 'Autre demande'],
    message: 'Votre projet en quelques lignes', rgpd: 'J’accepte que mes coordonnées soient utilisées pour répondre à ma demande. Voir la <a href="/politique-confidentialite">politique de confidentialité</a>.',
    envoyer: 'Envoyer la demande', facultatif: 'facultatif',
  },
  en: {
    titre: 'Your enquiry', nom: 'Full name', societe: 'Company or establishment', email: 'Email', tel: 'Phone',
    sujet: 'What do you need?', sujets: ['Equipment audit', 'Kitchen design', 'Training', 'Public tenders', 'Digital tools', 'Other'],
    message: 'Your project in a few lines', rgpd: 'I agree that my details may be used to answer my enquiry. See the <a href="/politique-confidentialite">privacy policy</a>.',
    envoyer: 'Send enquiry', facultatif: 'optional',
  },
};

export function formulaire(langue = 'fr') {
  const t = TXT[langue];
  return `<form class="formulaire" method="post" action="/api/contact" data-langue="${langue}">
  <h2>${t.titre}</h2>
  <p class="formulaire__champ"><label for="f-nom">${t.nom}</label><input id="f-nom" name="nom" autocomplete="name" required maxlength="120"></p>
  <p class="formulaire__champ"><label for="f-societe">${t.societe} <span>(${t.facultatif})</span></label><input id="f-societe" name="societe" autocomplete="organization" maxlength="160"></p>
  <p class="formulaire__champ"><label for="f-email">${t.email}</label><input id="f-email" name="email" type="email" autocomplete="email" required maxlength="160"></p>
  <p class="formulaire__champ"><label for="f-tel">${t.tel} <span>(${t.facultatif})</span></label><input id="f-tel" name="telephone" type="tel" autocomplete="tel" maxlength="40"></p>
  <p class="formulaire__champ"><label for="f-sujet">${t.sujet}</label><select id="f-sujet" name="sujet">${t.sujets.map((s) => `<option>${s}</option>`).join('')}</select></p>
  <p class="formulaire__champ"><label for="f-message">${t.message}</label><textarea id="f-message" name="message" rows="6" required maxlength="5000"></textarea></p>
  <p class="formulaire__piege" aria-hidden="true"><label for="f-site">Site web</label><input id="f-site" name="site" tabindex="-1" autocomplete="off"></p>
  <input type="hidden" name="langue" value="${langue}">
  <p class="formulaire__case"><input id="f-rgpd" name="rgpd" type="checkbox" required value="oui"><label for="f-rgpd">${t.rgpd}</label></p>
  <p><button class="action" type="submit">${t.envoyer}</button></p>
  <p class="formulaire__retour" role="status" aria-live="polite"></p>
</form>
<script src="/assets/form.js" defer></script>`;
}
