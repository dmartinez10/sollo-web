# SEO & GEO Guide — sollo-web

How discoverable Sollo's landing site (https://sollo.my) is in **search engines (SEO)**
and **AI answer engines (GEO** — Generative Engine Optimization: ChatGPT, Perplexity,
Google AI Overviews, Claude, etc.), what's missing, and a prioritized plan to fix it.

Benchmarked against our sister site **TrendRider / AlturaFlow** (`TrendRider/trendrider-web`),
which has a mature setup worth copying.

_Last audited: 2026-06-16. Site is a static multi-page HTML site, no build step, deployed on Vercel._

---

## TL;DR scorecard

| Area | sollo-web today | TrendRider (reference) | Priority |
|---|---|---|---|
| `<title>` per page | ✅ all 7 pages | ✅ template-based | — |
| Meta description | ✅ all pages (some weak) | ✅ | P1 polish |
| Viewport / charset | ✅ | ✅ | — |
| **Open Graph / Twitter cards** | ❌ none | ✅ full + OG image | **P0** |
| **Canonical URLs** | ❌ none | ✅ | **P0** |
| **sitemap.xml** | ❌ none | ✅ generated | **P0** |
| **robots.txt `Sitemap:` line** | ❌ bare file | ✅ | **P0** |
| Favicon / app icons | ❌ not referenced | ✅ | P1 |
| **Structured data (JSON-LD)** | ❌ none | ✅ Org/WebSite/Software/FAQ | **P1** |
| **`llms.txt` (GEO)** | ❌ none | ✅ | **P1** |
| AI-crawler policy in robots | ⚠️ implicit allow | ⚠️ implicit allow | P2 |
| **Multi-language indexability** | ❌ client-side JS only | ⚠️ (also a gap there) | **P0 strategic** |
| Analytics | ❌ none found | ✅ GA + Vercel | P2 |

**Headline:** the foundations (titles, descriptions, mobile, clean URLs via `vercel.json`)
are solid. The gaps that cost us clicks are: **no social-share previews, no structured data,
no sitemap, and — most importantly — our translations are invisible to crawlers.**

---

## The #1 issue: our 7 languages are invisible to search & AI

`index.html` (and the other pages) ship as `lang="en"` and swap text **client-side** based on
`navigator.language` (see the inline script: supported = `en, ja, zh, vi, ko, es, pt`).

Why this hurts:
- **Googlebot crawls with a fixed `Accept-Language` (en-US).** It never triggers the `ja`/`zh`/…
  branches, so only the English copy is ever indexed. The Japanese version — our most important
  audience, people in Japan looking for government support — is **not in the index at all.**
- **There is one URL per page**, so `hreflang` (which needs distinct URLs per language) is impossible.
- **AI answer engines** that fetch the page see English only, so they'll never cite the JP content.

**Options (best → cheapest):**
1. **Generate static per-language pages at distinct URLs** — e.g. `sollo.my/ja/`, `sollo.my/zh/`,
   or `sollo.my/about` + `sollo.my/ja/about`. A small build script renders each language to its own
   HTML file (we already run Python in `scripts/`, so a generator fits). Then add `hreflang`
   alternates linking them. This is the correct fix and unlocks JP/ZH/etc. SEO + GEO.
2. **Pick the primary market and make it the default** — if the core audience is Japanese-speaking,
   serve Japanese as the crawlable default at `/` (keep the client-side switcher for others).
   Cheaper, but only one language gets full SEO.
3. **Status quo + accept English-only indexing** — fine only if English is genuinely the target.

> Recommendation: do **(1)** before spending heavily on the items below — otherwise we're
> optimizing a site that search engines only see in one language.

---

## SEO action plan

### P0 — ship-now wins (biggest click impact, ~1–2 hrs)

**1. Open Graph + Twitter cards on every page.** Right now, when sollo.my is shared on
LINE / WhatsApp / X / Slack / iMessage, there's no title, image, or description card — just a bare
link. This kills click-through. Add to each `<head>` (per-page values):

```html
<!-- Open Graph -->
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Sollo" />
<meta property="og:title" content="Sollo | Information you can trust" />
<meta property="og:description" content="Sollo helps people find and understand Japanese government support." />
<meta property="og:url" content="https://sollo.my/" />
<meta property="og:image" content="https://sollo.my/assets/og-image.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:locale" content="en" />
<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="Sollo | Information you can trust" />
<meta name="twitter:description" content="Sollo helps people find and understand Japanese government support." />
<meta name="twitter:image" content="https://sollo.my/assets/og-image.png" />
```

