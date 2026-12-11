# AEO 答案引擎优化技能（aeo-skills）

> 23 个 AEO（答案引擎优化）skill：AI Overview 模拟、引用差距、竞品监控、实体。

- 来源：[github.com/psyduckler/aeo-skills](https://github.com/psyduckler/aeo-skills)（开源社区，作者 psyduckler）
- 收录版本：[`5423d43`](https://github.com/psyduckler/aeo-skills/tree/5423d437329321ec4f34600cdc619f5aed0d1e87)，2026-12-11
- 许可证：MIT
- 外贸环节：⑥ GEO / AI 搜索
- 群鱼学院介绍页：https://qunyuai.com/skills/aeo-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install aeo-skills@b2b-trade-skills
```

## 包含的 Skill（23 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `aeo-ai-overview-simulator` | Simulate Google AI Overviews by running prompts through Gemini 3 Flash with Google Search grounding. | `aeo-ai-overview-simulator` |
| `aeo-analytics-free` | Track AI visibility — measure whether a brand is mentioned and cited by AI assistants (Gemini, ChatGPT, Perplexity) for target prompts. | `aeo-analytics-free` |
| `aeo-baseline` | Take an atomic AI visibility baseline for a brand. | `aeo-baseline` |
| `aeo-cannibalization-detector` | Detect when a brand's own pages compete against each other for the same AI prompt citations. | `aeo-cannibalization-detector` |
| `aeo-citation-gap-finder` | Compare what different AI models cite for the same prompts. | `aeo-citation-gap-finder` |
| `aeo-competitor-monitor` | Track competitor citations in AI Overviews over time. | `aeo-competitor-monitor` |
| `aeo-content-free` | Create or refresh AEO-optimized content that gets cited by AI assistants (Gemini, ChatGPT, Perplexity) using only free tools. | `aeo-content-free` |
| `aeo-entity-extractor` | Extract the specific entities (brands, people, statistics, tools, URLs) that Gemini mentions in its grounded responses for a given prompt. | `aeo-entity-extractor` |
| `aeo-freshness-decay-tracker` | Monitor how citation rates change as content ages. | `aeo-freshness-decay-tracker` |
| `aeo-grounding-query-mapper` | Map the exact search queries Gemini 3 Flash fires when answering prompts. | `aeo-grounding-query-mapper` |
| `aeo-init` | Initialize an AEO workspace by writing aeo.config.json — the workspace configuration file that every other v2 skill (aeo-baseline, aeo-track, aeo-repo… | `aeo-init` |
| `aeo-multi-prompt-strategy` | Find pages that win across multiple prompts — authority hubs that enter the recurring retrieval set for many query patterns at once. | `aeo-multi-prompt-strategy` |
| `aeo-optimize` | Turn an AEO visibility baseline into a concrete content work queue. | `aeo-optimize` |
| `aeo-pack-ai-tools` | Curated prompt pack for AI tool brands tracking their visibility in AI answer engines. | `aeo-pack-ai-tools` |
| `aeo-pack-b2b-saas` | Curated prompt pack for B2B SaaS AEO visibility tracking. | `aeo-pack-b2b-saas` |
| `aeo-pack-local-services` | Curated prompt pack for local service businesses (plumbers, dentists, lawyers, mechanics, restaurants, contractors, etc.) tracking AEO visibility. | `aeo-pack-local-services` |
| `aeo-prompt-frequency-analyzer` | Analyze what search queries Gemini uses when answering a prompt, by running it multiple times with Google Search grounding and reporting frequency dis… | `aeo-prompt-frequency-analyzer` |
| `aeo-prompt-question-finder` | Find question-based Google Autocomplete suggestions for any topic. | `aeo-prompt-question-finder` |
| `aeo-prompt-research-free` | Discover which AI prompts and topics matter for a brand's Answer Engine Optimization (AEO) using only free tools. | `aeo-prompt-research-free` |
| `aeo-report` | Read accumulated aeo-baseline evidence files and produce a visibility trend report. | `aeo-report` |
| `aeo-schema` | Analyze web pages and generate structured data (JSON-LD) optimized for AI citation. | `aeo-schema` |
| `aeo-source-authority-profiler` | Analyze WHY certain sources get cited by Gemini over others. | `aeo-source-authority-profiler` |
| `aeo-track` | Schedule recurring aeo-baseline runs without standing up Airflow, cron-monitor, or any external service. | `aeo-track` |
