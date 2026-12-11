# 外贸全流程 AI 助手（45 技能）

> 45 个外贸 B2B skill：找客户、OSINT 背调、开发信、单证、合规，覆盖全流程。

- 来源：[github.com/chefroger/smart-trade-ai](https://github.com/chefroger/smart-trade-ai)（开源社区，作者 chefroger）
- 收录版本：[`a639f07`](https://github.com/chefroger/smart-trade-ai/tree/a639f071eed91074cec5d516ca996098f6f568b7)，2026-12-11
- 许可证：AGPL-3.0
- 外贸环节：⑩ 主动开发与客户背调
- 群鱼学院介绍页：https://qunyuai.com/skills/smart-trade-ai

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install smart-trade-ai@b2b-trade-skills
```

## 包含的 Skill（45 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `auto-smtp-email` | (已禁用) SMTP 邮件发送 — 此 skill 已被禁用，不会被系统触发 | `skills/auto-smtp-email` |
| `auto-trade-customer-development` | 外贸客户开发编排器 — 搜索/背调/评分/写信/交付草稿/入库端到端流水线 | `skills/auto-trade-customer-development` |
| `b2b-buyer-persona` | 买家画像与角色分层 — 按决策角色（采购/技术/老板）定制价值主张和沟通策略 | `skills/b2b-buyer-persona` |
| `b2b-china-leads` | 国内企业线索挖掘 — 找货源厂家/挖竞品/找国内客户，免费公开渠道 | `skills/b2b-china-leads` |
| `b2b-cold-outreach` | B2B 冷 outreach 邮件撰写（产品推广信、开发信、跟进信），基于公司产品数据与目标市场情报生成个性化邮件 | `skills/b2b-cold-outreach` |
| `b2b-customer-finder` | 傻瓜式客户开发向导 — 三问启动，自动搜索客户 + 生成开发信 | `skills/b2b-customer-finder` |
| `b2b-customer-intel` | 单一客户深度画像 — 基于合法、公开或用户提供的业务信息分析决策链、采购偏好和沟通策略 | `skills/b2b-customer-intel` |
| `b2b-customer-mgmt` | 客户档案与分级管理 — A/B/C 分级、客户详情、文档库关联、CSV 批量导入 | `skills/b2b-customer-mgmt` |
| `b2b-customs-data` | 海关数据分析 — 进出口记录查询、采购商筛选、市场趋势分析 | `skills/b2b-customs-data` |
| `b2b-daily-automation` | 定时任务自动化 — 早安简报、日报/周报、LinkedIn/社媒文案生成（本地交付）、自动化工作流 | `skills/b2b-daily-automation` |
| `b2b-data-directory` | 数据目录管理 — 结构化知识库初始化、档案维护 | `skills/b2b-data-directory` |
| `b2b-doc-generation` | 外贸单证生成 — 生成报价单/PI/合同/商业提案等外贸专用文档（DOCX/XLSX/PPTX） | `skills/b2b-doc-generation` |
| `b2b-document` | 外贸文档分析 — 读取报价单/合同/PI/装箱单等贸易单据，提取报价、条款、规格等关键数据 | `skills/b2b-document` |
| `b2b-email-imitation` | 开发信仿写与再创作 — 分析优秀邮件样本的结构、语气和 Hook，应用到自家产品生成个性化开发信 | `skills/b2b-email-imitation` |
| `b2b-email-intel` | 邮箱背景调查 — 120+ 平台注册检测、社交档案发现、真实性评估 | `skills/b2b-email-intel` |
| `b2b-exhibition` | 展会全流程管理 — 展前邀约、展位设计、展中跟进、展后转化 | `skills/b2b-exhibition` |
| `b2b-guarantee-proposal` | 商业提案生成器 — 多Agent协作生成战略建议书/商业计划书/投资回报方案 | `skills/b2b-guarantee-proposal` |
| `b2b-inquiry-meeting` | 询盘分析会主持 — 周度询盘复盘会，输出销售主管可直接用于开会的材料 | `skills/b2b-inquiry-meeting` |
| `b2b-inquiry-training` | 询盘回复与 Top Sales 训练 — 双AI对抗训练法，模拟买家场景反复打磨回复质量 | `skills/b2b-inquiry-training` |
| `b2b-kol-imitation` | LinkedIn/社媒 KOL 风格模仿 — 分析行业意见领袖的内容风格并应用到自家品牌 | `skills/b2b-kol-imitation` |
| `b2b-lead-generation` | 多通道客户开发 — 搜索/开发信/询盘首响/报价异议与谈判 | `skills/b2b-lead-generation` |
| `b2b-linkedin-marketing` | LinkedIn 营销 — Profile 优化、内容策略、客户开发六步流水线（免费/付费会员能力分级） | `skills/b2b-linkedin-marketing` |
| `b2b-market-analysis` | 市场分析与作战地图 — 目标国市场认证要求、关税政策、关键词武器库、3 秒 Hook 等系统化市场进入策略 | `skills/b2b-market-analysis` |
| `b2b-onboarding` | 新用户部署 — 公司介绍 + 产品定位 + 目标客户画像 + 营销策略全套方案 | `skills/b2b-onboarding` |
| `b2b-osint` | 客户背景调查 — 6 层验证：邮箱注册检测/WHOIS/邮箱验证/制裁名单/技术栈/LinkedIn | `skills/b2b-osint` |
| `b2b-platform` | B2B 平台诊断 — 阿里国际站/MIC/独立站产品页分析与优化建议 | `skills/b2b-platform` |
| `b2b-product-description` | 产品高转化描述生成器 — 基于 FAB 方法生成产品描述、销售资料、邮件内容 | `skills/b2b-product-description` |
| `b2b-reddit-engagement` | Reddit 外贸社区互动 — 通过专业评论建立信任、引流 B2B 客户 | `skills/b2b-reddit-engagement` |
| `b2b-sales-pipeline` | 销售管线策略 — 客户旅程 5 阶段动作映射、30 天跟进时间表、KPI 追踪、客户状态分层与优化 | `skills/b2b-sales-pipeline` |
| `b2b-sales-playbook` | 销冠经验封装器 — 沉淀销售SOP/话术库，并对单个客户做逼单前提判断与推进动作 | `skills/b2b-sales-playbook` |
| `b2b-seo-aeo` | SEO + AEO 文章生成 — 面向 Google 搜索与 AI 搜索引擎优化内容 | `skills/b2b-seo-aeo` |
| `b2b-short-video` | 外贸 B2B 短视频脚本生成 — TikTok/YouTube Shorts/Instagram Reels 等平台 | `skills/b2b-short-video` |
| `b2b-six-thinking-hats` | 六顶思考帽决策教练 — 用 Edward de Bono 的方法论辅助复杂外贸决策 | `skills/b2b-six-thinking-hats` |
| `b2b-skill-generator` | 根据用户需求描述自动生成符合 smart-trade-ai 规范的新 B2B Skill | `skills/b2b-skill-generator` |
| `b2b-social-media` | 社媒营销 — Facebook/Instagram/TikTok/YouTube 内容策略与日历 | `skills/b2b-social-media` |
| `b2b-tech-drawing` | 工程图纸分析（实验性） — 从 PDF 图纸提取结构化信息，结果仅供初步参考，不可直接用于生产报价 | `skills/b2b-tech-drawing` |
| `b2b-tender-archive` | 批量解压与归档清理 — 覆盖 7z/rar/zip/gz，嵌套包多轮解压到 0 残留，删包一律进回收站 | `skills/b2b-tender-archive` |
| `b2b-tender-doc-match` | 招标文件匹配归档 — 按清单编号/名称匹配本地文件库，规范编号、成套打包、匹配率低不改阈值 | `skills/b2b-tender-doc-match` |
| `b2b-tender-download` | 招标大文件下载 — 对象清单 → 分块断点续传 → 大小与校验值双对上才算完成，带单实例锁 | `skills/b2b-tender-download` |
| `b2b-tender-info` | 招标发现 — 在公开采购平台实时找标、结构化提取、机会评估，只给有来源 URL 与发布日期的条目 | `skills/b2b-tender-info` |
| `b2b-tender-mail` | 招标/询价邮件抓取归档 — 用 IMAP 只读把时间窗口内的业务邮件连同附件按天归档，支持增量监控与补附件 | `skills/b2b-tender-mail` |
| `b2b-tender-processing` | 招标整理与询价单 — 读主招标文件、建标准项目文件夹、附件编号、生成 11 列询价单并逐项验证 | `skills/b2b-tender-processing` |
| `b2b-trade-compliance` | 外贸合规 & 规范校验 — 文化禁忌、缩写解释、ICC术语、翻译二审、投标招标、跨境电商上架 | `skills/b2b-trade-compliance` |
| `b2b-trade-ops` | 外贸履约与售后 — 催款/索赔/展会/验厂/样品/物流/满意度调查 | `skills/b2b-trade-ops` |
| `chat-memory` | 对话历史长期记忆查询 — 按时间段调取以往谈过的内容与结论 | `skills/chat-memory` |