> Create a dedicated **1200×630 `assets/og-image.png`** (branded, with the Sollo wordmark + tagline).
> Until then, `assets/sollomy-hero.png` can be a temporary fallback.

**2. Canonical URL on every page** (prevents www/duplicate dilution; we already 308 www→apex):

```html
<link rel="canonical" href="https://sollo.my/" />        <!-- index.html -->
<link rel="canonical" href="https://sollo.my/about" />   <!-- about.html, etc. (cleanUrls is on) -->
```

**3. `sitemap.xml`** at the repo root (static — no build needed):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://sollo.my/</loc><priority>1.0</priority></url>
  <url><loc>https://sollo.my/about</loc><priority>0.8</priority></url>
  <url><loc>https://sollo.my/sources</loc><priority>0.8</priority></url>
  <url><loc>https://sollo.my/form</loc><priority>0.6</priority></url>
  <url><loc>https://sollo.my/contact</loc><priority>0.5</priority></url>
  <url><loc>https://sollo.my/privacy</loc><priority>0.3</priority></url>
  <url><loc>https://sollo.my/terms</loc><priority>0.3</priority></url>
</urlset>
```

**4. Upgrade `robots.txt`** (currently just `User-agent: * / Allow: /`) to point at the sitemap:

```
User-agent: *
Allow: /

Sitemap: https://sollo.my/sitemap.xml
```

**5. Favicon + touch icons.** None are referenced. Add `favicon.ico`, `apple-touch-icon.png`,
and a `site.webmanifest`, then link them in `<head>`. (We have `assets/sollomy-logo.png` to derive from.)

Then: submit sollo.my to **Google Search Console** and **Bing Webmaster Tools**, and submit the sitemap.

### P1 — structured data & polish

**6. JSON-LD structured data** (this is what makes rich results in Google *and* feeds AI engines).
TrendRider keeps these in `src/lib/structured-data.ts`. For a static site, drop a `<script type="application/ld+json">`
in `<head>`. Minimum set for the homepage:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://sollo.my/#org",
      "name": "Sollo",
      "url": "https://sollo.my/",
      "logo": "https://sollo.my/assets/sollomy-logo.png",
      "description": "Sollo helps people find and understand Japanese government support programs."
    },
    {
      "@type": "WebSite",
      "@id": "https://sollo.my/#website",
      "url": "https://sollo.my/",
      "name": "Sollo",
      "publisher": { "@id": "https://sollo.my/#org" },
      "inLanguage": ["en", "ja", "zh", "vi", "ko", "es", "pt"]
    },
    {
      "@type": "MobileApplication",
      "name": "Sollo",
      "operatingSystem": "iOS, Android",
      "applicationCategory": "UtilitiesApplication",
      "description": "Find and understand Japanese government support programs you may qualify for.",
      "offers": { "@type": "Offer", "price": "0", "priceCurrency": "JPY" }
    }
  ]
}
</script>
```

> The app is **not published yet** (store badges show "Coming soon"). Don't add `aggregateRating`
> or store URLs until launch; add the App Store / Play `installUrl` then.

**7. FAQ schema** on a page that answers common questions ("What is Sollo?", "Is it free?",
"What support can I find?"). `FAQPage` JSON-LD wins both featured snippets and AI citations.

**8. Tighten thin descriptions.** Some are generic and one drifts off-message:
- `form.html` → "Complete and submit the Sollo online form." (vague)
- `sources.html` → "Official source links used by Sollo." (vague)
- `about.html` → "…solo lifestyle infrastructure for independent living in Japan." — this is a
  **different positioning** than the homepage's "Japanese government support." Pick one message and
  keep keyword focus consistent across pages.

### P2 — measurement & refinement

**9. Analytics.** Add **Vercel Web Analytics** (one snippet, privacy-friendly, no cookie banner) or GA4
so we can see which pages/queries actually pull clicks. TrendRider runs both Vercel Analytics + GA4.

**10. Per-language `hreflang`** — only after P0 option (1) gives us real per-language URLs.

---

## GEO — getting cited by AI answer engines

