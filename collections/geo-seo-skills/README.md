# GEO 与知识图谱技能（geo-seo-skills）

> 11 个 GEO/AEO skill：实体差距、llms.txt 校验、AI 爬虫审计、GA4 里的 ChatGPT 流量、Reddit AI 可见度。

- 来源：[github.com/zhuyansen/geo-seo-skills](https://github.com/zhuyansen/geo-seo-skills)（开源社区，作者 zhuyansen）
- 收录版本：[`5ff9f50`](https://github.com/zhuyansen/geo-seo-skills/tree/5ff9f50cb8e46f9156ec10918a19a219884f3bf6)，2026-12-11
- 许可证：MIT
- 外贸环节：⑥ GEO / AI 搜索
- 群鱼学院介绍页：https://qunyuai.com/skills/geo-seo-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install geo-seo-skills@b2b-trade-skills
```

## 包含的 Skill（11 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `aeo-answer-index` | Build a reproducible monthly AI Answer Index across ChatGPT, Perplexity, Gemini, and Claude. | `skills/aeo-answer-index` |
| `ga4-chatgpt-ai-traffic` | Set up accurate organic ChatGPT, Perplexity, Claude, Gemini, and Copilot referral tracking in GA4 via custom Channel Groups, Explorations, and BigQuer… | `skills/ga4-chatgpt-ai-traffic` |
| `geo-entity-gap-audit` | Audit a brand or founder's Knowledge Graph footprint, Schema.org @id graph, disambiguation risks, and off-site co-citation gaps. | `skills/geo-entity-gap-audit` |
| `gsc-genai-branded-halo` | Measure AI search attribution without vanity metrics by combining Google Search Console native brandedClassification, the Search Console Generative AI… | `skills/gsc-genai-branded-halo` |
| `llms-txt-validator` | Generate and validate a spec-compliant /llms.txt index, /llms-full.txt archive, RFC 8288 discovery headers, and clean Markdown (.md) twins for LLM ret… | `skills/llms-txt-validator` |
| `reddit-ai-visibility-playbook` | Execute a rule-respecting, non-spammy Reddit co-citation strategy to increase brand mentions in ChatGPT, Perplexity, and Google AI Overviews using ver… | `skills/reddit-ai-visibility-playbook` |
| `robots-ai-crawler-audit` | Audit robots.txt and edge WAF behavior across all major AI search and training user-agents. | `skills/robots-ai-crawler-audit` |
| `schema-org-graph-builder` | Generate and audit interconnected Schema.org @graph JSON-LD blocks using stable @id references across WebSite, Organization, Person, Article, Software… | `skills/schema-org-graph-builder` |
| `seo-content-factory-audit` | Run a disciplined, file-based SEO & GEO content factory with deterministic CSV handoffs (brief.md -> inventory.csv -> technical.csv -> plan.csv -> lin… | `skills/seo-content-factory-audit` |
| `seo-image-chisel` | Audit and upgrade technical blog posts and landing pages for maximum information gain per token (Content Chisel) and strict image SEO hygiene (real sc… | `skills/seo-image-chisel` |
| `technical-seo-crawl-budget` | Run an engineering-grade technical SEO and crawl-budget audit on Next.js, Astro, or programmatic SaaS sites. | `skills/technical-seo-crawl-budget` |
