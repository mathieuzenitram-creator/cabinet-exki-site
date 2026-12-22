// ---------------------------------------------------------------------------
// Fonction serverless Vercel — formulaire de contact de cabinet-exki.com
//
//   GET  /api/contact      → délivre le jeton exigé à l'envoi (anti-spam)
//   POST /api/contact      → valide, filtre, puis transmet la demande par e-mail
//
// Variables d'environnement (Vercel → Settings → Environment Variables) :
//   RESEND_API_KEY    clé API Resend                         — obligatoire
//   MAIL_DESTINATION  qui reçoit les demandes                 — e.portier@cabinet-exki.com
//   MAIL_EXPEDITEUR   expéditeur sur un domaine vérifié Resend — Cabinet EXKI <site@cabinet-exki.com>
//   FORM_SECRET       clé de signature des jetons (≥ 16 caractères, recommandé)
//
// La protection anti-spam est documentée dans lib/antispam.mjs.
// Sans JavaScript, le formulaire est posté en x-www-form-urlencoded : on
// accepte ce cas et on redirige vers /nous-contacter/merci.
// ---------------------------------------------------------------------------
import {
  delivrerJeton, verifierJeton, origineAcceptee, limiteur, ipDe, analyser, surUneLigne, TEL, EMAIL,
} from '../lib/antispam.mjs';

const DESTINATION = process.env.MAIL_DESTINATION || EMAIL;
const EXPEDITEUR = process.env.MAIL_EXPEDITEUR || 'Cabinet EXKI <site@cabinet-exki.com>';

const SUJETS = [
  'Audit de cuisine', 'Bureau d’études externalisé', 'Création de marché public', 'Maintenance', 'GMAO ou logiciel SAV',
  'Kitchen audit', 'Outsourced design office', 'Public tender', 'CMMS or service software',
  'Audit d’équipements', 'Conception de cuisine', 'Formation', 'Marchés publics / CCTP', 'Digitalisation', 'Autre demande',
  'Equipment audit', 'Kitchen design', 'Training', 'Public tenders', 'Digital tools', 'Other',
];

const PROFILS = {
  installateurs: 'Installateur / bureau d’études', chr: 'Restaurant / hôtel / traiteur', collectivites: 'Collectivité / établissement public', autre: 'Autre',
};

const tropDEnvois = limiteur(10 * 60 * 1000, 5);
const tropDeJetons = limiteur(10 * 60 * 1000, 30);
const tropPourCetteAdresse = limiteur(60 * 60 * 1000, 4);
const plafondInstance = limiteur(60 * 60 * 1000, 40);

const echapper = (s = '') => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const nettoyer = (s = '', max = 2000) => String(s ?? '').replace(/\r?\n/g, '\n').trim().slice(0, max);

const envoyerResend = (charge) => fetch('https://api.resend.com/emails', {
  method: 'POST',
  headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
  body: JSON.stringify(charge),
});

async function lireCorps(req) {
  let c = req.body;
  if (typeof c === 'string') {
    try { c = JSON.parse(c); } catch { c = Object.fromEntries(new URLSearchParams(c)); }
  }
  return c || {};
}

