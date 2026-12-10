import sys, json, re, os
from playwright.sync_api import sync_playwright
routes=[l.strip() for l in open(sys.argv[1]) if l.strip()]
out=sys.argv[2]; os.makedirs(out,exist_ok=True)
JS=open('/home/claude/outils/simplify.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1280,'height':900})
    ctx.add_init_script("try{localStorage.setItem('cookie-consent',JSON.stringify({necessary:true,analytics:false,marketing:false}))}catch(e){}")
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    for r in routes:
        pg=ctx.new_page()
        try:
            pg.goto('http://127.0.0.1:4173'+r,wait_until='load',timeout=30000)
            pg.wait_for_selector('h1',timeout=15000); pg.wait_for_timeout(800)
            data=pg.evaluate(JS)
            data['route']=r; data['title']=pg.title()
            data['meta']=pg.evaluate("""()=>{const m=n=>document.querySelector(n)?.getAttribute('content')||'';return {description:m('meta[name=description]'),ogimage:m('meta[property="og:image"]'),canonical:document.querySelector('link[rel=canonical]')?.href||'',jsonld:[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent)}}""")
            fn=(r.strip('/').replace('/','__') or 'accueil')+'.json'
            json.dump(data,open(os.path.join(out,fn),'w'),ensure_ascii=False,indent=1)
            print('ok',r,len(data['html']),flush=True)
        except Exception as e:
            print('ERR',r,str(e)[:120],flush=True)
        pg.close()
    b.close()
