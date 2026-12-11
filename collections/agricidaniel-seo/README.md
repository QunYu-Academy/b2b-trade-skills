# Claude SEO 全能审计（claude-seo）

> SEO 领域星最多的 skill：40 个子 skill + 子 agent，覆盖技术 SEO、E-E-A-T、Schema、GEO、电商 SEO、外链、内容 brief、Ahrefs/DataForSEO 对接。

- 来源：[github.com/AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)（开源社区，作者 AgriciDaniel）
- 收录版本：[`b209a09`](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f)，2026-12-11
- 许可证：MIT
- 外贸环节：④ SEO 规划与站内优化
- 群鱼学院介绍页：https://qunyuai.com/skills/claude-seo

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install agricidaniel-seo@b2b-trade-skills
```

## 包含的 Skill（35 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `seo` | Comprehensive SEO analysis for any website or business type. | `skills/seo` |
| `seo-agentic` | Audit and fix agent readiness: the Lighthouse Agentic Browsing fraction, accessibility tree for agents, robots.txt and Content-Signal for AI agents, W… | `skills/seo-agentic` |
| `seo-ahrefs` | Ahrefs API analyst (extension). | `extensions/ahrefs/skills/seo-ahrefs` |
| `seo-audit` | Run a full-site SEO audit and return a scored, prioritized report. | `skills/seo-audit` |
| `seo-backlinks` | Analyze a site's backlink profile, anchors, toxic signals, competitors, gaps, and disavow candidates. | `skills/seo-backlinks` |
| `seo-bing` | Bing Webmaster Tools + IndexNow extension. | `skills/seo-bing` |
| `seo-cluster` | Cluster keywords by SERP overlap and design hub-and-spoke content architecture with internal links. | `skills/seo-cluster` |
| `seo-competitor-pages` | Generate SEO-optimized competitor comparison and alternatives pages. | `skills/seo-competitor-pages` |
| `seo-content` | Evaluate page content for usefulness, E-E-A-T, readability, thinness, and AI citation readiness, plus last-mile draft cleanup (AI-typical phrasing and… | `skills/seo-content` |
| `seo-content-brief` | Generate competitive SEO content briefs with per-section word counts, competitor scoring, keyword placement guidance, and page-type templates. | `skills/seo-content-brief` |
| `seo-dataforseo` | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), backlink profiles, on-page analysis, co… | `skills/seo-dataforseo` |
| `seo-drift` | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes, and track regressions over time. | `skills/seo-drift` |
| `seo-ecommerce` | Analyze ecommerce SEO across product pages, product schema, Shopping visibility, marketplace signals, and keyword gaps. | `skills/seo-ecommerce` |
| `seo-firecrawl` | Full-site crawling, scraping, and site mapping via Firecrawl MCP. | `extensions/firecrawl/skills/seo-firecrawl` |
| `seo-flow` | FLOW framework integration: evidence-led SEO using the Find → Leverage → Optimize → Win loop. | `skills/seo-flow` |
| `seo-geo` | Audit and improve content for AI Overviews and answer engines, including citability, entity clarity, crawler access, brand signals, and passage struct… | `skills/seo-geo` |
| `seo-google` | Google SEO APIs: Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX field data with 25-week history, Indexing AP… | `skills/seo-google` |
| `seo-hreflang` | Hreflang and international SEO audit, validation, and generation. | `skills/seo-hreflang` |
| `seo-image-gen` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photography, infographics. | `skills/seo-image-gen` |
| `seo-images` | Image optimization analysis for SEO and performance. | `skills/seo-images` |
| `seo-local` | Audit local SEO, including Google Business Profile, NAP consistency, citations, reviews, local schema, location pages, and multi-location structure. | `skills/seo-local` |
| `seo-maps` | Maps intelligence for local SEO: geo-grid rank tracking, GBP profile auditing via API, review intelligence across Google/Tripadvisor/Trustpilot, cross… | `skills/seo-maps` |
| `seo-matomo` | Matomo Reporting API extension. | `extensions/matomo/skills/seo-matomo` |
| `seo-page` | Analyze one supplied URL across on-page, content, technical metadata, schema, images, and performance. | `skills/seo-page` |
| `seo-plan` | Strategic SEO planning for new or existing websites. | `skills/seo-plan` |
| `seo-posthog` | PostHog MCP extension. PostHog analytics as a GA4 alternative or complement. | `skills/seo-posthog` |
| `seo-profound` | Profound LLM citation tracker (extension). | `extensions/profound/skills/seo-profound` |
| `seo-programmatic` | Programmatic SEO planning and analysis for pages generated at scale from data sources. | `skills/seo-programmatic` |
| `seo-schema` | Detect, validate, or generate Schema.org JSON-LD for a supplied page or entity. | `skills/seo-schema` |
| `seo-seranking` | SE Ranking AI visibility analyst (extension). | `extensions/seranking/skills/seo-seranking` |
| `seo-shopify` | Uncapped, sitemap-complete crawl of a Shopify storefront using the merchant's Crawler Access signature from a project-local .shopify-env, feeding the… | `skills/seo-shopify` |
| `seo-sitemap` | Analyze existing XML sitemaps or generate new ones with industry templates. | `skills/seo-sitemap` |
| `seo-sxo` | Diagnose search-experience and intent mismatches using SERP page types, user stories, and persona scoring. | `skills/seo-sxo` |
| `seo-technical` | Audit technical SEO across crawlability, indexability, security, URLs, mobile, Core Web Vitals, rendering, structured data, and IndexNow. | `skills/seo-technical` |
| `seo-unlighthouse` | Multi-page Lighthouse audit via the MIT-licensed Unlighthouse CLI. | `extensions/unlighthouse/skills/seo-unlighthouse` |