AI engines (ChatGPT Search, Perplexity, Google AI Overviews, Claude) increasingly sit *between*
users and our site. To get surfaced and cited:

**1. Add an `llms.txt`** at the site root (the emerging convention AI crawlers look for; TrendRider has one).
Keep it short and link-rich:

```
# Sollo

> Sollo is a mobile app that helps people in Japan find and understand the government
> support programs (benefits, subsidies, allowances) they may qualify for, in plain language
> and in their own language. Information is sourced directly from official Japanese government sites.

## Key pages
- [Home](https://sollo.my/): what Sollo is and who it's for
- [Official sources](https://sollo.my/sources): the government sources Sollo pulls from
- [About](https://sollo.my/about): mission and approach

## Legal
- [Privacy Policy](https://sollo.my/privacy)
- [Terms of Service](https://sollo.my/terms)

## Optional
- [Sitemap](https://sollo.my/sitemap.xml)
```

**2. Decide an AI-crawler policy in `robots.txt`.** For a discovery-stage product that *needs reach*,
**allow** them (default). To be explicit and welcoming:

```
# AI answer engines — allowed (we want citations/clicks)
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Google-Extended
Allow: /
```
> Trade-off: `GPTBot` / `Google-Extended` / `ClaudeBot` also feed model *training*; `OAI-SearchBot`
> and `PerplexityBot` are retrieval/citation crawlers. If you ever want citations but **not** training,
> allow the search bots and disallow the training ones. For now, allow all — visibility > caution.

**3. Write for citeability.** AI engines lift clean, factual, self-contained sentences:
- Lead with a crisp definition: **"Sollo is a mobile app that …"** (already close on the homepage — good).
- Our **Official Sources** page is a GEO asset — it signals authority/E-E-A-T and gives engines
  verifiable citations. Keep it current and well-structured.
- Use real headings and short, declarative answers. Add a Q&A/FAQ block (pairs with FAQ schema above).
- Keep facts (eligibility, what's free, languages supported) explicit and up to date.

**4. Structured data doubles as GEO.** The Organization / MobileApplication / FAQ JSON-LD above also
helps AI engines understand the entity "Sollo." One investment, both channels.

---

## What to copy from TrendRider (`TrendRider/trendrider-web`)

- **`src/lib/structured-data.ts`** — modular JSON-LD generators (Organization, WebSite, Article,
  Product, FAQPage, SoftwareApplication, BreadcrumbList). Adapt the shapes for our static pages.
- **`src/components/SEO.tsx`** — single helper that emits title/description/OG/Twitter/canonical + JSON-LD
  together. For us: a small partial or generator script that stamps these into each page's `<head>`.
- **`public/llms.txt`** — copy the format.
- **`public/robots.txt`** with a `Sitemap:` line — copy the pattern.
- **OG image convention** — a static `1200×630` default in the public/assets folder.
- Its **gaps are also lessons:** it has multi-locale content but no `hreflang` alternates and a
  hardcoded `lang="en"` — exactly the trap we must avoid (see "#1 issue" above).

---

## Prioritized checklist

- [ ] **P0** Decide & implement multi-language URL strategy (static per-language pages) — _unlocks JP/ZH SEO+GEO_
- [ ] **P0** Open Graph + Twitter card meta on all 7 pages
- [ ] **P0** Create branded 1200×630 `assets/og-image.png`
- [ ] **P0** `<link rel="canonical">` on all pages
- [ ] **P0** `sitemap.xml` + add `Sitemap:` line to `robots.txt`
- [ ] **P0** Favicon + apple-touch-icon + webmanifest
- [ ] **P0** Submit to Google Search Console + Bing; submit sitemap
- [ ] **P1** JSON-LD: Organization + WebSite + MobileApplication on homepage
- [ ] **P1** FAQ page + FAQPage JSON-LD
- [ ] **P1** `llms.txt` at root
- [ ] **P1** Tighten thin/inconsistent meta descriptions; align positioning
- [ ] **P2** Add Vercel Web Analytics (or GA4)
- [ ] **P2** Explicit AI-crawler rules in `robots.txt`
- [ ] **P2** `hreflang` alternates (after per-language URLs exist)

---

_Most P0/P1 items are quick, snippet-level changes that fit our static setup — ask Claude to
implement them and they'll deploy automatically on push to `main`._
