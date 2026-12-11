# Meta 广告防封起步包（meta-ads-claude-starter）

> Meta 广告 + Claude Code 起步包：防封号、新账号预热、App 审核。

- 来源：[github.com/thaleslaray/meta-ads-claude-starter](https://github.com/thaleslaray/meta-ads-claude-starter)（开源社区，作者 thaleslaray）
- 收录版本：[`b30fdeb`](https://github.com/thaleslaray/meta-ads-claude-starter/tree/b30fdeb01860b987416689390aa4404ee9de8bdb)，2026-12-11
- 许可证：MIT
- 外贸环节：⑧ 广告投放
- 群鱼学院介绍页：https://qunyuai.com/skills/meta-ads-claude-starter

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install meta-ads-starter@b2b-trade-skills
```

## 包含的 Skill（3 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `meta-ads-compliance` | Regras de compliance e prevenção de ban para operar Meta Ads via AI. | `.claude/skills/meta-ads-compliance` |
| `meta-ads-warmup` | Acumula chamadas de API para desbloquear Advanced Access na Meta. | `.claude/skills/meta-ads-warmup` |
| `meta-app-review-approval` | Use whenever the user is preparing or submitting a Meta App Review for Marketing API features (Ads Management Standard Access, ads_read, ads_managemen… | `.claude/skills/meta-app-review-approval` |
