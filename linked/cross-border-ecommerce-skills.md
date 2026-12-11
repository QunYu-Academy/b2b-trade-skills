# 跨境电商 DTC 技能库（cross-border-ecommerce-skills）

> 58 个跨境电商/DTC skill：亚马逊、SEO/GEO、广告归因、红人、WhatsApp/LinkedIn 找客户；数据不足时会直说。

- 来源：[github.com/noique/cross-border-ecommerce-skills](https://github.com/noique/cross-border-ecommerce-skills)（开源社区，作者 noique）
- 收录版本：[`44fef9b`](https://github.com/noique/cross-border-ecommerce-skills/tree/44fef9b510168970ab4dade49a78dadc15c46557)，2026-12-11
- 许可证：CC BY-NC 4.0（禁止商用）
- 外贸环节：① 市场与选品调研
- 群鱼学院介绍页：https://qunyuai.com/skills/cross-border-ecommerce-skills

这个仓库没有给出允许转载的开源许可证（或限制商用），所以这里只用 git 子模块指向原仓库，不复制文件。请到原仓库查看、安装，并遵守作者的条款。

## 包含的 Skill（12 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `api-pacer` | Polite request pacing for any scraping or API-hitting skill: a zero-dependency Python pacer (Pacer, polite_get) that paces off the server's own rate-l… | `tools/api-pacer` |
| `backlink-kol-extractor` | Extract KOL, influencer, media, and partnership prospects from Semrush competitor backlink/refdomains/competitors xlsx data. | `tools/backlink-kol-extractor` |
| `browser-fetch` | A shared, pluggable real-browser rendering backend (default engine Selenium, headless, optional proxy) that mounts as fetchlib's L3 tier, so multiple… | `tools/browser-fetch` |
| `contact-extractor` | Multi-source contact email extraction for KOL / media prospect rows. | `tools/contact-extractor` |
| `fetchlib` | A compliance-first page-fetch waterfall for the repo's scraping skills: tiered backends that escalate only when the current tier is genuinely blocked… | `tools/fetchlib` |
| `google-whatsapp-prospecting` | Find B2B buyers' WhatsApp contacts at scale by Google-dorking product + region + WhatsApp signals, then validate, enrich, and run a compliant cold out… | `outbound-prospecting/google-whatsapp-prospecting` |
| `linkedin-prospecting` | Find overseas B2B decision-makers via Google/Bing reverse-search of LinkedIn profiles, enrich with email/phone via legitimate SaaS tools, then run a 4… | `outbound-prospecting/linkedin-prospecting` |
| `linktree-expander` | Expand a list of Linktree handles (e.g. | `tools/linktree-expander` |
| `media-press-discovery` | Build a journalist-level press outreach database from a list of media outlet domains. | `outbound-prospecting/media-press-discovery` |
| `reddit-voc` | Mine Reddit for pre-purchase Voice-of-Customer (VOC) insights for a DTC brand or Amazon product. | `voc-tools/reddit-voc` |
| `security-precommit-check` | Pre-commit security scanner for git repos — blocks API keys, proxy credentials, private keys, and project-specific secrets before they reach a remote. | `tools/security-precommit-check` |
| `serp-content-teardown` | Reverse-engineer what content shape wins a Google / AI-search niche from LOCAL Semrush xlsx exports + competitor HTML — fully deterministic, no LLM, n… | `brand-strategy/serp-content-teardown` |
