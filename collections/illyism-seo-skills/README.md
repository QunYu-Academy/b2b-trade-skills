# 30 个开源 SEO 技能（seo-skills）

> 30 个 SEO skill：技术 SEO 吐槽式审计、Ahrefs 调研、AI SEO 报告、博客翻新、内容覆盖、屏蔽 AI 爬虫等。

- 来源：[github.com/Illyism/seo-skills](https://github.com/Illyism/seo-skills)（开源社区，作者 Illyism）
- 收录版本：[`8611e46`](https://github.com/Illyism/seo-skills/tree/8611e46c9252823953d743c0ba5dc55e9d8c4649)，2026-12-11
- 许可证：MIT
- 外贸环节：④ SEO 规划与站内优化
- 群鱼学院介绍页：https://qunyuai.com/skills/illyism-seo-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install illyism-seo-skills@b2b-trade-skills
```

## 包含的 Skill（32 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `ahrefs-research` | Pulls Ahrefs data through the official MCP server or API v3 and ships a competitor gap Kanban with scaffolded pages, a clean link-replication CSV, Red… | `seo/ahrefs-research` |
| `ai-seo-report` | Write the AI SEO Tracker report brief from live MCP data. | `seo/ai-seo-report` |
| `aiseotracker` | AI SEO Tracker setup skill. Use when the user wants AI search visibility, ChatGPT or Perplexity rankings, citation tracking, or MCP connection help. | `seo/aiseotracker` |
| `awesome-tools` | Submit a software tool to Awesome Tools using the JSON API or browser WebMCP tools, and complete the free backlink path or review the paid listing opt… | `seo/awesome-tools` |
| `blitz-copy` | Writes high-converting landing pages, hero headlines, cold outreach emails, social hooks, video intros, and SERP titles using the Hook, Spike, and Pay… | `copywriting/blitz-copy` |
| `blitz-seo` | Runs a focused 30-day SEO sprint that concentrates search-intent alignment, internal link equity, first-hand proof, and targeted backlinks onto a sing… | `seo/blitz-seo` |
| `block-ai-scrapers` | Block AI coding agents (Claude Code, Cursor, OpenCode, Grok, Codex, ChatGPT, Perplexity), WebFetch tools, CLI scrapers, and headless browsers from scr… | `seo/block-ai-scrapers` |
| `blog-refresher` | Refresh and improve existing blog posts to outrank competitors using a 6-phase content audit and SERP gap analysis. | `seo/blog-refresher` |
| `content-coverage` | Plan and write blog posts that cover missing AI search prompts from live MCP data. | `seo/content-coverage` |
| `customer-journey` | Map how customers discover, evaluate, and choose a product across Google, AI chatbots (ChatGPT, Claude, Perplexity), and social platforms, using the 5… | `marketing/customer-journey` |
| `dataforseo-serp` | Pulls live Google SERPs, keyword volume and CPC, AI Overview references, and LLM answer citations from DataForSEO (MCP or REST v3) and ships keyword-c… | `seo/dataforseo-serp` |
| `diff-marketing` | Generate customer-focused marketing content from recent git changes, commits, merged pull requests, and shipped features. | `marketing/diff-marketing` |
| `directory-submissions` | Launch and submit a startup, SaaS, AI tool, or MCP server across 50+ high-DR software review sites, startup launchpads, MCP registries, and GitHub Awe… | `seo/directory-submissions` |
| `domain-migration` | Executes a domain rebrand, subdomain-to-subfolder merge, or blog URL consolidation with zero ranking loss, shipping a verified 1-to-1 redirect config,… | `seo/domain-migration` |
| `google-search-console` | Query Google Search Console via the 4 free read-only Search Console tools on LinkDR's hosted MCP (https://linkdr.com/mcp, no GCP project or service ac… | `seo/google-search-console` |
| `honest-link-outreach` | Generate a vetted backlink outreach batch (`seo/outreach-batch-YYYY-MM-DD.md`) with a SEND/CUT prospect table, ranking target URLs, and structurally v… | `seo/honest-link-outreach` |
| `internal-linking` | Runs reverse internal linking ("traffic-to-money routing") in the user's repo, editing high-traffic informational posts in place to pass contextual li… | `seo/internal-linking` |
| `intro` | Write short, Semrush-style blog post intros with journey teasers, practical relevance, and reader intent matching. | `content/intro` |
| `linkdr` | Plan and quote managed backlink orders on LinkDR (linkdr.com) and build a prefilled /agent/checkout URL. | `seo/linkdr` |
| `on-page` | Run a fast technical + on-page SEO check and ship structural fixes (SSR HTML, indexability, title, H1, direct lead, Q&A H2s, HTML table, site focus, A… | `seo/on-page` |
| `parasite-and-pr` | Generate a ready-to-publish third-party syndication bundle (`marketing/distribution/<slug>/`) with a privacy-audited wire press release, a canonicaliz… | `marketing/parasite-and-pr` |
| `proof-kb` | Build and maintain an atomic First-Hand Proof Knowledge Base (seo/kb/) inside a repository, draft or upgrade pages with Consensus + Proof Card archite… | `seo/proof-kb` |
| `reddit-serp` | Finds unlocked Reddit threads that already rank on Google page 1 or get cited by AI Overviews and ChatGPT for bottom-of-funnel keywords, and writes `s… | `seo/reddit-serp` |
| `scribiz` | Get the transcript, on-screen text, summary, and chapters of any video or audio with Scribiz. | `content/scribiz` |
| `seo-autopilot` | Runs end-to-end daily SEO for a product inside its repository with persistent state in seo/, covering site health checks, commit fact-checks, Page 2 t… | `seo/seo-autopilot` |
| `seo-blog-images` | Plan, generate, compress, verify, and wire high-CTR cover images and inline proof visuals into blog posts (MDX, Astro, Next.js, Hugo, HTML) with stric… | `content/seo-blog-images` |
| `seo-roast` | Runs a brutal, revenue-first SEO teardown of a site and its codebase, kills fatal crawl, programmatic, layout, authority, and AI-visibility blockers i… | `seo/seo-roast` |
| `seo-title-optimization` | Rewrite and audit SEO page titles, title tags, MDX frontmatter titles, H1 alignment, and bulk title improvements. | `seo/seo-title-optimization` |
| `understand-customers` | Builds a buyer-psychology research brief covering customer pains, switching triggers, objections, inner monologue, and verbatim phrasing before writin… | `copywriting/understand-customers` |
| `unslop-seo` | Run an in-place editorial de-slopping and structural Answer-Engine (GEO / LLM citation) HTML pass across MDX blog posts, landing pages, and documentat… | `content/unslop-seo` |
| `vs-and-alternatives` | Ships `/vs/[competitor]`, `/[competitor]-alternative`, and `Best [Category] for [Persona]` listicle routes built on verified public switching triggers… | `seo/vs-and-alternatives` |
| `youtube-seo` | Turns a product demo, tutorial, or audit recording into 2 YouTube title options, a Key Moments description with `00:00` chapters phrased as searchable… | `content/youtube-seo` |
