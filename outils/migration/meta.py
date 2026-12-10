import json,glob,re
from playwright.sync_api import sync_playwright
files=sorted(glob.glob('extrait/*.json'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(); ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    pg=ctx.new_page()
    for f in files:
        d=json.load(open(f))
        pg.goto('http://127.0.0.1:4173'+d['route'],wait_until='load'); pg.wait_for_selector('main'); pg.wait_for_timeout(500)
        d['meta']=pg.evaluate("""()=>{const L=s=>{const a=[...document.querySelectorAll(s)];return a.length?a[a.length-1]:null};const m=s=>L(s)?.getAttribute('content')||'';return {description:m('meta[name=description]'),keywords:m('meta[name=keywords]'),ogtype:m('meta[property="og:type"]'),canonical:L('link[rel=canonical]')?.getAttribute('href')||'',jsonld:[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent)}}""")
        d['title']=pg.title()
        json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
    b.close()
