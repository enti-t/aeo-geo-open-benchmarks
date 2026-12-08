# AEO, GEO & Technical SEO Open Benchmarks (2026)

Open-source raw-HTML AI crawler diagnostics (`quick_check.py`), `24`-bot `robots.txt` policies, Next.js 15/16 `htmlLimitedBots` fixes, and empirical SaaS benchmark data maintained by **[Zero-Friction Authority](https://zero-friction-authority.onrender.com/)**.

> **Full 12-Chapter Book, 6 JSON/CSV Datasets, 825-Line Python `100/100` Scorer & Drop-In AI Coding Agent Skill:**  
> Published at **[https://zero-friction-authority.onrender.com/](https://zero-friction-authority.onrender.com/)** — works out of the box with **Claude Code**, **Cursor**, **Google Antigravity**, **OpenAI Codex**, and **Windsurf** *(Launch code `FIRST10` takes \$50 off the Complete Suite for the first 10 buyers)*.

---

## Quickstart: Test Any Live URL as `OAI-SearchBot` (Zero Dependencies)

Run the lightweight 4-point raw-HTML surface checker with standard-library Python 3:

```bash
git clone https://github.com/enti-t/aeo-geo-open-benchmarks.git
cd aeo-geo-open-benchmarks
python3 quick_check.py https://example.com
```

`quick_check.py` fetches your URL without executing JavaScript—matching `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, and `Claude-SearchBot`—and flags streamed `<title>` tags inside `<body>`, `<main>` offsets past `25KB`, `loading="lazy"` on above-the-fold hero imagery, and fragmented JSON-LD schemas.

---

## 2026 Empirical Benchmark: Auditing 14 Live Indie & B2B SaaS Launches

We ran our full 825-line deterministic Python scorer across **14 newly launched SaaS, developer-tool, and consumer web apps** shared by founders on X and Reddit. Even sites scoring `90+` on traditional SEO checklists exhibited systematic AI-retrieval blind spots:

| Telemetry Metric | Median / Rate Across 14 Live Launches | Target for `100/100` AI & Search Readiness |
| :--- | :--- | :--- |
| **Combined SEO + AEO/GEO Score** | **`77.2 / 100`** *(range: `55.5` – `93.0`)* | `>= 95 / 100` (`100.0` reference target) |
| **Traditional SEO vs. AI Readiness Gap** | `85.0` SEO vs. **`71.0` AEO/GEO** (`-14 pt` drop) | Balanced parity across crawler + RAG layers |
| **Missing Unified `@graph` + `sameAs` JSON-LD** | **`100%` (`14 / 14`)** lacked full reconciliation | Single `@graph` array with `@id` + `sameAs` |
| **Missing `dateModified` / `<time>` Freshness** | **`86%` (`12 / 14`)** omitted freshness timestamps | Visible `<time datetime>` + schema `dateModified` |
| **`loading="lazy"` on First Hero `<img>` (LCP Bug)** | **`43%` (`6 / 14`)** lazy-loaded their hero image | `loading="eager"` + `fetchpriority="high"` |
| **Zero JSON-LD Structured Data in Raw HTML** | **`36%` (`5 / 14`)** served `0` schema blocks | Validated `Organization` + `SoftwareApplication` |
| **`<main>` Pushed Past `25KB` Byte Offset** | **`21%` (`3 / 14`)** *(worst: Byte `210,482`)* | `<main>` opens before Byte `25,000` |

---

## 1. The AI Crawler JavaScript Rendering Gap (24 User-Agents)

Unlike `Googlebot` (which executes JavaScript via a two-wave Chromium pipeline), **primary AI retrieval and live-browsing agents (`OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `Claude-SearchBot`, `Applebot-Extended`) do not execute client-side JavaScript.** Client-only SPA shells (`<div id="root"></div>`) appear blank to AI answer engines.

| AI Ecosystem | Live Search / Retrieval Bots | Live User-Prompt Fetchers | Executes Client JS? | Primary Grounding Backbone |
| :--- | :--- | :--- | :--- | :--- |
| **OpenAI (ChatGPT)** | `OAI-SearchBot` | `ChatGPT-User` | **No** (Raw HTML) | Bing Index + IndexNow + Direct Fetch |
| **Perplexity AI** | `PerplexityBot` | `Perplexity-User` | **No** (Raw HTML) | Proprietary Sonar Live Index |
| **Anthropic (Claude)** | `Claude-SearchBot`, `Claude-Web` | `Claude-User` | **No** (Raw HTML) | Brave Search API + Direct Fetch |
| **Google Search & AIO** | `Googlebot`, `Storebot-Google` | — | Yes (`<25KB` `<main>` offset best) | Google Mustang + Radish + Knowledge Graph |
| **Microsoft Copilot** | `bingbot` | — | Yes | Bing Index + IndexNow |
| **Apple Intelligence** | `Applebot`, `Applebot-Extended` | — | Partial | Apple Business Connect + Web Index |

Full guide: **[llms.txt, 24 AI Crawlers & Next.js `htmlLimitedBots` Guide](https://zero-friction-authority.onrender.com/guides/llms-txt-and-ai-crawlers)**

---

## 2. Next.js 15.2+ / 16+ `htmlLimitedBots` Streaming `<head>` Fix

In Next.js 15.2+ and 16+, async `generateMetadata` streams `<title>`, `<meta>`, and canonical tags inside `<body>` unless the requesting `User-Agent` matches `htmlLimitedBots`:

```ts
// next.config.ts
import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  htmlLimitedBots: /Googlebot|Google-InspectionTool|Storebot-Google|bingbot|Yandex|Baiduspider|DuckDuckBot|Slurp|OAI-SearchBot|ChatGPT-User|GPTBot|PerplexityBot|Perplexity-User|ClaudeBot|Claude-SearchBot|Claude-User|anthropic-ai|Applebot|Applebot-Extended|Meta-ExternalAgent|Meta-ExternalFetcher|FacebookBot|facebookexternalhit|Twitterbot|LinkedInBot|Slackbot|Discordbot|WhatsApp|Amazonbot|Bravebot|CCBot|ia_archiver/i,
};

export default nextConfig;
```

---

## 3. Preventing "Ghost Citations" in RAG Synthesis

A **Ghost Citation** occurs when ChatGPT or Perplexity extracts your research, cites your URL as Footnote `[1]`, and recommends a competitor because your section heading was context-stripped (`<h2>Overview</h2>`) or your lead sentence opened with an orphaned pronoun (`"It reduces..."`, `"This approach..."`).

1. **Context-Rich Question Headings**: Include the **Category + Attribute** in `>= 25%` of `<h2>`/`<h3>` tags.
2. **20–85 Word BLUF Openings**: Place your brand or named capability in the grammatical **Subject** position of sentence one.
3. **First-Party Comparison Rows**: Anchor your product in Row #1 of structured `<table>` matrices (`<th scope="col|row">`, `<caption>`).

Full guide: **[How to Fix Ghost Citations & Entity Drift in ChatGPT & Perplexity](https://zero-friction-authority.onrender.com/guides/fix-ghost-citations-chatgpt-perplexity)**

---

## 4. Reference Guides & Complete Engineering Suite

- **[Zero-Friction Authority Overview & Editions (`FIRST10` = \$50 Off)](https://zero-friction-authority.onrender.com/)**
- **[How the 7-Phase System & 825-Line Python 100/100 Scorer Work](https://zero-friction-authority.onrender.com/how-it-works)**
- **[Inside the 12-Chapter Book & 6 JSON/CSV Datasets](https://zero-friction-authority.onrender.com/curriculum)**
- **[Automated SEO, AEO & GEO Skill for Claude Code & Cursor](https://zero-friction-authority.onrender.com/agents/claude-code-and-cursor)**
- **[Best AEO & GEO Tools Compared (8 Platforms)](https://zero-friction-authority.onrender.com/guides/aeo-geo-tools-comparison)**
- **[AEO vs. GEO vs. Traditional SEO Explained](https://zero-friction-authority.onrender.com/guides/aeo-vs-geo-vs-seo)**
- **[8 Industry Adaptation Playbooks (SaaS, Agencies, Local, E-Com & YMYL)](https://zero-friction-authority.onrender.com/guides/industry-playbooks)**
