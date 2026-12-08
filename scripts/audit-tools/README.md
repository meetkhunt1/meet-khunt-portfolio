# Audit tools (personalized, password-protected audit pages)

Everything needed to build an audit at meetkhunt.com/audit/<slug>/.

Work folder for screenshots and drafts: `$AUDIT_SRC/<slug>/` (default `/tmp/audits-src`). NEVER commit
plaintext audits, screenshots or body.md to this public repo. Only the encrypted `content/audits/<slug>.json` is committed.

## Steps per lead
1. `python3 scripts/audit-tools/shot.py <slug> <url>`: mobile (390px, 2x) top + full page, desktop top + full, and `info.json`
   (title, meta description, h1/h2, CTAs with y-positions, image/alt counts, page text).
2. `python3 scripts/audit-tools/sheet.py <slug>` → `/tmp/sheet_<slug>.jpg`: the whole mobile page as columns. Look at it plus `m_top.png`.
3. `python3 scripts/audit-tools/probe.py <url> "<js arrow fn>"`: run JS on the live mobile page (e.g. positions of elements, link targets).
4. Find 3–5 REAL, specific problems (pop-up covering the first screen, mismatched review counts/prices, stale "Black Friday"/"2025"
   badges, timers that reset, the offer the ad promised missing above the fold, the buy button far down, unclickable offer boxes,
   broken copy, missing meta description, alt-text counts). Each one must be visible in a screenshot or in the page text.
5. Annotated images (`from ann import *`: `box(draw,(x0,y0,x1,y1),width)`, `label(draw,(x,y),text,size)`, `save(img,name,width=520)`),
   cropped from m_top.png / m_full.png (coordinates are 2x CSS px). 2–3 images per audit, named 01-…jpg, 02-…jpg in the slug folder.
6. Write `body.md` and `meta.json` from `template/` (same structure every time). The closing section (outcome example,
   "Is this for you?" cards, chat FAQ, "Book a 30-min call" button to https://calendly.com/khuntmeet9/30min) is added automatically by build.py.
7. `AUDIT_SRC=... python3 scripts/audit-tools/build.py <slug>` → encrypts to `content/audits/<slug>.json` (images inlined, AES-256-GCM).
8. Commit only `content/audits/*.json`, push to main (deploys automatically), then check https://meetkhunt.com/audit/<slug>/ returns 200.

## Honesty rules
- Only state what you saw on the live page; quote exact text. Never invent numbers, results or claims about their business.
- Full-page screenshots can stretch sections sized in `vh` into huge empty areas: never report "empty space" from m_full.png alone.
- Pages can differ by country (geo redirects, currency). Say which version you checked if it matters.
- If a claim depends on timing (e.g. a countdown that resets), check it twice and say how you checked.
- Write as "I" (Meet). Friendly, specific, no hype, no prices, no free-work offers, no past client names.
- Icons in headings: `{{meta}}`, `{{google}}`, `{{shopify}}`.
