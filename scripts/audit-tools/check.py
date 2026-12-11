"""Full-page check: looks at EVERYTHING on the live page (mobile), so the audit can pick only what matters.

python3 scripts/audit-tools/check.py <slug> <url> [--cart] [--no-home]
Also checks the HOMEPAGE (same checks, screenshots page_5s.png / home_5s.png / home_full.png) unless the URL is already the homepage,
and compares the offers on the two pages.
Writes $AUDIT_SRC/<slug>/check.json and prints a short checklist. Nothing here goes into the audit by itself:
it is raw evidence. --cart also taps the first add-to-cart button (never goes to checkout, never enters data).
"""
import sys, json, os, re, time
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

slug, U = sys.argv[1], sys.argv[2]
CART = '--cart' in sys.argv
out = os.path.join(os.environ.get('AUDIT_SRC', '/tmp/audits-src'), slug); os.makedirs(out, exist_ok=True)
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
VH = 844

PAGE_JS = r"""() => {
 const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05; };
 const top = e => Math.round(e.getBoundingClientRect().top + scrollY);
 const txt = document.body.innerText;
 const buy = [...document.querySelectorAll('a,button,input[type=submit]')].filter(vis)
   .filter(e => /add to (cart|bag)|buy|shop now|order now|get (yours|it|started)|claim|checkout|try/i.test(e.innerText || e.value || ''))
   .map(e => ({t: (e.innerText || e.value).trim().slice(0, 50), y: top(e), h: Math.round(e.getBoundingClientRect().height)}));
 const fixed = [...document.querySelectorAll('body *')].filter(e => { const s = getComputedStyle(e); return (s.position === 'fixed' || s.position === 'sticky') && vis(e); })
   .map(e => { const r = e.getBoundingClientRect(); return {t: (e.innerText || '').trim().slice(0, 80), area: Math.round(100 * r.width * r.height / (innerWidth * innerHeight)), y: Math.round(r.top), h: Math.round(r.height)}; })
   .filter(f => f.area >= 3 && f.y < innerHeight && f.y + f.h > 0).sort((a, b) => b.area - a.area).slice(0, 8);
 const small = [...document.querySelectorAll('a,button')].filter(vis).filter(e => { const r = e.getBoundingClientRect(); return (r.height < 30 || r.width < 30) && (e.innerText || '').trim(); }).length;
 const imgs = [...document.images];
 const scripts = [...document.scripts].map(s => s.src).join(' ') + ' ' + document.documentElement.innerHTML.slice(0, 400000);
 const apps = ['klaviyo','okendo','judge.me','yotpo','stamped','loox','reviews.io','rebuy','recharge','gorgias','attentive','postscript','replo','gempages','pagefly','shogun','zipify','privy','justuno','hotjar','clarity','triplewhale','northbeam','afterpay','klarna','shop pay','tiktok','pinterest','snapchat'].filter(a => scripts.toLowerCase().includes(a));
 const first = txt.slice(0, 1).length ? [...document.querySelectorAll('h1,h2,h3,p,a,button,span,div')].filter(e => vis(e) && e.children.length === 0 && top(e) < 844 && (e.innerText||'').trim()).map(e => e.innerText.trim()).filter((v, i, a) => a.indexOf(v) === i).slice(0, 40) : [];
 return {
  url: location.href, title: document.title, desc: document.querySelector('meta[name=description]')?.content || '',
  height: document.body.scrollHeight, overflowX: document.documentElement.scrollWidth > innerWidth + 2,
  h1: [...document.querySelectorAll('h1')].map(e => e.innerText.trim()),
  firstScreen: first, buy, firstBuyY: buy.length ? Math.min(...buy.map(b => b.y)) : null,
  fixedOverlays: fixed, smallTapTargets: small,
  images: imgs.length, brokenImages: imgs.filter(i => i.complete && i.naturalWidth === 0 && i.src).map(i => i.src.slice(0, 100)).slice(0, 10),
  noAlt: imgs.filter(i => !i.alt).length,
  prices: [...new Set(txt.match(/[$£€]\s?\d[\d,]*(\.\d\d)?|\d[\d,]*(\.\d\d)?\s?(USD|AUD|CAD|NZD|GBP|EUR)/g) || [])].slice(0, 30),
  reviewMentions: [...new Set(txt.match(/[\d,.]+\+?\s*(k\s*)?(\d-star\s*)?(reviews?|ratings?|customers|happy customers|sold)/gi) || [])].slice(0, 20),
  starRatings: [...new Set(txt.match(/\b[1-5]\.\d\s*(\/\s*5|stars?|out of 5)?/g) || [])].slice(0, 10),
  stale: [...new Set(txt.match(/black friday|cyber monday|bfcm|\b20(1\d|2[0-5])\b|ends (tonight|today|soon)|last chance|sold out|out of stock|pre-?order|coming soon|lorem ipsum|\{\{.*?\}\}|undefined|NaN/gi) || [])],
  timers: !!document.querySelector('[class*=countdown],[class*=timer],[id*=countdown]'),
  shipping: [...new Set(txt.match(/free (shipping|delivery)[^.\n]{0,40}|ships? (in|within)[^.\n]{0,30}|(order|arrive)s? by[^.\n]{0,30}|returns?[^.\n]{0,40}(days|free)/gi) || [])].slice(0, 8),
  guarantee: [...new Set(txt.match(/\d+[- ]day[^.\n]{0,40}(guarantee|returns?|trial)|money[- ]back[^.\n]{0,30}/gi) || [])].slice(0, 5),
  apps, shopify: !!window.Shopify,
  links: [...new Set([...document.querySelectorAll('a[href]')].map(a => a.href).filter(h => h.startsWith(location.origin) && !h.includes('#')))].slice(0, 60),
  text: txt.slice(0, 12000)
 };
}"""

