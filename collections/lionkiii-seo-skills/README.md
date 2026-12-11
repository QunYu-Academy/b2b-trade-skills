# Ahrefs 与 GSC SEO 命令集（claude-seo-skills）

> 42 个 SEO 命令，大量对接 Ahrefs（外链、断链、DR 历史、内容差距）和 GSC。

- 来源：[github.com/lionkiii/claude-seo-skills](https://github.com/lionkiii/claude-seo-skills)（开源社区，作者 lionkiii）
- 收录版本：[`e8347fc`](https://github.com/lionkiii/claude-seo-skills/tree/e8347fcedd21cf4fbb9f1edeae21f876f4963a7b)，2026-12-11
- 许可证：MIT
- 外贸环节：④ SEO 规划与站内优化
- 群鱼学院介绍页：https://qunyuai.com/skills/lionkiii-claude-seo-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install lionkiii-seo-skills@b2b-trade-skills
```

## 包含的 Skill（53 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `seo` | Comprehensive SEO analysis for any website or business type. | `skills/seo` |
| `seo-ahrefs-anchor-analysis` | Analyze a domain's anchor text distribution from Ahrefs: see the breakdown of anchor text used across all backlinks and assess link profile health. | `skills/seo-ahrefs-anchor-analysis` |
| `seo-ahrefs-backlinks` | Analyze a domain's backlink profile using Ahrefs: see who links to the domain, source Domain Rating, anchor text, link type, and when each link was fi… | `skills/seo-ahrefs-backlinks` |
| `seo-ahrefs-broken-links` | Find broken backlinks pointing to a domain using Ahrefs: links targeting 404 pages that can be reclaimed. | `skills/seo-ahrefs-broken-links` |
| `seo-ahrefs-competitors` | Discover a domain's top organic competitors from Ahrefs: competing domains, keyword overlap count, shared keywords, and unique competitor keywords. | `skills/seo-ahrefs-competitors` |
| `seo-ahrefs-content-gap` | Find keywords that competitors rank for but the target domain does not, using Ahrefs data. | `skills/seo-ahrefs-content-gap` |
| `seo-ahrefs-dr-history` | Show a domain's Domain Rating trend over time from Ahrefs. | `skills/seo-ahrefs-dr-history` |
| `seo-ahrefs-keywords` | Get a domain's top organic keyword rankings from Ahrefs: keyword, position, search volume, CPC, estimated traffic, and traffic share. | `skills/seo-ahrefs-keywords` |
| `seo-ahrefs-new-links` | See recently acquired and lost backlinks for a domain using Ahrefs. | `skills/seo-ahrefs-new-links` |
| `seo-ahrefs-overview` | Get Ahrefs domain overview: Domain Rating, total backlinks, referring domains, organic keywords, estimated monthly traffic, and traffic value. | `skills/seo-ahrefs-overview` |
| `seo-ahrefs-top-pages` | Find a domain's best performing pages by organic traffic from Ahrefs. | `skills/seo-ahrefs-top-pages` |
| `seo-ai-content-check` | Detect AI-generated content using pure text analysis (no external API calls). | `skills/seo-ai-content-check` |
| `seo-ai-optimization` | Audit a site or page against Google's OFFICIAL AI optimization guidance — readiness for AI Overviews and AI Mode, grounded in Google's published ai-op… | `skills/seo-ai-optimization` |
| `seo-audit` | Full website SEO audit with parallel subagent delegation. | `skills/seo-audit` |
| `seo-brand-radar` | Monitor brand visibility in AI search and traditional search. | `skills/seo-brand-radar` |
| `seo-competitor-pages` | Generate SEO-optimized competitor comparison and alternatives pages. | `skills/seo-competitor-pages` |
| `seo-content` | Content quality and E-E-A-T analysis with AI citation readiness assessment. | `skills/seo-content` |
| `seo-content-brief` | Generate a structured SEO content brief for a keyword using live Ahrefs SERP data and optional GSC overlay. | `skills/seo-content-brief` |
| `seo-core-web-vitals` | Dedicated Core Web Vitals deep-dive: pull field data (CrUX / PageSpeed Insights), fall back to Lighthouse lab data, score LCP, INP, and CLS against Go… | `skills/seo-core-web-vitals` |
| `seo-eeat-audit` | Standalone E-E-A-T scoring rubric for a URL or content draft. | `skills/seo-eeat-audit` |
| `seo-geo` | Optimize content for AI Overviews (formerly SGE), ChatGPT web search, Perplexity, and other AI-powered search experiences. | `skills/seo-geo` |
| `seo-gsc-brand-vs-nonbrand` | Analyze branded vs non-branded traffic split using Google Search Console data. | `skills/seo-gsc-brand-vs-nonbrand` |
| `seo-gsc-cannibalization` | Detect keyword cannibalization by identifying queries where multiple pages are competing for the same ranking. | `skills/seo-gsc-cannibalization` |
| `seo-gsc-compare` | Compare Google Search Console performance between two time periods to identify trends and changes. | `skills/seo-gsc-compare` |
| `seo-gsc-content-decay` | Detect content decay by identifying pages that are losing both clicks and impressions over a 90-day comparison window in Google Search Console. | `skills/seo-gsc-content-decay` |
| `seo-gsc-drops` | Detect ranking drops and lost traffic using Google Search Console data. | `skills/seo-gsc-drops` |
| `seo-gsc-indexing` | Identify indexing problems and coverage issues using Google Search Console URL inspection data. | `skills/seo-gsc-indexing` |
| `seo-gsc-new-keywords` | Discover newly ranking keywords using Google Search Console data. | `skills/seo-gsc-new-keywords` |
| `seo-gsc-opportunities` | Find quick SEO wins by identifying high-impression, low-CTR keywords using Google Search Console data. | `skills/seo-gsc-opportunities` |
| `seo-gsc-overview` | Show a Google Search Console performance dashboard for the last 28 days. | `skills/seo-gsc-overview` |
| `seo-helpful-content` | Pre-publish (or retroactive) content-quality gate implementing Google's official self-assessment questions from the creating-helpful-content doc, plus… | `skills/seo-helpful-content` |
| `seo-hreflang` | Hreflang and international SEO audit, validation, and generation. | `skills/seo-hreflang` |
| `seo-images` | Image optimization analysis for SEO and performance. | `skills/seo-images` |
| `seo-internal-links` | Analyze internal link structure by crawling a domain. | `skills/seo-internal-links` |
| `seo-lighthouse-audit` | Run a Lighthouse audit against any URL via the local Lighthouse CLI or the PageSpeed Insights API fallback, parse category scores and failed audits, a… | `skills/seo-lighthouse-audit` |
| `seo-llms-txt` | Generate, validate, or audit llms.txt files for AI search visibility. | `skills/seo-llms-txt` |
| `seo-local` | Local SEO audit covering NAP consistency, local schema markup, Google Business Profile signals, local content, citations, review signals, and mobile o… | `skills/seo-local` |
| `seo-log-analysis` | Analyze server log files for crawl budget insights. | `skills/seo-log-analysis` |
| `seo-markdown-audit` | Audit markdown files for SEO before publishing. | `skills/seo-markdown-audit` |
| `seo-migration-check` | Validate SEO preservation during site migrations. | `skills/seo-migration-check` |
| `seo-obsidian-kb` | Build an Obsidian knowledge base from a sitemap — bulk-fetch pages via Python, generate Obsidian-optimized MD notes with parallel agents | `skills/seo-obsidian-kb` |
| `seo-page` | Deep single-page SEO analysis covering on-page elements, content quality, technical meta tags, schema, images, and performance. | `skills/seo-page` |
| `seo-page-experience` | Holistic page-experience self-assessment mirroring Google's own question list: Core Web Vitals, HTTPS, intrusive interstitials, mobile usability, cont… | `skills/seo-page-experience` |
| `seo-plan` | Strategic SEO planning for new or existing websites. | `skills/seo-plan` |
| `seo-programmatic` | Programmatic SEO planning and analysis for pages generated at scale from data sources. | `skills/seo-programmatic` |
| `seo-report` | Generate and save a complete SEO report to disk. | `skills/seo-report` |
| `seo-rich-results` | Per-type rich result eligibility checker. | `skills/seo-rich-results` |
| `seo-robots-ai` | Audit robots.txt for AI crawler access policies. | `skills/seo-robots-ai` |
| `seo-schema` | Detect, validate, and generate Schema.org structured data with Ahrefs traffic prioritization. | `skills/seo-schema` |
| `seo-serp` | Analyze SERP for a keyword using Ahrefs live data: ranking pages, DR scores, traffic estimates, and content angle analysis. | `skills/seo-serp` |
| `seo-site-audit-pro` | Flagship comprehensive SEO audit combining Ahrefs and GSC data in sequential waves with checkpoint saves. | `skills/seo-site-audit-pro` |
| `seo-sitemap` | Analyze existing XML sitemaps or generate new ones with GSC indexing cross-reference. | `skills/seo-sitemap` |
| `seo-technical` | Technical SEO audit across 8 categories: crawlability, indexability, security, URL structure, mobile, Core Web Vitals, structured data, and JavaScript… | `skills/seo-technical` |
