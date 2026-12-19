---
title: "Shopify Page Speed Optimization: A Practical Checklist"
slug: "shopify-page-speed-optimization"
seoTitle: "Shopify Page Speed Optimization Checklist | Meet Khunt"
description: "A Shopify page speed optimization checklist: measure Core Web Vitals in your admin, then fix apps, images, JavaScript, fonts and theme code in order."
excerpt: "Most slow Shopify stores aren't slow because of Shopify. They're slow because of apps, oversized images and scripts added over time. Here's how to measure it properly and what to fix first."
category: "shopify"
tags:
  - "Shopify"
  - "Page Speed"
  - "Core Web Vitals"
  - "CRO"
author: "meet-khunt"
publishedAt: "2026-12-19"
featuredImage: "/images/blog/shopify-page-speed-optimization.webp"
featuredImageAlt: "Illustrated checklist card showing Shopify Core Web Vitals targets for LCP, INP and CLS with ticked fixes for apps, images and scripts"
featured: false
draft: false
cta: "cro"
related:
  - "shopify-cro-common-conversion-problems"
  - "when-to-redesign-shopify-store"
  - "shopify-development-vs-theme-customization"
---

**Shopify page speed optimization** comes down to two steps: measure how real visitors experience your store using the Core Web Vitals report in your Shopify admin, then fix the causes in order of impact, which on most stores means apps and third-party scripts, images, and theme code. Shopify already runs the hosting, CDN and caching, so the work is in what's been added to the store, not the platform underneath it.

This checklist walks through both steps. Platform details come from Shopify's own documentation and Google's web.dev, linked throughout.

## Measure first: what "fast" means on Shopify {#measure-first}

