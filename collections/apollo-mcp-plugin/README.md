# Apollo 官方获客插件（apollo-mcp-plugin）

> Apollo 官方插件：找潜客、补全联系人、加进序列、分析。

- 来源：[github.com/apolloio/apollo-mcp-plugin](https://github.com/apolloio/apollo-mcp-plugin)（官方出品，作者 apolloio）
- 收录版本：[`e4fcd6f`](https://github.com/apolloio/apollo-mcp-plugin/tree/e4fcd6fe211a20ad40f88e3778b5cd1db17b45e6)，2026-12-11
- 许可证：MIT
- 外贸环节：⑩ 主动开发与客户背调
- 群鱼学院介绍页：https://qunyuai.com/skills/apollo-mcp-plugin

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install apollo-mcp-plugin@b2b-trade-skills
```

## 包含的 Skill（6 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `analytics` | Answer read-only Apollo sales analytics questions about email, calls, meetings, tasks, opportunities, sequences, and conversations. | `skills/analytics` |
| `enrich-lead` | Resolve and enrich a lead with Apollo using staged approvals. | `skills/enrich-lead` |
| `gtm-strategist` | Turns a sales or pipeline goal into an opinionated, executable GTM play using Apollo. | `skills/gtm-strategist` |
| `onboarding` | Connect and verify Apollo MCP with OAuth, explain safety boundaries, and route to a public workflow. | `skills/onboarding` |
| `prospect` | Find and rank Apollo prospects from an ideal customer profile with search-first results and staged approvals. | `skills/prospect` |
| `sequence-load` | Prepare and load Apollo contacts into a sequence with staged approvals. | `skills/sequence-load` |
