"use client";

import { useEffect, useRef, useState, type FormEvent } from "react";
import Prose from "@/components/content/Prose";
import "./audit.css";
import type { EncryptedAudit } from "@/lib/audits";
import { track, watchReport } from "./track";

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

const pwKey = (slug: string) => `audit-pw:${slug}`;

export default function AuditGate({ audit }: { audit: EncryptedAudit }) {
  const [password, setPassword] = useState("");
  const [html, setHtml] = useState<string | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [checking, setChecking] = useState(true);
  const reportRef = useRef<HTMLDivElement>(null);

  /* First visit in this tab session: log the view. Already unlocked in this
     session: open the report straight away with the remembered password. */
  useEffect(() => {
    let saved: string | null = null;
    try {
      saved = sessionStorage.getItem(pwKey(audit.slug));
    } catch {
      /* storage blocked */
    }
    track(audit.slug, "view", {
      brand: audit.brand,
      restored: Boolean(saved),
      ref: document.referrer.slice(0, 150),
      width: window.innerWidth,
    });
    const attempt = saved ? decrypt(audit, saved) : Promise.reject(new Error("no saved password"));
    attempt
      .then(setHtml)
      .catch(() => {
        try {
          if (saved) sessionStorage.removeItem(pwKey(audit.slug));
        } catch {
          /* ignore */
        }
      })
      .finally(() => setChecking(false));
  }, [audit]);

  useEffect(() => {
    if (!html || !reportRef.current) return;
    return watchReport(audit.slug, audit.brand, reportRef.current);
  }, [html, audit]);

  async function onSubmit(e: FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      const result = await decrypt(audit, password);
      try {
        sessionStorage.setItem(pwKey(audit.slug), password);
      } catch {
        /* storage blocked: they just type it again next time */
      }
      track(audit.slug, "unlock", { brand: audit.brand });
      setHtml(result);
    } catch {
      track(audit.slug, "wrong_password", { brand: audit.brand });
      setError("That password didn't work. It's in the email I sent you.");
    } finally {
      setBusy(false);
    }
  }

  if (checking && !html) {
    return <section className="section-row min-h-[60vh]" aria-busy="true" />;
  }

  if (html) {
    return (
      <article className="section-row pb-24 pt-[24px] lg:pt-[32px]">
        <div ref={reportRef} className="audit-report mx-auto max-w-[860px]">
          <Prose html={html} />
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
