# ColdIQ 获客外联技能（ColdIQ-s-GTM-Skills）

> 98 个 GTM skill：137 个销售触发信号、34 个邮件模板、ABM、Clay 工作流。

- 来源：[github.com/Cold-IQ/ColdIQ-s-GTM-Skills](https://github.com/Cold-IQ/ColdIQ-s-GTM-Skills)（开源社区，作者 Cold-IQ）
- 收录版本：[`1a07684`](https://github.com/Cold-IQ/ColdIQ-s-GTM-Skills/tree/1a07684c9bb64a2ae696597de7ecd95dabef3adc)，2026-12-11
- 许可证：未声明许可证
- 外贸环节：⑩ 主动开发与客户背调
- 群鱼学院介绍页：https://qunyuai.com/skills/coldiq-s-gtm-skills

这个仓库没有给出允许转载的开源许可证（或限制商用），所以这里只用 git 子模块指向原仓库，不复制文件。请到原仓库查看、安装，并遵守作者的条款。

## 包含的 Skill（91 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `abm-strategy` | LinkedIn Ads ABM strategy including campaign structure, budget math, ad formats for ABM, and ads-to-outbound signaling. | `master-skills/linkedin-ads/.claude/skills/abm-strategy` |
| `account-selection` | ABM account selection framework for building, scoring, staging, and managing target account lists. | `master-skills/list-building-prospeo/.claude/skills/account-selection` |
| `ai-personalization-prompts` | 6 AI personalization prompts (lemlist style) plus 2 email templates - ICP Identification, Company Description, Similar Product, Top 3 Problems, Subjec… | `skills/ai-personalization-prompts` |
| `atl-btl-messaging` | Above-the-Line (ATL) and Below-the-Line (BTL) messaging framework for targeting executives vs end-users. | `skills/atl-btl-messaging` |
| `atl-messaging` | Writes cold emails targeted at VP, C-Level, and Director personas (Above-the-Line). | `master-skills/cold-email/.claude/skills/atl-messaging` |
| `bridgebound-firmographic-15` | 15 Firmographic Bridgebound triggers from Flip The Script - Financial Events, M&A Activity, Growth Signals, and Product/Marketing moves. | `skills/bridgebound-firmographic-15` |
| `bridgebound-history-16` | 16 history-based Bridgebound triggers from Flip The Script - Demo Pipeline, Closed-Lost, Executive Churn, Email Engagement, and Reciprocity. | `skills/bridgebound-history-16` |
| `bridgebound-in-market-20` | 20 "In Market" Bridgebound triggers from Flip The Script - Adjacent Vendors, Competitors, and Time-Based signals. | `skills/bridgebound-in-market-20` |
| `bridgebound-relationship-39` | 39 relationship-based Bridgebound triggers from Flip The Script - Common VCs, Customers, C-Suite, Employees, VC Partners, Advisors, Board Members, Spo… | `skills/bridgebound-relationship-39` |
| `bridgebound-symptoms-11` | 11 Symptoms & Signs Bridgebound triggers from Flip The Script - Overt Negatives, Lacking Positives, and Industry Influencers. | `skills/bridgebound-symptoms-11` |
| `btl-messaging` | Writes cold emails targeted at Managers and Individual Contributors (Below-the-Line). | `master-skills/cold-email/.claude/skills/btl-messaging` |
| `buying-signals-6` | 6 buying signals ranked by purchase correlation - Former Customers, New Leadership, High-Intent Website, Tech Stack Change, Expansion, and Hiring/Down… | `skills/buying-signals-6` |
| `clean-validate` | Verify emails and phone numbers, spot-check a batch, deduplicate and merge records, manage bounce rates, and maintain list hygiene. | `master-skills/list-building-prospeo/.claude/skills/clean-validate` |
| `cold-call-scripts` | 1-minute cold call script (5 steps) and no-show phone script. | `skills/cold-call-scripts` |
| `cold-email` | Expert cold email strategist for B2B outbound campaigns. | `master-skills/cold-email` |
| `cold-email-4-sequence` | Standard 4-email cold outreach sequence framework. | `skills/cold-email-4-sequence` |
| `cold-email-templates-34` | Complete library of 34 cold email templates - 23 First Touch, 4 Follow-Up, 4 Re-Engagement, plus key principles. | `skills/cold-email-templates-34` |
| `coldiq-messaging-templates` | 6 ColdIQ messaging templates - Ask Before Pitch, Not Too Different Persona, Upfront Value, Leverage Content, and Why Are You Paying. | `skills/coldiq-messaging-templates` |
| `company-events` | Company event signal tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/company-events` |
| `competitor-signals` | Competitor engagement signal tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/competitor-signals` |
| `content-engagement` | Content engagement signal tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/content-engagement` |
| `copywriting` | Cold email copywriting frameworks, principles, and sequence structure. | `master-skills/cold-email/.claude/skills/copywriting` |
| `deduplicate` | Deduplicate prospect lists, merge data from multiple sources, and ensure data quality across columns. | `master-skills/list-building/.claude/skills/deduplicate` |
| `define-icp` | Define Ideal Customer Profile with firmographic, technographic, and behavioral criteria plus scoring tiers. | `master-skills/list-building-prospeo/.claude/skills/define-icp` |
| `design-director` | Use when designing anything OUTSIDE the ColdIQ brand — client demos, lead magnets, side projects, experiments, post visuals — and the work involves vi… | `skills/design-director` |
| `design-packages` | Use when choosing an art direction, visual style, or complete design system for a new page, landing, or site — or when the user asks to browse, compar… | `skills/design-packages` |
| `design-stack` | Use when the user wants a polished UI component, animation, chart, or design pattern for a web app and it could come from an existing design gallery i… | `skills/design-stack` |
| `design-studio` | Interactive launcher for design work. | `skills/design-studio` |
| `devils-advocate` | Adversarially reviews whatever you bring it — prompts, strategies, plans, arguments, decisions, or workflows — and returns a structured, honest critiq… | `skills/devils-advocate` |
| `drawing-analyzer` | Pre-process and analyze construction drawing PDFs (architectural, structural, MEP, civil) so Claude can answer questions and run quantity takeoffs acc… | `skills/drawing-analyzer` |
| `email-1-variations-7` | 7 Email 1 variations from ColdIQ core framework plus Email 2 and Email 3 templates. | `skills/email-1-variations-7` |
| `email-infra` | Complete cold email infrastructure setup, DNS configuration, warmup, and troubleshooting. | `master-skills/cold-email/.claude/skills/email-infra` |
| `email-metrics-benchmarks` | Email metrics to track, 2X levers, and structure checklist for cold outreach. | `skills/email-metrics-benchmarks` |
| `email-writing-frameworks` | 5 proven email writing frameworks for cold outreach - Do the Maths, Short-Trigger, Challenge of Similar Companies, Neutral Insight, and Leader Respons… | `skills/email-writing-frameworks` |
| `find-contacts` | Find contacts and decision makers at target companies with Prospeo search_person, smart job title expansion and bulk enrichment. | `master-skills/list-building-prospeo/.claude/skills/find-contacts` |
| `first-touch` | Writes first cold emails for B2B outbound campaigns. | `master-skills/cold-email/.claude/skills/first-touch` |
| `follow-up` | Writes follow-up emails for B2B cold email sequences. | `master-skills/cold-email/.claude/skills/follow-up` |
| `funding` | Funding round signal tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/funding` |
| `gtm-philosophy` | Core GTM philosophy principles and multi-channel coordination strategy. | `skills/gtm-philosophy` |
| `gtm-plays-11` | 11 GTM plays with detailed execution - New Team Members, Skills-Targeting, Role-Targeting, Industry Research, Resources for ICs, Leaving Employees, No… | `skills/gtm-plays-11` |
| `hiring` | Hiring signal tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/hiring` |
| `inbound-triggers-30` | 30 inbound premises from Flip The Script - Content & Events, Product Interest, Social & Intent, and Sponsored Influencers. | `skills/inbound-triggers-30` |
| `job-changes` | Job change signal tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/job-changes` |
| `josh-braun-copywriting` | Josh Braun's 5 cold email writing principles plus personalization best practices. | `skills/josh-braun-copywriting` |
| `lead-sources-guide` | Lead sources by use case with a data workspace delivery-ready templates - Apollo, LinkedIn Sales Navigator, a data workspace, Ocean.io, Openmart, and… | `skills/lead-sources-guide` |
| `linkedin-ads` | Expert LinkedIn Ads strategist for B2B companies. | `master-skills/linkedin-ads` |
| `linkedin-ads-audiences` | Build and manage LinkedIn Ads audiences, targeting, exclusions, and ABM account lists. | `master-skills/linkedin-ads/.claude/skills/audiences` |
| `linkedin-ads-bidding` | Configure LinkedIn Ads bidding strategies, budget allocation, and cost optimization. | `master-skills/linkedin-ads/.claude/skills/bidding` |
| `linkedin-ads-campaign-setup` | Set up LinkedIn Ads campaign architecture with proper funnel layers, retargeting segments, and pre-launch checklists. | `master-skills/linkedin-ads/.claude/skills/campaign-setup` |
| `linkedin-ads-copy` | Write high-converting LinkedIn Ads copy using proven B2B frameworks. | `master-skills/linkedin-ads/.claude/skills/copy` |
| `linkedin-ads-creative` | Design LinkedIn Ads creative strategy including format selection, visual best practices, Thought Leader Ads, and refresh cadence. | `master-skills/linkedin-ads/.claude/skills/creative` |
| `linkedin-ads-measurement` | Set up LinkedIn Ads measurement, attribution, KPIs, and conversion tracking. | `master-skills/linkedin-ads/.claude/skills/measurement` |
| `linkedin-ads-optimization` | Troubleshoot and optimize LinkedIn Ads campaigns for better performance. | `master-skills/linkedin-ads/.claude/skills/optimization` |
| `linkedin-ads-outbound-sync` | Synchronize LinkedIn Ads engagement with outbound sales for coordinated ABM plays. | `master-skills/linkedin-ads/.claude/skills/ads-outbound-sync` |
| `linkedin-campaign-complete` | Complete LinkedIn campaign guide - targeting strategy, copywriting rules, human-like campaign steps, and message templates. | `skills/linkedin-campaign-complete` |
| `linkedin-content` | Expert LinkedIn organic content strategist for B2B founders and GTM leaders. | `master-skills/linkedin-content` |
| `linkedin-cta` | Design LinkedIn call-to-actions, drive saves/comments/follows, and optimize profiles for conversion. | `master-skills/linkedin-content/.claude/skills/cta` |
| `linkedin-engagement` | LinkedIn engagement strategy including comment tactics, DM sequences, dwell time optimization, and platform limits. | `master-skills/linkedin-content/.claude/skills/engagement` |
| `linkedin-formats` | Select the optimal LinkedIn content format and follow format-specific guidelines. | `master-skills/linkedin-content/.claude/skills/formats` |
| `linkedin-hooks` | Write high-converting LinkedIn hooks and first lines. | `master-skills/linkedin-content/.claude/skills/hooks` |
| `linkedin-limits-warmup` | LinkedIn limits for 2024-2026 with warm-up protocol for inactive accounts. | `skills/linkedin-limits-warmup` |
| `linkedin-repurposing` | Repurpose LinkedIn content across formats and leverage creator tools. | `master-skills/linkedin-content/.claude/skills/repurposing` |
| `linkedin-scheduling` | Optimize LinkedIn posting times, frequency, and the Golden Hour routine. | `master-skills/linkedin-content/.claude/skills/scheduling` |
| `linkedin-storytelling` | Structure LinkedIn post bodies using proven storytelling frameworks. | `master-skills/linkedin-content/.claude/skills/storytelling` |
| `linkedin-success-factors` | 7 key LinkedIn success factors and campaign takeaways. | `skills/linkedin-success-factors` |
| `list-building` | Expert B2B list building orchestrator for outbound sales campaigns. | `master-skills/list-building` |
| `list-building-prospeo` | ColdIQ x Prospeo edition. Expert B2B list building orchestrator for outbound sales campaigns, with Prospeo as the data layer. | `master-skills/list-building-prospeo` |
| `list-building-tips` | Pro tips for B2B list building - source mixing, enrichment workflow, template usage, and efficiency principles. | `skills/list-building-tips` |
| `multi-signal` | Multi-signal stacking and scoring framework for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/multi-signal` |
| `n8n` | Expert n8n workflow automation consultant for B2B sales and GTM teams. | `master-skills/n8n` |
| `n8n-crm-automation` | Build CRM automations with n8n for HubSpot, Salesforce, lead routing, and Slack notifications. | `master-skills/n8n/.claude/skills/crm-automation` |
| `n8n-error-handling` | Implement error handling, retries, and monitoring in n8n workflows. | `master-skills/n8n/.claude/skills/error-handling` |
| `n8n-self-hosting` | Deploy and scale self-hosted n8n with Docker, PostgreSQL, and queue mode. | `master-skills/n8n/.claude/skills/self-hosting` |
| `n8n-triggers-webhooks` | Configure n8n triggers and webhooks for real-time and scheduled automations. | `master-skills/n8n/.claude/skills/triggers-webhooks` |
| `n8n-workflow-design` | Design n8n workflow architectures for B2B GTM automations. | `master-skills/n8n/.claude/skills/workflow-design` |
| `outbound-triggers-6` | 6 Outbound premises from Flip The Script - CXO Passdown, Groundswell strategies, Multi-Persona, and Cold Outbound. | `skills/outbound-triggers-6` |
| `outreach-4-categories` | The 4 categories of outreach from Flip The Script - Inbound, Postbound, Bridgebound, and Outbound. | `skills/outreach-4-categories` |
| `persona-mapping` | Map buying committee personas within target accounts for ABM and outbound campaigns. | `master-skills/list-building-prospeo/.claude/skills/persona-mapping` |
| `personalization` | Builds personalization strategies and AI prompts for cold email at scale. | `master-skills/cold-email/.claude/skills/personalization` |
| `personalization-6-buckets` | Complete 6 Buckets of Personalization framework from Flip The Script - Self-Authored Content, Engaged Content, Self-Identified Traits, Junk Drawer, Ba… | `skills/personalization-6-buckets` |
| `personalization-hooks` | Personalization Hooks to Relevance - Strong Hook vs Lite Hook patterns with examples. | `skills/personalization-hooks` |
| `personalization-playbooks` | Camp Personalization vs No Personalization playbooks by outreach category - Inbound, Postbound, Bridgebound, and Outbound. | `skills/personalization-playbooks` |
| `qualify-accounts` | Qualify and score target accounts using ICP scoring matrices, ABM tier assignment, intent data layering, and lookalike building. | `master-skills/list-building-prospeo/.claude/skills/qualify-accounts` |
| `re-engagement` | Writes re-engagement emails to revive cold or lost leads. | `master-skills/cold-email/.claude/skills/re-engagement` |
| `sdr-master-prompts` | ColdIQ SDR master prompts - What ColdIQ Does and Default Lead Messaging prompts for sales/SDR assistants. | `skills/sdr-master-prompts` |
| `sdr-outbound-rules` | SDR outbound writing rules, 8 allowed messaging frameworks, and tone guidelines by offer type. | `skills/sdr-outbound-rules` |
| `signal-sourcer` | Expert signal-based selling strategist for B2B outbound teams. | `master-skills/signal-sourcer` |
| `source-companies` | Find target companies with Prospeo search_company using reverse ICP, Company Lookalike, Key Customers, integrations and website filters. | `master-skills/list-building-prospeo/.claude/skills/source-companies` |
| `subject-lines` | Writes and optimizes subject lines for cold emails. | `master-skills/cold-email/.claude/skills/subject-lines` |
| `tech-changes` | Technology stack change signal tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/tech-changes` |
| `website-visitors` | Website visitor identification and tracking for B2B outbound. | `master-skills/signal-sourcer/.claude/skills/website-visitors` |
