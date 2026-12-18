---
title: "Checkout Champ Upsells and Downsells: How Step Paths Work"
slug: "checkout-champ-upsells-downsells"
seoTitle: "Checkout Champ Upsells & Downsells: How Paths Work | Meet Khunt"
description: "How Checkout Champ upsells and downsells work: offers in the campaign, upsell pages in the funnel, and the arrows that route yes, no and declined payments."
excerpt: "A Checkout Champ upsell is two things: an offer in the campaign and an upsell page in the funnel. The arrows between pages decide who sees it. Here's how the step path fits together, and where it usually breaks."
category: "checkout-champ"
tags:
  - "Checkout Champ"
  - "Upsells"
  - "Funnels"
  - "Downsells"
author: "meet-khunt"
publishedAt: "2026-12-18"
featuredImage: "/images/blog/checkout-champ-upsells-downsells.webp"
featuredImageAlt: "Illustrated funnel path card showing checkout leading to upsell 1, with yes routing to upsell 2 and no routing to a downsell before the thank-you page"
featured: false
draft: false
cta: "checkout-champ"
related:
  - "checkout-champ-funnel-qa-checklist"
  - "checkout-champ-shopify"
  - "shopify-post-purchase-upsells"
---

A **Checkout Champ upsell** is built from two parts that live in different places. The *offer* (the product, price and billing) sits in the campaign. The *upsell page* sits in the funnel, and the arrows that connect it to other pages decide who sees it and where each button goes next. A downsell is simply another upsell page that the "no" button routes to.

Most upsell problems I see come from those two parts being out of step: the page shows one thing, the offer behind the button charges another, or an arrow sends a customer somewhere nobody planned. This guide walks through how the pieces fit together, using Checkout Champ's own documentation, and how I plan and test the step path when I build these funnels.

## The two halves of a Checkout Champ upsell {#two-halves}

### The offer: what gets charged

