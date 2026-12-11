# Apify 官方技能（agent-skills）

> Apify 官方 skill，含万能爬虫。

- 来源：[github.com/apify/agent-skills](https://github.com/apify/agent-skills)（官方出品，作者 apify）
- 收录版本：[`64aa987`](https://github.com/apify/agent-skills/tree/64aa987a6c6d1609a09aa6ed717c5ba8687e1392)，2026-12-11
- 许可证：Apache-2.0（依据：README）
- 外贸环节：① 市场与选品调研
- 群鱼学院介绍页：https://qunyuai.com/skills/apify-agent-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install apify-agent-skills@b2b-trade-skills
```

## 包含的 Skill（8 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `apify-actor-development` | Create, modify, debug, and deploy Apify Actors, and write their input and output schemas. | `skills/apify-actor-development` |
| `apify-actor-runtime` | Test and develop Apify Actors on a local Actor runtime instead of the Apify platform - install it via the Apify CLI, then load its version-matched ski… | `skills/apify-actor-runtime` |
| `apify-actorization` | Convert existing projects into Apify Actors - serverless cloud programs. | `skills/apify-actorization` |
| `apify-api-to-server-actor` | Turn an existing HTTP API into an Apify Server Actor that works as a thin, pay-per-call wrapper around it, so a company can sell its API on Apify Stor… | `skills/apify-api-to-server-actor` |
| `apify-fix-git-connection` | Repair an Apify Actor's broken Git connection - pushes to GitHub that no longer start a build, builds that fail to clone the repository, or a GitHub i… | `skills/apify-fix-git-connection` |
| `apify-generate-output-schema` | Deprecated. Output schema generation moved to the apify-actor-development skill; prefer that skill whenever it is available. | `skills/apify-generate-output-schema` |
| `apify-integration-development` | Design and build an official Apify integration for a company's product - workflow-automation apps (Zapier/n8n-style), AI agent plugins (coding-agent s… | `skills/apify-integration-development` |
| `apify-ultimate-scraper` | Universal AI-powered web scraper for any platform. | `skills/apify-ultimate-scraper` |
