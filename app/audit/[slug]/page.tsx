import type { Metadata } from "next";
import { notFound } from "next/navigation";
import AuditGate from "@/components/audit/AuditGate";
import { getAudit, getAudits } from "@/lib/audits";

type Params = { slug: string };

export const dynamicParams = false;

/** One private page per encrypted audit in content/audits/. */
export function generateStaticParams(): Params[] {
  return getAudits().map(({ slug }) => ({ slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<Params>;
}): Promise<Metadata> {
  const { slug } = await params;
  const audit = getAudit(slug);
  return {
    title: { absolute: audit ? `Private store audit for ${audit.brand} | Meet Khunt` : "Private audit" },
    description: "A private store audit. Enter the password from the email to open it.",
    /* Private pages: never in search results, never followed, not in the sitemap. */
    robots: { index: false, follow: false, nocache: true },
  };
}

export default async function AuditPage({ params }: { params: Promise<Params> }) {
  const { slug } = await params;
  const audit = getAudit(slug);
  if (!audit) notFound();

  return (
    <main className="flex w-full flex-col items-center overflow-hidden pt-20">
      <AuditGate audit={audit} />
    </main>
  );
}
