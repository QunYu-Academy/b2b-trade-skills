# Extruct 外联邮件技能（gtm-skills）

> 21 个外联 skill：账户调研、邮件生成、回复模拟、竞品监控、发送。

- 来源：[github.com/extruct-ai/gtm-skills](https://github.com/extruct-ai/gtm-skills)（开源社区，作者 extruct-ai）
- 收录版本：[`fd772f5`](https://github.com/extruct-ai/gtm-skills/tree/fd772f57071c7586282bbf1cb64faa2a1b422189)，2026-12-11
- 许可证：未声明许可证
- 外贸环节：⑩ 主动开发与客户背调
- 群鱼学院介绍页：https://qunyuai.com/skills/extruct-ai-gtm-skills

这个仓库没有给出允许转载的开源许可证（或限制商用），所以这里只用 git 子模块指向原仓库，不复制文件。请到原仓库查看、安装，并遵守作者的条款。

## 包含的 Skill（21 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `account-research` | Deep-research a single target account into a decision-ready dossier: the entity tree, the buying units and decision-makers, live signals (open/closed… | `skills/account-research` |
| `atomic-message` | Draft ONE cold-outreach message from a signal + persona + channel: a single cold email, a LinkedIn note, or a follow-up. | `skills/atomic-message` |
| `campaign-sending` | Upload finalized emails for sequencing and sending. | `skills/campaign-sending` |
| `competitor-monitoring` | Set up and run competitive intelligence monitoring. | `skills/competitor-monitoring` |
| `context-building` | Build and maintain a global company context file that all other GTM skills read from. | `skills/context-building` |
| `email-generation` | Render a cold-outreach email sequence from a fixed template set and a contact CSV whose input fields are already filled. | `skills/email-generation` |
| `email-prompt-building` | Design a cold-outreach email sequence as a FIXED TEMPLATE SET — real, human-approved copy with {{input_field}} placeholders and variant-routing rules. | `skills/email-prompt-building` |
| `email-response-simulation` | Deep persona simulation and skeptical buyer review for cold emails. | `skills/email-response-simulation` |
| `email-search` | Get verified emails and phones for contacts found by people-search. | `skills/email-search` |
| `email-verification` | Validate email addresses before campaign sending. | `skills/email-verification` |
| `enrichment-design` | Design enrichment columns that bridge research hypotheses to list enrichment. | `skills/enrichment-design` |
| `extruct-api` | Run explicit Extruct API tasks through the bundled Extruct CLI. | `skills/extruct-api` |
| `hypothesis-building` | Generate testable pain hypotheses from the company context file (ICP, win cases, product knowledge) and user input. | `skills/hypothesis-building` |
| `inbox-reply` | Manage and reply to lead responses in Instantly unibox. | `skills/inbox-reply` |
| `list-building` | Build targeted company lists for outbound campaigns using Extruct. | `skills/list-building` |
| `list-enrichment` | Add research-powered enrichment columns to Extruct company tables. | `skills/list-enrichment` |
| `list-segmentation` | Take an enriched Extruct table and a hypothesis set, then segment companies by hypothesis fit and assign tiers based on data richness and signal stren… | `skills/list-segmentation` |
| `market-research` | Research a target vertical's pain points using deep research APIs and distill findings into a numbered hypothesis set. | `skills/market-research` |
| `people-search` | Find LinkedIn profiles of decision makers at target companies using Extruct's company_people_finder. | `skills/people-search` |
| `post-engagers` | Extract people who engage (comment, react, repost) on a LinkedIn post, enrich their profile / email / company data, and land them in a local SQLite CR… | `skills/post-engagers` |
| `table-creation` | Create an Extruct company table from user-provided data, upload rows, and optionally add enrichment columns. | `skills/table-creation` |
