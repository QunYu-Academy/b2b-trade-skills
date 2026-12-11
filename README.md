<div align="center">

# B2B 外贸 Skill 全景图

**把一整条外贸链路交给 AI：从选品、建站、SEO，到找客户、写开发信、出报价。**

群鱼学院 · 90 个仓库 · 1557 个 Skill · 2026-12-11 更新 · [English](README.en.md)

</div>

这里收录了 [群鱼学院官网 Skills 页](https://qunyuai.com/skills) 上的 90 个条目：群鱼学院的 7 个原创 Skill，加上 83 个经过筛选的开源 Skill。筛选标准是：必须是单独、完整、能直接装上用的 Skill，不收 awesome 清单、镜像站和跨领域的超大合集。每个条目都按它在外贸流程里负责的环节归了类，下面这张图可以看出整条链路哪里已经能用 AI 做、哪里还是空白。

## 外贸全流程总览

从左到右是一笔外贸生意的完整链路。每个方框写着这个环节有多少个仓库、多少个 Skill，以及几个代表。紫色是群鱼原创重点覆盖的环节，灰色虚线框是目前还没有成熟开源 Skill 的环节。

```mermaid
flowchart LR
  subgraph P1["1 · 准备"]
    direction TB
    market["① 市场与选品调研<br/>11 个仓库 · 335 个 Skill<br/>last30days-skill · claude-deep-research-skill · amazon-sorftime-research-mcp-skill"]
    brand["② 品牌与产品素材<br/>3 个仓库 · 31 个 Skill<br/>b2b-design-kit · ui-ux-pro-max-skill · baoyu-skills"]
  end
  subgraph P2["2 · 建站与被找到"]
    direction TB
    site["③ 独立站建站<br/>6 个仓库 · 34 个 Skill<br/>b2b-fast-builder · b2b-builder · vercel-labs-agent-skills"]
    seo["④ SEO 规划与站内优化<br/>19 个仓库 · 456 个 Skill<br/>b2b-seo-site-architecture · b2b-seo-onpage · b2b-seo-internal-links"]
    content["⑤ 内容与多语种文案<br/>6 个仓库 · 202 个 Skill<br/>humanizer-multilingual · humanizer-zh · humanizer"]
    geo["⑥ GEO / AI 搜索<br/>10 个仓库 · 76 个 Skill<br/>geo-seo-claude · geo-content-optimizer-skill · egeoagents"]
    data["⑦ 搜索数据与排名监测<br/>11 个仓库 · 116 个 Skill<br/>florianbruniaux-google-search-console-mcp · ahrefs-api-skills · semrush-cli-skill"]
  end
  subgraph P3["3 · 主动获客"]
    direction TB
    ads["⑧ 广告投放<br/>4 个仓库 · 56 个 Skill<br/>meta-ads-claude-starter · marketing-engineering-skills · ads-creative-skill"]
    social["⑨ 社媒与视频<br/>4 个仓库 · 19 个 Skill<br/>xiaohongshu-mcp-skills · youtube-seo-skills · xhs-research"]
    leads["⑩ 主动开发与客户背调<br/>12 个仓库 · 204 个 Skill<br/>smart-trade-ai · trade-skills-collection · osint-agent"]
    email["⑪ 开发信与邮件跟进<br/>3 个仓库 · 27 个 Skill<br/>email-marketing-bible · email-marketing-skills · resend-skills"]
  end
  subgraph P4["4 · 成交与交付"]
    direction TB
    deal["⑫ 询盘、报价与成交<br/>1 个仓库 · 1 个 Skill<br/>dsh-waimao"]
    fulfil["⑬ 单证、合规与交付<br/>由综合包部分覆盖<br/>smart-trade-ai"]
    gap1["生产跟单与验货"]:::gap
    gap2["订舱物流与清关"]:::gap
    gap3["收汇与信用风险"]:::gap
    gap4["售后与复购"]:::gap
  end
  market --> brand --> site --> seo --> content --> geo --> data
  data --> ads --> social --> leads --> email --> deal --> fulfil
  fulfil -.-> gap1 -.-> gap2 -.-> gap3 -.-> gap4
  gap4 -. 复购和转介绍 .-> leads
  classDef gap fill:#f4f4f5,stroke:#a1a1aa,stroke-dasharray:5 4,color:#71717a
  classDef qunyu fill:#eef2ff,stroke:#4f46e5,color:#1e1b4b
  class site,seo,content,brand qunyu
```

## 每个环节用什么

覆盖度按「主要负责这个环节的仓库 + 顺带覆盖的综合包」计算：●●● 8 个以上，●●○ 3–7 个，●○○ 1–2 个。

| 环节 | 做什么 | 覆盖度 | 先用这几个 |
|---|---|:---:|---|
| ① 市场与选品调研 | 看需求、看对手、选品找货源 | ●●● | [近 30 天社媒热点调研（last30days-skill）](#last30days-skill), [深度调研技能（claude-deep-research-skill）](#claude-deep-research-skill), [亚马逊选品分析技能（amazon-sorftime-research-MCP-skill）](#amazon-sorftime-research-mcp-skill), [Firecrawl 官方技能（skills）](#firecrawl-skills) |
| ② 品牌与产品素材 | 整理产品资料、做视觉和设计规范 | ●●○ | [外贸网站设计助手](#b2b-design-kit), [UI/UX Pro Max 设计技能（ui-ux-pro-max-skill）](#ui-ux-pro-max-skill), [宝玉内容创作技能（baoyu-skills）](#baoyu-skills) |
| ③ 独立站建站 | 规划、搭建、部署外贸网站 | ●●○ | [极速外贸建站（站群）](#b2b-fast-builder), [B2B 询盘网站全流程建站](#b2b-builder), [Vercel 官方技能（agent-skills）](#vercel-labs-agent-skills), [WordPress 官方技能（agent-skills）](#wordpress-agent-skills) |
| ④ SEO 规划与站内优化 | 关键词分页、标题正文、内链、技术审计 | ●●● | [网站架构规划](#b2b-seo-site-architecture), [页面 SEO 优化（On-page）](#b2b-seo-onpage), [网站内链优化](#b2b-seo-internal-links), [Claude SEO 全能审计（claude-seo）](#claude-seo) |
| ⑤ 内容与多语种文案 | 写博客和产品页，去 AI 味、去翻译腔 | ●●● | [多语种外贸文案去 AI 味（Humanizer Multilingual）](#humanizer-multilingual), [中文文本去 AI 味（Humanizer-zh）](#humanizer-zh), [英文文本去 AI 味（Humanizer 英文原版）](#humanizer), [营销技能全家桶（marketingskills）](#marketingskills) |
| ⑥ GEO / AI 搜索 | 让 ChatGPT、Perplexity、AI Overviews 引用你 | ●●● | [GEO 优先的 AI 搜索优化（geo-seo-claude）](#geo-seo-claude), [GEO 内容优化（中文）](#geo-content-optimizer-skill), [eGEO 生成式搜索优化工具包（eGEOagents）](#egeoagents), [AEO.js 网站 AI 可读性工具](#aeo-js) |
| ⑦ 搜索数据与排名监测 | 接 Search Console、Ahrefs、Semrush 看数据找机会 | ●●● | [GSC+Bing+GA4 96 工具 MCP（google-search-console-mcp）](#florianbruniaux-google-search-console-mcp), [Ahrefs 官方 API 技能（ahrefs-api-skills）](#ahrefs-api-skills), [Semrush 数据 MCP（semrush-mcp）](#semrush-cli-skill), [DataForSEO 关键词与外链分析（dataforseo-claude）](#dataforseo-claude) |
| ⑧ 广告投放 | Meta / Google 账户诊断和广告创意 | ●●○ | [Meta 广告防封起步包（meta-ads-claude-starter）](#meta-ads-claude-starter), [49 个投放营销技能（marketing-engineering-skills）](#marketing-engineering-skills), [广告创意生成技能（ads-creative-skill）](#ads-creative-skill), [Meta 广告专家技能（meta-ads-skill）](#meta-ads-skill) |
| ⑨ 社媒与视频 | 小红书、YouTube 等平台的内容和运营 | ●●● | [小红书运营技能（xiaohongshu-mcp-skills）](#xiaohongshu-mcp-skills), [YouTube SEO 技能包（youtube-seo-skills）](#youtube-seo-skills), [小红书调研技能（xhs-research）](#xhs-research), [小红书封面生成（xiaohongshu-skills）](#xiaohongshu-skills) |
| ⑩ 主动开发与客户背调 | 找进口商、做背调、识别骗子客户 | ●●● | [外贸全流程 AI 助手（45 技能）](#smart-trade-ai), [外贸主动开发技能合集（trade-skills-collection）](#trade-skills-collection), [外贸防骗与背调情报（osint-agent）](#osint-agent), [B2B 客户背调评级（b2b-lead-intel）](#b2b-lead-intel) |
| ⑪ 开发信与邮件跟进 | 冷邮件、邮件序列、发信 | ●●● | [邮件营销圣经（email-marketing-bible）](#email-marketing-bible), [邮件营销专家技能（email-marketing-skills）](#email-marketing-skills), [Resend 官方邮件技能（resend-skills）](#resend-skills) |
| ⑫ 询盘、报价与成交 | 回复询盘、出报价单、推进成交 | ●●○ | [DeepSeek 外贸获客插件（dsh-waimao）](#dsh-waimao) |
| ⑬ 单证、合规与交付 | 外贸单证、合规检查、海关数据 | ●○○ | 见综合包：[外贸全流程 AI 助手（45 技能）](#smart-trade-ai) |
| 生产跟单、物流、收汇、售后 | 跟单验货、订舱清关、信保收汇、复购 | ○○○ | 暂无成熟的开源 Skill，欢迎推荐 |

## 怎么串起来用

下面是一条可以直接照着走的路线，每一步都能交给对应的 Skill：

1. **选品和定市场**：用 `last30days-skill` 看海外买家最近在讨论什么，`claude-deep-research-skill` 做行业和竞品调研。
2. **整理素材和视觉**：用 `ui-ux-pro-max-skill` 定配色、字体和设计规范，`baoyu-skills` 做文章配图和封面。
3. **规划网站**：用 `b2b-seo-site-architecture` 按采购关键词规划要建哪些页面，`b2b-design-kit` 确认页面结构和视觉。
4. **建站上线**：多站、小语种站用 `b2b-fast-builder`，要 CMS 的品牌站用 `b2b-builder`；WordPress 和 Shopify 有官方 Skill。
5. **写内容、做 SEO**：`b2b-seo-onpage` 落实标题和正文关键词，`b2b-seo-internal-links` 补内链，`humanizer-multilingual` 把 20 种语言的文案改得像当地行业写手写的。
6. **抢 AI 搜索**：`geo-seo-claude`、`aeo-skills` 检查并提升被 ChatGPT、Perplexity、Google AI Overviews 引用的概率。
7. **看数据迭代**：Search Console、Ahrefs、Semrush、DataForSEO 都有对应 Skill，让 AI 直接读数据找机会词。
8. **主动开发**：`smart-trade-ai`、`trade-skills-collection` 找进口商，`osint-agent`、`b2b-lead-intel` 做背调、防骗。
9. **开发信和跟进**：`email-marketing-bible` 写邮件和序列，`resend-skills` 把询盘通知接到邮箱。
10. **询盘到成交**：`dsh-waimao` 做询盘回复和报价 PDF，`smart-trade-ai` 里有询盘会议、单证和合规相关的 Skill。

生产跟单、物流、收汇和售后复购，目前还没有找到能直接用的开源 Skill，是接下来最值得补的环节。

## 安装

### 一句话安装（Codex）

把下面任意一句发给 Codex 即可。地址里的 `<安装名>` 和 `<skill>` 换成表格里写的名字。

**装一个 Skill：**

```text
用 $skill-installer 安装 https://github.com/QunYu-Academy/b2b-trade-skills/tree/main/collections/humanizer-multilingual/skills/humanizer-multilingual
```

**先看一个仓库里有哪些 Skill，再挑着装：**

```text
列出 https://github.com/QunYu-Academy/b2b-trade-skills/tree/main/collections/agricidaniel-seo/skills 里的所有 Skill 和作用，我选好后用 $skill-installer 安装
```

**批量安装：**

```text
用 $skill-installer 从 QunYu-Academy/b2b-trade-skills 一次安装这几个路径：collections/b2b-seo-onpage/skills/b2b-seo-onpage、collections/b2b-seo-internal-links/skills/b2b-seo-internal-links、collections/humanizer-multilingual/skills/humanizer-multilingual
```

**按环节批量安装：**

```text
读 https://github.com/QunYu-Academy/b2b-trade-skills 的 README，把「④ SEO 规划与站内优化」环节里群鱼原创的 Skill 全部用 $skill-installer 装上，装完列出清单
```

装完重启 Codex 生效。

### Claude Code

先添加这个合集，再按需安装其中任意一个仓库：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install humanizer-multilingual@b2b-trade-skills
/plugin install b2b-seo-onpage@b2b-trade-skills
/plugin install agricidaniel-seo@b2b-trade-skills
```

安装名写在下面表格每个仓库名下方（如 `agricidaniel-seo`）。打开 `/plugin` 也可以浏览全部。

### Cursor、Gemini CLI 等其他工具

推荐直接从原作者仓库安装，能拿到最新版（需要 Node.js）：

```bash
npx skills add AgriciDaniel/claude-seo
npx skills add QunYu-Academy/humanizer-multilingual
```

也可以把本仓库 `collections/<仓库>/skills/<skill>/` 整个文件夹复制到你工具的 skills 目录（如 `~/.claude/skills/`、`~/.codex/skills/`）。

**整个下载**（含 13 个链接到原仓库的子模块）：

```bash
git clone --recurse-submodules https://github.com/QunYu-Academy/b2b-trade-skills.git
```

## 全部仓库

共 90 个。每个仓库点开都有一份 README，列出它包含的每个 Skill 和作用；所有 Skill 的总表在 [CATALOG.md](CATALOG.md)。

图例：🐟 群鱼原创　🏢 官方出品　🔗 只链接到原仓库（原仓库没有允许转载的许可证或限制商用，所以没复制文件）

### ① 市场与选品调研

看需求、看对手、选品找货源

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="last30days-skill"></a>[**近 30 天社媒热点调研（last30days-skill）**](collections/last30days-skill)<br/><sub>[mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)</sub><br/><sub>安装名 `last30days-skill`</sub> | 研究任何话题最近 30 天在 Reddit、X、YouTube、TikTok 上的讨论。 | `last30days` | MIT |
| <a id="claude-deep-research-skill"></a>[**深度调研技能（claude-deep-research-skill）**](collections/deep-research-199bio)<br/><sub>[199-biotechnologies/claude-deep-research-skill](https://github.com/199-biotechnologies/claude-deep-research-skill)</sub><br/><sub>安装名 `deep-research-199bio`</sub> | 8 阶段深度调研 skill，带来源可信度打分。 | `deep-research` | MIT |
| <a id="amazon-sorftime-research-mcp-skill"></a>[**亚马逊选品分析技能（amazon-sorftime-research-MCP-skill）**](collections/amazon-sorftime-research-mcp-skill)<br/><sub>[liangdabiao/amazon-sorftime-research-MCP-skill](https://github.com/liangdabiao/amazon-sorftime-research-MCP-skill)</sub><br/><sub>安装名 `amazon-sorftime-research-mcp-skill`</sub> | 亚马逊选品 skill：Listing 分析、品类、关键词、差评、1688 找货源。 | `1688-xuanpin-sourcing`, `amazon-analyse`, `category-selection`, `keyword-research`, `product-research`, `review-analysis` 等 8 个 | MIT |
| <a id="firecrawl-skills"></a>🏢 [**Firecrawl 官方技能（skills）**](collections/firecrawl-skills)<br/><sub>[firecrawl/skills](https://github.com/firecrawl/skills)</sub><br/><sub>安装名 `firecrawl-skills`</sub> | Firecrawl 官方 37 个 skill：搜索、抓取、爬站、浏览器交互。 | `account-firmographic-waterfall`, `activist-stake-follow-up`, `adverse-event-signal-triage-for-a-marketed-drug`, `aer-directive-change-compliance-check`, `agency-new-business-prospects`, `aircraft-pre-buy-records-check` 等 284 个 | ISC |
| <a id="apify-agent-skills"></a>🏢 [**Apify 官方技能（agent-skills）**](collections/apify-agent-skills)<br/><sub>[apify/agent-skills](https://github.com/apify/agent-skills)</sub><br/><sub>安装名 `apify-agent-skills`</sub> | Apify 官方 skill，含万能爬虫。 | `apify-actor-development`, `apify-actor-runtime`, `apify-actorization`, `apify-api-to-server-actor`, `apify-fix-git-connection`, `apify-generate-output-schema` 等 8 个 | Apache-2.0 |
| <a id="opc-skills"></a>[**一人公司技能包（opc-skills）**](collections/opc-skills)<br/><sub>[ReScienceLab/opc-skills](https://github.com/ReScienceLab/opc-skills)</sub><br/><sub>安装名 `opc-skills`</sub> | 一人公司 skill：Reddit/X 调研、找域名、做 logo 和 banner、SEO/GEO、Product Hunt。 | `archive`, `banner-creator`, `domain-hunter`, `logo-creator`, `nanobanana`, `producthunt` 等 11 个 | Apache-2.0 |
| <a id="amazon-skills"></a>[**亚马逊卖家技能（amazon-skills）**](collections/amazon-skills)<br/><sub>[zach22-1999/amazon-skills](https://github.com/zach22-1999/amazon-skills)</sub><br/><sub>安装名 `amazon-skills`</sub> | 7 个亚马逊卖家 skill：选品、需求验证、Listing 健康检查、搜索词报告。 | `zach-feature-demand-validator`, `zach-listing-health-checker`, `zach-product-research`, `zach-search-term-analyzer`, `zach-search-term-report-analyzer`, `zach-seller-skill-creator` 等 7 个 | MIT |
| <a id="cross-border-ecommerce-skills"></a>🔗 [**跨境电商 DTC 技能库（cross-border-ecommerce-skills）**](linked/cross-border-ecommerce-skills.md)<br/><sub>[noique/cross-border-ecommerce-skills](https://github.com/noique/cross-border-ecommerce-skills)</sub> | 58 个跨境电商/DTC skill：亚马逊、SEO/GEO、广告归因、红人、WhatsApp/LinkedIn 找客户；数据不足时会直说。 | `api-pacer`, `backlink-kol-extractor`, `browser-fetch`, `contact-extractor`, `fetchlib`, `google-whatsapp-prospecting` 等 12 个 | CC BY-NC 4.0（禁止商用） |
| <a id="claude-marketing-research-skill"></a>[**营销调研技能（claude-marketing-research-skill）**](collections/marketing-research-ishwarjha)<br/><sub>[ishwarjha/claude-marketing-research-skill](https://github.com/ishwarjha/claude-marketing-research-skill)</sub><br/><sub>安装名 `marketing-research-ishwarjha`</sub> | 结构化营销调研：竞品分析、客户画像、定位。 | `marketing-research` | Apache-2.0 |
| <a id="amazon-listing-skill"></a>🔗 [**亚马逊 Listing 生成（amazon-listing-skill）**](linked/amazon-listing-skill.md)<br/><sub>[OnestarQQ/amazon-listing-skill](https://github.com/OnestarQQ/amazon-listing-skill)</sub> | 上传商品图，生成亚马逊标题、五点描述和套图提示词。 | `amazon-image-skill` | 未声明许可证 |
| <a id="competitor-analysis-skill"></a>🔗 [**竞品分析报告（中文）**](linked/competitor-analysis-skill.md)<br/><sub>[LunaGeller/competitor-analysis-skill](https://github.com/LunaGeller/competitor-analysis-skill)</sub> | 中文竞品研究 skill，输出结构化的竞品和机会报告。 | `competitor-analysis` | 未声明许可证 |

### ② 品牌与产品素材

整理产品资料、做视觉和设计规范

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="b2b-design-kit"></a>🐟 [**外贸网站设计助手**](collections/b2b-design-kit)<br/><sub>[Miraclemin/b2b-design-kit](https://github.com/Miraclemin/b2b-design-kit)</sub><br/><sub>安装名 `b2b-design-kit`</sub> | 把网站视觉实验室里拖好的页面结构，做成能点开、能改的整页 HTML 预览，确认后交给 WordPress Builder 建站。 | `b2b-design-kit` | 群鱼学院版权所有 |
| <a id="ui-ux-pro-max-skill"></a>[**UI/UX Pro Max 设计技能（ui-ux-pro-max-skill）**](collections/ui-ux-pro-max-skill)<br/><sub>[nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)</sub><br/><sub>安装名 `ui-ux-pro-max-skill`</sub> | 16 万星的 UI/UX 设计 skill：配色、字体、组件、设计系统。让独立站不再像模板。 | `banner-design`, `brand`, `design`, `design-system`, `slides`, `ui-styling` 等 7 个 | MIT |
| <a id="baoyu-skills"></a>[**宝玉内容创作技能（baoyu-skills）**](collections/baoyu-skills)<br/><sub>[JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)</sub><br/><sub>安装名 `baoyu-skills`</sub> | 宝玉的 23 个内容 skill：文章配图、封面、漫画、图表、X 推文转 Markdown、发布到公众号/X。 | `baoyu-article-illustrator`, `baoyu-comic`, `baoyu-compress-image`, `baoyu-cover-image`, `baoyu-danger-gemini-web`, `baoyu-danger-x-to-markdown` 等 23 个 | MIT |

### ③ 独立站建站

规划、搭建、部署外贸网站

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="b2b-fast-builder"></a>🐟 [**极速外贸建站（站群）**](collections/b2b-fast-builder)<br/><sub>[QunYu-Academy/b2b-fast-builder](https://github.com/QunYu-Academy/b2b-fast-builder)</sub><br/><sub>安装名 `b2b-fast-builder`</sub> | 用 AI 建设和维护多个细分产品站、小语种站：完整静态 HTML、无需 CMS，询盘先存档再邮件通知，可从免费额度起步。 | `b2b-fast-builder` | 群鱼学院版权所有 |
| <a id="b2b-builder"></a>🐟 [**B2B 询盘网站全流程建站**](collections/b2b-builder)<br/><sub>[QunYu-Academy/b2b-builder-skill](https://github.com/QunYu-Academy/b2b-builder-skill)</sub><br/><sub>安装名 `b2b-builder`</sub> | 研究、设计、构建到发布一个带 CMS 的外贸 B2B 询盘网站：Next.js + Payload CMS，Vercel、Supabase、R2 交付。 | `b2b-builder` | 群鱼学院版权所有 |
| <a id="vercel-labs-agent-skills"></a>🏢 [**Vercel 官方技能（agent-skills）**](collections/vercel-labs-agent-skills)<br/><sub>[vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)</sub><br/><sub>安装名 `vercel-labs-agent-skills`</sub> | Vercel 官方：React 最佳实践、网页设计规范、部署到 Vercel。 | `deploy-to-vercel`, `vercel-cli-with-tokens`, `vercel-composition-patterns`, `vercel-optimize`, `vercel-react-best-practices`, `vercel-react-native-skills` 等 9 个 | MIT |
| <a id="wordpress-agent-skills"></a>🏢 [**WordPress 官方技能（agent-skills）**](collections/wordpress-agent-skills)<br/><sub>[WordPress/agent-skills](https://github.com/WordPress/agent-skills)</sub><br/><sub>安装名 `wordpress-agent-skills`</sub> | WordPress 官方 skill：区块、主题、插件开发。 | `blueprint`, `wordpress-router`, `wp-abilities-api`, `wp-abilities-audit`, `wp-abilities-verify`, `wp-ability-development` 等 20 个 | GPL-2.0-or-later |
| <a id="shopify-ai-toolkit"></a>🏢 [**Shopify 官方 AI 工具包（Shopify-AI-Toolkit）**](collections/shopify-ai-toolkit)<br/><sub>[Shopify/Shopify-AI-Toolkit](https://github.com/Shopify/Shopify-AI-Toolkit)</sub><br/><sub>安装名 `shopify-ai-toolkit`</sub> | Shopify 官方 AI 工具包，23 个 skill：后台管理、主题、Hydrogen、Functions、自定义数据。 | `shopify`, `ucp` | MIT |
| <a id="jackzhang1314-b2b-fast-builder"></a>🔗 [**外贸 B2B 快速建站（jackzhang 版）**](linked/jackzhang1314-b2b-fast-builder.md)<br/><sub>[jackzhang1314/b2b-fast-builder](https://github.com/jackzhang1314/b2b-fast-builder)</sub> | 外贸 AI 建站 skill：按搜索需求规划页面，生成静态 HTML，接询盘邮件，支持小语种站和站群。 | `b2b-fast-builder` | 未声明许可证 |

### ④ SEO 规划与站内优化

关键词分页、标题正文、内链、技术审计

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="b2b-seo-site-architecture"></a>🐟 [**网站架构规划**](collections/b2b-seo-site-architecture)<br/><sub>[QunYu-Academy/b2b-seo-site-architecture](https://github.com/QunYu-Academy/b2b-seo-site-architecture)</sub><br/><sub>安装名 `b2b-seo-site-architecture`</sub> | 把产品目录、关键词原表和同行页面交给 Codex，规划外贸网站要建哪些页、每页承接哪些采购词，交付可逐页确认的工作台。 | `b2b-seo-site-architecture` | 群鱼学院版权所有 |
| <a id="b2b-seo-onpage"></a>🐟 [**页面 SEO 优化（On-page）**](collections/b2b-seo-onpage)<br/><sub>[QunYu-Academy/b2b-seo-onpage](https://github.com/QunYu-Academy/b2b-seo-onpage)</sub><br/><sub>安装名 `b2b-seo-onpage`</sub> | 把已分给某页的采购关键词，落实到 SEO Title、H1、首屏和各节正文，可以只改一个标题，也可以整站按工作台优化。 | `b2b-seo-onpage` | 群鱼学院版权所有 |
| <a id="b2b-seo-internal-links"></a>🐟 [**网站内链优化**](collections/b2b-seo-internal-links)<br/><sub>[QunYu-Academy/b2b-seo-internal-links](https://github.com/QunYu-Academy/b2b-seo-internal-links)</sub><br/><sub>安装名 `b2b-seo-internal-links`</sub> | 从网站现有内容里找出值得加的那一条链接：来源页、原句、锚文本、目标页，以及读者点过去能解决什么问题。 | `b2b-seo-internal-links` | 群鱼学院版权所有 |
| <a id="claude-seo"></a>[**Claude SEO 全能审计（claude-seo）**](collections/agricidaniel-seo)<br/><sub>[AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)</sub><br/><sub>安装名 `agricidaniel-seo`</sub> | SEO 领域星最多的 skill：40 个子 skill + 子 agent，覆盖技术 SEO、E-E-A-T、Schema、GEO、电商 SEO、外链、内容 brief、Ahrefs/DataForSEO 对接。 | `seo`, `seo-agentic`, `seo-ahrefs`, `seo-audit`, `seo-backlinks`, `seo-bing` 等 35 个 | MIT |
| <a id="open-seo-mcp-claude-skills"></a>[**Ryze SEO 审计与排名技能（open-seo-mcp-claude-skills）**](collections/open-seo-ryze)<br/><sub>[Ryze-AI-Adgent/open-seo-mcp-claude-skills](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills)</sub><br/><sub>安装名 `open-seo-ryze`</sub> | 8 个 SEO skill：审计、关键词、排名追踪、外链、竞品差距、AI 可见度、SEO 与广告对比。 | `ai-visibility`, `backlink-check`, `competitor-gap`, `content-brief`, `keyword-research`, `rank-tracking` 等 8 个 | MIT |
| <a id="illyism-seo-skills"></a>[**30 个开源 SEO 技能（seo-skills）**](collections/illyism-seo-skills)<br/><sub>[Illyism/seo-skills](https://github.com/Illyism/seo-skills)</sub><br/><sub>安装名 `illyism-seo-skills`</sub> | 30 个 SEO skill：技术 SEO 吐槽式审计、Ahrefs 调研、AI SEO 报告、博客翻新、内容覆盖、屏蔽 AI 爬虫等。 | `ahrefs-research`, `ai-seo-report`, `aiseotracker`, `awesome-tools`, `blitz-copy`, `blitz-seo` 等 32 个 | MIT |
| <a id="kostja94-marketing-skills"></a>[**160 个营销与页面 SEO 技能（marketing-skills）**](collections/kostja94-marketing-skills)<br/><sub>[kostja94/marketing-skills](https://github.com/kostja94/marketing-skills)</sub><br/><sub>安装名 `kostja94-marketing-skills`</sub> | 160+ 营销 skill，SEO 部分最细：40+ 类页面（关于我们、404、对比页、FAQ…）各有写法，还有社媒、红人、联盟营销。 | `404-page-generator`, `about-page-generator`, `affiliate-marketing`, `affiliate-page-generator`, `ai-traffic-tracking`, `alternatives-page-generator` 等 177 个 | MIT |
| <a id="everyinfra-seo-skills"></a>[**全球多市场 SEO/GEO 套件（seo-skills）**](collections/everyinfra-seo-skills)<br/><sub>[everyinfra/seo-skills](https://github.com/everyinfra/seo-skills)</sub><br/><sub>安装名 `everyinfra-seo-skills`</sub> | 全球 SEO/GEO skill，带 18 个国家市场入口、56 个脚本，适合做多国家、多语言站。 | `seo-suite` | Apache-2.0 |
| <a id="seo-promt-master"></a>[**一键 SEO/GEO 审计报告（Seo-Promt-Master）**](collections/seo-promt-master)<br/><sub>[umutxyp/Seo-Promt-Master](https://github.com/umutxyp/Seo-Promt-Master)</sub><br/><sub>安装名 `seo-promt-master`</sub> | 零依赖的 SEO/GEO 审计 CLI，同时是 agent skill，可直接生成 Markdown 报告。 | `seo-audit` | MIT |
| <a id="seo-geo-aeo-skill"></a>🔗 [**SEO/GEO/AEO 综合审计（SEO-GEO-AEO-Skill）**](linked/seo-geo-aeo-skill.md)<br/><sub>[SNLabat/SEO-GEO-AEO-Skill](https://github.com/SNLabat/SEO-GEO-AEO-Skill)</sub> | 单个 SEO/GEO/AEO 综合审计 skill，结构清晰。 | `seo-geo-aeo` | 未声明许可证 |
| <a id="seo-party-skills"></a>[**反推同行 SEO 技能（seo-party-skills）**](collections/seo-party-skills)<br/><sub>[every-app/seo-party-skills](https://github.com/every-app/seo-party-skills)</sub><br/><sub>安装名 `seo-party-skills`</sub> | 10 个实验性 SEO skill：反推对手 SEO/GEO、找客户用的关键词、免费工具引流、钱页。 | `chatgpt-business-setup`, `competitor-strategy`, `customer-keywords`, `free-tool`, `keyword-gap`, `money-pages` 等 10 个 | MIT |
| <a id="30x-seo"></a>[**30x SEO 技能包（30x-seo）**](collections/30x-seo)<br/><sub>[norahe0304-art/30x-seo](https://github.com/norahe0304-art/30x-seo)</sub><br/><sub>安装名 `30x-seo`</sub> | 23 个 SEO skill：架构、内链蚕食、内容审计、外链、AI 可见度，命名统一、说明完整。 | `30x-seo-ai-visibility`, `30x-seo-architecture`, `30x-seo-backlinks`, `30x-seo-cannibalization`, `30x-seo-competitor-pages`, `30x-seo-content-audit` 等 25 个 | MIT |
| <a id="agentic-seo-skills"></a>[**SEO 运营系统插件（agentic-seo-skills）**](collections/agentic-seo-skills)<br/><sub>[conversion-agency/agentic-seo-skills](https://github.com/conversion-agency/agentic-seo-skills)</sub><br/><sub>安装名 `agentic-seo-skills`</sub> | 把 SEO 做成一套运营系统：项目 Wiki、DataForSEO 流程、内容 brief、E-E-A-T、内链、关键词。 | `agentic-seo`, `autoresearch`, `backlink-analysis`, `brain-keeper`, `competitive-analysis`, `content-import` 等 21 个 | MIT |
| <a id="seo-turbo"></a>[**SEO 审计修复发布一条龙（seo-turbo）**](collections/seo-turbo)<br/><sub>[BoxiBoxi/seo-turbo](https://github.com/BoxiBoxi/seo-turbo)</sub><br/><sub>安装名 `seo-turbo`</sub> | 审计→修复→发布一条龙的 12 个 skill，接真实 Google 数据。 | `audit`, `backlinks`, `keywords`, `outline`, `plan`, `publish` 等 12 个 | MIT |
| <a id="lhitches-claude-seo-skills"></a>[**StudioHawk 主题权威技能（claude-seo-skills）**](collections/studiohawk-seo-skills)<br/><sub>[lhitches/claude-seo-skills](https://github.com/lhitches/claude-seo-skills)</sub><br/><sub>安装名 `studiohawk-seo-skills`</sub> | SEO 代理商 StudioHawk 出品，公开了主题权威地图、评价证明整理两个 skill。 | `ai-clicks-sorter`, `review-proof-sorter`, `topical-authority-map` | MIT |
| <a id="seojuice-skills"></a>[**SEOJuice 深度 SEO 技能（seojuice-skills）**](collections/seojuice-skills)<br/><sub>[calm-north/seojuice-skills](https://github.com/calm-north/seojuice-skills)</sub><br/><sub>安装名 `seojuice-skills`</sub> | 14 个 SEO skill：诊断、提速、建主题群、内链修复、网站迁移、本地排名、AI 优化。 | `audit`, `audit-speed`, `beat-competitors`, `brief`, `build-clusters`, `build-links` 等 14 个 | MIT |
| <a id="lionkiii-claude-seo-skills"></a>[**Ahrefs 与 GSC SEO 命令集（claude-seo-skills）**](collections/lionkiii-seo-skills)<br/><sub>[lionkiii/claude-seo-skills](https://github.com/lionkiii/claude-seo-skills)</sub><br/><sub>安装名 `lionkiii-seo-skills`</sub> | 42 个 SEO 命令，大量对接 Ahrefs（外链、断链、DR 历史、内容差距）和 GSC。 | `seo`, `seo-ahrefs-anchor-analysis`, `seo-ahrefs-backlinks`, `seo-ahrefs-broken-links`, `seo-ahrefs-competitors`, `seo-ahrefs-content-gap` 等 53 个 | MIT |
| <a id="semrush-skills"></a>🏢 [**Semrush 官方 SEO 技能（skills）**](collections/semrush-skills)<br/><sub>[semrush/skills](https://github.com/semrush/skills)</sub><br/><sub>安装名 `semrush-skills`</sub> | Semrush 官方 8 个 skill：外链审计、竞品差距、内容 brief、内链、关键词、Schema、SERP、技术审计。 | `backlink-audit`, `competitor-gap`, `content-brief`, `internal-link-audit`, `keyword-research`, `schema-markup` 等 8 个 | Apache-2.0 |
| <a id="romeoseo-seo-skills"></a>[**50 个 SEO/AEO/GEO 技能（seo-skills）**](collections/romeoseo-seo-skills)<br/><sub>[RomeoSEO/seo-skills](https://github.com/RomeoSEO/seo-skills)</sub><br/><sub>安装名 `romeoseo-seo-skills`</sub> | 50 个免费 SEO/AEO/GEO skill，有 AI 购物可见度、品牌事实、AI 流量分析等新方向。 | `ai-agent-readiness`, `ai-brand-facts`, `ai-citable-pages`, `ai-prompt-research`, `ai-search-visibility`, `ai-shopping-visibility` 等 52 个 | MIT |

### ⑤ 内容与多语种文案

写博客和产品页，去 AI 味、去翻译腔

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="humanizer-multilingual"></a>🐟 [**多语种外贸文案去 AI 味（Humanizer Multilingual）**](collections/humanizer-multilingual)<br/><sub>[QunYu-Academy/humanizer-multilingual](https://github.com/QunYu-Academy/humanizer-multilingual)</sub><br/><sub>安装名 `humanizer-multilingual`</sub> | 20 种语言的外贸博客和网页去 AI 味、去套话、去翻译腔，参数、认证和关键词一个不改。 | `humanizer-multilingual` | MIT |
| <a id="humanizer-zh"></a>[**中文文本去 AI 味（Humanizer-zh）**](collections/humanizer-zh)<br/><sub>[op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)</sub><br/><sub>安装名 `humanizer-zh`</sub> | 删掉中文文章里的空话、套话和模板腔，让文字读起来像人写的，同时不改事实、数字和作者的态度。 | `humanizer-zh` | MIT |
| <a id="humanizer"></a>[**英文文本去 AI 味（Humanizer 英文原版）**](collections/humanizer)<br/><sub>[blader/humanizer](https://github.com/blader/humanizer)</sub><br/><sub>安装名 `humanizer`</sub> | 把 AI 写的英文改得像人写的，不改原意。Humanizer-zh 参考的英文原版，GitHub 上 7 万多星。 | `humanizer` | MIT |
| <a id="marketingskills"></a>[**营销技能全家桶（marketingskills）**](collections/marketingskills)<br/><sub>[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)</sub><br/><sub>安装名 `marketingskills`</sub> | 营销类星最多：53 个 skill，CRO、文案、SEO、AI SEO、广告、冷邮件、定价、落地页、竞品、分析。 | `ab-testing`, `ad-creative`, `ads`, `ai-seo`, `analytics`, `aso` 等 53 个 | MIT |
| <a id="seomachine"></a>[**SEO 长文写作工作台（seomachine）**](collections/seomachine)<br/><sub>[TheCraigHewitt/seomachine](https://github.com/TheCraigHewitt/seomachine)</sub><br/><sub>安装名 `seomachine`</sub> | 一个专门写长篇 SEO 博客的 Claude Code 工作区，含调研、写作、优化、发布命令和 26 个营销 skill。 | `ab-test-setup`, `analytics-tracking`, `competitor-alternatives`, `content-strategy`, `copy-editing`, `copywriting` 等 26 个 | MIT |
| <a id="aaron-marketing-skills"></a>[**AI 营销团队 120 技能（aaron-marketing-skills）**](collections/aaron-marketing-skills)<br/><sub>[aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills)</sub><br/><sub>安装名 `aaron-marketing-skills`</sub> | 120 个营销 skill，覆盖品牌叙事、SEO/GEO、社媒、邮件、付费广告、红人、新品发布 7 个方向，每个方向配审核关卡（如 CORE-EEAT 内容质量、CITE 域名可信度）。原 seo-geo-claude-skills 的… | `ad-account-auditor`, `ad-creative-builder`, `ad-test-designer`, `advocacy-program-designer`, `attribution-reconciler`, `audience-belief-mapper` 等 120 个 | Apache-2.0 |

### ⑥ GEO / AI 搜索

让 ChatGPT、Perplexity、AI Overviews 引用你

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="geo-seo-claude"></a>[**GEO 优先的 AI 搜索优化（geo-seo-claude）**](collections/geo-seo-zubair)<br/><sub>[zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude)</sub><br/><sub>安装名 `geo-seo-zubair`</sub> | GEO 星最多的 skill：AI 引用度打分、品牌提及、AI 爬虫检查、llms.txt 生成、各 AI 平台优化、出提案报告。 | `geo`, `geo-audit`, `geo-brand-mentions`, `geo-citability`, `geo-compare`, `geo-content` 等 16 个 | MIT |
| <a id="geo-content-optimizer-skill"></a>[**GEO 内容优化（中文）**](collections/geo-content-optimizer-skill)<br/><sub>[liangdabiao/GEO-Content-Optimizer-Skill](https://github.com/liangdabiao/GEO-Content-Optimizer-Skill)</sub><br/><sub>安装名 `geo-content-optimizer-skill`</sub> | 中文 GEO 方法论 skill：让内容更容易被 ChatGPT、Perplexity 引用，带内容优化和 GEO 检查。 | `geo`, `geo-content-optimizer`, `geo-optimizer` | MIT |
| <a id="egeoagents"></a>[**eGEO 生成式搜索优化工具包（eGEOagents）**](collections/egeoagents)<br/><sub>[mverab/eGEOagents](https://github.com/mverab/eGEOagents)</sub><br/><sub>安装名 `egeoagents`</sub> | GEO/AEO 工具包：内容打分、Schema 生成、竞品分析、循环优化。 | `competitive-analysis`, `content-scoring`, `geo-loop`, `schema-generator`, `validation-doctor` | MIT |
| <a id="aeo-js"></a>[**AEO.js 网站 AI 可读性工具**](collections/aeo-js)<br/><sub>[rubenmarcus/aeo.js](https://github.com/rubenmarcus/aeo.js)</sub><br/><sub>安装名 `aeo-js`</sub> | 让网站被 ChatGPT、Claude、Perplexity 读懂：检查并生成 llms.txt 等文件。 | `aeo` | MIT |
| <a id="orangeo-ai-visibility-skill"></a>[**AI 可见度体检（orangeo-ai-visibility-skill）**](collections/orangeo-ai-visibility-skill)<br/><sub>[OranAi-Ltd/orangeo-ai-visibility-skill](https://github.com/OranAi-Ltd/orangeo-ai-visibility-skill)</sub><br/><sub>安装名 `orangeo-ai-visibility-skill`</sub> | AI 可见度体检：robots.txt、llms.txt、Schema、引用信号逐项检查。 | `orangeo-ai-visibility-skill` | MIT |
| <a id="ultimate-seo-geo"></a>[**SEO+GEO 打分审计（ultimate-seo-geo）**](collections/ultimate-seo-geo)<br/><sub>[mykpono/ultimate-seo-geo](https://github.com/mykpono/ultimate-seo-geo)</sub><br/><sub>安装名 `ultimate-seo-geo`</sub> | SEO+GEO 打分审计，覆盖 AI Overviews 等 AI 搜索可见度。 | `ultimate-seo-geo` | MIT |
| <a id="geo-seo-skills"></a>[**GEO 与知识图谱技能（geo-seo-skills）**](collections/geo-seo-skills)<br/><sub>[zhuyansen/geo-seo-skills](https://github.com/zhuyansen/geo-seo-skills)</sub><br/><sub>安装名 `geo-seo-skills`</sub> | 11 个 GEO/AEO skill：实体差距、llms.txt 校验、AI 爬虫审计、GA4 里的 ChatGPT 流量、Reddit AI 可见度。 | `aeo-answer-index`, `ga4-chatgpt-ai-traffic`, `geo-entity-gap-audit`, `gsc-genai-branded-halo`, `llms-txt-validator`, `reddit-ai-visibility-playbook` 等 11 个 | MIT |
| <a id="china-geo-optimizer"></a>[**国内 AI 引擎 GEO 优化（china-geo-optimizer）**](collections/china-geo-optimizer)<br/><sub>[esncy/china-geo-optimizer](https://github.com/esncy/china-geo-optimizer)</sub><br/><sub>安装名 `china-geo-optimizer`</sub> | 针对国内 AI（Kimi、豆包、DeepSeek、文心、通义）的 GEO 优化 skill。 | `china-geo-optimizer` | MIT |
| <a id="aeo-skills"></a>[**AEO 答案引擎优化技能（aeo-skills）**](collections/aeo-skills)<br/><sub>[psyduckler/aeo-skills](https://github.com/psyduckler/aeo-skills)</sub><br/><sub>安装名 `aeo-skills`</sub> | 23 个 AEO（答案引擎优化）skill：AI Overview 模拟、引用差距、竞品监控、实体。 | `aeo-ai-overview-simulator`, `aeo-analytics-free`, `aeo-baseline`, `aeo-cannibalization-detector`, `aeo-citation-gap-finder`, `aeo-competitor-monitor` 等 23 个 | MIT |
| <a id="openclaw-seo-aeo-skills"></a>[**OpenClaw SEO/AEO 技能包（openclaw-seo-aeo-skills）**](collections/openclaw-seo-aeo-skills)<br/><sub>[jrr996shujin-png/openclaw-seo-aeo-skills](https://github.com/jrr996shujin-png/openclaw-seo-aeo-skills)</sub><br/><sub>安装名 `openclaw-seo-aeo-skills`</sub> | OpenClaw 用的 14 个 SEO/AEO skill：网站健康、从 Reddit/Quora 挖长尾问题、月报。 | `aeo-content-strategy`, `seo-aeo-diagnostics`, `seo-competitive-intel`, `seo-competitor-content`, `seo-content-performance`, `seo-content-quality-signals` 等 14 个 | MIT |

### ⑦ 搜索数据与排名监测

接 Search Console、Ahrefs、Semrush 看数据找机会

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="florianbruniaux-google-search-console-mcp"></a>[**GSC+Bing+GA4 96 工具 MCP（google-search-console-mcp）**](collections/florianbruniaux-google-search-console-mcp)<br/><sub>[FlorianBruniaux/google-search-console-mcp](https://github.com/FlorianBruniaux/google-search-console-mcp)</sub><br/><sub>安装名 `florianbruniaux-google-search-console-mcp`</sub> | 96 个工具：GSC、Bing、GA4、CrUX，附 31 个审计 skill（蚕食、索引、内链、AI Overviews 影响）。 | `ai-overviews-impact`, `cannibalization-check`, `content-opportunities`, `crawl-import`, `crawl-log-audit`, `heading-audit` 等 16 个 | MIT |
| <a id="ahrefs-api-skills"></a>🏢 [**Ahrefs 官方 API 技能（ahrefs-api-skills）**](collections/ahrefs-api-skills)<br/><sub>[ahrefs/ahrefs-api-skills](https://github.com/ahrefs/ahrefs-api-skills)</sub><br/><sub>安装名 `ahrefs-api-skills`</sub> | Ahrefs 官方 skill，教 AI 正确调用 Ahrefs API 和 Python SDK。 | `ahrefs-python` | Apache-2.0 |
| <a id="semrush-cli-skill"></a>[**Semrush 数据 MCP（semrush-mcp）**](collections/semrush-cli-skill)<br/><sub>[mrkooblu/semrush-mcp](https://github.com/mrkooblu/semrush-mcp)</sub><br/><sub>安装名 `semrush-cli-skill`</sub> | Semrush API 的 MCP 服务。 | `semrush-cli` | MIT |
| <a id="dataforseo-claude"></a>[**DataForSEO 关键词与外链分析（dataforseo-claude）**](collections/dataforseo-zubair)<br/><sub>[zubair-trabzada/dataforseo-claude](https://github.com/zubair-trabzada/dataforseo-claude)</sub><br/><sub>安装名 `dataforseo-zubair`</sub> | 基于 DataForSEO 数据的 13 个 skill + 5 个子 agent：关键词、外链、排名、竞品、内容差距、出报告。 | `seo`, `seo-audit`, `seo-backlinks`, `seo-compare`, `seo-competitors`, `seo-content` 等 16 个 | MIT |
| <a id="dataforseo-mcp-skill"></a>🏢 [**DataForSEO 官方 MCP（mcp-server-typescript）**](collections/dataforseo-mcp-skill)<br/><sub>[dataforseo/mcp-server-typescript](https://github.com/dataforseo/mcp-server-typescript)</sub><br/><sub>安装名 `dataforseo-mcp-skill`</sub> | DataForSEO 官方 MCP：关键词、SERP、外链、站内审计数据，按量计费，便宜。 | `dataforseo-mcp-server` | Apache-2.0 |
| <a id="seranking-seo-skills"></a>[**SE Ranking 官方 SEO 技能（seo-skills）**](collections/seranking-seo-skills)<br/><sub>[seranking/seo-skills](https://github.com/seranking/seo-skills)</sub><br/><sub>安装名 `seranking-seo-skills`</sub> | SE Ranking 官方 33 个 skill：内容 brief、AI 搜索占有率、本地 GMB、SEO+广告、代理商提案。 | `ai-search-gaps-to-social-campaign`, `client-onboarding-proposal`, `local-gmb-visibility`, `seo-ads`, `seo-agency-landing-page`, `seo-ai-search-share-of-voice` 等 32 个 | MIT |
| <a id="localseoskills"></a>[**本地 SEO 技能包（localseoskills）**](collections/localseoskills)<br/><sub>[garrettjsmith/localseoskills](https://github.com/garrettjsmith/localseoskills)</sub><br/><sub>安装名 `localseoskills`</sub> | 40 个本地 SEO skill：Google 商家资料优化、Bing Places、Apple 商家、本地 AI 搜索。 | `ahrefs-tool`, `ai-local-search`, `apple-business-connect`, `bing-places`, `brief`, `brightlocal-tool` 等 40 个 | MIT |
| <a id="surendranb-gsc-mcp-skills"></a>[**Search Console MCP（含分析技能）**](collections/surendranb-gsc-mcp-skills)<br/><sub>[surendranb/google-search-console-mcp](https://github.com/surendranb/google-search-console-mcp)</sub><br/><sub>安装名 `surendranb-gsc-mcp-skills`</sub> | Google Search Console MCP，附 5 个分析 skill（品牌可见度、意图分段、引用机会）。 | `brand-visibility`, `citation-opportunities`, `intent-efficiency`, `intent-segmentation`, `search-appearance-audit` | MIT |
| <a id="product-seo"></a>[**用 Search Console 找增长机会（product-seo）**](collections/product-seo)<br/><sub>[tipsai/product-seo](https://github.com/tipsai/product-seo)</sub><br/><sub>安装名 `product-seo`</sub> | 用你自己的 Search Console 数据找增长机会，目标是从搜索带来注册/询盘。 | `product-seo` | MIT |
| <a id="local-falcon-skills"></a>[**Local Falcon 本地排名 MCP**](collections/local-falcon-skills)<br/><sub>[local-falcon/mcp](https://github.com/local-falcon/mcp)</sub><br/><sub>安装名 `local-falcon-skills`</sub> | Local Falcon 本地 SEO 网格排名 MCP。 | `local-falcon`, `local-falcon-mcp` | MIT |
| <a id="mangools-seo-skills"></a>[**Mangools 关键词调研流水线（seo-skills）**](collections/mangools-seo-skills)<br/><sub>[mangools/seo-skills](https://github.com/mangools/seo-skills)</sub><br/><sub>安装名 `mangools-seo-skills`</sub> | Mangools 官方的关键词调研流水线：关键词、竞品差距、按优先级排的内容计划。 | `kw-research-pipeline` | MIT |

### ⑧ 广告投放

Meta / Google 账户诊断和广告创意

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="meta-ads-claude-starter"></a>[**Meta 广告防封起步包（meta-ads-claude-starter）**](collections/meta-ads-starter)<br/><sub>[thaleslaray/meta-ads-claude-starter](https://github.com/thaleslaray/meta-ads-claude-starter)</sub><br/><sub>安装名 `meta-ads-starter`</sub> | Meta 广告 + Claude Code 起步包：防封号、新账号预热、App 审核。 | `meta-ads-compliance`, `meta-ads-warmup`, `meta-app-review-approval` | MIT |
| <a id="marketing-engineering-skills"></a>[**49 个投放营销技能（marketing-engineering-skills）**](collections/marketing-engineering-skills)<br/><sub>[Ryze-AI-Adgent/marketing-engineering-skills](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills)</sub><br/><sub>安装名 `marketing-engineering-skills`</sub> | 49 个营销 skill，偏投放：账户结构审查、广告文案变体、预算分配、归因、异常检测、AI 可见度。 | `ab-test-analyzer`, `account-structure-review`, `ad-copy-variant-generator`, `ad-extension-audit`, `ad-spend-allocator`, `ai-visibility-audit` 等 49 个 | MIT |
| <a id="ads-creative-skill"></a>[**广告创意生成技能（ads-creative-skill）**](collections/ads-creative-skill)<br/><sub>[aidityasadhakim/ads-creative-skill](https://github.com/aidityasadhakim/ads-creative-skill)</sub><br/><sub>安装名 `ads-creative-skill`</sub> | 自动生成广告创意：品牌 DNA、模板生成。 | `brand-dna`, `template-builder`, `template-generate` | MIT |
| <a id="meta-ads-skill"></a>🔗 [**Meta 广告专家技能（meta-ads-skill）**](linked/meta-ads-skill.md)<br/><sub>[Varnan-Tech/meta-ads-skill](https://github.com/Varnan-Tech/meta-ads-skill)</sub> | 教 AI 当 Meta 广告专家，配合 Meta Ads MCP 做投放编排。 | `meta-ads-expert` | 未声明许可证 |

### ⑨ 社媒与视频

小红书、YouTube 等平台的内容和运营

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="xiaohongshu-mcp-skills"></a>[**小红书运营技能（xiaohongshu-mcp-skills）**](collections/xiaohongshu-mcp-skills)<br/><sub>[autoclaw-cc/xiaohongshu-mcp-skills](https://github.com/autoclaw-cc/xiaohongshu-mcp-skills)</sub><br/><sub>安装名 `xiaohongshu-mcp-skills`</sub> | 配合上面 MCP 的 9 个 skill：内容规划、搜索、互动、发布。 | `post-to-xhs`, `setup-xhs-mcp`, `xhs-content-plan`, `xhs-explore`, `xhs-interact`, `xhs-login` 等 9 个 | MIT |
| <a id="youtube-seo-skills"></a>[**YouTube SEO 技能包（youtube-seo-skills）**](collections/youtube-seo-skills)<br/><sub>[deeployCO/youtube-seo-skills](https://github.com/deeployCO/youtube-seo-skills)</sub><br/><sub>安装名 `youtube-seo-skills`</sub> | YouTube SEO 8 个 skill：频道审计、关键词、标题描述优化、缩略图、竞品。 | `youtube-seo`, `youtube-seo-audit`, `youtube-seo-channel`, `youtube-seo-competitor`, `youtube-seo-keywords`, `youtube-seo-optimize` 等 8 个 | MIT |
| <a id="xhs-research"></a>[**小红书调研技能（xhs-research）**](collections/xhs-research)<br/><sub>[kunhai1994/xhs-research](https://github.com/kunhai1994/xhs-research)</sub><br/><sub>安装名 `xhs-research`</sub> | 小红书调研 skill，基于 last30days 和 xiaohongshu-mcp。 | `xhs-research` | MIT |
| <a id="xiaohongshu-skills"></a>🔗 [**小红书封面生成（xiaohongshu-skills）**](linked/xiaohongshu-skills.md)<br/><sub>[freestylefly/xiaohongshu-skills](https://github.com/freestylefly/xiaohongshu-skills)</sub> | 按主题生成小红书封面图。 | `xiaohongshu-cover-generator` | 未声明许可证 |

### ⑩ 主动开发与客户背调

找进口商、做背调、识别骗子客户

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="smart-trade-ai"></a>[**外贸全流程 AI 助手（45 技能）**](collections/smart-trade-ai)<br/><sub>[chefroger/smart-trade-ai](https://github.com/chefroger/smart-trade-ai)</sub><br/><sub>安装名 `smart-trade-ai`</sub> | 45 个外贸 B2B skill：找客户、OSINT 背调、开发信、单证、合规，覆盖全流程。 | `auto-smtp-email`, `auto-trade-customer-development`, `b2b-buyer-persona`, `b2b-china-leads`, `b2b-cold-outreach`, `b2b-customer-finder` 等 45 个 | AGPL-3.0 |
| <a id="trade-skills-collection"></a>[**外贸主动开发技能合集（trade-skills-collection）**](collections/trade-skills-collection)<br/><sub>[FloydTang/trade-skills-collection](https://github.com/FloydTang/trade-skills-collection)</sub><br/><sub>安装名 `trade-skills-collection`</sub> | 外贸主动开发 skill 合集：客户搜索、线索整理、背调、开发信、竞品监控、组合链路。 | `trade-active-outreach-combo`, `trade-customer-intel`, `trade-customer-intel-for-openclaw`, `trade-lead-discovery`, `trade-lead-discovery-openclaw`, `trade-lead-screening` 等 9 个 | MIT |
| <a id="osint-agent"></a>[**外贸防骗与背调情报（osint-agent）**](collections/osint-agent)<br/><sub>[FONGBEE/osint-agent](https://github.com/FONGBEE/osint-agent)</sub><br/><sub>安装名 `osint-agent`</sub> | 外贸防骗和背调：识别骗子客户、皮包供应商，一条命令出 OSINT 调查报告。 | `b2b-global-strategy`, `osint`, `strategic-growth-advisor` | MIT |
| <a id="b2b-lead-intel"></a>[**B2B 客户背调评级（b2b-lead-intel）**](collections/b2b-lead-intel)<br/><sub>[thetu385-creator/b2b-lead-intel](https://github.com/thetu385-creator/b2b-lead-intel)</sub><br/><sub>安装名 `b2b-lead-intel`</sub> | 客户背调与开发情报 skill：8 阶段流程、5 维 100 分评级、客户速览卡。 | `b2b-lead-intel` | MIT |
| <a id="coldiq-s-gtm-skills"></a>🔗 [**ColdIQ 获客外联技能（ColdIQ-s-GTM-Skills）**](linked/coldiq-s-gtm-skills.md)<br/><sub>[Cold-IQ/ColdIQ-s-GTM-Skills](https://github.com/Cold-IQ/ColdIQ-s-GTM-Skills)</sub> | 98 个 GTM skill：137 个销售触发信号、34 个邮件模板、ABM、Clay 工作流。 | `abm-strategy`, `account-selection`, `ai-personalization-prompts`, `atl-btl-messaging`, `atl-messaging`, `bridgebound-firmographic-15` 等 91 个 | 未声明许可证 |
| <a id="firmable-mcp-gtm-skills"></a>[**Firmable 账户情报技能（firmable-mcp-gtm-skills）**](collections/firmable-mcp-gtm-skills)<br/><sub>[Firmable/firmable-mcp-gtm-skills](https://github.com/Firmable/firmable-mcp-gtm-skills)</sub><br/><sub>安装名 `firmable-mcp-gtm-skills`</sub> | 22 个 GTM skill：账户简报、找相似客户、采购委员会、拓展信号。 | `abm-lookalike-targeting`, `account-brief`, `account-expansion-mapper`, `account-expansion-signals`, `annual-account-job-change-check`, `build-prospecting-list` 等 22 个 | MIT |
| <a id="extruct-ai-gtm-skills"></a>🔗 [**Extruct 外联邮件技能（gtm-skills）**](linked/extruct-ai-gtm-skills.md)<br/><sub>[extruct-ai/gtm-skills](https://github.com/extruct-ai/gtm-skills)</sub> | 21 个外联 skill：账户调研、邮件生成、回复模拟、竞品监控、发送。 | `account-research`, `atomic-message`, `campaign-sending`, `competitor-monitoring`, `context-building`, `email-generation` 等 21 个 | 未声明许可证 |
| <a id="superleads"></a>🔗 [**SuperLeads 外贸客户开发**](linked/superleads.md)<br/><sub>[fleixweb/superleads](https://github.com/fleixweb/superleads)</sub> | 外贸客户开发技能包：批量找客户、单客户背调、市场分析；不编造邮箱，标出待核实。 | `analyzing-product-outbound-market`, `researching-customer-background`, `using-superleads` | PolyForm 非商用 |
| <a id="foreign-trade-lead-agent"></a>🔗 [**外贸主动获客 Agent（foreign-trade-lead-agent）**](linked/foreign-trade-lead-agent.md)<br/><sub>[zhangruiying12138-web/foreign-trade-lead-agent](https://github.com/zhangruiying12138-web/foreign-trade-lead-agent)</sub> | 外贸主动获客 skill：一句话或一张产品图找客户，线索质检，批量写个性化开发信。 | `foreign-trade-lead-agent` | 未声明许可证 |
| <a id="apollo-mcp-plugin"></a>🏢 [**Apollo 官方获客插件（apollo-mcp-plugin）**](collections/apollo-mcp-plugin)<br/><sub>[apolloio/apollo-mcp-plugin](https://github.com/apolloio/apollo-mcp-plugin)</sub><br/><sub>安装名 `apollo-mcp-plugin`</sub> | Apollo 官方插件：找潜客、补全联系人、加进序列、分析。 | `analytics`, `enrich-lead`, `gtm-strategist`, `onboarding`, `prospect`, `sequence-load` | MIT |
| <a id="foreign-trade-dev-skill"></a>🔗 [**外贸客户深度背调（foreign-trade-dev-skill）**](linked/foreign-trade-dev-skill.md)<br/><sub>[hongjunte/foreign-trade-dev-skill](https://github.com/hongjunte/foreign-trade-dev-skill)</sub> | 4 阶段 B2B 客户背调，生成 HTML 报告。README 带作者推广信息。 | `foreign-trade-dev-skill` | 未声明许可证 |
| <a id="foreign-trade-customer-background-check"></a>🔗 [**客户背调写入飞书（foreign-trade-customer-background-check）**](linked/foreign-trade-customer-background-check.md)<br/><sub>[Elvinaskill/foreign-trade-customer-background-check](https://github.com/Elvinaskill/foreign-trade-customer-background-check)</sub> | 有证据支撑的外贸客户背调，结果写回飞书多维表格。 | `foreign-trade-customer-background-check` | PolyForm 非商用 |

### ⑪ 开发信与邮件跟进

冷邮件、邮件序列、发信

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="email-marketing-bible"></a>[**邮件营销圣经（email-marketing-bible）**](collections/email-marketing-bible)<br/><sub>[CosmoBlk/email-marketing-bible](https://github.com/CosmoBlk/email-marketing-bible)</sub><br/><sub>安装名 `email-marketing-bible`</sub> | SmartrMail 创始人写的邮件营销 skill：规划、写、审计、发送。 | `email-marketing-bible` | MIT |
| <a id="email-marketing-skills"></a>[**邮件营销专家技能（email-marketing-skills）**](collections/email-marketing-skills)<br/><sub>[email-marketing-skills-hub/email-marketing-skills](https://github.com/email-marketing-skills-hub/email-marketing-skills)</sub><br/><sub>安装名 `email-marketing-skills`</sub> | Poptin 出品的 21 个邮件营销 skill，按行业和职能分（电商、自动化、分群）。 | `automotive-email-marketing-specialist`, `ecommerce-email-marketing-specialist`, `education-email-marketing-specialist`, `email-automation-specialist`, `email-campaign-specialist`, `email-deliverability-specialist` 等 21 个 | MIT |
| <a id="resend-skills"></a>🏢 [**Resend 官方邮件技能（resend-skills）**](collections/resend-skills)<br/><sub>[resend/resend-skills](https://github.com/resend/resend-skills)</sub><br/><sub>安装名 `resend-skills`</sub> | Resend 官方：发收邮件、React Email 模板、邮件最佳实践。独立站询盘通知可用。 | `agent-email-inbox`, `email-best-practices`, `react-email`, `resend`, `resend-cli` | MIT |

### ⑫ 询盘、报价与成交

回复询盘、出报价单、推进成交

| 仓库 | 是做什么的 | 包含的 Skill | 许可证 |
|---|---|---|---|
| <a id="dsh-waimao"></a>[**DeepSeek 外贸获客插件（dsh-waimao）**](collections/dsh-waimao)<br/><sub>[shine-233/dsh-waimao](https://github.com/shine-233/dsh-waimao)</sub><br/><sub>安装名 `dsh-waimao`</sub> | DeepSeek Harness 的外贸插件：Google 三层搜客、WhatsApp 客服、邮件跟进、报价 PDF。 | `waimao` | MIT |

## 收录和版权说明

- **77 个仓库复制了 Skill 文件**：原仓库使用 MIT、Apache-2.0、ISC、GPL、AGPL 等允许转载的许可证，或在 README / package.json 里声明了 MIT、Apache-2.0。每个文件夹都保留了原作者的 LICENSE，并在 README 里写明了上游地址和收录时的 commit。我们只复制了含 SKILL.md 的文件夹，没有改动内容。
- **13 个仓库只做链接**：原仓库没有写许可证（默认保留所有权利），或者是 CC BY-NC、PolyForm Noncommercial 这类禁止商用的许可证。它们在 `linked/` 里以 git 子模块的形式指向原仓库，不复制任何文件，使用前请看原作者的条款。
- **7 个群鱼原创**：版权归群鱼学院，欢迎安装使用，转载或商用请先联系群鱼学院。其中 Humanizer Multilingual 采用 MIT 许可证，参考了 [blader/humanizer](https://github.com/blader/humanizer) 和 [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)。
- 本仓库自己写的文件（README、CATALOG、catalog.json、脚本）采用 MIT 许可证。
- 如果你是某个 Skill 的作者，希望调整收录方式或移除，请提 Issue，我们会尽快处理。

## 致谢

感谢所有开源 Skill 的作者。上游仓库会持续更新，本仓库是 2026-12-11 的快照，想用最新版请从原仓库安装。

---

群鱼学院 · [qunyuai.com/skills](https://qunyuai.com/skills)
