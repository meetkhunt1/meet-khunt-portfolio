CAL='https://calendly.com/khuntmeet9/30min'
def closing(brand, page, outcome_html, extra_faq=''):
    return f'''
## What this could mean for {brand}

<p>I can't promise a number without seeing your analytics. But here's how the maths works on paid traffic, using round example numbers, not your real ones:</p>

<div class="audit-outcome">
<div><p>Today (example)</p><p class="big">1,000 → 20</p><p>1,000 ad clicks at a 2% conversion rate = 20 orders.</p></div>
<div class="is-after"><p>After the fixes (example)</p><p class="big">1,000 → 25</p><p>Same 1,000 clicks, same ad spend, at 2.5% = 25 orders. That's 25% more sales without spending a dollar more on ads.</p></div>
</div>

{outcome_html}

## Is this for you?

<div class="audit-fit">
<div class="is-yes"><h3>It's for you if…</h3><ul>
<li>You're paying for ads and want more of those clicks to turn into orders</li>
<li>You know small details on a page (where the button sits, what people read first) change what people do</li>
<li>You want fixes live in days, on your current theme, not a big redesign</li>
</ul></div>
<div class="is-no"><h3>It's not for you if…</h3><ul>
<li>You think the {page} doesn't really affect conversion, and more traffic will fix everything</li>
<li>You'd rather keep raising ad budgets than fix what happens after the click</li>
<li>You're happy with how the {page} converts today and don't want to test anything</li>
</ul></div>
</div>

## Questions you might have

<div class="audit-faq">
<p class="q">Okay, so what do I do now?</p>
<p class="a">Book a 30-minute call with me. I'll walk you through this audit, what I'd fix first, and how we'd do it.</p>
<p class="a">No slides, no hard sell. If it's not a fit, you still keep the audit.</p>
<p class="q">Will these small changes really make a difference?</p>
<p class="a">On paid traffic, yes. You already pay for every click. The {page} decides how many of those clicks become orders</p>
<p class="a">Small fixes stack up: a clearer first screen, proof in the right place, fewer reasons to leave</p>
<p class="q">Do I need a new theme or a full rebuild?</p>
<p class="a">Nope. Everything in this audit works on your current setup. We change sections, not the whole store</p>
<p class="q">Will it break my store or my ads?</p>
<p class="a">No. I work on a copy of your theme, you preview every change, and nothing goes live until you say so. Your ads keep running the whole time</p>
<p class="q">How long does it take?</p>
<p class="a">Most of these fixes go live within days. I use an AI-assisted workflow with detailed QA, so it's fast without cutting corners</p>
{extra_faq}<p class="q">Why are you sending me this?</p>
<p class="a">I look at stores that are running ads and spot the gaps after the click. Yours stood out, so I wrote it up properly instead of sending a generic pitch :)</p>
</div>

<div class="audit-cta">
<h3>Want me to build it?</h3>
<p>I build and fix Shopify stores with an AI-assisted workflow, so changes like these go live in days, not weeks. I've delivered 50+ projects; you can see some of them at <a href="https://meetkhunt.com/projects/">meetkhunt.com/projects</a>.</p>
<p><a class="audit-btn" href="{CAL}" target="_blank" rel="noopener">Book a 30-min call →</a></p>
<p class="audit-sign">Meet Khunt</p>
</div>
'''
