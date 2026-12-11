# OpenClaw SEO/AEO 技能包（openclaw-seo-aeo-skills）

> OpenClaw 用的 14 个 SEO/AEO skill：网站健康、从 Reddit/Quora 挖长尾问题、月报。

- 来源：[github.com/jrr996shujin-png/openclaw-seo-aeo-skills](https://github.com/jrr996shujin-png/openclaw-seo-aeo-skills)（开源社区，作者 jrr996shujin-png）
- 收录版本：[`847940a`](https://github.com/jrr996shujin-png/openclaw-seo-aeo-skills/tree/847940a0f94c8fbb7949782a0ad64fd07ed2c80b)，2026-12-11
- 许可证：MIT
- 外贸环节：⑥ GEO / AI 搜索
- 群鱼学院介绍页：https://qunyuai.com/skills/openclaw-seo-aeo-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install openclaw-seo-aeo-skills@b2b-trade-skills
```

## 包含的 Skill（14 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `aeo-content-strategy` | AEO/GEO content strategy skill that combines Reddit and Quora monitoring, long-tail question mining, and content topic recommendations into one action… | `aeo-content-strategy` |
| `seo-aeo-diagnostics` | 网站 SEO/AEO 基础诊断技能。当用户要求对网站做 SEO 基础诊断、技术审计、AEO 可访问性检查、或想了解网站在搜索引擎和 AI 引擎面前的健康状况时，使用此技能。即使用户只是说'帮我看看这个网站有什么问题'或'检查一下我的网站'，也应触发。此技能编排 7 个子模块执行完整诊断：技术基础、搜… | `seo-aeo-diagnostics` |
| `seo-competitive-intel` | 品牌 vs 竞品 SEO/AEO 竞争情报监测系统。将关键词排名追踪、内容表现分析、竞品内容监测、月度汇总报告整合为一个 composition skill。当用户提到'关键词排名''竞品监测''内容表现''排名掉了''竞品发了什么新文章''月度 SEO 报告''流量下降了''帮我看看我们的 SEO… | `seo-competitive-intel` |
| `seo-competitor-content` | 竞品内容监测子模块。每周扫描竞品网站的新发布内容（Blog、Docs、Learning、Updates、Help Center），追踪竞品文章排名趋势和估算流量，对排名上升的文章做深度分析。当用户提到'竞品发了什么新东西''竞品的博客''对手最近在做什么内容''竞品排名上升了'时触发。数据源：SEM… | `seo-competitive-intel/competitor-content` |
| `seo-content-performance` | 品牌内容表现追踪子模块。每周追踪品牌网站每篇文章的排名、流量、用户行为数据，自动标记流量持续下降的衰退内容，生成更新提醒。当用户提到'文章表现怎么样''哪篇文章流量掉了''需要更新的内容''内容衰退''上周发的文章怎么样了'时触发。数据源：Google Search Console API + Go… | `seo-competitive-intel/content-performance` |
| `seo-content-quality-signals` | 内容质量信号诊断子模块。检查页面的作者信息（E-E-A-T 信号）、发布/更新日期、页面内容字数和可读性。当用户提到"内容质量""E-E-A-T""作者权威性""内容新鲜度""可读性分析"时触发。这些信号在 AI 引擎选择引用来源时权重越来越高。 | `seo-aeo-diagnostics/content-quality-signals` |
| `seo-content-structure` | 内容结构诊断子模块。检查页面的 Meta 标签（title/description）质量、H1-H4 标题层级、列表独立性、结构化表格、FAQ 格式。当用户提到"标题标签""meta description""内容结构""heading 层级""FAQ 优化"时触发。这些检查直接影响 AI 引擎对页… | `seo-aeo-diagnostics/content-structure` |
| `seo-keyword-ranking` | 关键词监测与排名追踪子模块。追踪品牌和竞品在目标关键词上的 Google 和 Bing 排名变化，按类别分组管理关键词，排名大幅下滑时自动报警。当用户提到'排名掉了''关键词排名''竞品排在哪''加个新关键词''哪些词我们还没覆盖'时触发。数据源：SEMrush API + Google Searc… | `seo-competitive-intel/keyword-ranking` |
| `seo-monthly-report` | 月度 SEO 竞争情报汇总报告子模块。汇总当月的关键词排名、内容表现、竞品动态数据，生成 React 交互看板，包含月环比对比和行动建议清单。当用户提到'生成月度报告''本月 SEO 总结''出报告''月度看板'时触发。输出格式为 React 交互看板（.jsx 文件）。 | `seo-competitive-intel/monthly-report` |
| `seo-multimedia-accessibility` | 多媒体可访问性诊断子模块。检查图片 alt 文本覆盖率和质量、视频转录文字/字幕可用性。当用户提到"图片 SEO""alt 标签""视频 SEO""无障碍访问""图片替代文字"时触发。这直接影响 AI 引擎对多媒体内容的理解能力。 | `seo-aeo-diagnostics/multimedia-accessibility` |
| `seo-search-accessibility` | 搜索引擎可访问性诊断子模块。检查网站对搜索引擎爬虫和 AI 引擎（GPTBot、Bingbot、Googlebot）的可访问性，包括 Robots.txt 配置、XML Sitemap、HTML vs JS 渲染方式、Canonical 标签设置。当用户提到"爬虫抓不到""robots.txt""s… | `seo-aeo-diagnostics/search-accessibility` |
| `seo-site-architecture` | 站内架构诊断子模块。检查网站的内部链接健康度和核心页面点击深度。当用户提到"内部链接""网站架构""页面深度""链接结构""孤岛页面""导航结构"时触发。良好的站内架构帮助搜索引擎和 AI 引擎高效地发现和理解网站全部内容。 | `seo-aeo-diagnostics/site-architecture` |
| `seo-structured-data` | 结构化数据诊断子模块。检查网站的 Schema Markup（Organization、Article、FAQ 等）、Open Graph 标签、Twitter Card 标签、hreflang 多语言标签。当用户提到"结构化数据""schema""rich snippet""社交分享卡片""og… | `seo-aeo-diagnostics/structured-data` |
| `seo-technical-foundation` | SEO/AEO 技术基础诊断子模块。检查网站的技术健康状况，包括死链扫描、页面加载速度分析、移动端适配检测、HTTPS 安全配置。当用户提到"网站打不开""页面很慢""手机上显示不对""SSL 证书"或任何技术层面的网站问题时触发。也可作为完整诊断流程的第一个子模块被编排器调用。 | `seo-aeo-diagnostics/technical-foundation` |
