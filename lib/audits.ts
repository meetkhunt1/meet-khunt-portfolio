import fs from "node:fs";
import path from "node:path";

/**
 * Private store audits: one encrypted JSON per brand in content/audits/,
 * written by scripts/encrypt-audit.mjs. The report itself is ciphertext; only
 * the slug and brand name are readable.
 */
export type EncryptedAudit = {
  slug: string;
  brand: string;
  created: string;
  iterations: number;
  salt: string;
  iv: string;
  data: string;
};

const DIR = path.join(process.cwd(), "content", "audits");

export function getAudits(): EncryptedAudit[] {
  if (!fs.existsSync(DIR)) return [];
  return fs
    .readdirSync(DIR)
    .filter((f) => f.endsWith(".json"))
    .map((f) => JSON.parse(fs.readFileSync(path.join(DIR, f), "utf8")) as EncryptedAudit);
}

export function getAudit(slug: string): EncryptedAudit | undefined {
  return getAudits().find((a) => a.slug === slug);
}
