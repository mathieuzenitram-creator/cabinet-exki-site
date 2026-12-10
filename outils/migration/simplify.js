async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  // ouvrir accordéons fermés
  for (let i = 0; i < 3; i++) {
    const closed = [...document.querySelectorAll('main button[aria-expanded="false"]')].filter(b => b.closest('[data-orientation],[data-state]') && !b.getAttribute('aria-haspopup'));
    if (!closed.length) break;
    closed.forEach(b => b.click()); await sleep(250);
  }
  const main = document.querySelector('main') || document.body;
  // onglets : capturer chaque panneau
  const tablists = [...main.querySelectorAll('[role=tablist]')];
  const tabSnapshots = new Map();
  for (const tl of tablists) {
    const tabs = [...tl.querySelectorAll('[role=tab]')];
    const panels = [];
    for (const t of tabs) {
      t.dispatchEvent(new MouseEvent('mousedown', {bubbles: true})); t.click(); await sleep(250);
      const id = t.getAttribute('aria-controls'); const pan = id && document.getElementById(id);
      if (pan) panels.push({label: t.innerText.trim(), node: pan.cloneNode(true)});
    }
    tabSnapshots.set(tl, panels);
  }
  const assets = new Set();
  const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const attr = s => esc(s).replace(/"/g,'&quot;');
  const isHidden = el => { const cs = getComputedStyle(el); return cs.display === 'none' || cs.visibility === 'hidden' || el.getAttribute('aria-hidden') === 'true' && !el.querySelector('img'); };
  const BLOCK = new Set(['P','H1','H2','H3','H4','H5','UL','OL','LI','TABLE','BLOCKQUOTE','FIGURE','DETAILS']);
  function conv(n, live = true) {
    if (n.nodeType === 3) return esc(n.textContent.replace(/\s+/g, ' '));
    if (n.nodeType !== 1) return '';
    const t = n.tagName;
    if (['SCRIPT','STYLE','NOSCRIPT','SVG','svg','IFRAME','INPUT','SELECT','TEXTAREA','FORM','VIDEO'].includes(t)) {
      if (t === 'FORM') return '<div data-formulaire></div>';
      return '';
    }
    if (live && n.isConnected && isHidden(n)) return '';
    if (n.getAttribute && n.getAttribute('role') === 'tablist' && tabSnapshots.has(n)) {
      return tabSnapshots.get(n).map(p => `<section class="onglet"><h3>${esc(p.label)}</h3>${kids(p.node, false)}</section>`).join('');
    }
    if (n.getAttribute && n.getAttribute('role') === 'tabpanel') return ''; // déjà capturé
    const k = () => kids(n, live);
    const cls = (n.getAttribute('class') || '');
    switch (t) {
      case 'H1': case 'H2': case 'H3': case 'H4': case 'H5': case 'H6': { const tt = k().replace(/<\/?(p|div|span)[^>]*>/g,' ').replace(/\s*<br>\s*/g,' ').replace(/\s+/g,' ').trim(); return tt ? `<${t.toLowerCase()}>${tt}</${t.toLowerCase()}>` : ''; }
      case 'P': { const tt = k().replace(/<\/p><p>/g,'<br>').replace(/<\/?p>/g,'').trim(); return tt ? `<p>${tt}</p>` : ''; }
      case 'UL': case 'OL': return `<${t.toLowerCase()}>${k()}</${t.toLowerCase()}>`;
      case 'LI': return `<li>${k().trim()}</li>`;
      case 'STRONG': case 'B': { const tt = k(); return tt.trim() ? `<strong>${tt}</strong>` : tt; }
      case 'EM': case 'I': { const tt = k(); return tt.trim() ? `<em>${tt}</em>` : tt; }
      case 'BR': return '<br>';
      case 'TABLE': return `<table>${k()}</table>`;
      case 'THEAD': case 'TBODY': case 'TR': return `<${t.toLowerCase()}>${k()}</${t.toLowerCase()}>`;
      case 'TH': case 'TD': return `<${t.toLowerCase()}>${k().trim()}</${t.toLowerCase()}>`;
      case 'BLOCKQUOTE': return `<blockquote>${k()}</blockquote>`;
      case 'IMG': {
        let src = n.currentSrc || n.getAttribute('src') || ''; if (!src || src.startsWith('data:')) return '';
        try { const u = new URL(src, location.href); if (u.host === location.host) src = u.pathname; } catch (e) {}
        assets.add(src);
        return `<img src="${attr(src)}" alt="${attr(n.getAttribute('alt') || '')}">`;
      }
      case 'A': {
        let h = n.getAttribute('href') || ''; const tt = k().trim(); if (!tt) return '';
        return `<a href="${attr(h)}">${tt}</a>`;
      }
      case 'BUTTON': {
        const tt = n.innerText.trim(); if (!tt || tt.length > 80) return '';
        if (n.getAttribute('aria-expanded') !== null && n.closest('[data-orientation="vertical"]')) return `<h4 class="question">${esc(tt)}</h4>`;
        return `<span data-bouton>${esc(tt)}</span>`;
      }
      case 'SECTION': { const c = k(); return c.trim() ? `<section>${c}</section>` : ''; }
      default: {
        const c = k(); if (!c.trim()) return '';
        if (/\bgrid\b/.test(cls) && /grid-cols|md:grid-cols|lg:grid-cols/.test(cls) && n.children.length > 1) return `<div class="grille">${c}</div>`;
        const pc = (n.parentElement && n.parentElement.getAttribute('class')) || '';
        if (/\bgrid\b/.test(pc) && /grid-cols/.test(pc) && n.children.length > 1 && !(/\bgrid\b/.test(cls) && /grid-cols/.test(cls))) return `<div class="carte">${c}</div>`;
        if (/rounded/.test(cls) && /(border|shadow|bg-card|bg-white)/.test(cls) && /\bp-\d|\bpx-\d/.test(cls) && n.innerText.length < 1500) return `<div class="carte">${c}</div>`;
        // texte nu dans un div → paragraphe
        if (!/<(p|h\d|div|ul|ol|table|img|section|blockquote|a)\b/.test(c) && [...n.childNodes].every(x => x.nodeType === 3 || (x.nodeType === 1 && !BLOCK.has(x.tagName) && !['DIV','SECTION'].includes(x.tagName)))) {
          const tt = c.trim(); return tt ? `<p>${tt}</p>` : '';
        }
        return c;
      }
    }
  }
  function kids(n, live) { let s = ''; n.childNodes.forEach(c => s += conv(c, live)); return s; }
  const html = conv(main);
  const crumbs = [...document.querySelectorAll('nav[aria-label*="readcrumb"] a, nav.py-3 a')].map(a => ({t: a.innerText.trim(), h: a.getAttribute('href')}));
  return {html, assets: [...assets], h1: (main.querySelector('h1')||{}).innerText || '', crumbs};
}
