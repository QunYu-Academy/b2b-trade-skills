# GEO 内容优化（中文）

> 中文 GEO 方法论 skill：让内容更容易被 ChatGPT、Perplexity 引用，带内容优化和 GEO 检查。

- 来源：[github.com/liangdabiao/GEO-Content-Optimizer-Skill](https://github.com/liangdabiao/GEO-Content-Optimizer-Skill)（开源社区，作者 liangdabiao）
- 收录版本：[`f56124f`](https://github.com/liangdabiao/GEO-Content-Optimizer-Skill/tree/f56124f0583a7c5e9642637f2cc1034811860caf)，2026-12-11
- 许可证：MIT（依据：skills/geolook/LICENSE）
- 外贸环节：⑥ GEO / AI 搜索
- 群鱼学院介绍页：https://qunyuai.com/skills/geo-content-optimizer-skill

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install geo-content-optimizer-skill@b2b-trade-skills
```

## 包含的 Skill（3 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `geo` | 完整的 GEO（生成式引擎优化）服务流水线：给一个产品官网 URL 和介绍材料， 做站点诊断与 AI 答案采样、生成带验收标准的执行工单、产出可直接部署的资产 （llms.txt / JSON-LD / 定义块 / FAQ / 内容大纲与初稿）、自动验收工单是否闭环、 并打包成可直接发给客户的交付物… | `skills/geolook` |
| `geo-content-optimizer` | AI 驱动的网页内容优化分析工具。输入 URL，自动抓取页面标题，通过 Google 搜索进行查询扩展， 获取 Google AI 概览，对比有机搜索覆盖与 AI 生成概览，生成中文优化建议报告。 | `skills/geo-content-optimizer` |
| `geo-optimizer` | GEO (Generative Engine Optimization) 全流程优化工具。帮助品牌内容被 ChatGPT、Perplexity、Gemini 等 AI 搜索引擎引用。 | `skills/geo-optimizer` |
