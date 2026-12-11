# SEO 运营系统插件（agentic-seo-skills）

> 把 SEO 做成一套运营系统：项目 Wiki、DataForSEO 流程、内容 brief、E-E-A-T、内链、关键词。

- 来源：[github.com/conversion-agency/agentic-seo-skills](https://github.com/conversion-agency/agentic-seo-skills)（开源社区，作者 conversion-agency）
- 收录版本：[`a45ab26`](https://github.com/conversion-agency/agentic-seo-skills/tree/a45ab262e6f9de1b773786b57773f15376a26859)，2026-12-11
- 许可证：MIT
- 外贸环节：④ SEO 规划与站内优化
- 群鱼学院介绍页：https://qunyuai.com/skills/agentic-seo-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install agentic-seo-skills@b2b-trade-skills
```

## 包含的 Skill（21 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `agentic-seo` | Load Agentic SEO's canonical runtime context and route broad, ambiguous, or compound Agentic SEO requests through the right gates and downstream skill… | `skills/agentic-seo` |
| `autoresearch` | When the user wants a rigorous iteration loop for an artifact, prompt, briefing, content structure, or Agentic SEO skill. | `skills/autoresearch` |
| `backlink-analysis` | When the user wants backlink, referring-domain, anchor, link-quality, link-gap, link-intersect, anchor-diff, link-velocity, brand-mention, or competit… | `skills/backlink-analysis` |
| `brain-keeper` | When the user wants to ingest sources, change brain pages, register decisions, catalog content publications, or lint brain pages for provenance and li… | `skills/brain-keeper` |
| `competitive-analysis` | When the user wants to compare domains or URLs against competitors across SEO footprint, share of voice, keyword/content gap, head-to-head pages, off-… | `skills/competitive-analysis` |
| `content-import` | When the user wants to bulk-import existing public content from a website (via sitemap or a list of URLs) into project/contents/<origin>/<slug>.md as… | `skills/content-import` |
| `content-seo` | When the user wants to brief, write, review, optimize, or publish public SEO content. | `skills/content-seo` |
| `data-setup` | When the user wants to configure, validate, or troubleshoot DataForSEO or another SEO data provider securely. | `skills/data-setup` |
| `eeat` | When the user wants to audit, strengthen, or prepare evidence for Experience, Expertise, Authoritativeness, and Trust. | `skills/eeat` |
| `internal-links` | When the user wants internal link opportunities, contextual link recommendations, anchor text improvements, or validation before applying internal lin… | `skills/internal-links` |
| `keyword-research` | When the user wants keyword research, keyword expansion, search volume, CPC, competition, long-tail opportunities, or clustering inputs for a market. | `skills/keyword-research` |
| `page-report` | Shared report-page contract for Agentic SEO modules that render editable, human-first Markdown reports in the Web Companion. | `skills/page-report` |
| `project-init` | When the user wants to create, initialize, or prepare one Agentic SEO project with the standard local project structure, blank brain templates, conten… | `skills/project-init` |
| `seo-analysis` | When the user wants a keyword SERP analysis with competitor comparison, target page gaps, or player-score interpretation. | `skills/seo-analysis` |
| `seo-skills-creator` | When the user wants to create, rewrite, evaluate, or improve an Agentic SEO skill. | `skills/seo-skills-creator` |
| `seo-tools-creator` | When the user wants to create, port, fork, or review deterministic provider tools for Agentic SEO. | `skills/seo-tools-creator` |
| `serp-extract` | When the user wants to capture SERP evidence, search result snapshots, competitor URLs, or SERP features for specific keywords without doing SEO analy… | `skills/serp-extract` |
| `spec-driven` | MUST USE PROACTIVELY before executing a user request with two or more distinct deliverables, downstream skills, Agentic SEO pillars, dependencies, or… | `skills/spec-driven` |
| `start` | Friendly first-run alias that routes new Agentic SEO users to the canonical agentic-seo and project-init workflow without duplicating process rules. | `skills/start` |
| `technical-seo` | When the user wants a deterministic technical SEO audit, page-template validation, JSON audit interpretation, or repair-priority report for a rendered… | `skills/technical-seo` |
| `topic-cluster` | When the user wants to build, refresh, or promote an SEO topic cluster (pillar + satellites) backed by keyword and SERP evidence. | `skills/topic-cluster` |
