// Formulaire de contact : envoi sans rechargement, avec le jeton anti-spam
// délivré par /api/contact (voir lib/antispam.mjs). Sans JavaScript, le
// formulaire part en POST classique et le serveur redirige vers la page de remerciement.
(() => {
  const form = document.querySelector('form.formulaire');
  if (!form) return;
  const en = form.dataset.langue === 'en';
  const retour = form.querySelector('.formulaire__retour');
  const bouton = form.querySelector('button[type=submit]');
  // Préremplissage depuis le lien : ?profil=chr|collectivites|installateurs
  try {
    const profil = new URLSearchParams(location.search).get('profil');
    const champ = form.querySelector('[name=profil]');
    if (champ && profil && [...champ.options].some((o) => o.value === profil)) champ.value = profil;
  } catch (e) { /* rien */ }
  let jeton = null, demande = null;
  const chercherJeton = () => {
    if (jeton) return Promise.resolve(jeton);
    if (!demande) demande = fetch('/api/contact', { headers: { Accept: 'application/json' } })
      .then((r) => r.json()).then((j) => { jeton = j.jeton || null; demande = null; return jeton; })
      .catch(() => { demande = null; return null; });
    return demande;
  };
  form.addEventListener('input', chercherJeton, { once: true });
  const patienter = (ms) => new Promise((r) => setTimeout(r, ms));

  async function envoyer(essai) {
    const donnees = Object.fromEntries(new FormData(form));
    donnees.jeton = (await chercherJeton()) || '';
    jeton = null; // à usage unique
    const r = await fetch(form.action, {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(donnees),
    });
    const j = await r.json().catch(() => ({}));
    if (r.status === 429 && j.code === 'trop_vite' && essai < 2) { await patienter(Math.min(j.attendreMs || 1500, 3000)); return envoyer(essai + 1); }
    if (/^jeton_/.test(j.code || '') && essai < 2) return envoyer(essai + 1);
    if (!r.ok) throw new Error(j.erreur || '');
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    bouton.disabled = true;
    retour.textContent = en ? 'Sending…' : 'Envoi en cours…';
    try {
      await envoyer(0);
      form.reset();
      retour.textContent = en ? 'Thank you, your enquiry has been sent. We will reply within one working day.' : 'Merci, votre demande est envoyée. Nous revenons vers vous sous un jour ouvré.';
    } catch (err) {
      retour.textContent = err.message || (en ? 'Sending failed. Please email us directly.' : 'L’envoi n’a pas abouti. Écrivez-nous directement par e-mail.');
    } finally {
      bouton.disabled = false;
    }
  });
})();
