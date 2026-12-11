# GSC+Bing+GA4 96 工具 MCP（google-search-console-mcp）

> 96 个工具：GSC、Bing、GA4、CrUX，附 31 个审计 skill（蚕食、索引、内链、AI Overviews 影响）。

- 来源：[github.com/FlorianBruniaux/google-search-console-mcp](https://github.com/FlorianBruniaux/google-search-console-mcp)（开源社区，作者 FlorianBruniaux）
- 收录版本：[`f50600c`](https://github.com/FlorianBruniaux/google-search-console-mcp/tree/f50600c0196701a126847391691528b6e49625dc)，2026-12-11
- 许可证：MIT
- 外贸环节：⑦ 搜索数据与排名监测
- 群鱼学院介绍页：https://qunyuai.com/skills/florianbruniaux-google-search-console-mcp

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install florianbruniaux-google-search-console-mcp@b2b-trade-skills
```

## 包含的 Skill（16 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `ai-overviews-impact` | Assess evidence limits for Google AI Overview exposure and investigate | `.claude/skills/ai-overviews-impact` |
| `cannibalization-check` | Review same-query Google Search pages for evidence of harmful intent competition before considering consolidation. | `.claude/skills/cannibalization-check` |
| `content-opportunities` | Review content optimization candidates from observed Google query/page rows. | `.claude/skills/content-opportunities` |
| `crawl-import` | Import and paginate local SiteOne crawl exports as versioned site-owned snapshots, reconcile exact URLs with supplied GSC page rows, and explain cover… | `.claude/skills/crawl-import` |
| `crawl-log-audit` | Audit a selected local Apache common or combined access log for SEO crawl requests, HTTP errors, declared Googlebot/Bingbot and explicit time coverage… | `.claude/skills/crawl-log-audit` |
| `heading-audit` | Audit the heading structure of a page. | `.claude/skills/heading-audit` |
| `indexing-audit` | Inspect Google URL indexing states for a bounded sample, with raw coverage and fetch evidence. | `.claude/skills/indexing-audit` |
| `internal-linking-audit` | Review anchors and link placement on a single public page. | `.claude/skills/internal-linking-audit` |
| `link-equity-map` | Review a bounded site-wide internal-link graph sample and its coverage. | `.claude/skills/link-equity-map` |
| `onpage-audit` | Review one public page with fetched heading, link, technical, content and schema checks plus optional provider context. | `.claude/skills/onpage-audit` |
| `page-deep-dive` | Full diagnostic for a single URL combining indexing status, search performance, | `.claude/skills/page-deep-dive` |
| `python-clean-code` | Review Python code in the gsc-mcp codebase for clean code violations. | `.claude/skills/python-clean-code` |
| `schema-audit` | Review fetched JSON-LD with local required-field rules, preserving unassessed Google eligibility. | `.claude/skills/schema-audit` |
| `seo-weekly-report` | Generate a complete weekly SEO performance report for a site, including | `.claude/skills/seo-weekly-report` |
| `sitemap-audit` | Audit submitted sitemap status and compare sitemap URLs with Search Analytics visibility. | `.claude/skills/sitemap-audit` |
| `traffic-drop-diagnosis` | Diagnose a Google Search traffic decline with dated property totals, query and page changes, and explicit evidence limits. | `.claude/skills/traffic-drop-diagnosis` |
