# 外贸防骗与背调情报（osint-agent）

> 外贸防骗和背调：识别骗子客户、皮包供应商，一条命令出 OSINT 调查报告。

- 来源：[github.com/FONGBEE/osint-agent](https://github.com/FONGBEE/osint-agent)（开源社区，作者 FONGBEE）
- 收录版本：[`cc8f4de`](https://github.com/FONGBEE/osint-agent/tree/cc8f4dec475c50efb557c81bfa3c6770ccd5954a)，2026-12-11
- 许可证：MIT
- 外贸环节：⑩ 主动开发与客户背调
- 群鱼学院介绍页：https://qunyuai.com/skills/osint-agent

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install osint-agent@b2b-trade-skills
```

## 包含的 Skill（3 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `b2b-global-strategy` | B2B制造业全球化市场战略规划。五步流程：多平台竞品识别→竞争格局分析→市场切入策略→区域市场开发→数字推广战略。智能检测产品渠道（纯B2B/B2B+B2C），自动跳过不相关分析。触发词：b2b-gtm, 出海战略, 全球化布局, market entry, go-to-market。 | `skills/b2b-global-strategy` |
| `osint` | Run the osint-agent B2B commercial OSINT workflow for company research, competitor intelligence, supplier checks, Amazon seller investigation, industr… | `codex-skill/osint` |
| `strategic-growth-advisor` | AI-powered strategic growth advisor applying Rumelt, Hormozi, Helmer 7 Powers, Porter, Roger Martin, Harnish, and Dan Sullivan frameworks. | `skills/strategic-growth-advisor` |
