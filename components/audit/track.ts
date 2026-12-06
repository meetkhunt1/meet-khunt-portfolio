/**
 * Audit page tracking. Each audit is made for one known prospect, so we only
 * record what happens on the page (opened, unlocked, read, clicked), never
 * anything about the visitor beyond the browser/device line.
 *
 * Events go to /t/a.php (logged on the server, alerts emailed to Meet) and to
 * GA4 as audit_<event>.
 */
const ENDPOINT = "/t/a.php";

function rid() {
  return Math.random().toString(36).slice(2, 10) + Date.now().toString(36);
}

function stored(storage: () => Storage, key: string) {
  try {
    const s = storage();
    let v = s.getItem(key);
    if (!v) {
      v = rid();
      s.setItem(key, v);
    }
    return v;
  } catch {
    return rid();
  }
}

type Data = Record<string, string | number | boolean>;

export function track(slug: string, event: string, data: Data = {}) {
  if (typeof window === "undefined") return;
  const body = JSON.stringify({
    slug,
    event,
    sid: stored(() => sessionStorage, "audit-sid"),
    vid: stored(() => localStorage, "audit-vid"),
    data,
  });
  try {
    const ok = navigator.sendBeacon?.(ENDPOINT, new Blob([body], { type: "application/json" }));
    if (!ok) {
      void fetch(ENDPOINT, { method: "POST", body, keepalive: true, headers: { "Content-Type": "application/json" } });
    }
  } catch {
    /* tracking must never break the page */
  }
  try {
    const w = window as unknown as { gtag?: (...a: unknown[]) => void };
    w.gtag?.("event", `audit_${event}`, { audit_slug: slug, ...data });
  } catch {
    /* ignore */
  }
}

/**
 * Reading behaviour once the report is visible: scroll depth (25/50/75/100),
 * which sections were seen, time actually spent on the page, link clicks and
 * a summary when the visitor leaves.
 */
export function watchReport(slug: string, brand: string, root: HTMLElement) {
  const sent = new Set<string>();
  const once = (key: string, event: string, data: Data) => {
    if (sent.has(key)) return;
    sent.add(key);
    track(slug, event, data);
  };

  let maxScroll = 0;
  const onScroll = () => {
    const rect = root.getBoundingClientRect();
    const seen = Math.min(1, Math.max(0, (window.innerHeight - rect.top) / rect.height));
    const pct = Math.round(seen * 100);
    maxScroll = Math.max(maxScroll, pct);
    for (const m of [25, 50, 75, 100]) {
      if (pct >= (m === 100 ? 97 : m)) once(`s${m}`, "scroll", { percent: m });
    }
  };
  window.addEventListener("scroll", onScroll, { passive: true });

  const headings = [...root.querySelectorAll("h2")];
  const io = new IntersectionObserver(
    (entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        const title = (e.target.textContent || "").trim().slice(0, 80);
        once(`h:${title}`, "section", { title });
      }
    },
    { threshold: 0.6 },
  );
  headings.forEach((h) => io.observe(h));

  let seconds = 0;
  const tick = window.setInterval(() => {
    if (document.visibilityState !== "visible") return;
    seconds += 5;
    if (seconds % 30 === 0) track(slug, "time", { seconds, scroll: maxScroll });
  }, 5000);

  const onClick = (ev: MouseEvent) => {
    const a = (ev.target as HTMLElement).closest("a");
    if (!a) return;
    const label = (a.textContent || "").trim().slice(0, 60) || a.href;
    once(`c:${a.href}`, "click", { label, href: a.href, brand });
  };
  root.addEventListener("click", onClick);

  const onLeave = () => once("leave", "leave", { seconds, scroll: maxScroll });
  window.addEventListener("pagehide", onLeave);

  onScroll();
  return () => {
    window.removeEventListener("scroll", onScroll);
    window.removeEventListener("pagehide", onLeave);
    root.removeEventListener("click", onClick);
    io.disconnect();
    window.clearInterval(tick);
  };
}
