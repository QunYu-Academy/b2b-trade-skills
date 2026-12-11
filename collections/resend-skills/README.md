# Resend 官方邮件技能（resend-skills）

> Resend 官方：发收邮件、React Email 模板、邮件最佳实践。独立站询盘通知可用。

- 来源：[github.com/resend/resend-skills](https://github.com/resend/resend-skills)（官方出品，作者 resend）
- 收录版本：[`01e15c3`](https://github.com/resend/resend-skills/tree/01e15c35f5705f9b4075f04c8258bf0c99a4e2d7)，2026-12-11
- 许可证：MIT
- 外贸环节：⑪ 开发信与邮件跟进
- 群鱼学院介绍页：https://qunyuai.com/skills/resend-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install resend-skills@b2b-trade-skills
```

## 包含的 Skill（5 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `agent-email-inbox` | Use when building any system where email content triggers actions — AI agent inboxes, automated support handlers, email-to-task pipelines, or any work… | `skills/agent-email-inbox` |
| `email-best-practices` | Use when building email features, emails going to spam, high bounce rates, setting up SPF/DKIM/DMARC authentication, implementing email capture, ensur… | `skills/email-best-practices` |
| `react-email` | Use when building HTML email templates with React components, adding a visual email editor to an application using the React Email visual editor, rend… | `skills/react-email` |
| `resend` | Use when working with the Resend email API — sending transactional emails (single or batch), receiving inbound emails via webhooks, managing email tem… | `skills/resend` |
| `resend-cli` | Operate the Resend platform from the terminal — send emails (including React Email .tsx templates via --react-email), manage domains, contacts, broadc… | `skills/resend-cli` |