def check_page(b, url, label, cart):
    ctx = b.new_context(viewport={'width': 390, 'height': VH}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='en-US', user_agent=UA)
    pg = ctx.new_page()
    errors, failed, bytes_total = [], [], [0]
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text[:160]))
    pg.on('requestfailed', lambda r: failed.append(r.url[:120]))
    def onresp(r):
        try:
            if r.status >= 400 and urlparse(r.url).netloc == urlparse(url).netloc: failed.append(f'{r.status} {r.url[:120]}')
            l = r.headers.get('content-length'); bytes_total[0] += int(l) if l else 0
        except Exception: pass
    pg.on('response', onresp)
    pg.add_init_script("window.__lcp=0;new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});")
    t0 = time.time()
    try: pg.goto(url, wait_until='load', timeout=60000)
    except Exception as e: print('load timeout', e)
    load_s = round(time.time() - t0, 1)
    pg.wait_for_timeout(5000)  # pop-ups usually appear here
    pg.screenshot(path=os.path.join(out, f'{label}_5s.png'))
    first_fixed = pg.evaluate(PAGE_JS)['fixedOverlays']
    timing = pg.evaluate("()=>{const n=performance.getEntriesByType('navigation')[0]||{};return {ttfb:Math.round(n.responseStart||0),dcl:Math.round(n.domContentLoadedEventEnd||0),load:Math.round(n.loadEventEnd||0),lcp:Math.round(window.__lcp||0),requests:performance.getEntriesByType('resource').length}}")
    for y in range(0, 40000, 700):
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(120)
    pg.wait_for_timeout(1500); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(600)
    info = pg.evaluate(PAGE_JS)
    if label == 'home': pg.screenshot(path=os.path.join(out, 'home_full.png'), full_page=True)
    info['overlaysAfter5s'] = first_fixed
    info['timing'] = {**timing, 'wallLoadSeconds': load_s, 'transferMB': round(bytes_total[0] / 1e6, 1)}
    info['consoleErrors'] = errors[:15]; info['failedRequests'] = failed[:15]
    bad = []
    for h in info['links'][:40]:
        try:
            r = ctx.request.head(h, timeout=15000, max_redirects=5)
            if r.status >= 400: bad.append(f'{r.status} {h}')
        except Exception: pass
    info['brokenLinks'] = bad
    if cart and info['buy']:
        try:
            btn = pg.locator('button,a,input[type=submit]').filter(has_text=re.compile(r'add to (cart|bag)', re.I)).first
            before = pg.evaluate("()=>document.body.innerText.length")
            btn.scroll_into_view_if_needed(); btn.tap(timeout=8000); pg.wait_for_timeout(3500)
            pg.screenshot(path=os.path.join(out, 'm_cart.png'))
            info['cartTest'] = pg.evaluate("()=>({url:location.href, drawer:!![...document.querySelectorAll('[class*=drawer],[class*=cart],[id*=cart]')].find(e=>e.getBoundingClientRect().width>200&&getComputedStyle(e).visibility!=='hidden'&&e.getBoundingClientRect().left<200), text:document.body.innerText.slice(0,1500)})")
            info['cartTest']['textGrewBy'] = pg.evaluate("()=>document.body.innerText.length") - before
        except Exception as e:
            info['cartTest'] = {'error': str(e)[:200]}
    ctx.close()
    return info


