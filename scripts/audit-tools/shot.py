import sys, json, os
from playwright.sync_api import sync_playwright
slug, U = sys.argv[1], sys.argv[2]
out = os.path.join(os.environ.get('AUDIT_SRC','/tmp/audits-src'), slug); os.makedirs(out, exist_ok=True); os.chdir(out)
JS = """()=>({url:location.href,h:document.body.scrollHeight, title:document.title, desc:document.querySelector('meta[name=description]')?.content, h1:[...document.querySelectorAll('h1')].map(e=>e.innerText).slice(0,8), h2:[...document.querySelectorAll('h2,h3')].map(e=>e.innerText.trim()).filter(Boolean).slice(0,40), ctas:[...document.querySelectorAll('a,button')].filter(a=>/shop|buy|get|claim|order|try|check|add to|cart|start|save/i.test(a.innerText)&&a.offsetParent).map(a=>[a.innerText.trim().slice(0,60),(a.href||'').slice(0,120),Math.round(a.getBoundingClientRect().top+scrollY)]).slice(0,30), imgs:document.images.length, noalt:[...document.images].filter(i=>!i.alt).length, gen:[...document.querySelectorAll('meta[name=generator]')].map(m=>m.content), replo:!!document.querySelector('[data-replo-element],[class*=replo]'), text:document.body.innerText.slice(0,9000)})"""
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
with sync_playwright() as p:
    b=p.chromium.launch()
    m=b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='en-US', user_agent=UA)
    pm=m.new_page()
    try: pm.goto(U, wait_until='networkidle', timeout=60000)
    except Exception as e: print('nidle', e)
    pm.wait_for_timeout(4000)
    pm.screenshot(path='m_top.png')
    for y in range(0, 30000, 800):
        pm.evaluate(f"window.scrollTo(0,{y})"); pm.wait_for_timeout(120)
    pm.wait_for_timeout(1500); pm.evaluate("window.scrollTo(0,0)"); pm.wait_for_timeout(800)
    info=pm.evaluate(JS); info['vh']=844
    pm.screenshot(path='m_full.png', full_page=True)
    json.dump(info, open('info.json','w'), indent=1)
    d=b.new_context(viewport={'width':1440,'height':900}, locale='en-US')
    pd=d.new_page()
    try: pd.goto(U, wait_until='networkidle', timeout=60000)
    except Exception as e: print('nidle', e)
    pd.wait_for_timeout(3500); pd.screenshot(path='d_top.png')
    pd.screenshot(path='d_full.png', full_page=True)
    b.close()
print(slug, 'done', info['url'], info['h'])