export default async function handler(req, res) {
  if (req.method === 'GET') {
    if (tropDeJetons(ipDe(req))) return res.status(429).json({ erreur: 'Trop de requêtes.' });
    res.setHeader('Cache-Control', 'no-store');
    return res.status(200).json({ jeton: delivrerJeton() });
  }
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'GET, POST');
    return res.status(405).json({ erreur: 'Méthode non autorisée.' });
  }

  const ip = ipDe(req);
  const corps = await lireCorps(req);
  const json = String(req.headers['content-type'] || '').includes('application/json');
  const en = corps.langue === 'en';
  const tel = en ? '+33 6 41 83 02 78' : TEL;
  const reponse = (statut, erreur, extra = {}) => {
    if (!json) {
      // Formulaire envoyé sans JavaScript
      if (statut === 200) { res.setHeader('Location', en ? '/en/nous-contacter?envoye=1' : '/nous-contacter/merci'); return res.status(303).end(); }
      res.setHeader('Content-Type', 'text/plain; charset=utf-8');
      return res.status(statut).send(`${erreur}\n\n${en ? 'Back' : 'Retour'} : https://cabinet-exki.com/nous-contacter`);
    }
    return res.status(statut).json(statut === 200 ? { ok: true } : { erreur, ...extra });
  };

  // Origine : un robot qui poste directement n'en a pas. On lui répond « ok ».
  if (!origineAcceptee(req)) {
    console.warn('[antispam] origine refusée', { ip, origine: req.headers.origin || req.headers.referer || '(aucune)' });
    return reponse(200);
  }

  // Jeton : exigé pour les envois faits par le script de la page.
  if (json) {
    const j = verifierJeton(corps.jeton);
    if (!j.ok) {
      if (j.code === 'trop_vite') return res.status(429).json({ erreur: j.message, code: j.code, attendreMs: j.attendreMs });
      console.warn('[antispam] jeton refusé', { ip, code: j.code });
      if (j.code === 'jeton_absent') return reponse(200);
      return res.status(403).json({ erreur: j.message, code: j.code });
    }
  }

  if (tropDEnvois(ip)) return reponse(429, en ? `Too many requests. Please call ${tel}.` : `Trop de demandes envoyées. Merci d'appeler le ${tel}.`);
  if (nettoyer(corps.site)) { console.warn('[antispam] piège rempli', { ip }); return reponse(200); }

  const nom = nettoyer(corps.nom, 120);
  const societe = nettoyer(corps.societe, 160);
  const email = nettoyer(corps.email, 160);
  const telephone = nettoyer(corps.telephone, 40);
  const sujet = nettoyer(corps.sujet, 120);
  const profil = PROFILS[nettoyer(corps.profil, 20)] || '';
  const message = nettoyer(corps.message, 5000);

  const manquants = [];
  if (!nom) manquants.push(en ? 'name' : 'nom');
  if (!email || !/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(email)) manquants.push(en ? 'valid email' : 'e-mail valide');
  if (!message) manquants.push(en ? 'message' : 'message');
  if (!corps.rgpd) manquants.push(en ? 'consent to the privacy policy' : 'acceptation de la politique de confidentialité');
  if (manquants.length) return reponse(400, `${en ? 'Please fill in' : 'Merci de renseigner'} : ${manquants.join(', ')}.`);

  if (tropPourCetteAdresse(email.toLowerCase())) return reponse(429, en ? `Too many requests. Please call ${tel}.` : `Trop de demandes pour cette adresse. Merci d'appeler le ${tel}.`);

  const a = analyser({ nom, email, telephone, etablissement: societe, sujet, message, sujetsAutorises: SUJETS });
  if (a.verdict === 'rejet') {
    console.warn('[antispam] message refusé', { ip, score: a.score, motifs: a.motifs, email });
    return reponse(422, en
      ? `Your message was blocked by our spam filter. Please call ${tel} or email ${DESTINATION}.`
      : `Votre message a été bloqué par notre filtre anti-spam. Merci d'appeler le ${tel} ou d'écrire à ${DESTINATION}.`, { code: 'filtre' });
  }
  const suspect = a.verdict === 'suspect';

  if (plafondInstance('global')) return reponse(429, en ? `Form unavailable. Please call ${tel}.` : `Le formulaire est saturé. Merci d'appeler le ${tel}.`);
  if (!process.env.RESEND_API_KEY) {
    console.error('RESEND_API_KEY absente — message non envoyé.');
    return reponse(500, en ? `Form temporarily unavailable. Please email ${DESTINATION}.` : `Formulaire momentanément indisponible. Écrivez-nous à ${DESTINATION}.`);
  }

  const ligne = (l, v) => (v ? `<tr><td style="padding:6px 16px 6px 0;color:#4f5b67;white-space:nowrap">${l}</td><td style="padding:6px 0;color:#16212c"><b>${echapper(v)}</b></td></tr>` : '');
  const html = `<div style="font-family:Arial,Helvetica,sans-serif;max-width:640px;margin:0 auto;padding:24px;color:#16212c">
  <p style="margin:0 0 4px;font-size:13px;color:#4f5b67">cabinet-exki.com${en ? ' — version anglaise' : ''}</p>
  <h1 style="margin:0 0 20px;font-size:20px;font-weight:600">${suspect ? 'Demande à vérifier' : 'Nouvelle demande'} — ${echapper(sujet)}</h1>
  ${suspect ? `<p style="background:#f6eee5;border-left:3px solid #c49a70;padding:10px 14px;font-size:13px">Marquée par le filtre anti-spam : ${echapper(a.motifs.join(' ; '))}. Vérifiez avant de répondre.</p>` : ''}
  <table role="presentation" style="font-size:14px;border-collapse:collapse">
    ${ligne('Nom', nom)}${ligne('Société', societe)}${ligne('E-mail', email)}${ligne('Téléphone', telephone)}${ligne('Profil', profil)}${ligne('Besoin', sujet)}
  </table>
  <div style="margin-top:20px;padding:14px 18px;background:#eef0f1;font-size:14px;white-space:pre-wrap">${echapper(message)}</div>
  <p style="margin-top:18px;font-size:12px;color:#8a949e">IP ${echapper(ip)}</p>
</div>`;
  const texte = [`Nouvelle demande — cabinet-exki.com`, suspect ? `/!\\ À vérifier : ${a.motifs.join(' ; ')}` : null, '',
    `Nom       : ${nom}`, societe ? `Société   : ${societe}` : null, `E-mail    : ${email}`, telephone ? `Téléphone : ${telephone}` : null,
    profil ? `Profil    : ${profil}` : null, `Besoin    : ${sujet}`, '', message].filter((x) => x !== null).join('\n');

  try {
    const r = await envoyerResend({
      from: EXPEDITEUR, to: DESTINATION.split(',').map((s) => s.trim()).filter(Boolean), reply_to: email,
      subject: surUneLigne(`${suspect ? '[Site - à vérifier]' : '[Site]'} ${sujet}${profil ? ` (${profil})` : ''} — ${nom}${societe ? ` (${societe})` : ''}`),
      html, text: texte,
    });
    if (!r.ok) {
      console.error('Erreur Resend :', r.status, await r.text());
      return reponse(502, en ? `Sending failed. Please email ${DESTINATION}.` : `L'envoi a échoué. Écrivez-nous à ${DESTINATION}.`);
    }
    if (!suspect) {
      await envoyerResend({
        from: EXPEDITEUR, to: [email], reply_to: DESTINATION.split(',')[0].trim(),
        subject: en ? 'We have received your enquiry — Cabinet EXKI' : 'Nous avons bien reçu votre demande — Cabinet EXKI',
        text: en
          ? `Hello ${nom},\n\nThank you for your enquiry (${sujet}). We will reply within one working day.\n\nYour message:\n${message}\n\nCabinet EXKI\n+33 6 41 83 02 78 — ${DESTINATION}`
          : `Bonjour ${nom},\n\nNous avons bien reçu votre demande (${sujet}). Nous revenons vers vous sous un jour ouvré.\n\nVotre message :\n${message}\n\nCabinet EXKI\nConseil, audit et formation pour les acteurs de la restauration\n${TEL} — ${DESTINATION}`,
      }).catch((e) => console.warn('Accusé de réception non envoyé :', e?.message));
    }
    return reponse(200);
  } catch (e) {
    console.error('Erreur envoi :', e);
    return reponse(500, en ? `An error occurred. Please call ${tel}.` : `Une erreur est survenue. Merci d'appeler le ${tel}.`);
  }
}
