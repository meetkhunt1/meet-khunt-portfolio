---
title: "Ecommerce Conversion Tracking: Set It Up and Check It's Right"
slug: "ecommerce-conversion-tracking"
seoTitle: "Ecommerce Conversion Tracking: Setup & QA Checklist | Meet Khunt"
description: "How ecommerce conversion tracking works for Shopify stores and funnels: pixels, server events, purchases and UTMs, and how to catch double-counted sales."
excerpt: "Ad platforms optimise on the conversions you send them, so wrong tracking means wrong decisions. Here's how ecommerce conversion tracking fits together across Shopify and funnels, and the checks that catch missing and double-counted purchases."
category: "ecommerce-development"
tags:
  - "Tracking"
  - "Conversion Tracking"
  - "Shopify"
  - "Funnels"
  - "Analytics"
author: "meet-khunt"
publishedAt: "2027-01-02"
featuredImage: "/images/blog/ecommerce-conversion-tracking.webp"
featuredImageAlt: "Illustrated tracking card showing funnel events from page view to purchase, with pixel and server events merging into one deduplicated purchase"
featured: false
draft: false
cta: "cro"
related:
  - "checkout-champ-funnel-qa-checklist"
  - "shopify-ab-testing"
  - "shopify-cro-audit-checklist"
---

**Ecommerce conversion tracking** is how your store or funnel tells ad platforms and analytics tools what visitors did: which pages they viewed, what they added to cart, whether they started checkout and, most importantly, whether they bought and for how much. It usually combines browser pixels, server-side events and UTM parameters on your links. Getting it right matters because ad platforms optimise on the conversions you send them: a purchase that's missed, or counted twice, changes where your budget goes.

This guide explains the pieces of ecommerce and funnel tracking, how they fit together on Shopify and on funnel platforms, and the checks I run before launch to catch missing and duplicated purchases. Tracking (pixels, UTMs and events) is part of every store and funnel I build and test with live orders.

## The events that matter {#events}

Most ecommerce tracking is built around a handful of steps in the buying journey:

| Step | Typical event | Why it matters |
|---|---|---|
| Page view | Page viewed | Traffic and landing page performance |
| Product view | Product viewed | Interest in specific products |
| Add to cart | Added to cart | Intent; the first big drop-off point |
| Checkout started | Checkout started | How many reach checkout |
| Purchase | Purchase, with value and currency | The conversion ad platforms optimise on |
| Upsell accepted | Extra purchase or order update | Funnel revenue after the first payment |

Event names differ between platforms, but the steps are the same. The **purchase** event carries the most weight, and it needs a value, a currency and a unique order ID.

## The pieces of a tracking setup {#pieces}

### Browser pixels

A pixel is code that runs in the visitor's browser and sends events to a platform such as Meta, TikTok or Google. It's quick to set up, but it can miss events when scripts are blocked or a page closes before the pixel fires.

### Server-side events

Server-side tracking sends the same events from a server instead of the browser. Meta's version is the **Conversions API**, which it describes as creating ["a connection between an advertiser's marketing data"](https://developers.facebook.com/docs/marketing-api/conversions-api) and Meta. Server events are more resilient than browser events, and many setups send both.

### Deduplication

