# DataForSEO 关键词与外链分析（dataforseo-claude）

> 基于 DataForSEO 数据的 13 个 skill + 5 个子 agent：关键词、外链、排名、竞品、内容差距、出报告。

- 来源：[github.com/zubair-trabzada/dataforseo-claude](https://github.com/zubair-trabzada/dataforseo-claude)（开源社区，作者 zubair-trabzada）
- 收录版本：[`67ac4f0`](https://github.com/zubair-trabzada/dataforseo-claude/tree/67ac4f0fbf12e1ab950e8cbda47fb8f087b29f1c)，2026-12-11
- 许可证：MIT
- 外贸环节：⑦ 搜索数据与排名监测
- 群鱼学院介绍页：https://qunyuai.com/skills/dataforseo-claude

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install dataforseo-zubair@b2b-trade-skills
```

## 包含的 Skill（16 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `seo` | Full SEO toolkit for Claude Code, powered by the DataForSEO API. | `seo` |
| `seo-audit` | Full SEO audit powered by the DataForSEO API. | `skills/seo-audit` |
| `seo-backlinks` | Backlink profile audit via the DataForSEO Backlinks API. | `skills/seo-backlinks` |
| `seo-compare` | Head-to-head SEO comparison of two domains powered by the DataForSEO API. | `skills/seo-compare` |
| `seo-competitors` | Identify true SEO competitors and quantify the gap, powered by the DataForSEO Labs API. | `skills/seo-competitors` |
| `seo-content` | Content topical authority and gap analysis powered by the DataForSEO Labs API. | `skills/seo-content` |
| `seo-content-gap` | Find keywords competitors rank for that you don't, via the DataForSEO Labs domain_intersection endpoint. | `skills/seo-content-gap` |
| `seo-email` | Draft a personalized cold email to a prospect based on the SEO audit findings. | `skills/seo-email` |
| `seo-keywords` | Keyword research and opportunity scoring via the DataForSEO Keywords Data and Labs APIs. | `skills/seo-keywords` |
| `seo-prospect` | Find local-business SEO prospects in a single command. | `skills/seo-prospect` |
| `seo-quick` | 60-second SEO snapshot powered by the DataForSEO API. | `skills/seo-quick` |
| `seo-rankings` | On-demand rank checking via the DataForSEO SERP API. | `skills/seo-rankings` |
| `seo-report` | Generate a markdown SEO report deliverable from a saved DataForSEO-powered audit. | `skills/seo-report` |
| `seo-report-pdf` | Generate a professional, client-ready PDF SEO report from a saved DataForSEO-powered audit. | `skills/seo-report-pdf` |
| `seo-technical` | Technical SEO site audit via the DataForSEO On-Page API. | `skills/seo-technical` |
| `seo-watchlist` | Track multiple domains and keywords across runs using the DataForSEO SERP API. | `skills/seo-watchlist` |
