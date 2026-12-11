# eGEO 生成式搜索优化工具包（eGEOagents）

> GEO/AEO 工具包：内容打分、Schema 生成、竞品分析、循环优化。

- 来源：[github.com/mverab/eGEOagents](https://github.com/mverab/eGEOagents)（开源社区，作者 mverab）
- 收录版本：[`d0af415`](https://github.com/mverab/eGEOagents/tree/d0af415486b4108b85559733d42592b164a87e42)，2026-12-11
- 许可证：MIT
- 外贸环节：⑥ GEO / AI 搜索
- 群鱼学院介绍页：https://qunyuai.com/skills/egeoagents

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install egeoagents@b2b-trade-skills
```

## 包含的 Skill（5 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `competitive-analysis` | Analyze AI-search competitors for a query and recommend ranking strategy. | `.claude/skills/competitive-analysis` |
| `content-scoring` | Score content against the 10 GEO criteria with evidence and prioritized fixes. | `.claude/skills/content-scoring` |
| `geo-loop` | Run one bounded eGEOagents loop iteration over a workspace domain - read the charter and fresh collector data, do ONE unit of work, write substrate ar… | `.claude/skills/geo-loop` |
| `schema-generator` | Generate JSON-LD schema markup for pages and content types with an implementation checklist. | `.claude/skills/schema-generator` |
| `validation-doctor` | Check Brave Search and Chrome DevTools MCP availability and provide exact setup snippets. | `.claude/skills/validation-doctor` |
