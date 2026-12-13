---
title: "Post-Purchase Upsells on Shopify: Your Options and How to Set Them Up"
slug: "shopify-post-purchase-upsells"
seoTitle: "Post-Purchase Upsells on Shopify: Options & Setup | Meet Khunt"
description: "How post-purchase upsells work on Shopify: the native post-purchase page, its limits, funnel checkouts with one-click upsells, and how to set up and test them."
excerpt: "Shopify's post-purchase page lets you show an offer after payment, but it has real limits: one app, card payments only, and offers that don't show for some orders. Here are your options, and how to set them up so they actually appear."
category: "shopify"
tags:
  - "Shopify"
  - "Upsells"
  - "Post-Purchase"
  - "AOV"
author: "meet-khunt"
publishedAt: "2026-12-13"
featuredImage: "/images/blog/shopify-post-purchase-upsells.webp"
featuredImageAlt: "Illustrated Shopify flow: checkout, order confirmed, post-purchase offer with an add-to-order button, then the thank-you page"
featured: false
draft: false
cta: "shopify"
related:
  - "funnelish-vs-checkout-champ"
  - "checkout-champ-funnel-qa-checklist"
  - "shopify-cro-common-conversion-problems"
---

A **post-purchase upsell on Shopify** is an extra offer shown to a customer right after they've paid, before they reach the thank-you page. Because the order is already placed and the card is already on file, accepting the offer can take a single click. That's why post-purchase offers are a popular way for DTC brands to lift order value without adding friction before checkout.

There are two main ways to do it on Shopify: **use Shopify's post-purchase page through an app**, or **run your funnel and checkout in a platform built for one-click upsells**, such as Funnelish or Checkout Champ, and sync the orders back to Shopify. This guide covers how each works, the limits that catch brands out, and how to set up and test an offer so it actually shows.

## How Shopify's post-purchase page works

Shopify's developer documentation on [product offers](https://shopify.dev/docs/apps/build/checkout/product-offers) describes a post-purchase offer as "an additional sales opportunity that's displayed to customers immediately after they complete checkout". The post-purchase page "appears after the order is confirmed, but before the Thank you page".

Post-purchase offers are provided by **apps** that use Shopify's post-purchase extension. A few points from the same documentation shape how you plan them:

- **One app at a time.** "Only one app can be selected for post-purchase product offers." If you install several upsell apps, you choose which one runs the post-purchase page in your checkout settings.
- **One page.** You get a single post-purchase page (which an app can paginate through several offers).
- **Up to three accepted offers.** "A customer can accept a maximum of three post-purchase offers for each checkout."
- **The card must be on file.** The customer's credit card has to be vaulted before the offer is shown, which is what makes a quick accept possible.

## When the post-purchase page doesn't appear

This is the part most brands only discover after launch. According to Shopify's [limitations list](https://shopify.dev/docs/apps/build/checkout/product-offers), the post-purchase page isn't shown in several common situations:

| Situation | What happens |
| --- | --- |
| Customer pays with a wallet or installments (Apple Pay, Google Pay, Amazon Pay, Klarna, Affirm, Afterpay) | Post-purchase page isn't shown |
| Customer pays with a gift card or any non-credit-card method | Not shown |
| Payment provider requires the CVV to be retained (Shopify lists Braintree, Payflow Pro, PayPal Payments Pro and Eway as examples) | Not supported |
| Order is for local delivery | Offers aren't shown |
| Order has duties, or is in a currency other than the store's default | Offers aren't shown |
| Order wasn't placed through the Online Store sales channel | Not eligible |
| Order total under $0.50 | Not eligible |
| No shipping address (for example, local pickup) | A subscription can't be added post-purchase |

Shopify also notes that post-purchase checkout extensions are in beta and that using them on a live store requires requesting access. That matters if you're building a custom extension; most brands use an existing upsell app instead.

**What this means in practice:** if many of your customers check out with Apple Pay, Google Pay or buy-now-pay-later, a large share of orders may never see the post-purchase page. Check your payment mix before relying on it.

## Option 1: An app on Shopify's post-purchase page

**Best for:** brands that want to keep Shopify's own checkout and add a simple offer after purchase.

**How to set it up:**

1. Choose a post-purchase upsell app from the Shopify App Store that fits your offer type: single product, bundle, subscription upgrade or discount.
2. In your checkout settings, select it as the app for the post-purchase page.
3. Build the offer: product, discount (if any), headline, image and the accept and decline buttons.
4. Set targeting, for example which products or order values trigger which offer.
5. Test it with real test orders (see the checklist below).

