# 外贸主动开发技能合集（trade-skills-collection）

> 外贸主动开发 skill 合集：客户搜索、线索整理、背调、开发信、竞品监控、组合链路。

- 来源：[github.com/FloydTang/trade-skills-collection](https://github.com/FloydTang/trade-skills-collection)（开源社区，作者 FloydTang）
- 收录版本：[`a98b306`](https://github.com/FloydTang/trade-skills-collection/tree/a98b306de5a20100ef1192c2abf8d5d3936422eb)，2026-12-11
- 许可证：MIT（依据：per-skill LICENSE）
- 外贸环节：⑩ 主动开发与客户背调
- 群鱼学院介绍页：https://qunyuai.com/skills/trade-skills-collection

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install trade-skills-collection@b2b-trade-skills
```

## 包含的 Skill（9 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `trade-active-outreach-combo` | Run or resume a deliverable active-outreach workflow across lead discovery, screening, customer intel, and outreach email. | `主动开发链路组合包` |
| `trade-customer-intel` | Build bilingual, evidence-backed, SIEGER v2 customer intelligence reports for foreign-trade leads. | `客户背调skill` |
| `trade-customer-intel-for-openclaw` | OpenClaw-native SIEGER-aligned customer intelligence. | `客户背调skill/for-openclaw` |
| `trade-lead-discovery` | Find the first batch of foreign-trade prospect companies from public web, LinkedIn, and user-authorized data sources such as customs exports, trade sh… | `客户搜索skill` |
| `trade-lead-discovery-openclaw` | Discover prospect companies from a structured OpenClaw search brief, including public search and user-authorized data sources, then output a conservat… | `客户搜索skill/for-openclaw` |
| `trade-lead-screening` | Normalize and screen scattered foreign-trade leads into a conservative, structured lead pool that can flow into customer-intel research. | `线索整理skill` |
| `trade-lead-screening-openclaw` | Normalize an OpenClaw lead bundle into a conservative lead-screening package with missing-field warnings, manual-review reasons, and customer-intel-re… | `线索整理skill/for-openclaw` |
| `trade-outreach-email` | Generate conservative, editable English outreach drafts for foreign-trade sales from structured lead inputs and customer-intel signals. | `开发信skill` |
| `trade-outreach-email-for-openclaw` | OpenClaw-native version of the foreign-trade outreach email skill. | `开发信skill/for-openclaw` |
