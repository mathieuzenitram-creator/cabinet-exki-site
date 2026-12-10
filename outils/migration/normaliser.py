"""Transforme les pages extraites du site Lovable (rendu réel) en contenu propre pour build.mjs."""
import json, glob, re, os, sys, html as H
from PIL import Image
SRC = sys.argv[1]; DIST = sys.argv[2]; OUT = 'data/pages'; IMG = 'static/img'
os.makedirs(OUT, exist_ok=True); os.makedirs(IMG, exist_ok=True)
GENERIQUE = 'Cabinet EXKI accompagne restaurants, hôtels et collectivités en France : audit'
dims = {}
def image(src):
    nom = re.sub(r'-[A-Za-z0-9_]{8}(\.\w+)$', r'\1', os.path.basename(src))
    base, ext = os.path.splitext(nom); dest = f'{base}.webp'
    if dest not in dims:
        chemin = os.path.join(DIST, src.lstrip('/'))
        if not os.path.exists(chemin): return None
        im = Image.open(chemin)
        if im.mode in ('P', 'LA'): im = im.convert('RGBA')
        if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
        im.save(os.path.join(IMG, dest), 'WEBP', quality=78, method=6)
        dims[dest] = im.size
    return dest
CTA = re.compile(r"(rappel|devis|rendez-vous|discut|audit|accompagnement|programme|contact|commander|postuler|recevoir)", re.I)
def nettoyer(h, route):
    h = re.sub(r'<div data-formulaire></div>', '', h)
    def bouton(m):
        t = m.group(1)
        return f'<a class="action" href="/nous-contacter">{t}</a>' if CTA.search(t) else ''
    h = re.sub(r'<span data-bouton>([^<]*)</span>', bouton, h)
    def img(m):
        src, alt = H.unescape(m.group(1)), m.group(2)
        d = image(src)
        if not d: return ''
        w, hh = dims[d]
        return f'<img src="/img/{d}" alt="{alt}" width="{w}" height="{hh}" loading="lazy" decoding="async">'
    h = re.sub(r'<img src="([^"]+)" alt="([^"]*)">', img, h)
    h = re.sub(r'href="https?://(www\.)?cabinet-exki\.com', 'href="', h)
    # pastilles en tête de hero → simple chapeau
    h = re.sub(r'^<section><div class="carte">([^<]{2,60})</div>', r'<section><p class="contexte">\1</p>', h)
    # actions en double dans une même section
    def dedoublonner(sec):
        vus = set()
        def f(m):
            if m.group(0) in vus: return ''
            vus.add(m.group(0)); return m.group(0)
        return re.sub(r'<a class="action" href="/nous-contacter">[^<]*</a>', f, sec.group(0))
    h = re.sub(r'<section>.*?</section>', dedoublonner, h, flags=re.S)
    h = re.sub(r'<p>\s*</p>|<div class="(grille|carte)">\s*</div>|<section>\s*</section>|<ol></ol>|<ul></ul>', '', h)
    return h.strip()
def famille(r):
    if r == '/': return 'accueil'
    for p, f in [('/actualites/', 'article'), ('/services/', 'service'), ('/secteurs/', 'secteur'), ('/references/', 'reference'),
                 ('/agences/', 'agence'), ('/label-qualite', 'label')]:
        if r.startswith(p): return f
    if r in ('/mentions-legales', '/cgv', '/politique-confidentialite'): return 'legal'
    return 'rubrique'
pages = []
for f in sorted(glob.glob(f'{SRC}/*.json')):
    d = json.load(open(f)); r = d['route']
    h = d['html']
    if r == '/catalogue':
        i = h.find('<h1>'); h = h[h.rfind('<img', 0, i):] if i > 0 else h
        h = h.replace('<p><a class="action" href="/nous-contacter">Imprimer en PDF</a></p>', '')
    p = {'chemin': r, 'famille': famille(r), 'h1': ' '.join(d['h1'].split()),
         'titre': d['title'], 'description': d['meta']['description'],
         'motsCles': d['meta'].get('keywords', ''), 'html': nettoyer(h, r), 'schemas': []}
    if p['description'].startswith(GENERIQUE): p['description'] = ''
    if p['titre'].startswith('Cabinet EXKI — Conseil, Audit') and r != '/': p['titre'] = ''
    for j in d['meta']['jsonld']:
        try: s = json.loads(j)
        except Exception: continue
        for x in (s if isinstance(s, list) else [s]):
            if x.get('@type') in ('Article', 'Service', 'FAQPage', 'Course', 'HowTo'):
                p['schemas'].append(x)
            if x.get('@type') == 'Article': p['date'] = x.get('datePublished', '')[:10]; p['maj'] = x.get('dateModified', '')[:10]
    nom = (r.strip('/').replace('/', '__') or 'accueil') + '.json'
    existant = os.path.join(OUT, nom)
    if os.path.exists(existant) and json.load(open(existant)).get('redige'):
        continue  # page réécrite à la main depuis la migration : ne pas l'écraser
    json.dump(p, open(os.path.join(OUT, nom), 'w'), ensure_ascii=False, indent=1)
    pages.append(r)
json.dump(dims, open('data/images.json', 'w'), indent=0)
print(len(pages), 'pages,', len(dims), 'images')
