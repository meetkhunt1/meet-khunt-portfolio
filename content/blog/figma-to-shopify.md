---
title: "Figma to Shopify: How a Design Becomes a Working Theme"
slug: "figma-to-shopify"
seoTitle: "Figma to Shopify: How a Design Becomes a Theme | Meet Khunt"
description: "Figma to Shopify explained: how a design maps to Shopify sections and blocks, how to prepare the Figma file, the build process, and what designs usually miss."
excerpt: "Turning a Figma design into a Shopify store isn't just coding the screens. It's mapping the design onto Shopify's sections and blocks so the team can edit it, and filling the gaps designs leave. Here's how it works."
category: "shopify"
tags:
  - "Figma to Shopify"
  - "Shopify"
  - "Theme Development"
  - "Shopify Sections"
author: "meet-khunt"
publishedAt: "2026-12-14"
featuredImage: "/images/blog/figma-to-shopify.webp"
featuredImageAlt: "Illustrated Figma frame split into labelled blocks, mapped with arrows onto Shopify theme sections and blocks"
featured: false
draft: false
cta: "shopify"
related:
  - "shopify-development-vs-theme-customization"
  - "white-label-shopify-development-agencies"
  - "when-to-redesign-shopify-store"
---

**Figma to Shopify** means turning a Figma design into a working Shopify theme: real pages, built in Liquid, HTML, CSS and JavaScript, that match the design and stay editable in Shopify's theme editor. Done well, the store looks like the design file *and* the brand's team can change text, images and section order without calling a developer.

The key is that a Figma design is a set of static screens, while a Shopify store is a system of **templates, sections and blocks** filled with live product data. This guide explains how the design maps onto that system, how to prepare the Figma file, how the build runs, and what designs usually leave out. I build Figma-to-Shopify projects for DTC brands and for agencies, so this is the process I follow.

## How Shopify themes are structured

Shopify's [theme architecture](https://shopify.dev/docs/storefronts/themes/architecture) is what the design gets translated into:

- **Templates** decide what appears on each type of page (home, product, collection and so on). In Online Store 2.0 themes, Shopify describes JSON templates as data files that list which sections appear on a page by default.
- **Sections** are the main building units of a page: a hero, a product grid, a testimonial strip.
- **Blocks** sit inside sections and can be added, removed and reordered, such as individual slides, features or FAQ items.

Shopify's [Online Store 2.0](https://shopify.dev/docs/storefronts/themes/os20) lets merchants add and remove sections on any page in the theme editor. So the goal of a Figma-to-Shopify build is to turn the design into **well-made sections and blocks**, not hard-coded pages.

## Mapping a Figma design onto Shopify

The most important step happens before any code: deciding how each part of the design becomes a section, a block or a setting.

| In the Figma design | Becomes in Shopify | Why |
| --- | --- | --- |
| A page layout (home, product, collection) | A template using sections | So the team can rearrange the page |
| A distinct band of the page (hero, feature row, reviews) | A section | Reusable across pages |
| Repeating items inside a band (slides, features, FAQs) | Blocks | Add, remove and reorder in the editor |
| Text, images, links, colours in a band | Section and block settings | Editable without code |
| Product name, price, variants, stock | Shopify product data | Updates automatically from the admin |
| Repeated elements (buttons, badges, cards) | Shared snippets and styles | One change updates everywhere |

A good section map means one design can serve many pages, and the store keeps working as products and content change.

## Three ways to build a Figma design in Shopify

| Approach | What it means | When it fits |
| --- | --- | --- |
| **Adapt an existing theme** | Style a well-built theme to match the design | The design is close to a standard theme layout |
| **Custom sections on an existing theme** | Keep the theme's foundations; build new sections for the custom parts | The design has distinctive pages or bands, but standard checkout, cart and account behaviour |
| **Fully custom theme** | Build the theme from the ground up to the design | The design departs heavily from standard themes, or the brand needs full control |

Many projects land in the middle: a solid theme as the base, with custom sections built for the pages that make the brand distinctive. If you're weighing how much custom work you need, [Shopify development vs theme customization](/blog/shopify-development-vs-theme-customization/) covers the difference.

## How to prepare the Figma file

A complete file avoids guesswork, rework and surprises. Before handing a design over:

- [ ] **Mobile and desktop frames** for every page. Many shoppers will see the mobile version first, so the mobile design matters as much as the desktop one.
- [ ] **Real content lengths:** long product names, long reviews, short and long descriptions
- [ ] **States:** hover, active, disabled, sold out, sale price, out-of-stock variant, empty collection, form errors
- [ ] **Components** for repeated elements (buttons, product cards, badges), so they're built once and reused
- [ ] **Interactions noted:** sliders, tabs, accordions, sticky elements, the cart drawer
- [ ] **Exported assets:** icons as SVG, images at high resolution, fonts you have licences to use on the web
- [ ] **A note on what should be editable** by the brand's team, and what can stay fixed

## What designs usually miss

Even good designs leave gaps that only show up once real products and real shoppers arrive. I check these at the start of every project:

- **Variant selection:** how size and colour options look when there are many, and what happens when one is unavailable
- **Long and short content:** a 60-character product name, or a product with no reviews yet
- **Cart drawer and cart page:** often not designed in detail
- **Search, 404, account and policy pages:** easy to forget, but customers see them
- **Apps on the page:** reviews, subscriptions and upsell apps add their own elements that need styling
- **Tablet widths:** layouts between phone and desktop

Agreeing how these should look up front is what keeps the finished store looking like the design.

## The build process

1. **Review the Figma file** and agree the section map: what becomes a section, a block or a setting.
2. **Build on an unpublished theme** in the store, so the live store keeps selling throughout.
3. **Build sections** in Liquid, HTML, CSS and JavaScript, with settings that match the design and are clearly labelled in the theme editor.
4. **Set up templates and content,** using real products so the pages are tested with real data.
5. **QA across devices and browsers,** including the states and edge cases above, plus a test order through cart and checkout.
6. **Hand over** with notes on how to edit each section, then publish when the brand signs off.

For agencies, this same process works white label: the agency owns the design and client, and the developer builds under the agency's name. See [white label Shopify development](/blog/white-label-shopify-development-agencies/).

## FAQ

### How long does a Figma to Shopify build take?

It depends on the number of unique pages and sections, how custom they are, and how complete the Figma file is. A landing page or a single redesigned page is a much smaller job than a full store with custom product, collection and home pages. A complete file with mobile frames and states shortens it.

### Will we be able to edit the store after it's built?

You should be. When the design is built as sections and blocks with settings, your team can change text, images, links and section order in the theme editor. Ask for that explicitly, because hard-coded pages look the same on launch day but are much harder to update.

### Do we need a fully custom theme?

Not always. If most of the design fits within a well-built theme, styling it and adding custom sections for the distinctive parts is often faster and easier to maintain. A fully custom theme makes sense when the design departs significantly from standard theme layouts.

## The takeaway

Figma to Shopify works best when the design is mapped onto Shopify's templates, sections and blocks before any code is written, the Figma file covers mobile and real-world states, and the build happens on an unpublished theme with real products. The result matches the design and stays easy for your team to run.

If you have a Figma design ready for Shopify, see my [Shopify development services](/shopify-developer/) or [get in touch](/contact/).
