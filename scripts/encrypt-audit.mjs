/**
 * Encrypts a private store audit for /audit/<slug>/.
 *
 *   node scripts/encrypt-audit.mjs <report.md> <slug> <password> "<Brand name>"
 *
 * The Markdown report is turned into HTML and encrypted with AES-256-GCM, using
 * a key derived from the password (PBKDF2-SHA256). Only the encrypted JSON is
 * written to content/audits/<slug>.json, so the report text never sits in this
 * repository or in the built site as plain text. The page asks for the
 * password and decrypts in the visitor's browser.
 *
 * Passwords are normalised the same way here and in the browser: lower case,
 * letters and digits only ("Rag Cutter" and "ragcutter" both work).
 */
import fs from "node:fs";
import path from "node:path";
import { webcrypto as crypto } from "node:crypto";
import { marked } from "marked";

const [, , reportPath, slug, password, brand] = process.argv;
if (!reportPath || !slug || !password || !brand) {
  console.error('Usage: node scripts/encrypt-audit.mjs <report.md> <slug> <password> "<Brand name>"');
  process.exit(1);
}
if (!/^[a-z0-9-]+$/.test(slug)) {
  console.error("Slug must be lower-case letters, digits and dashes.");
  process.exit(1);
}

const ITERATIONS = 250000;
const normalise = (p) => p.toLowerCase().replace(/[^a-z0-9]/g, "");

/* Tool icons: write {{shopify}}, {{google}}, {{meta}}... in the report. */
const icons = JSON.parse(fs.readFileSync(path.join(path.dirname(new URL(import.meta.url).pathname), "audit-icons.json"), "utf8"));
const md = fs.readFileSync(reportPath, "utf8").replace(/\{\{(\w+)\}\}/g, (m, k) => icons[k] ?? m);
let html = await marked.parse(md, { gfm: true });
/* Screenshots sit next to the report; inline them so they are encrypted too. */
const mime = { jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", webp: "image/webp", gif: "image/gif" };
html = html.replace(/src="(?!https?:|data:)([^"]+)"/g, (m, rel) => {
  const file = path.resolve(path.dirname(reportPath), rel);
  const ext = path.extname(file).slice(1).toLowerCase();
  if (!fs.existsSync(file) || !mime[ext]) throw new Error(`Image not found or unsupported: ${rel}`);
  return `src="data:${mime[ext]};base64,${fs.readFileSync(file).toString("base64")}" loading="lazy"`;
});
const salt = crypto.getRandomValues(new Uint8Array(16));
const iv = crypto.getRandomValues(new Uint8Array(12));
const baseKey = await crypto.subtle.importKey(
  "raw",
  new TextEncoder().encode(normalise(password)),
  "PBKDF2",
  false,
  ["deriveKey"],
);
const key = await crypto.subtle.deriveKey(
  { name: "PBKDF2", salt, iterations: ITERATIONS, hash: "SHA-256" },
  baseKey,
  { name: "AES-GCM", length: 256 },
  false,
  ["encrypt"],
);
const cipher = new Uint8Array(
  await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, new TextEncoder().encode(html)),
);

const b64 = (u8) => Buffer.from(u8).toString("base64");
const out = {
  slug,
  brand,
  created: new Date().toISOString().slice(0, 10),
  iterations: ITERATIONS,
  salt: b64(salt),
  iv: b64(iv),
  data: b64(cipher),
};
const dir = path.join(process.cwd(), "content", "audits");
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, `${slug}.json`), JSON.stringify(out, null, 2) + "\n");
console.log(`Wrote content/audits/${slug}.json -> https://meetkhunt.com/audit/${slug}/`);
