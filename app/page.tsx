import Footer from "@/components/layout/Footer";
import Hero from "@/components/sections/Hero";
import Services from "@/components/sections/Services";
import SelectedWork from "@/components/sections/SelectedWork";
import Process from "@/components/sections/Process";
import Tools from "@/components/sections/Tools";
import About from "@/components/sections/About";
import HomeFaq from "@/components/sections/HomeFaq";
import Contact from "@/components/sections/Contact";
import type { Metadata } from "next";
import { HOME_FAQ, SERVICES, SITE } from "@/lib/data";

/* Title and description come from the layout; this only adds the canonical,
   which the home page was missing. */
export const metadata: Metadata = { alternates: { canonical: "/" } };
import { CC_PATH } from "@/lib/checkout-champ";
import {
  PERSON_ID,
  SITE_URL,
  WEBSITE_ID,
  jsonLd,
  personSchema,
  websiteSchema,
} from "@/lib/schema";

/* Who Meet is and what he sells, for search engines and AI assistants. */
const structuredData = jsonLd([
  personSchema([
    "Shopify development",
    "Shopify Liquid",
    "Checkout Champ",
    "Funnelish",
    "Landing pages",
    "Advertorials",
    "Conversion rate optimization",
    "Figma to Shopify",
    "HTML",
    "CSS",
    "JavaScript",
  ]),
  websiteSchema(),
  {
    "@type": "ProfessionalService",
    "@id": `${SITE_URL}/#service`,
    name: "Meet Khunt - Ecommerce Development",
    url: `${SITE_URL}/`,
    description: SITE.description,
    founder: { "@id": PERSON_ID },
    areaServed: "Worldwide",
    knowsLanguage: "en",
    makesOffer: [
      ...SERVICES.map((s) => ({
        "@type": "Offer",
        itemOffered: { "@type": "Service", name: s.label, description: s.blurb },
      })),
      {
        "@type": "Offer",
        itemOffered: {
          "@type": "Service",
          name: "Checkout Champ Development",
          url: `${SITE_URL}${CC_PATH}`,
        },
      },
    ],
  },
  {
    "@type": "WebPage",
    "@id": `${SITE_URL}/#webpage`,
    url: `${SITE_URL}/`,
    name: SITE.title,
    isPartOf: { "@id": WEBSITE_ID },
    about: { "@id": PERSON_ID },
  },
  {
    "@type": "FAQPage",
    "@id": `${SITE_URL}/#faq`,
    mainEntity: HOME_FAQ.items.map((item) => ({
      "@type": "Question",
      name: item.q,
      acceptedAnswer: { "@type": "Answer", text: item.a },
    })),
  },
]);

export default function Home() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: structuredData }} />
      <main className="flex w-full flex-col items-center overflow-hidden">
        <Hero />
        <Services />
        <SelectedWork />
        <Process />
        <Tools />
        <About />
        <HomeFaq />
        <Contact />
        <Footer />
      </main>
    </>
  );
}