**Strengths:** stays inside Shopify's checkout, quick to launch, no change to the main purchase flow.

**Limits:** the restrictions in the table above, one app at a time, and less control over the page design than a custom-built funnel.

## Option 2: A funnel checkout with one-click upsells

**Best for:** brands running paid-traffic funnels that want full control over offers, chained upsells and downsells, and the page design.

Funnel platforms run their own checkout and post-purchase steps, then pass orders back to your store:

- **Funnelish** says its funnels support ["one-click upsells and downsells … with no limit on how many a funnel chains"](https://funnelish.com/how-it-works), and that with its Shopify integration ["every paid funnel order then becomes a normal Shopify order"](https://funnelish.com/funnelish-for-shopify), with the main item, bumps and upsells arriving as one order.
- **Checkout Champ** lists ["True One-Click Upsells"](https://checkoutchamp.com/), order bumps and dynamic upsell offers by product, and says it works with Shopify.

**Strengths:** chained upsells and downsells, full design control, offers configured per funnel or campaign.

**Limits:** it's a bigger setup. You're running a separate checkout, so payments, product sync, tracking and QA all need setting up properly. I've compared the two platforms in [Funnelish vs Checkout Champ](/blog/funnelish-vs-checkout-champ/).

## Which option should you choose?

| | Shopify post-purchase page + app | Funnel checkout (Funnelish / Checkout Champ) |
| --- | --- | --- |
| Checkout | Shopify's own | The funnel platform's |
| Number of offers | One page; up to 3 accepted per checkout | Chained upsells and downsells (per platform) |
| Design control | Limited to the app's options | Full page design |
| Payment coverage | Card payments only (see limits) | Depends on the platform's gateways |
| Setup effort | Low | Higher: checkout, sync, tracking, QA |
| Best for | Storefront brands adding a simple offer | Paid-traffic funnels built around offers |

## What makes a good post-purchase offer

- **Complementary, not competing.** Offer something that makes the first purchase better: a refill, an accessory, a bigger bundle.
- **One clear decision.** One product, one price, one accept button, and a clear way to decline.
- **Honest pricing.** Show exactly what will be charged. Customers who feel tricked here ask for refunds.
- **A downsell when it fits.** If the first offer is declined, a smaller or cheaper option can still convert, where your setup supports it.
- **Fast and mobile-first.** The page should load instantly on a phone, because the customer's attention is already moving on.

## Testing checklist

- [ ] Offer appears after a **card** test order
- [ ] Checked what happens with Apple Pay, Google Pay or installments (it shouldn't break, and you know it won't show)
- [ ] Accepting charges once, with the right amount, and adds to the same order
- [ ] Declining goes straight to the thank-you page, or to the downsell
- [ ] Refresh and back button don't create duplicate charges
- [ ] Order, fulfillment and inventory show the upsell correctly
- [ ] Purchase tracking counts the upsell value without double-counting the order

For the full end-to-end version, see my [funnel QA checklist](/blog/checkout-champ-funnel-qa-checklist/).

## FAQ

### Does Shopify have built-in post-purchase upsells?

Shopify provides the post-purchase page that appears after the order is confirmed, but the offers themselves come from an app that uses Shopify's post-purchase extension. Only one app can run the post-purchase page at a time.

### Why isn't my Shopify post-purchase offer showing?

Usually because the order doesn't qualify. Shopify doesn't show the post-purchase page for wallet or installment payments (such as Apple Pay, Google Pay or Klarna), gift cards, local delivery, orders with duties, orders in a non-default currency, or orders placed outside the Online Store channel. Also check that the right app is selected in your checkout settings.

### How many post-purchase offers can a customer accept?

According to Shopify's documentation, a customer can accept a maximum of three post-purchase offers per checkout.

## The takeaway

Post-purchase upsells on Shopify work best when you pick the right setup for your store. Shopify's post-purchase page with an app suits storefront brands adding a simple offer, as long as you know which orders won't see it. A funnel checkout suits paid-traffic brands that want chained upsells and full control. Either way, test every path with real orders.

If you'd like post-purchase offers or upsell funnels built and tested on Shopify, see my [Shopify development services](/shopify-developer/) or [get in touch](/contact/).