In Checkout Champ, [a campaign is "a collection of offers and upsells"](https://help.checkoutchamp.com/funnel-builder/onboarding-and-activation). Each upsell is a product configured as an offer, and its settings decide what the customer is actually charged.

Offers can be added from the funnel's settings or in the CRM campaign. According to the [Offers and Upsells article](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/funnel-visualizer/edit-funnel-settings/offers-and-upsells), you either **Add Existing Product** (configure an offer for a product you already have) or **Add New Product** (create one and apply a billing schedule). The billing type can be one-time or recurring, and upsells have extra options, such as **Use Offer Mid**, which forces the upsell to use the same merchant account as the main offer.

Checkout Champ's onboarding guide also asks you to make sure [all offers and upsells have a gateway applied](https://help.checkoutchamp.com/funnel-builder/onboarding-and-activation). An upsell without one is a classic reason a "yes" click doesn't turn into a charge.

### The page: what the customer sees

The upsell page is a page type in the funnel. Checkout Champ describes it as adding ["the opportunity to make an additional sale (or sales) after checkout"](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/funnel-visualizer/page-types). It has buttons, product selection and cart elements, and each button is tied to the upsell product it submits.

The page is where design and copy live: the headline, the product shot, the "Yes, add this to my order" button and the "No thanks" link. None of that decides the price. If the page says $29 and the offer says $39, the customer is charged $39.

## How the step path works {#how-step-paths-work}

The step path is the order of pages a customer moves through: checkout, then upsells and downsells, then the thank-you page. In Checkout Champ's Funnel Visualizer you build it by drawing arrows between pages.

From the [Connecting Funnel Pages guide](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/funnel-visualizer/connecting-funnel-pages):

- **Drawing an arrow.** You click and drag from one page to the next. A new arrow shows **red** until it's configured.
- **Assigning buttons.** In the arrow's settings you select every button or link on the page that should send the customer along that arrow.
- **Approve and Decline.** On upsell pages, buttons are split into **Approve** and **Decline** options, based on whether the upsell's payment was approved or declined at the gateway. So you can route a failed payment somewhere different from a successful one.
- **Publishing.** Configured arrows turn green, edited arrows show blue until you publish, and changes don't go live until the funnel is published.

If a button isn't assigned to any arrow, the customer gets an error: "No page routing found. Please verify this button or link is set properly on an arrow."

## Where downsells fit {#where-downsells-fit}

A downsell is the offer a customer sees after saying no to an upsell, usually a smaller quantity, a lower price or a lighter version of the same product. In Checkout Champ it's just another upsell page; what makes it a downsell is how it's routed.

The [same guide](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/funnel-visualizer/connecting-funnel-pages) spells out the pattern: the **YES** buttons on the upsell go to the next upsell, the **NO** buttons go to the downsell, and from the downsell both YES and NO go on to the next upsell or the thank-you page.

A typical path with two upsells and one downsell looks like this:

| Page | Yes button goes to | No button goes to |
|---|---|---|
| Checkout | Upsell 1 | n/a (no "no" button) |
| Upsell 1 | Upsell 2 | Downsell 1 |
| Downsell 1 | Upsell 2 | Upsell 2 |
| Upsell 2 | Thank-you page | Thank-you page |

Two details are easy to miss:

- **The downsell has two exits, and both need arrows.** It's common to route its "yes" button and forget the "no thanks" link, which then errors.
- **Declined payments are a third outcome.** If Upsell 1's payment is declined, you choose whether that goes to the thank-you page, the downsell or somewhere else. The docs give both [as examples](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/funnel-visualizer/connecting-funnel-pages), so it's a decision to make, not a default to assume.

## Routing by product, country and customer {#conditional-routing}

Not every customer should see the same upsells. Checkout Champ's arrows can carry conditions, all described in the [Connecting Funnel Pages guide](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/funnel-visualizer/connecting-funnel-pages):

- **Dynamic Upsells.** Route based on the products purchased, including variants and product tags. "Match all selected products" only routes when every selected product was bought. This is how you show a refill offer only to people who bought the starter kit.
- **Countries.** Skip an upsell for specific countries by drawing an arrow past it and assigning those countries to it. That's useful when an upsell product can't ship everywhere.
- **New and repeat customers.** Route returning buyers differently, and an "Include Product Previously Purchased" option covers customers who bought before.

Every condition adds a path, and every path needs testing. A funnel with two upsells, a downsell and a country skip has more routes than most people expect.

## Upgrades: replacing the product instead of adding one {#upgrades}

Sometimes the post-purchase offer isn't "add this" but "upgrade to the bigger pack". Checkout Champ handles that with its [Replacement feature](https://help.checkoutchamp.com/funnel-builder/creating-and-editing-funnels-pages/funnel-visualizer-and-page-builder/page-builder-2.0/page-building-tips/upgrade-or-replace-a-product), which "replace[s] a previously purchased item with a different item, within the same order session". You set it up on the funnel page with the **Replacement** dropdown, choosing which earlier product the upsell replaces.

Pricing an upgrade depends on how your account processes transactions:

- **Standard Transaction Flow:** each upsell is its own transaction, so the upgrade offer should be priced at the *difference* between the original item and the upgrade.
- **Single Transaction Flow:** upsells are processed on the main offer's transaction, so the upgrade offer should be the *full* price of the upgraded item.

Get this wrong and customers are charged twice for the upgrade, or get it at a discount nobody intended. Check which flow the account uses before you price an upgrade.

## How I plan an upsell path before building it {#planning}

When I build Checkout Champ funnels from a Figma design and an offer sheet, I map the path on paper before touching the Funnel Visualizer:

1. **List the offers.** Every upsell and downsell, with product, quantity, price, billing type and whether it's an add-on or a replacement.
2. **Draw every exit.** For each page: where "yes" goes, where "no" goes, and where a declined payment goes.
3. **Mark the conditions.** Which arrows depend on product purchased, country or new vs repeat customer.
4. **Match pages to offers.** Each button on each page is tied to the right offer. The page copy and price have to match the campaign.
5. **Build, then route, then publish.** Pages first, arrows second, and nothing goes live until every arrow is green and the funnel is published.

## Testing the step path {#testing}

A step path can only be checked by walking it. I place live test orders down each route: accept everything, decline everything, decline then accept the downsell, a declined upsell payment, and each conditional route. For each one I check:

- [ ] The customer lands on the page the map says they should
- [ ] Every button and "no thanks" link is routed (no routing errors)
- [ ] The charge in the CRM matches the offer price on the page
- [ ] Replacement offers remove the original item and charge the right amount
- [ ] Recurring upsells bill on the right schedule
- [ ] The purchase and upsell events fire once, with the right values

The full version of that checklist, including tracking and order data, is in my [Checkout Champ funnel QA checklist](/blog/checkout-champ-funnel-qa-checklist/).

## FAQ {#faq}

### Is a downsell a different page type in Checkout Champ?

No. A downsell is an upsell page that the previous upsell's "no" button routes to. The page type is the same; the routing makes it a downsell.

### What happens if an upsell payment is declined?

It follows whatever arrow you've set for the Decline option. Checkout Champ lets you route declined upsell payments separately from approved ones, for example straight to the thank-you page or on to a downsell.

### Can I show different upsells to different customers?

Yes. Arrows can route by products purchased (Dynamic Upsells), by country, and by new or repeat customer, so different buyers can see different offers.

## The takeaway {#takeaway}

A Checkout Champ upsell works when three things agree: the **offer** in the campaign, the **page** the customer sees, and the **arrow** that routes each button. Map every exit before you build, price upgrades for your transaction flow, and walk every path with a test order before traffic arrives.

If you'd rather hand the build off, I set up [Checkout Champ funnels end to end](/checkout-champ-developer/), from Figma and copy to configured offers, step paths and tested checkout. If your store runs on Shopify, see how [Checkout Champ and Shopify fit together](/blog/checkout-champ-shopify/).
