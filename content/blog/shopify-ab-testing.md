---
title: "Shopify A/B Testing: How to Run Tests That Actually Tell You Something"
slug: "shopify-ab-testing"
seoTitle: "Shopify A/B Testing: Tools, What to Test & Mistakes | Meet Khunt"
description: "Shopify A/B testing explained: Shopify's built-in Rollouts experiments, testing apps and funnel tools, what to test first, and the mistakes that waste tests."
excerpt: "Shopify now has built-in A/B testing through Rollouts, alongside apps and funnel platforms. Here's how each option works, what's worth testing first, how to run a test properly, and the mistakes that make results meaningless."
category: "shopify"
tags:
  - "Shopify"
  - "A/B Testing"
  - "CRO"
  - "Conversion Rate"
author: "meet-khunt"
publishedAt: "2026-12-27"
featuredImage: "/images/blog/shopify-ab-testing.webp"
featuredImageAlt: "Illustrated A/B test card showing a control and a treatment version of a Shopify page with a 50/50 traffic split and a conversion rate comparison"
featured: false
draft: false
cta: "cro"
related:
  - "shopify-cro-audit-checklist"
  - "landing-page-vs-product-page"
  - "shopify-cro-common-conversion-problems"
---

**Shopify A/B testing** means showing two versions of something in your store, such as a theme change, a page layout or a discount, to different visitors at the same time, then comparing which one converts better. Shopify now has a built-in way to do it, **Experiments in Rollouts**, alongside third-party testing apps and the split testing built into funnel platforms. Which one you use depends on what you're testing and where that page lives.

This guide covers the three ways to A/B test on Shopify, what's worth testing first, how to run a test that gives a clear answer, and the mistakes that make results meaningless. I set up A/B tests as part of the stores, landing pages and funnels I build, so the process below is the one I follow.

## Three ways to A/B test on Shopify {#three-ways}

### 1. Shopify Rollouts: Experiments

Shopify's Rollouts let you schedule and test changes from the admin, under **Markets > Rollouts** ([Shopify Help](https://help.shopify.com/en/manual/markets/rollouts)). An **Experiment** is the rollout type for A/B testing: Shopify describes it as testing "a new strategy by comparing control and treatment groups" ([rollout types](https://help.shopify.com/en/manual/markets/rollouts/rollout-types)).

What the help centre says about it:

- **What you can test:** theme changes (editing or replacing the main theme), checkout and account settings, catalogs and discounts
- **Traffic split:** by default 50% control and 50% treatment, with an end date 90 days after the start
- **Metrics:** for theme experiments, conversion rate, bounce rate, reached-checkout rate and added-to-cart rate, shown as confidence intervals ([analytics](https://help.shopify.com/en/manual/markets/rollouts/analytics))
- **Plans:** Rollouts are available on the Basic plan or higher; Experiments on the Grow plan or higher ([requirements](https://help.shopify.com/en/manual/markets/rollouts/requirements-and-considerations))

There are limits worth knowing before you plan a test. According to the same requirements page, you **can't change Liquid templates** as part of a rollout, you can't change the traffic split once an experiment starts, rollouts don't apply to vintage themes, and publishing a new theme removes theme edits from rollouts that haven't ended. Experiments also apply only to the online store.

**Best for:** testing theme-level changes, checkout settings or discounts without adding an app.

### 2. A/B testing apps

Third-party testing apps from the Shopify App Store add their own split testing to the storefront. Depending on the app, that can include page templates, prices, shipping thresholds or individual elements. Features, methods and pricing vary a lot, so check what each app can test, how it splits traffic and how it reports results before you commit.

**Best for:** tests Rollouts doesn't cover, such as different templates or more granular page changes.

### 3. Split testing in a funnel platform

If your paid traffic goes through a funnel platform, test there. Funnelish lists split testing among its [features](https://funnelish.com/how-it-works), and Checkout Champ's help centre explains [creating a split variation](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/page-builder-2.0/page-building-tips/creating-a-split-variation) to send visitors to different versions of a page by percentage. Tests run on the funnel's own pages and checkout, so you can compare landing pages, offers and upsell paths on the traffic that actually pays for ads.

**Best for:** landing pages, advertorials, offers and checkout flows outside the Shopify theme.

| Option | Tests | Where | Watch out for |
|---|---|---|---|
| **Rollouts Experiments** | Theme, checkout settings, catalogs, discounts | Shopify admin | Plan requirement; no Liquid template changes |
| **Testing apps** | Varies by app: pages, templates, prices, elements | Storefront | Extra scripts on the store; check how results are calculated |
| **Funnel platform** | Landing pages, offers, upsell paths | Funnel pages and checkout | Only covers traffic that goes through the funnel |

## What to test first {#what-to-test}

The best first tests come from evidence, not ideas lists. Use your conversion funnel and session data to find where people drop off, then test changes there. My [Shopify CRO audit checklist](/blog/shopify-cro-audit-checklist/) walks through finding those drop-off points. Common high-impact areas:

- **The first screen of your top landing page.** Headline, hero image and the offer shown above the fold.
- **The product page around the add-to-cart button.** Reviews, delivery information and guarantees placed near it.
- **The offer itself.** A bundle against a single unit, or a quantity break against a discount.
- **The landing page type.** A dedicated landing page against the product page for the same campaign. I've covered how to set that test up in [landing page vs product page](/blog/landing-page-vs-product-page/).
- **The cart.** Showing shipping thresholds, removing distractions, or changing the upsell.

Small cosmetic changes like button colours rarely move results enough to detect on a typical DTC store's traffic. Test changes big enough to matter.

## How to run a Shopify A/B test properly {#how-to-run}

1. **Write a hypothesis.** "Moving reviews next to the add-to-cart button will increase add-to-cart rate, because visitors hesitate without proof." A hypothesis tells you what to measure and what you learned, whatever happens.
2. **Change one thing.** If the treatment changes the headline, images and price at once, you won't know which one made the difference.
3. **Choose the deciding metric in advance.** Conversion rate, add-to-cart rate, revenue per visitor or average order value. Pick one before the test starts.
4. **Check both versions work.** Place a live test order through each version, on a phone, and check tracking fires on both.
5. **Run it long enough.** Cover full weeks, so weekdays and weekends are both included, and wait for enough orders on each side. Don't stop the test the first day one version looks ahead.
6. **Don't change things mid-test.** New campaigns, a theme publish or a sale on one side all skew the results. Shopify notes that publishing a new theme removes theme edits from rollouts that haven't ended.
7. **Decide, then record it.** Ship the winner, write down what you tested and what happened, and use it to plan the next test.

### Pre-launch checklist

- [ ] One clear hypothesis and one change
- [ ] Deciding metric chosen in advance
- [ ] Both versions tested with a live order on mobile
- [ ] Tracking and purchase events firing once on both versions
- [ ] No sales, theme publishes or big campaign changes planned during the test
- [ ] An end date or a minimum number of orders agreed before starting

## Common Shopify A/B testing mistakes {#mistakes}

- **Calling the test too early.** Early leads often disappear. Wait for the planned duration or sample.
- **Testing on too little traffic.** If a version would need months to show a difference, test a bigger change or test where the traffic is.
- **Judging by conversion rate alone.** A discount can raise conversion rate and still lower revenue. Check revenue per visitor and order value too.
- **Testing everything at once.** Several tests on overlapping pages and traffic can interfere with each other.
- **A broken variant.** A treatment with a bug loses for the wrong reason. QA both versions first.
- **Tracking that doesn't match.** If one version double-fires a purchase event, the test is decided by the bug, not by the visitors.

## FAQ {#faq}

### Does Shopify have built-in A/B testing?

Yes. Shopify's Rollouts include an Experiment type for A/B testing theme changes, checkout settings, catalogs and discounts, available from the Grow plan upward according to Shopify's help centre. For tests it doesn't cover, such as Liquid template changes, you need an app or a funnel platform.

### How long should a Shopify A/B test run?

Long enough to cover full weeks and collect enough orders on each version to trust the difference. On lower-traffic stores that can mean several weeks, which is why it's worth testing bigger changes on the pages with the most traffic.

### Can I A/B test prices on Shopify?

Shopify's Experiments can test catalogs and discounts, which covers some pricing and offer tests. Some third-party apps also offer price testing. Check how each handles what the customer sees at checkout before running one.

## The takeaway {#takeaway}

Use Shopify's Rollouts Experiments for theme, checkout and discount tests, an app for tests Rollouts can't run, and your funnel platform's split testing for landing pages and offers. Whichever tool you use, test one meaningful change at a time, pick the deciding metric before you start, check both versions with a live order, and let the test run its course.

If you'd like help deciding what to test and building the variants, see my [conversion optimization service](/conversion-optimization/).