def report(info, label):
    t = info['timing']
    print(f"\n== {label.upper()}: {info['url']}")
    print(f"speed: wall {t['wallLoadSeconds']}s, TTFB {t['ttfb']}ms, LCP {t['lcp']}ms, load {t['load']}ms, {t['requests']} requests, ~{t['transferMB']}MB")
    print(f"first buy/shop button at y={info['firstBuyY']} (screen = {VH}px); buttons: {[(x['t'], x['y']) for x in info['buy'][:6]]}")
    print(f"overlays after 5s: {info['overlaysAfter5s']}")
    print(f"first screen text: {info['firstScreen'][:15]}")
    print(f"h1: {info['h1']} | overflowX: {info['overflowX']} | small tap targets: {info['smallTapTargets']}")
    print(f"prices: {info['prices']}")
    print(f"reviews: {info['reviewMentions']} stars: {info['starRatings']}")
    print(f"stale/odd text: {info['stale']} | timer: {info['timers']}")
    print(f"shipping: {info['shipping']} | guarantee: {info['guarantee']}")
    print(f"app hints (from page code, may include leftovers): {info['apps']} | shopify: {info['shopify']}")
    print(f"broken: images {info['brokenImages']} links {info['brokenLinks']} failed {info['failedRequests'][:5]} console {len(info['consoleErrors'])}")
    if 'cartTest' in info: print('cart test:', {k: v for k, v in info['cartTest'].items() if k != 'text'})


OFFER = re.compile(r"\d+\s?% off|save \d+%?|free (shipping|delivery|gift)[^.\n]{0,40}|buy \d+[^.\n]{0,30}|bundle[^.\n]{0,30}|code [A-Z0-9]{3,}", re.I)

with sync_playwright() as p:
    b = p.chromium.launch()
    result = {'page': check_page(b, U, 'page', CART)}
    home_url = f"{urlparse(U).scheme}://{urlparse(U).netloc}/"
    if urlparse(U).path.strip('/') and '--no-home' not in sys.argv:
        result['home'] = check_page(b, home_url, 'home', False)
    b.close()

pg_info = result['page']
report(pg_info, 'ad / audited page')
if 'home' in result:
    h = result['home']
    report(h, 'homepage')
    po = sorted(set(m.group(0).lower().strip() for m in OFFER.finditer(pg_info['text'])))
    ho = sorted(set(m.group(0).lower().strip() for m in OFFER.finditer(h['text'])))
    result['offerCompare'] = {'pageOnly': [o for o in po if o not in ho][:15], 'homeOnly': [o for o in ho if o not in po][:15]}
    print(f"\n== OFFERS: only on audited page: {result['offerCompare']['pageOnly']}")
    print(f"           only on homepage:     {result['offerCompare']['homeOnly']}")
    print("   (a different deal on the homepage vs the ad page confuses people who click around before buying)")
json.dump(result, open(os.path.join(out, 'check.json'), 'w'), indent=1)