Speed scores from a single test vary from run to run. What counts is how the store performs for real visitors, which Google measures with three **Core Web Vitals**. According to [web.dev](https://web.dev/articles/vitals), a page is in good shape when, at the 75th percentile of page loads:

| Metric | What it measures | Good |
|---|---|---|
| **LCP** (Largest Contentful Paint) | How fast the main content (often the hero image) appears | 2.5 seconds or less |
| **INP** (Interaction to Next Paint) | How fast the page responds to taps and clicks | 200 ms or less |
| **CLS** (Cumulative Layout Shift) | How much the layout jumps while loading | 0.1 or less |

### Where to find it in Shopify

Shopify reports these metrics for your own store:

- **Summary:** a performance summary appears on the **Online Store > Themes** page of your admin ([Shopify Help](https://help.shopify.com/en/manual/online-store/web-performance/web-performance-dashboard)).
- **Full reports:** go to **Analytics > Reports** and search for the LCP, INP or CLS reports. You need the Reports staff permission.
- **Where the data comes from:** Shopify says the reports use ["real user data"](https://help.shopify.com/en/manual/online-store/web-performance/overview) from visitors on Chromium-based browsers and Firefox, shown at the 75th percentile by default.

Two caveats from Shopify's docs: a new store or one in password mode may have no data yet, and the reports can lag by up to 36 hours. Google's PageSpeed Insights is still useful for diagnosing a single page, but use the admin reports to judge whether a change actually helped your customers.

**Check mobile separately.** Most DTC traffic from paid social lands on phones, and mobile results are usually worse than desktop.

## The checklist, in order of impact {#checklist}

### 1. Apps and third-party scripts

Shopify's own advice is to ["evaluate your installed apps and third-party code"](https://help.shopify.com/en/manual/online-store/web-performance/improving-web-performance) and make sure each one earns its cost in speed. For INP problems in particular, Shopify says the likely cause is "too much JavaScript in your store from either theme code, app code, or third party/tag manager code."

- [ ] List every installed app and what it adds to the storefront
- [ ] Remove apps you no longer use, then check the theme for leftover code (Shopify notes uninstalling may not remove it)
- [ ] Audit your tag manager and remove unused or low-value tags
- [ ] Question apps that only add something small, like a badge or a timer, that a theme section could do

### 2. Images

The hero image is often the LCP element, so it's the single image that matters most.

- [ ] **Never lazy-load the LCP image.** Shopify's [theme performance guide](https://shopify.dev/docs/storefronts/themes/best-practices/performance) rates this as high impact, and recommends marking it with `fetchpriority="high"`
- [ ] Resize images to the size they're displayed at, rather than uploading 4000px photos for a 600px slot
- [ ] Use Shopify's `image_url` and `image_tag` filters. According to [Shopify's docs](https://shopify.dev/docs/api/liquid/filters/image_tag), `image_tag` generates a `srcset` and adds width and height attributes, which prevents layout shift
- [ ] Add a `sizes` attribute where images aren't full width, because `image_tag` doesn't add one by default
- [ ] Remove autoplay sliders from the first screen: they load several large images before the visitor sees anything

A detail worth knowing: `image_tag` sets `loading="lazy"` automatically for images in sections further down the page, unless you use its `preload` option. Above-the-fold images are the exception to get right.

### 3. JavaScript in the theme

Shopify calls too much JavaScript, ["loaded at the wrong time or written inefficiently"](https://shopify.dev/docs/storefronts/themes/best-practices/performance), one of the primary causes of poor INP.

- [ ] Load non-critical scripts with `defer` (or `async` for independent third-party scripts)
- [ ] Remove render-blocking app scripts from the `<head>`
- [ ] Load features like reviews widgets, chat or quick view only when the visitor interacts with them
- [ ] Run Shopify's **Theme Check** linter, which flags parser-blocking scripts, oversized bundles and remote assets

### 4. Fonts

- [ ] Self-host web fonts on Shopify's CDN rather than loading them from a third party
- [ ] Use fewer font families and weights; every weight is another file
- [ ] Consider system fonts for body text, which Shopify's guide lists as a way to eliminate font loading delays
- [ ] Reduce layout shift when a fallback font swaps for the web font (Shopify suggests the CSS `size-adjust` property)

### 5. Theme structure and Liquid

- [ ] Use an up-to-date Online Store 2.0 theme; Shopify's help centre describes these as optimized
- [ ] Avoid stacking too many sections on one template, especially the homepage
- [ ] Paginate large collections instead of loading hundreds of products at once
- [ ] Avoid deeply nested Liquid loops, which slow server response; Shopify's **Theme Inspector for Chrome** shows which Liquid is slow
- [ ] Use `<link rel="preload">` sparingly: Shopify suggests only one or two critical resources

## What you don't need to fix on Shopify {#what-not-to-fix}

Generic speed tools often suggest enabling a CDN, compression or browser caching. Shopify's documentation says it already handles those, so ["suggestions that are based on these items don't apply to Shopify stores"](https://help.shopify.com/en/manual/online-store/web-performance/improving-web-performance). Skip those items and spend the time on apps, images and scripts.

The same goes for chasing a perfect Lighthouse score. A lab score is a diagnostic, not the goal. For reference, Shopify requires themes in its Theme Store to have a [minimum average Lighthouse performance score of 60](https://shopify.dev/docs/storefronts/themes/best-practices/performance) across the home, product and collection pages, which shows that a reasonable score, not a perfect one, is the bar.

## Quick wins vs developer work {#quick-wins}

| Fix | Who can usually do it | Typical effort |
|---|---|---|
| Remove unused apps | Store owner | Low |
| Resize and replace heavy images | Store owner | Low |
| Clean up tag manager tags | Marketer | Low to medium |
| Remove leftover app code from the theme | Developer | Medium |
| Fix LCP image loading and `sizes` | Developer | Medium |
| Defer or lazy-load scripts | Developer | Medium |
| Rebuild heavy sections or move to a newer theme | Developer | High |

If the quick wins don't move the numbers, the remaining work is usually in the theme code. I build Shopify theme sections in Liquid, and when I do, the hero image loads first, images use `image_tag` with proper sizes, and scripts only load when they're needed. If you want someone to work through the developer items, see my [Shopify development services](/shopify-developer/).

## FAQ {#faq}

### Does page speed affect Shopify conversions?

Slow pages give visitors more time to leave before they see the product, especially on mobile and paid traffic. Speed is one of several conversion problems worth checking; I've covered the others in [common Shopify conversion problems](/blog/shopify-cro-common-conversion-problems/).

### Why is my PageSpeed Insights score different from Shopify's report?

They measure different things. Shopify says its reports use real user data from Chromium-based browsers and Firefox, while PageSpeed Insights' field data comes from Chrome's CrUX report and its lab score comes from a single simulated test. Use Shopify's reports to track progress.

### Will a new theme fix a slow store?

Sometimes. A modern theme helps if the current one is outdated or heavily patched, but installing the same apps and scripts on a new theme brings the same problems back. Fix apps and images first; if the theme is still the bottleneck, it may be time for a [store redesign](/shopify-store-redesign/).

## The takeaway {#takeaway}

Measure Core Web Vitals in **Analytics > Reports**, on mobile, before changing anything. Then work in order: apps and third-party scripts, images (starting with the LCP image), theme JavaScript, fonts, and theme structure. Recheck the reports after each round, and allow for the reporting lag before judging a change.

If speed is one part of a wider conversion problem, my [conversion optimization service](/conversion-optimization/) looks at the whole path from landing to checkout.
