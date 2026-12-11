# Firmable 账户情报技能（firmable-mcp-gtm-skills）

> 22 个 GTM skill：账户简报、找相似客户、采购委员会、拓展信号。

- 来源：[github.com/Firmable/firmable-mcp-gtm-skills](https://github.com/Firmable/firmable-mcp-gtm-skills)（开源社区，作者 Firmable）
- 收录版本：[`facc342`](https://github.com/Firmable/firmable-mcp-gtm-skills/tree/facc342e99cc46ebba0133e7af66ba447b7bc7ca)，2026-12-11
- 许可证：MIT
- 外贸环节：⑩ 主动开发与客户背调
- 群鱼学院介绍页：https://qunyuai.com/skills/firmable-mcp-gtm-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install firmable-mcp-gtm-skills@b2b-trade-skills
```

## 包含的 Skill（22 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `abm-lookalike-targeting` | Build a tiered ABM target list by taking the top closed-won accounts from whichever CRM is connected (HubSpot, Salesforce, Pipedrive, MS Dynamics 365… | `plugins/firmable-prospecting/skills/abm-lookalike-targeting` |
| `account-brief` | A full structured overview of an account: description, size, tech footprint, org registers, and ICP fit, in one call. | `plugins/firmable-account-intel/skills/account-brief` |
| `account-expansion-mapper` | Use when the user manages an existing customer and wants to find expansion opportunities: untapped departments and personas to grow into. | `plugins/firmable-account-intel/skills/account-expansion-mapper` |
| `account-expansion-signals` | Find expansion signals on managed CRM accounts this quarter (headcount growth, new office openings, or funding raised) using Firmable signal data. | `plugins/firmable-account-intel/skills/account-expansion-signals` |
| `annual-account-job-change-check` | Check whether contacts on closed-won annual accounts have changed jobs or left their company in the last 90 days, using the connected CRM (contacts, a… | `plugins/firmable-account-intel/skills/annual-account-job-change-check` |
| `build-prospecting-list` | Build and save a targeted account list from Firmable's database by industry, size, location and more. | `plugins/firmable-prospecting/skills/build-prospecting-list` |
| `buying-committee-mapper` | Use when the user is working a deal and needs the full stakeholder map at a target account. | `plugins/firmable-account-intel/skills/buying-committee-mapper` |
| `crm-gap-finder` | Find records in a Firmable list that are missing key data like email or phone before you push to CRM. | `plugins/firmable-crm-hygiene/skills/crm-gap-finder` |
| `crm-push-prep` | Use when the user wants to push a finished Firmable list to their connected CRM. | `plugins/firmable-crm-hygiene/skills/crm-push-prep` |
| `find-lookalike-accounts` | Find more companies like a strong customer or recent win, using Firmable's similarity engine. | `plugins/firmable-prospecting/skills/find-lookalike-accounts` |
| `hiring-based-sales-motion` | Find companies hiring for roles that signal they need what you sell, an active buying motion without waiting for signal agents. | `plugins/firmable-prospecting/skills/hiring-based-sales-motion` |
| `icp-drift-detector` | See how many accounts in a list still fit your ICP and which have drifted out. | `plugins/firmable-market-planning/skills/icp-drift-detector` |
| `list-to-crm-readiness` | Check which records in a Firmable list have email or phone, and which are missing critical fields, before a CRM push or bulk outreach. | `plugins/firmable-crm-hygiene/skills/list-to-crm-readiness` |
| `low-hanging-fruit-finder` | Pick the easiest, highest-fit wins to work first, from a list or a segment. | `plugins/firmable-prospecting/skills/low-hanging-fruit-finder` |
| `meeting-prep-brief` | Use when the user has a meeting booked and names a person AND a company. | `plugins/firmable-account-intel/skills/meeting-prep-brief` |
| `persona-coverage-audit` | Use when the user wants to know which target personas they have (and are missing) across the accounts in a list. | `plugins/firmable-prospecting/skills/persona-coverage-audit` |
| `personalized-outreach` | Draft a personalized first-touch message grounded in real company and contact context. | `plugins/firmable-prospecting/skills/personalized-outreach` |
| `recommend-contacts` | Get a shortlist of the right people to contact at an account, by seniority and department, matched to what you sell. | `plugins/firmable-prospecting/skills/recommend-contacts` |
| `signal-agent-explainer` | Understand which Firmable signal agents are configured, what each monitors, and what action a hit calls for. | `plugins/firmable-market-planning/skills/signal-agent-explainer` |
| `tam-market-sizer` | Get a defensible market-size number for a territory plan or business case: a real count from Firmable's database, not an AI estimate. | `plugins/firmable-market-planning/skills/tam-market-sizer` |
| `tech-stack-snapshot` | See the full technology stack a company runs, by category, with grounded conversation hooks. | `plugins/firmable-account-intel/skills/tech-stack-snapshot` |
| `territory-white-space` | See the ICP-fit accounts in your territory that are not already in any of your Firmable lists: your uncovered market. | `plugins/firmable-market-planning/skills/territory-white-space` |
