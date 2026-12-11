# 本地 SEO 技能包（localseoskills）

> 40 个本地 SEO skill：Google 商家资料优化、Bing Places、Apple 商家、本地 AI 搜索。

- 来源：[github.com/garrettjsmith/localseoskills](https://github.com/garrettjsmith/localseoskills)（开源社区，作者 garrettjsmith）
- 收录版本：[`2e59da8`](https://github.com/garrettjsmith/localseoskills/tree/2e59da89a1cb47d5d6051ad9b4c9a7642c01570a)，2026-12-11
- 许可证：MIT
- 外贸环节：⑦ 搜索数据与排名监测
- 群鱼学院介绍页：https://qunyuai.com/skills/localseoskills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install localseoskills@b2b-trade-skills
```

## 包含的 Skill（40 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `ahrefs-tool` | When the user wants backlink analysis, link gap analysis, competitor link profiles, referring domain data, or link building research. | `skills/ahrefs-tool` |
| `ai-local-search` | When the user wants to optimize for AI-powered local search results including Google AI Overviews, AI Mode, ChatGPT, Gemini, Perplexity, or Grok. | `skills/ai-local-search` |
| `apple-business-connect` | When the user wants to optimize their Apple Maps listing, set up Apple Business Connect, or improve visibility in Apple's ecosystem. | `skills/apple-business-connect` |
| `bing-places` | When the user wants to optimize their Bing Maps listing, set up Bing Places for Business, or improve visibility in Microsoft's search ecosystem. | `skills/bing-places` |
| `brief` | Manages persistent work state (briefs) for local SEO engagements. | `skills/brief` |
| `brightlocal-tool` | When the user wants citation audits, citation building, review monitoring across platforms, GBP audit scoring, or white-label local SEO reports. | `skills/brightlocal-tool` |
| `client-deliverables` | When the user needs to create a client-facing document such as an SEO audit, proposal, scope of work, competitive analysis report, onboarding document… | `skills/client-deliverables` |
| `dataforseo-tool` | When the user needs bulk SERP data, local pack data at scale, keyword volumes for hundreds of terms at once, Google Maps business data programmaticall… | `skills/dataforseo-tool` |
| `dispatch` | Quick-reference for which skills to load together based on what the user is asking. | `skills/dispatch` |
| `gbp-api-automation` | When the user wants to programmatically manage Google Business Profiles at scale via API, automate GBP updates, build GBP management tools, or integra… | `skills/gbp-api-automation` |
| `gbp-optimization` | When the user wants to set up, optimize, or manage a Google Business Profile, or improve visibility in Google's local map pack. | `skills/gbp-optimization` |
| `gbp-posts` | When the user wants to create, schedule, or optimize Google Business Profile posts. | `skills/gbp-posts` |
| `gbp-suspension-recovery` | When the user's Google Business Profile has been suspended, disabled, or is under review. | `skills/gbp-suspension-recovery` |
| `geogrid-analysis` | When the user wants to analyze local ranking data using geogrid scans, interpret map pack rankings across a geographic area, or understand ARP/ATRP/So… | `skills/geogrid-analysis` |
| `google-analytics-tool` | When the user wants traffic data, conversion tracking, user behavior on location pages, GBP traffic attribution, or geographic traffic patterns. | `skills/google-analytics-tool` |
| `google-search-console-tool` | When the user wants to know what queries drive traffic to their site, which pages are indexed, click-through rates, organic search performance, or tec… | `skills/google-search-console-tool` |
| `local-citations` | When the user wants to build citations, fix NAP inconsistencies, manage business directory listings, or audit citation presence. | `skills/local-citations` |
| `local-competitor-analysis` | When the user wants to analyze local search competitors, benchmark against map pack rivals, or understand why competitors outrank them. | `skills/local-competitor-analysis` |
| `local-content-briefs` | Generate complete semantic content briefs for local SEO content — location pages, service pages, blog posts, FAQ content, and pillar pages. | `skills/local-content-briefs` |
| `local-content-strategy` | Build a complete local content strategy from keyword research output. | `skills/local-content-strategy` |
| `local-falcon-tool` | When the user wants to run a geogrid scan, check existing scan reports, track ranking trends over time, monitor GBP changes via Falcon Guard, or analy… | `skills/local-falcon-tool` |
| `local-keyword-research` | When the user wants to research keywords for a local business, find local search opportunities, build a keyword map for location pages, or understand… | `skills/local-keyword-research` |
| `local-landing-pages` | When the user wants to create location pages, service-area pages, city pages, or locally-relevant content for SEO. | `skills/local-landing-pages` |
| `local-link-building` | When the user wants to build local backlinks, earn links from community organizations, or develop a local link building strategy. | `skills/local-link-building` |
| `local-markets` | Country-specific local SEO facts for businesses outside the United States. | `skills/local-markets` |
| `local-ppc-ads` | When the user wants to run geographically targeted Google Ads (PPC) campaigns for a local business. | `skills/local-ppc-ads` |
| `local-reporting` | When the user wants to create local SEO reports, track local ranking performance, set up reporting dashboards, or communicate results to clients. | `skills/local-reporting` |
| `local-schema` | When the user wants to implement LocalBusiness structured data, location schema, or local-specific JSON-LD markup. | `skills/local-schema` |
| `local-search-ads` | When the user wants to run ads that appear inside the Google Maps local pack / map pack results. | `skills/local-search-ads` |
| `local-seo-audit` | When the user wants to audit, review, or diagnose a business's local search presence. | `skills/local-seo-audit` |
| `localseodata-tool` | When the user wants to pull local SEO data — SERP results, local pack rankings, business profile data, reviews, citations, audits, geogrid scans, keyw… | `skills/localseodata-tool` |
| `lsa-ads` | When the user wants help with Google Local Services Ads (LSAs), the pay-per-lead ad format with the Google Verified badge. | `skills/lsa-ads` |
| `lsa-spy-tool` | When the user wants to check Local Services Ads rankings, see who's ranking in LSA results, monitor LSA competitive landscape, or track LSA ranking ch… | `skills/lsa-spy-tool` |
| `multi-location-seo` | When the user manages SEO across multiple business locations (10-500+). | `skills/multi-location-seo` |
| `review-management` | When the user wants to generate more reviews, respond to reviews, build a review strategy, or manage online reputation. | `skills/review-management` |
| `screaming-frog-tool` | When the user wants a technical site audit, crawl data analysis, location page quality checks, duplicate content detection, schema validation at scale… | `skills/screaming-frog-tool` |
| `semrush-tool` | When the user wants keyword research with search volume, competitive keyword analysis, site audit data, position tracking, or competitor organic analy… | `skills/semrush-tool` |
| `serpapi-tool` | When the user wants to check live SERP results for a keyword, see what's in the local pack right now, check People Also Ask, see AI Overviews, verify… | `skills/serpapi-tool` |
| `service-area-seo` | When the user operates a service-area business (SAB) without a public storefront. | `skills/service-area-seo` |
| `whitespark-tool` | When the user wants citation gap analysis, managed citation building, review generation campaigns, or local rank tracking. | `skills/whitespark-tool` |