When the pixel and the server both report the same purchase, the platform needs to know it's one purchase, not two. Meta's recommended method is to send the **same event name and event ID** from both; matching events are then counted once ([Meta deduplication guide](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events)). Google Analytics does something similar for purchases: it ["deduplicates purchase events with the same transaction ID"](https://support.google.com/analytics/answer/12313109), and Google says the transaction ID must be unique for each order.

### UTM parameters

UTMs are tags on your links that tell analytics where a visit came from. Google lists parameters including utm_source, utm_medium, utm_campaign, utm_content and utm_term, and says ["you should always use utm_source, utm_medium, and utm_campaign"](https://support.google.com/analytics/answer/10917952). Values are case sensitive, so agree a naming convention and stick to it.

## Tracking on Shopify {#shopify}

Shopify manages pixels from the **Customer events** section of the admin ([Shopify Help](https://help.shopify.com/en/manual/promoting-marketing/pixels)). There are two kinds:

- **App pixels**, installed by marketing and data apps such as the official channel apps for ad platforms
- **Custom pixels**, added manually by a developer in the pixels manager

Shopify describes customer events as actions that take place in the customer's browser, such as page views, product views, cart updates, purchases and searches. In practice, most stores connect their main ad platforms through the official apps and use custom pixels for anything those don't cover.

Two things to watch on Shopify: make sure the same platform isn't installed twice (for example an app pixel *and* an old hard-coded script in the theme), and check that tracking still works after theme changes.

## Tracking on funnel platforms {#funnels}

Funnels add steps Shopify doesn't have: advertorials, quizzes, order forms, one-click upsells and downsells. Each step needs its events placed deliberately:

- **Landing and pre-sell pages:** page view, and often a custom event for clicking through to the offer
- **Order form or checkout:** checkout started, then purchase on the thank-you page or after payment
- **Upsells:** a separate purchase event per accepted upsell, or an updated order value, depending on how the platform records upsells
- **Thank-you page:** purchase fired once, even if the customer refreshes the page

If your funnel sends orders back to Shopify, decide **which system reports the purchase** to each ad platform. If both the funnel and Shopify fire a purchase for the same order, you'll double-count unless the events are deduplicated.

## Common tracking problems {#problems}

- **Double-counted purchases.** Two pixels for the same platform, pixel and server events without a shared event ID, or a thank-you page that fires on refresh.
- **Missing purchases.** The pixel isn't on the final step, the customer closed the page early, or express payments skip the page the pixel was on.
- **Wrong values.** Revenue sent without currency, tax and shipping handled inconsistently, or upsells not included.
- **Lost attribution.** UTMs stripped by redirects between the landing page, funnel and store.
- **Empty or reused order IDs.** Google warns against sending an empty string as a transaction ID, because all such purchases would be treated as duplicates.
- **Tracking broken by changes.** A theme update, a new app or a rebuilt funnel page that quietly removed a script.

## Tracking QA checklist {#checklist}

Before sending paid traffic, and after any change to the store or funnel:

- [ ] Each ad platform is installed once, in one place
- [ ] Walk the journey with the platform's test or debug tool open and watch each event fire
- [ ] Place a live test order and confirm exactly **one** purchase event per platform
- [ ] The purchase value and currency match the order total
- [ ] Pixel and server events for the purchase share the same event ID
- [ ] The order ID is unique and never empty
- [ ] Refreshing the thank-you page doesn't fire another purchase
- [ ] Accepted upsells are reported the way you intend
- [ ] UTMs survive from the ad, through every redirect, to the order
- [ ] Compare the platform's reported purchases with real orders after a few days

This is the same discipline as testing the funnel itself. My [Checkout Champ funnel QA checklist](/blog/checkout-champ-funnel-qa-checklist/) covers the full pre-launch pass, including tracking.

## FAQ {#faq}

### Do I need server-side tracking?

For most DTC brands spending meaningfully on paid social, sending both browser and server events, properly deduplicated, gives platforms a more complete picture. Check what your current setup already sends, including any ad platform apps you've installed, before adding another layer.

### Why don't my ad platform's purchases match Shopify's orders?

Some difference is normal: platforms attribute sales by their own rules and time windows. Big gaps usually mean double-counting (too many purchases) or missing events (too few). Run the QA checklist above and compare against real orders.

### How does tracking affect A/B testing?

Directly. If one version of a page double-fires a purchase, the test is decided by the bug. Check tracking on every variant before a test starts; I've covered this in [Shopify A/B testing](/blog/shopify-ab-testing/).

## The takeaway {#takeaway}

Good ecommerce conversion tracking comes down to a few rules: track the key steps, send the purchase once with the right value, currency and a unique order ID, deduplicate pixel and server events, keep UTMs intact, and test it all with a live order whenever something changes.

If you want tracking set up and checked as part of a store or funnel build, see my [conversion optimization service](/conversion-optimization/).
