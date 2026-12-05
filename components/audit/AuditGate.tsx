"use client";

import { useState, type FormEvent } from "react";
import Prose from "@/components/content/Prose";
import type { EncryptedAudit } from "@/lib/audits";

/** Same rule as scripts/encrypt-audit.mjs: lower case, letters and digits only. */
const normalise = (p: string) => p.toLowerCase().replace(/[^a-z0-9]/g, "");

const fromB64 = (s: string) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));

async function decrypt(audit: EncryptedAudit, password: string): Promise<string> {
  const baseKey = await crypto.subtle.importKey(
    "raw",
    new TextEncoder().encode(normalise(password)),
    "PBKDF2",
    false,
    ["deriveKey"],
  );
  const key = await crypto.subtle.deriveKey(
    { name: "PBKDF2", salt: fromB64(audit.salt), iterations: audit.iterations, hash: "SHA-256" },
    baseKey,
    { name: "AES-GCM", length: 256 },
    false,
    ["decrypt"],
  );
  const plain = await crypto.subtle.decrypt(
    { name: "AES-GCM", iv: fromB64(audit.iv) },
    key,
    fromB64(audit.data),
  );
  return new TextDecoder().decode(plain);
}

export default function AuditGate({ audit }: { audit: EncryptedAudit }) {
  const [password, setPassword] = useState("");
  const [html, setHtml] = useState<string | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function onSubmit(e: FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      setHtml(await decrypt(audit, password));
    } catch {
      setError("That password didn't work. It's in the email I sent you.");
    } finally {
      setBusy(false);
    }
  }

  if (html) {
    return (
      <article className="section-row pb-24 pt-[24px] lg:pt-[32px]">
        <div className="mx-auto max-w-[780px]">
          <p className="label text-muted">Private store audit · {audit.brand}</p>
          <Prose html={html} className="mt-8" />
        </div>
      </article>
    );
  }

  return (
    <section className="section-row pb-24 pt-[24px] lg:pt-[32px]">
      <div className="relative mx-auto max-w-[560px] overflow-hidden rounded-[28px] border border-white/10 bg-[#111116] px-6 py-14 lg:px-12">
        <div
          aria-hidden
          className="absolute inset-0 bg-[radial-gradient(ellipse_at_50%_120%,rgba(238,33,36,0.35),rgba(238,33,36,0.08)_40%,transparent_70%)]"
        />
        <div className="relative">
          <p className="label text-muted">Private store audit</p>
          <h1 className="mt-4 font-sans text-[34px] leading-[1.05] tracking-[-0.02em] lg:text-[44px]">
            {audit.brand}
          </h1>
          <p className="mt-4 text-[16px] leading-relaxed text-fg/75">
            I put this audit together for {audit.brand} only. Enter the password from my email to open it.
          </p>
          <form onSubmit={onSubmit} className="mt-8 flex flex-col gap-3 sm:flex-row">
            <label htmlFor="audit-password" className="sr-only">
              Password
            </label>
            <input
              id="audit-password"
              type="password"
              autoComplete="off"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Password"
              className="min-w-0 flex-1 rounded-full border border-white/15 bg-black/30 px-5 py-3 text-[16px] text-fg outline-none placeholder:text-faint focus:border-white/40"
            />
            <button type="submit" disabled={busy || !password} className="pill disabled:opacity-50">
              {busy ? "Opening…" : "Open audit"}
            </button>
          </form>
          {error && (
            <p role="alert" className="mt-4 text-[15px] text-accent">
              {error}
            </p>
          )}
        </div>
      </div>
    </section>
  );
}
