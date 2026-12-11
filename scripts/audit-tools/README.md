# Audit tools (personalized, password-protected audit pages)

Everything needed to build an audit at meetkhunt.com/audit/<slug>/.

Work folder for screenshots and drafts: `$AUDIT_SRC/<slug>/` (default `/tmp/audits-src`). NEVER commit
plaintext audits, screenshots, notes or body.md to this public repo. Only the encrypted `content/audits/<slug>.json` is committed.

**The rule (Meet, 11 Dec 2026): look at EVERYTHING, report ONLY what actually costs them sales.**
A founder should read the audit and think "yes, that's a real problem, I'd pay to fix it". Fewer, sharper points beat a long list.

## Steps per lead

### A. Look at everything
1. `python3 scripts/audit-tools/shot.py <slug> <url>`: mobile (390px, 2x) top + full page, desktop top + full, and `info.json`.
2. `python3 scripts/audit-tools/check.py <slug> <url> [--cart]`: the full check on the live mobile page → `check.json` + printed checklist:
   speed (TTFB, LCP, load, requests, MB), first buy button position, pop-ups/overlays covering the first screen after 5 s,
   first-screen text, prices, review counts and star ratings, stale or broken text (old years, Black Friday after it ended,
   sold out, `{{ }}`, undefined), timers, shipping/returns/guarantee lines, broken images, broken internal links,
   failed requests, console errors, small tap targets, sideways scrolling. Use `--cart` on product pages: it taps
   add-to-cart (never checkout, never types anything) and screenshots `m_cart.png`.
   It ALSO checks the **homepage** with the same checks (`home_5s.png` = first screen after 5 s, `home_full.png`) and compares
   the offers on the two pages. Many ad visitors tap the logo or "Shop all" before buying, so the homepage matters too.
3. `python3 scripts/audit-tools/sheet.py <slug>` → `/tmp/sheet_<slug>.jpg`. Look at the WHOLE mobile page top to bottom, plus
   `m_top.png`, `d_top.png` and `m_cart.png`. If they run Meta ads, open the ad (Leads MCP `meta_ads_lookup`) and compare what the
   ad promises with what the page shows first.
4. `python3 scripts/audit-tools/probe.py <url> "<js arrow fn>"` for anything you need to confirm (positions, link targets, text).
5. Go through this checklist and write EVERY issue you find into `notes.md` in the work folder (not committed):
   - **Ad → page:** does the first screen match the ad's offer, product and wording?
   - **First screen (phone):** what product it is, the price, the offer, the buy button. Anything covering it (pop-up, cookie bar, chat)?
   - **Offer:** one clear deal, or several competing ones? Are discount, free gift and shipping thresholds consistent everywhere?
   - **Buying:** how far down is the first buy button? Sticky add-to-cart? Variant picker clear? Does add-to-cart work and what happens after?
   - **Trust near the button:** reviews/stars (and do the counts match across the page?), returns, guarantee, delivery time.
   - **Broken or wrong:** 404 links to products, broken images, wrong or mismatched prices, expired promos, sold-out items being pushed, placeholder text.
   - **Speed:** LCP over ~2.5 s or load over ~4 s on the test, very heavy pages (10 MB+).
   - **Copy:** confusing headline, typos in key places, claims that contradict each other.
   - **Mobile:** sideways scrolling, tiny or overlapping buttons, text cut off.
   - **Homepage:** does a full-screen pop-up cover it? Is the deal on the homepage different from the ad page (e.g. 17% off on the
     product, a "15% off first order" pop-up on the homepage)? Is the main product easy to find from the first screen? Broken links
     or sold-out items pushed there? Homepage findings go through the same sales test; at most 1 of the 2–4 findings is homepage-only.

### B. Keep only what matters
6. Score every note with the **sales test**. Keep it only if ALL four are true:
   1. A paying ad visitor actually sees or hits it (not buried in the footer).
   2. It plausibly stops them buying, or lowers what they spend.
   3. You can show it: a screenshot, their exact words, or a measured number.
   4. The fix is clear and doable on their current page.
   Rank what's left: broken/wrong things first (dead links, broken add-to-cart, wrong prices, expired offers), then the first
   screen and offer, then trust near the buy button, then speed. **Report 2–4 findings. Never pad.** If only 2 pass, write 2.
   If the page is genuinely good, say so and give the 1–2 things that would still help.
7. **Never report these** (unless they truly hurt sales on this page, e.g. a 7-second load): alt-text counts, meta description,
   H1/heading structure, SEO, redirects, number of apps, console errors, "add urgency/scarcity", "add more reviews" when they
   already show reviews, generic best practice that would be true for any store, anything you only suspect.

### C. Write it
8. Annotated images (`from ann import *`: `box(draw,(x0,y0,x1,y1),width)`, `label(draw,(x,y),text,size)`, `save(img,name,width=520)`),
   cropped from m_top.png / m_full.png / m_cart.png (coordinates are 2x CSS px). One image per finding where it helps, named 01-…jpg, 02-…jpg.
9. Write `body.md` and `meta.json` from `template/`. The closing section (outcome example, "Is this for you?" cards, chat FAQ,
   "Book a 30-min call" button to https://calendly.com/khuntmeet9/30min) is added automatically by build.py.
10. `AUDIT_SRC=... python3 scripts/audit-tools/build.py <slug>` → encrypts to `content/audits/<slug>.json` (images inlined, AES-256-GCM).
11. Commit only `content/audits/*.json`, push to main (deploys automatically), then check https://meetkhunt.com/audit/<slug>/ returns 200.

## Writing rules (no slop)
- Write like Meet talking to a founder: plain words, short sentences, "I". Each finding: what I saw (quote their exact text in bold),
  why it costs them buyers (one sentence), the fix (one line). 3–5 sentences per finding, no more.
- Praise once, and make it specific (something real on their page), not "your brand is amazing".
- Banned words/phrases: seamless, elevate, unlock, leverage, game-changer, robust, crucial, delve, journey, friction, streamline,
  boost, optimize/optimise, "in today's…", "it's worth noting", "let's dive in", "take it to the next level", "best practices".
  No exclamation marks, no emoji, no long dashes used as decoration.
- Summary numbers at the top: only real numbers you measured that belong to a finding (e.g. "6.1 s until the main image shows",
  "3 different offers on the first screen", "1,440 px down to the first Add to cart"). 2–3 cards. If you don't have strong numbers, leave the summary out.

## Honesty rules
- Only state what you saw on the live page; quote exact text. Never invent numbers, results or claims about their business.
- Speed numbers come from one test from a server, not a real phone on 4G: say "on my test" and round them.
- Full-page screenshots can stretch sections sized in `vh` into huge empty areas: never report "empty space" from m_full.png alone.
- Pages can differ by country (geo redirects, currency). Say which version you checked if it matters.
- If a claim depends on timing (e.g. a countdown that resets, a pop-up), check it twice and say how you checked.
- Write as "I" (Meet). No hype, no prices, no free-work offers, no past client names.
- Icons in headings: `{{meta}}`, `{{google}}`, `{{shopify}}`.
