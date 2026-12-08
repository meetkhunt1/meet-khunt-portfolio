import sys,json
from playwright.sync_api import sync_playwright
U=sys.argv[1]; js=sys.argv[2]
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
with sync_playwright() as p:
    b=p.chromium.launch(); m=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA)
    pg=m.new_page()
    try: pg.goto(U,wait_until='networkidle',timeout=60000)
    except: pass
    pg.wait_for_timeout(3000)
    for y in range(0,30000,800): pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(100)
    print(json.dumps(pg.evaluate(js),indent=0)[:6000])
    b.close()
