# 全部 Skill 清单

90 个仓库，1557 个 Skill，按外贸环节排列。描述取自每个 SKILL.md 的 description（多数为英文，过长的截到第一句）。机器可读版本见 [catalog.json](catalog.json)。

## ① 市场与选品调研

看需求、看对手、选品找货源

### [近 30 天社媒热点调研（last30days-skill）](collections/last30days-skill/README.md)

研究任何话题最近 30 天在 Reddit、X、YouTube、TikTok 上的讨论。 · [上游仓库](https://github.com/mvanhorn/last30days-skill) · MIT

| Skill | 作用 |
|---|---|
| `last30days` | Research the last 30 days; doctor diagnoses broken sources. |

### [Apify 官方技能（agent-skills）](collections/apify-agent-skills/README.md)

Apify 官方 skill，含万能爬虫。 · [上游仓库](https://github.com/apify/agent-skills) · Apache-2.0

| Skill | 作用 |
|---|---|
| `apify-actor-development` | Create, modify, debug, and deploy Apify Actors, and write their input and output schemas. |
| `apify-actor-runtime` | Test and develop Apify Actors on a local Actor runtime instead of the Apify platform - install it via the Apify CLI, then load its version-matched skill with apify runtime skill. |
| `apify-actorization` | Convert existing projects into Apify Actors - serverless cloud programs. |
| `apify-api-to-server-actor` | Turn an existing HTTP API into an Apify Server Actor that works as a thin, pay-per-call wrapper around it, so a company can sell its API on Apify Store as a distribution channel. |
| `apify-fix-git-connection` | Repair an Apify Actor's broken Git connection - pushes to GitHub that no longer start a build, builds that fail to clone the repository, or a GitHub integration rejected as invalid or expired (for example after Apify API… |
| `apify-generate-output-schema` | Deprecated. Output schema generation moved to the apify-actor-development skill; prefer that skill whenever it is available. |
| `apify-integration-development` | Design and build an official Apify integration for a company's product - workflow-automation apps (Zapier/n8n-style), AI agent plugins (coding-agent skills+MCP bundles or OpenClaw/Hermes-style harnesses), AI framework pa… |
| `apify-ultimate-scraper` | Universal AI-powered web scraper for any platform. |

### [一人公司技能包（opc-skills）](collections/opc-skills/README.md)

一人公司 skill：Reddit/X 调研、找域名、做 logo 和 banner、SEO/GEO、Product Hunt。 · [上游仓库](https://github.com/ReScienceLab/opc-skills) · Apache-2.0

| Skill | 作用 |
|---|---|
| `archive` | Archive session learnings, debugging solutions, and deployment logs to .archive/yyyy-mm-dd/ as indexed markdown with searchable tags. |
| `banner-creator` | Create banners using AI image generation. |
| `domain-hunter` | Search domains, compare prices, find promo codes, get purchase recommendations. |
| `logo-creator` | Create logos using AI image generation. |
| `nanobanana` | Generate and edit images using Google Gemini 3 Pro Image (Nano Banana Pro). |
| `producthunt` | Search and retrieve content from Product Hunt. |
| `reddit` | Search and retrieve content from Reddit. |
| `requesthunt` | Generate user demand research reports from real user feedback. |
| `seo-geo` | SEO & GEO (Generative Engine Optimization) for websites. |
| `skill-name` | Clear description of what this skill does and when to use it. |
| `twitter` | Search and retrieve content from Twitter/X. |

### [亚马逊选品分析技能（amazon-sorftime-research-MCP-skill）](collections/amazon-sorftime-research-mcp-skill/README.md)

亚马逊选品 skill：Listing 分析、品类、关键词、差评、1688 找货源。 · [上游仓库](https://github.com/liangdabiao/amazon-sorftime-research-MCP-skill) · MIT

| Skill | 作用 |
|---|---|
| `1688-xuanpin-sourcing` | 亚马逊×1688 跨境选品寻源编排技能。用卖家精灵 MCP（v2）做市场调研（核心词趋势/ASIN 商品池/头部评论）， 四维度看词（流量等级/蓝海度/ABA前三垄断度/相关性），本地算账（毛利率/保本ACoS/CPC上限）， 再编排本机已装的 1688 技能族：product-find 找货（文字搜/图搜）、source-suppliers 找工厂、 sourcing-inquiry 批量询盘，最后出图案设计简报。对应「查词→看词→算… |
| `amazon-analyse` | 对亚马逊竞品Listing进行全维度穿透分析，包括文案逻辑、评论分析、关键词分析、市场动态等。分析完成后自动保存为Markdown报告文档到reports/目录。Invoke when user uses /amazon-analyse command with a product ASIN. |
| `category-selection` | 亚马逊品类自动化选品分析技能。通过五维评分模型对亚马逊品类进行深度市场调研，生成Markdown分析报告。当用户使用 /category-selection 命令或提出'分析XX品类'、'XX品类市场调研'、'XX品类选品'等需求时触发此技能。支持配置分析数量，默认Top20。 |
| `keyword-research` | 亚马逊关键词深度调研与智能分类分析。基于 Sorftime MCP 数据采集 2000+ 关键词，通过 LLM Agent 按 8 维度智能分类（否定词、品牌词、材质词、场景词、属性词、功能词、核心词、其他），生成 Markdown 报告、CSV 词库和 HTML 仪表板。触发方式：/keyword-research {ASIN} {SITE} |
| `product-research` | 基于Sorftime MCP的深度选品调研。通过LLM Agent执行多维度分析：数据采集→属性标注→交叉分析→竞品VOC→壁垒评估→选品决策评估。交互式执行，输出Markdown报告和Dashboard看板。 |
| `review-analysis` | 对亚马逊商品评论进行深度分析，自动识别产品痛点、分析退货原因，生成改进建议和客服回复模板。Invoke when user uses /review-analysis command with a product ASIN. |
| `sif-amazon-research` | Use this skill for Amazon e-commerce research, market validation, competitor analysis, traffic diagnosis, keyword strategy, advertising review, launch evaluation, and growth optimization using the Sif MCP server and Sif'… |
| `xiyou-insight` | 基于西柚洞察MCP的亚马逊竞品分析与广告策略工具。提供7大核心工作场景：实时监控广告投放效果、快速找到高性价比流量缺口、快速拆解对标竞对打法、提升新品推广效率、精准拆解竞品流量以及广告策略、透视竞品广告策略和预算、高效搭建关键词库。适用于亚马逊卖家进行竞品分析、广告优化和关键词研究。 |

### [深度调研技能（claude-deep-research-skill）](collections/deep-research-199bio/README.md)

8 阶段深度调研 skill，带来源可信度打分。 · [上游仓库](https://github.com/199-biotechnologies/claude-deep-research-skill) · MIT

| Skill | 作用 |
|---|---|
| `deep-research` | Use when the user needs multi-source research with citation tracking, evidence persistence, and structured report generation. |

### [亚马逊卖家技能（amazon-skills）](collections/amazon-skills/README.md)

7 个亚马逊卖家 skill：选品、需求验证、Listing 健康检查、搜索词报告。 · [上游仓库](https://github.com/zach22-1999/amazon-skills) · MIT

| Skill | 作用 |
|---|---|
| `zach-feature-demand-validator` | 功能需求真伪验证器。用三维数据（Review/关键词/社区）验证微创新是否真实需求。 |
| `zach-listing-health-checker` | 以真实消费者视角检查亚马逊Listing健康状态。通过网页抓取模拟消费者浏览体验， 检查页面可见性、价格、卖家信息、购物车、配送、类目节点、排名、差评等关键指标， 并验证关键词搜索可见性。使用时机：新品上架后验收、日常巡检、排查Listing异常。 |
| `zach-product-research` | 基于Sorftime MCP的选品分析，发现高潜力市场机会、多维度属性标注与交叉分析、验证竞争格局、测算投入产出、输出Go/No-Go决策与选品报告。 |
| `zach-search-term-analyzer` | 分析 Amazon Brand Analytics 热门搜索词报告（Top Search Terms）。场景化框架：自家 ASIN 在/不在该词点击 TOP3 走完全不同的业务判断（存量经营 vs 市场进入），确定性脚本输出场景状态、市场结构象限与成交系数，直接对接广告分池和 Listing 关键词布局。 |
| `zach-search-term-report-analyzer` | 分析 Amazon Ads SP / SB / SD 搜索词报告。确定性脚本负责清洗、时间窗聚合、词根聚类和决策计算，AI 助手或人工负责词根级语义分类；通过词根继承减少长尾词的待判定比例，输出 Markdown、CSV、HTML 和 JSON 六类结果。 |
| `zach-seller-skill-creator` | 亚马逊卖家专用的 skill 创建器（中文）。当用户想把一个亚马逊运营/自媒体/日常工作流程变成可复用的 skill 时使用。触发场景包括但不限于：用户说"我想做一个 skill""把这个流程变成 skill""帮我写个自动化""优化我已有的 skill""给这个工作流做个自动化"，即使用户没用"skill"这个词，只要在描述"以后每次都这样做"的重复性工作时也应触发。本 skill 的核心差异：强制用户先回答 6 个业务问题（业务目标… |
| `zach-sif-cvr-threshold-analyzer` | 基于领星 ASIN 360 或同类日业务报表，以及用户自己 SIF MCP 导出的日级关键词自然排名 JSON，回测 CVR 与核心词/稳定词自然排名波动的关系，并输出观察线、危险线、广告 CVR 确认线。 |

### [Firecrawl 官方技能（skills）](collections/firecrawl-skills/README.md)

Firecrawl 官方 37 个 skill：搜索、抓取、爬站、浏览器交互。 · [上游仓库](https://github.com/firecrawl/skills) · ISC

| Skill | 作用 |
|---|---|
| `account-firmographic-waterfall` | Use when a target account list needs firmographics (industry, headcount, HQ, tech, LinkedIn) with a source on every field. |
| `activist-stake-follow-up` | Use when a new Schedule 13D lands and an analyst, investor relations team or banker needs to know what the activist wants and how it usually plays out. |
| `adverse-event-signal-triage-for-a-marketed-drug` | Use when a pharmacovigilance scientist, medical affairs lead or hospital pharmacist sees a possible new safety signal for a marketed drug. |
| `aer-directive-change-compliance-check` | Use when a regulatory compliance coordinator at an Alberta oil and gas producer needs to know what changed in recent AER bulletins and directives. |
| `agency-new-business-prospects` | Use when a marketing or creative agency needs brands to pitch. |
| `aircraft-pre-buy-records-check` | Use before a pilot, aircraft broker or flight-school operator makes an offer on a used US-registered aircraft. |
| `alberta-energy-project-regulatory-tracker` | Use when a developer, investor, landowner or lender needs to know where an Alberta oil, gas, pipeline or power project sits with its regulators. |
| `alberta-utility-rate-application-intervention-prep` | Use when a consumer advocate or regulatory analyst intervening at the Alberta Utilities Commission is preparing on a utility's rate application. |
| `allergen-aware-group-pizza-order` | Use when an office manager or event organiser is ordering Domino's for a group with dietary needs (gluten-free, dairy-free, vegetarian, calorie-conscious). |
| `almond-pollination-hive-move-timing` | Use when a commercial beekeeper is deciding when to truck hives into almond orchards for pollination. |
| `anime-title-licensing-demand-check` | Use when an anime licensing manager at a distributor is deciding whether to bid for a series in Western markets. |
| `antibiotic-pipeline-health-check` | Use when an AMR policy analyst, biotech investor or hospital stewardship lead needs to know whether new antibiotics are actually coming for a resistant pathogen. |
| `athlete-endorsement-shortlist` | Use when a brand partnerships manager is shortlisting athletes for a regional endorsement deal. |
| `audiobook-rights-pitch-pack` | Use when a literary agent is pitching audio rights for a client's book to audiobook publishers. |
| `audit-planning-risk-scan-for-a-listed-client` | Use when an audit senior or audit manager plans the year-end audit of a listed client and needs an outside-in view of where material misstatement risk sits. |
| `austender-incumbent-and-contract-history-read` | Use when a bid manager at an Australian consultancy weighs an open AusTender approach to market. |
| `auto-loan-collateral-value-check` | Use when an auto loan underwriter is checking whether the vehicle behind a loan application supports the amount requested. |
| `backcountry-permit-and-trip-window-for-an-outfitter` | Use when an outdoor guide or outfitter is choosing dates for a guided backcountry trip that needs a permit. |
| `bank-branch-closure-community-impact` | Use when a city economic-development office, community-reinvestment officer or bank regulator reviewer wants to know what a bank's branch closures mean for a neighbourhood. |
| `bank-commercial-real-estate-concentration-screen` | Use when a bank equity analyst, bank examiner or deposit broker wants to find banks most exposed to commercial real estate stress. |
| `bank-counterparty-check` | Use when a treasury, finance or ops lead must decide whether to keep deposits or a credit line at a US bank. |
| `beat-writer-postgame-notes-pack` | Use when a sports beat writer has minutes after the final whistle to file and needs the notes package. |
| `behavioral-health-provider-desert-map` | Use when a county behavioral health director or community mental health planner must show where people cannot find a psychiatrist or therapist. |
| `bom-second-source-check-for-a-hardware-build` | Use when a hardware team is freezing a bill of materials and needs every critical part to have real stock and a second source before a production run. |
| `bounced-email-repair` | Use when an email campaign returns bounces. |
| `brazil-marketplace-partner-reputation-check` | Use when an ecommerce manager selling in Brazil is choosing a marketplace or logistics partner and wants consumer reputation evidence. |
| `brazil-soybean-crop-estimate-check` | Use when a South America crop analyst at a trading house is checking Brazil's soybean crop outlook. |
| `breakout-player-merchandise-demand-check` | Use when a licensed merchandise buyer, sports retailer or memorabilia dealer sees a player suddenly breaking out and must decide how deep to stock. |
| `buying-committee-map` | Use when an account executive needs the people who will decide, influence and block a deal at one target account. |
| `calorie-and-allergen-card-for-a-new-dish` | Use when a chef, menu developer or chain R&D lead is adding a dish and needs a calorie estimate and allergen statement before menus print. |
| `campaign-receipts-compliance-spot-check` | Use when a campaign treasurer or political compliance director reviews receipts before an FEC filing deadline. |
| `campsite-booking-with-fallback-and-hazard-check` | Use when someone is planning a camping trip to a US public-land area and wants a site that is actually free on their dates, a private fallback, and a check for wildfire risk and active weather alerts. |
| `casting-shortlist-momentum-check` | Use when a casting director is narrowing a shortlist for a lead or supporting role and wants to know who is rising, who is over-committed and how their recent films landed with audiences. |
| `charter-aircraft-vetting-for-a-jet-broker` | Use when a private jet charter broker is vetting the specific aircraft an operator offers for a client trip. |
| `classic-consignment-listing-prep` | Use when a consignment specialist at a classic or enthusiast car dealer is preparing an online auction listing. |
| `clinical-trial-site-feasibility-scan` | Use when a CRO feasibility lead or sponsor is choosing cities or hospitals to open sites for a trial. |
| `co-marketing-partner-finder` | Use when a partner or co-marketing manager needs non-competing brands to run joint promotions, bundles or shared webinars with. |
| `cocoa-or-coffee-origin-sourcing-risk` | Use when a chocolate, coffee or food buyer is planning purchases from one origin country and wants the next quarter's risk in one view. |
| `collector-car-auction-bid-ceiling` | Use before bidding on an enthusiast car auction on Cars & Bids. |
| `commercial-tenant-credit-check-before-signing` | Use when a landlord, asset manager or leasing broker is about to sign a commercial lease and needs to know whether the tenant entity can pay. |
| `commodity-pool-operator-due-diligence` | Use when an operational due diligence analyst at a fund of funds, family office or wealth platform reviews a managed futures manager before allocating. |
| `community-bank-acquisition-screen` | Use when an FIG banker or a bank's corporate development team is looking for acquisition targets in a state or metro. |
| `community-health-needs-assessment-data-pack` | Use when a nonprofit hospital's community benefit manager starts the triennial community health needs assessment. |
| `community-wildfire-defense-grant-case-builder` | Use when a county fire-adapted communities coordinator or hazard-mitigation grant writer prepares a wildfire defense grant. |
| `competitor-displacement-list` | Use when a team wants accounts running a competitor's product. |
| `competitor-displacement-triggers` | Use when a sales rep or founder wants accounts that are hiring people to run a competitor's product. |
| `competitor-media-mix-map` | Use when leadership asks where a competitor is spending across podcasts and Meta and whether it is working. |
| `competitor-team-build-out-tracker` | Use when a talent intelligence analyst or recruiting lead wants to know which teams a competitor is building and how fast. |
| `connected-medical-device-security-intake` | Use when a clinical engineering or medical device cybersecurity manager reviews a networked device before it goes on the hospital network. |
| `consign-or-sell-locally-estate-piece-routing` | Use when an estate sale company owner must decide, piece by piece, whether to consign to a major auction house or sell through a local online auction. |
| `contract-modification-creep-audit` | Use when an inspector general auditor or contract oversight analyst suspects a federal award grew far beyond what was competed. |
| `corporate-ppa-country-screen` | Use when a corporate renewable energy procurement manager is choosing which countries to target for power purchase agreements. |
| `council-district-constituent-issue-brief` | Use when a Seattle city council legislative aide prepares for a constituent meeting or neighbourhood walk. |
| `country-elevator-bid-sheet-check` | Use when a grain merchandiser at a country elevator is setting the daily cash bid and basis for corn or soybeans. |
| `country-power-transition-benchmark` | Use when an energy investor, policy analyst or corporate sustainability team needs to compare how fast countries are decarbonising their power. |
| `county-credit-snapshot-for-a-municipal-bond` | Use when a municipal bond credit analyst reviews a county or county-backed issuer before buying or at a rating review. |
| `creative-fatigue-replacement-brief` | Use when a paid social team sees a winning Meta ad tiring and needs the next concepts fast. |
| `creator-outlier-research` | Use when a creator, agency or brand wants to know which videos are breaking out for a channel, a competitor set or a niche, how fast they are gaining views, and what the breakouts have in common. |
| `creator-outreach-list` | Use when a brand or agency needs creators to partner with. |
| `crm-account-data-refresh` | Use when CRM account records have gone stale. |
| `crm-export-bulk-match` | Use when a CRM or spreadsheet export of known contacts needs current titles and verified emails in bulk. |
| `crop-hail-claim-weather-verification` | Use when a crop insurance adjuster needs to verify a hail or windstorm claim before a field inspection. |
| `cross-market-sneaker-resale-check` | Use when a reseller or sneaker buyer is deciding whether to buy a Nike release at retail, and in which size and market to resell. |
| `crowded-commodity-positioning-check` | Use before a commodity trader or hedge fund analyst adds to a futures position and wants to know whether speculators are already crowded on the same side. |
| `crowdfunding-launch-benchmark` | Use before a hardware, game or consumer product launches on Kickstarter, when the team needs a realistic goal and pre-launch plan. |
| `dairy-and-livestock-heat-stress-plan` | Use before a hot spell when a dairy farmer, feedlot manager or livestock vet needs an hour-by-hour heat stress plan. |
| `dealership-acquisition-market-screen` | Use when a dealer group's corporate development director is screening a franchised dealership for acquisition. |
| `defi-protocol-fundamentals-check` | Use when a crypto fund research analyst evaluates a DeFi protocol token before an allocation. |
| `destination-demand-pulse-for-a-tour-operator` | Use when a tour operator, travel agency or destination marketer is deciding which destinations to push for next season. |
| `dialysis-market-capacity-gap-scan` | Use when a dialysis operator's development team, a nephrology group or a health-system strategist is choosing where to open or expand a dialysis unit. |
| `diesel-procurement-hedge-check` | Use when a fuel procurement manager for a trucking or delivery fleet is deciding whether to lock in diesel prices. |
| `discount-code-creator-recruiting-list` | Use when an affiliate or partnerships marketer wants creators who already sell with discount codes, ideally for competitors, before launching a creator affiliate program. |
| `disease-burden-versus-research-attention-gap` | Use when a research funder, foundation programme officer or policy analyst wants to know which diseases get far less research money and trial activity than their burden suggests. |
| `disposal-well-seismicity-check` | Use when a saltwater disposal operations engineer or regulatory geologist needs to review earthquake activity near a disposal well before a permit renewal or rate increase. |
| `district-federal-spending-town-hall-brief` | Use when a congressional district director or caseworker prepares a member for a town hall. |
| `domain-list-to-firmographics` | Use when someone hands over a bare list of domains and needs a clean table of company facts. |
| `drought-hydro-shortfall-check` | Use when a power trader, utility planner or industrial buyer in a hydro-heavy region (US Pacific Northwest, Brazil, Norway) worries that a dry season will cut hydro output and raise prices. |
| `drug-recall-pharmacy-substitution-plan` | Use when a hospital pharmacy buyer or pharmacy operations manager learns of a drug recall. |
| `drug-shortage-impact-assessment` | Use when a hospital pharmacy director or supply chain lead learns a drug is short and needs to plan. |
| `dynasty-trade-value-check` | Use when a dynasty fantasy football manager is offered a trade and wants to know if it is fair. |
| `earnings-claims-vs-hiring-check` | Use after an earnings call when an analyst wants to test whether management is really investing where it says it is. |
| `earnings-preview-pack` | Use before a company reports, in the week ahead of the print, when an equity analyst or portfolio manager needs a one-page preview. |
| `earthquake-health-response-first-look` | Use when a humanitarian health cluster coordinator or NGO medical lead needs a first look within hours of a major earthquake. |
| `economic-release-revision-check` | Use when a macro portfolio manager or economist reacts to a headline data release and needs to know how much of the move is revisions and how often first prints get revised. |
| `emerging-market-sovereign-stress-snapshot` | Use when an emerging markets sovereign credit analyst or EM debt portfolio manager needs a fast read on whether a country is heading toward a funding crisis. |
| `equipment-auction-pre-bid-check` | Use before bidding on a work truck, trailer or heavy equipment lot on AuctionTime. |
| `ev-charging-site-acquisition-screen` | Use when a site acquisition manager at an EV charging network is screening candidate locations. |
| `event-attendee-enrichment` | Use after a webinar, conference or meetup when the attendee export holds only names and emails. |
| `ex-us-launch-market-screen` | Use when a pharma or medtech market-access team is ranking countries for launch after US approval. |
| `export-nutrient-claim-consistency-check` | Use when a food exporter or brand selling the same product in the US, Canada, the Netherlands and Australia needs its nutrition panel and claims to hold up against each market's reference food database. |
| `fantasy-basketball-streaming-planner` | Use when, at the start of each week, a fantasy basketball manager in a category league wants the best free agents to stream for games played. |
| `fantasy-football-start-or-sit-consensus` | Use when a fantasy football manager on game week is torn between two or three players for a lineup slot. |
| `fantasy-waiver-breakout-finder` | Use before the weekly waiver run when a fantasy football manager wants players likely to break out who are still available in their league. |
| `farm-and-ranch-listing-land-profile` | Use when a farm and ranch real estate broker is preparing a listing and wants to describe the land with evidence. |
| `farm-operating-loan-stress-test` | Use when an agricultural loan officer is renewing a farm operating line and wants to stress the borrower's crop revenue. |
| `farmland-parcel-appraisal-fact-pack` | Use when a rural real estate appraiser is assembling the site description for a farmland appraisal. |
| `federal-revenue-dependence-check` | Use when an investor or credit analyst needs to know how much a listed company depends on US government contracts. |
| `feedlot-placement-margin-check` | Use when a feedlot cattle buyer is deciding whether to place feeder cattle now. |
| `fertilizer-to-grain-affordability-check` | Use before booking fall or spring fertilizer when a farmer, co-op agronomist or ag lender asks whether nitrogen is cheap or dear relative to the crop it grows. |
| `festival-film-acquisition-screen` | Use when, during or after a film festival, an acquisitions executive, sales agent or small distributor wants titles worth bidding on in their territory. |
| `firecrawl` | Any live-web task via the Firecrawl CLI — including ordinary web research: searching the web, reading or extracting pages, gathering sources, discovering site URLs, bulk extraction, downloading a site, change alerts, or… |
| `firecrawl-agent` | Autonomously navigate websites and extract structured data across pages. |
| `firecrawl-alexandria` | Find a direct path to structured data through ready-made workflows, data APIs, and indexes. |
| `firecrawl-business-contacts` | Find the published business contacts of companies with Firecrawl, whether the user names them or describes them by type and place: press and media, sales, partnerships and support inboxes, shared business phone numbers a… |
| `firecrawl-company-directories` | Extract structured company lists with Firecrawl from any page or site that lists companies: accelerator batches, VC portfolios, member and sponsor lists, marketplaces and app directories, YC, Crunchbase, Product Hunt or… |
| `firecrawl-competitive-intel` | Monitor competitor pricing, features, changelogs, dashboards, and product changes with Firecrawl. |
| `firecrawl-crawl` | Bulk-extract many pages from one site or section. |
| `firecrawl-dashboard-reporting` | Read metrics off web dashboards with Firecrawl browser: public stats, status and transparency pages as well as analytics tools the user is signed in to. |
| `firecrawl-deep-research` | Produce an intensive, cited analytical report: executive summary, multi-angle findings, contrarian views, open questions, and full sources. |
| `firecrawl-demo-walkthrough` | Walk through a product's key flows with Firecrawl browser and produce a structured UX/product walkthrough. |
| `firecrawl-developer-index` | Searches current documentation, release notes, API references and public repository issues for libraries, frameworks, SDKs, APIs and CLI tools with `firecrawl developer`. |
| `firecrawl-download` | Save a site or section as local files (markdown, screenshots). |
| `firecrawl-fantasy-sports` | Help fantasy players make start/sit, waiver, streaming, trade, draft and keeper decisions using current player news, usage, matchups and their league's scoring. |
| `firecrawl-interact` | Drive a live browser on a scraped page: click, fill forms, log in, paginate, infinite-scroll. |
| `firecrawl-job-postings` | Find current job postings on employer career pages and job boards. |
| `firecrawl-knowledge-base` | Build a knowledge base from web content with Firecrawl. |
| `firecrawl-knowledge-ingest` | Export documentation portals, help centers and API reference sites into local markdown or JSON with Firecrawl browser, including pages that render with JavaScript, hide content behind collapsible navigation or paginate. |
| `firecrawl-lead-gen` | Find and qualify new prospects with Firecrawl Alexandria people and company data: people by role, seniority, company, industry, size, location or technology, target accounts that match criteria, or the right contacts at… |
| `firecrawl-lead-research` | Enrich and research the people and companies the user names or supplies with Firecrawl Alexandria data: background on a person, a professional profile URL to look up, whether someone still holds a role, missing columns i… |
| `firecrawl-map` | Discover and list a site's URLs, with search filtering. |
| `firecrawl-market-research` | Research markets and companies with Firecrawl using current, cited figures: market size, growth, trends, financials and earnings. |
| `firecrawl-monitor` | Alert by webhook/email on web changes — use for "monitor/watch/track/alert me when": recurring checks on known URLs (prefer over repeated one-off scrapes) or web-wide watches for new results (queries + goal). |
| `firecrawl-parse` | Convert a local file (PDF, DOCX, XLSX, HTML, …) to markdown, or answer questions about its content. |
| `firecrawl-qa` | Test a live website with Firecrawl browser and write up what's broken: links, forms, mobile layout, performance and console errors. |
| `firecrawl-research-index` | Find the papers that answer a research query in Firecrawl's research paper index — a corpus of paper abstracts whose largest share is biomedical and life-science literature (PubMed, bioRxiv, medRxiv), alongside arXiv pre… |
| `firecrawl-research-papers` | Find and synthesize research papers, whitepapers, PDFs, technical reports, and academic sources with Firecrawl Research, using semantic paper search, related-paper expansion, and in-body verification over Firecrawl's pap… |
| `firecrawl-scrape` | Read a known webpage or execute a discovered workflow or data-provider capability. |
| `firecrawl-search` | Find web sources with query-relevant page excerpts and optional full-page content, and discover workflows, data APIs, and indexes. |
| `firecrawl-seo-audit` | Inspect a website's titles, meta descriptions, headings, canonicals, structured data and internal links for on-page and technical SEO issues. |
| `firecrawl-shop` | Researches products across retailers and review sites with Firecrawl and recommends what to buy within the user's budget and preferences, with current prices and sources. |
| `firecrawl-website-design-clone` | Extract an existing website's visual system into DESIGN.md, or collect its existing logo, colors, fonts and homepage messaging for a document. |
| `firecrawl-workflows` | Run focused Firecrawl workflows for research, documentation lookup, SEO audits, QA, lead discovery and enrichment, business contacts, current jobs, fantasy decisions, brand assets, knowledge bases and website design syst… |
| `fleet-ev-transition-fit-check` | Use when a fleet manager for a delivery, field-service or municipal fleet is deciding whether to replace part of the fleet with electric vehicles at one depot. |
| `fleet-recall-and-complaint-sweep` | Use when a fleet manager wants a quarterly safety sweep of every vehicle in the fleet. |
| `florida-restaurant-acquisition-first-look` | Use when a restaurant business broker or multi-unit operator is taking a first look at buying a Florida restaurant. |
| `fomc-odds-cross-check` | Use in the days before a Federal Reserve meeting, when someone asks what the market expects. |
| `foreign-currency-payment-timing-check` | Use when a corporate treasurer or AP manager has a large supplier payment or receipt in a foreign currency due in the coming weeks and must decide whether to convert now or wait. |
| `foreign-supplier-ownership-and-sanctions-screen` | Use before onboarding or paying a foreign supplier, subcontractor or joint-venture partner. |
| `formulary-addition-evidence-pack` | Use when a P&T committee pharmacist or drug information specialist prepares a formulary review for a newly approved drug. |
| `fresh-job-search` | Use when a job seeker or recruiter wants roles posted in the last few days for a title and place, across job boards, employers' own ATS boards and startup boards (Wellfound, Y Combinator), each checked for whether it is… |
| `freshly-funded-hiring-shortlist` | Use when a recruiter, agency or job seeker wants companies that just raised money but have not yet posted most of their roles. |
| `funding-trigger-prospect-list` | Use when sales wants to reach companies that just raised. |
| `fx-headwind-estimate` | Use before earnings or a guidance update when an analyst needs the currency translation effect on a multinational's revenue. |
| `game-asset-credits-audit` | Use when a game studio, indie developer or publisher is preparing a release and needs to check that every third-party 3D model, texture, sound and music track in the build is licensed for it. |
| `game-day-heat-and-storm-ops-plan` | Use when a stadium operations director is planning staffing and safety for an upcoming home game. |
| `game-level-asset-kit` | Use when a game developer, level designer or game jam team is blocking out a scene and wants one matching set of free assets for it. |
| `game-ready-3d-model-shortlist` | Use when a game developer or technical artist needs a 3D model for a game and has to know it can ship. |
| `game-sound-effects-cue-sheet` | Use when a game developer or sound designer needs sound effects for a list of in-game events and must know each one is licensed for a commercial game. |
| `gas-storage-weather-check` | Use when a natural gas trader or utility gas buyer, before or after the weekly EIA storage report, asks whether storage is tight going into heating season. |
| `generic-drug-supply-opportunity-scan` | Use when a generics manufacturer, CDMO or pharma business-development lead is looking for molecules worth entering because supply is fragile. |
| `graded-card-bid-ceilings-for-estate-auctions` | Use when a card dealer or collector is deciding how much to bid on PSA-graded cards in online estate, surplus and memorabilia auctions. |
| `grain-sale-timing-check` | Use when a grain farmer or elevator merchandiser is deciding whether to sell, store or hedge corn, soybeans or wheat this month. |
| `grant-need-statement-data-pack` | Use when a nonprofit or local-government grant writer is drafting the statement of need for a federal grant application. |
| `group-break-pricing-sheet` | Use when a sports card shop owner or breaker is pricing spots in a group break. |
| `guidance-hit-rate-scorecard` | Use when an equity research associate or buy-side analyst needs to know how reliable a management team's guidance has been before trusting the new outlook. |
| `health-financing-peer-comparison` | Use when a health economist at a ministry of health or development bank must benchmark a country's health financing against peers before a budget round. |
| `heat-wave-peak-load-check` | Use when a utility load forecaster or grid operations planner needs to check a coming heat wave against recent demand and history. |
| `heating-oil-dealer-winter-buying-plan` | Use when a heating oil or propane distributor is deciding how much winter supply to buy forward and when. |
| `heatwave-hospital-readiness-brief` | Use before a forecast heat event when a county health department, hospital emergency manager or EMS planner needs a readiness brief. |
| `hook-swipe-file-for-a-new-vertical` | Use when a copywriter or creative strategist starts on a client in an unfamiliar vertical and needs a swipe file of opening hooks that already work. |
| `hurricane-farm-and-ranch-exposure` | Use when an agricultural lender, crop insurer, co-op or extension office needs to know which farm counties a hurricane will hit and how hard. |
| `hurricane-gulf-coast-fuel-supply-risk` | Use when an active Atlantic storm threatens the US Gulf Coast and a fuel trader, distributor or fleet manager needs to know what it could do to gasoline and diesel supply. |
| `hurricane-season-beach-rental-booking-hedge` | Use before booking a Gulf, Florida, Carolina or Caribbean beach rental for a week between June and November. |
| `icp-account-list-builder` | Use when sales needs a fresh target account list matching an ideal customer profile. |
| `immunization-dropout-country-priority-list` | Use when a global health program officer at a foundation or NGO decides where to fund routine immunization work. |
| `imported-ingredient-cost-pass-through` | Use when a food manufacturer's procurement manager is deciding how much of an imported ingredient's cost rise to pass on. |
| `inbound-lead-enrichment-and-routing` | Use when demo requests or sign-ups arrive with only an email. |
| `insect-pest-spray-timing-by-degree-days` | Use when an independent crop consultant is timing scouting and insecticide applications for a degree-day driven pest. |
| `insurance-renewal-hazard-file-for-a-property-manager` | Use when a property manager or owner's risk lead is preparing for a property insurance renewal and wants hazard evidence for each building. |
| `interview-prep-pack-from-the-company-s-own-words` | Use when a career coach or job seeker prepares for interviews at a listed or well-known company. |
| `investor-outreach-list` | Use when a founder is preparing a raise and needs partners to approach. |
| `ipo-filing-comps-sheet` | Use when an S-1 drops and an ECM banker, buy-side analyst or reporter needs a fast comps sheet. |
| `iron-fortification-gap-scan` | Use when a food fortification program manager or public health nutritionist decides which staple foods to target for iron fortification. |
| `irrigation-district-water-demand-outlook` | Use when an irrigation district manager is planning deliveries for the next two weeks. |
| `laptop-fleet-refresh-quote-check` | Use when an IT asset manager is refreshing a fleet of business laptops and wants to sanity-check a reseller's quote. |
| `loan-player-progress-report` | Use when a football club's loan manager needs the monthly report on players out on loan. |
| `lobbying-to-vote-influence-map` | Use when a journalist, policy analyst or public-affairs team asks who is trying to influence a bill or agency and whether it paid off. |
| `lookalike-accounts-from-best-customers` | Use when a team wants more accounts like its best customers. |
| `meal-calorie-and-macro-estimate` | Use when someone logging food asks how many calories and how much protein, carbs and fat are in a meal they describe, or in a packaged product by name or barcode. |
| `measles-resurgence-early-warning` | Use when a public-health analyst, NGO programme lead or travel-health team needs to know where measles is likely to come back next. |
| `medical-device-recall-and-510-k-lineage-check` | Use when a hospital value-analysis committee, biomedical engineering lead or device buyer is evaluating a device before purchase or after a safety notice. |
| `medtech-country-entry-health-system-scan` | Use when a medical device or digital health company is choosing which country to launch in next and needs more than market size. |
| `mlb-hitter-regression-radar` | Use when, mid-season, a fantasy baseball manager, bettor or front-office analyst wants hitters whose results are out of line with their contact quality. |
| `mlb-pitcher-scouting-report` | Use when a scout, analyst, fantasy manager or bettor needs a current read on one MLB pitcher. |
| `mosquito-borne-disease-season-outlook` | Use when a state or county epidemiologist plans vector surveillance and messaging for the coming dengue or West Nile season. |
| `municipal-energy-upgrade-prospect-list` | Use when an energy services company business developer is building a prospect list of cities and counties likely to fund efficiency or solar upgrades. |
| `music-discovery-from-charts` | Use when a listener, playlist curator or music marketer wants new songs or artists to try, starting from a song, an artist or a country's charts. |
| `national-park-trip-plan` | Use when someone is planning a visit to a US national park and wants to know what is open, where to camp, what to do and what the weather will bring. |
| `network-adequacy-gap-check-for-a-county` | Use when a health plan network development manager must prove a county meets time-and-distance standards before a filing. |
| `new-car-dealer-quote-benchmark` | Use when a car buyer, small-fleet purchaser or buying-service agent is negotiating a new Nissan and wants leverage. |
| `new-grad-employer-outreach-list` | Use when a university career services director or employer relations manager wants new employers to bring to campus. |
| `new-store-local-launch-plan` | Use when a field or local marketing manager is planning the opening of a new store, clinic or studio and needs a launch radius plan. |
| `nyc-building-ownership-and-distress-screen` | Use when a broker, lender or acquisitions analyst wants to know who really owns a New York City building and whether it shows distress. |
| `offer-salary-benchmark` | Use when a recruiter, hiring manager or candidate needs to price a job offer for a specific title and city. |
| `opponent-injury-advance-brief` | Use when an NFL team's football operations or pro scouting analyst is preparing the weekly advance report on the next opponent. |
| `parcel-zoning-and-hazard-feasibility-screen` | Use when a developer, land buyer or architect needs a quick feasibility screen on a parcel before paying for surveys. |
| `partner-ecosystem-map` | Use when a partnerships team wants to find integration or referral partners. |
| `patio-season-opening-date-from-climate-history` | Use when a restaurant operator or bar owner is deciding when to open, staff and heat the patio for the season. |
| `pay-one-window-bid-prep` | Use when a streaming acquisitions exec is preparing a bid for a film's first pay or SVOD window after its theatrical run. |
| `peer-to-peer-rental-vehicle-pick` | Use when someone building a Turo hosting business is choosing which car to buy next for a given city. |
| `permit-turnaround-peer-benchmark` | Use when a city building official or permitting director must show council how long permits take versus peer cities. |
| `pitcher-velocity-drop-flag` | Use when an MLB club's athletic trainer or pitching coordinator wants an early warning on pitchers whose velocity or spin is slipping. |
| `planting-window-go-or-wait` | Use when a farmer, agronomist or custom planter must decide in spring whether to plant a field this week or wait. |
| `player-prop-edge-finder` | Use before NFL kickoff when a sports bettor wants player props where sportsbook lines disagree with independent projections. |
| `podcast-test-buy-plan-from-competitor-footprints` | Use when a brand that has never bought podcast ads wants a low-risk first test. |
| `post-marketing-safety-signal-triage` | Use when a pharmacovigilance lead, medical affairs team or health journalist sees a possible new side effect for a marketed drug. |
| `post-storm-procurement-opportunity-scan` | Use when a disaster-recovery contractor, debris hauler or emergency-management consultant needs to know where work will open after a hurricane. |
| `power-price-spike-explainer` | Use after a US wholesale power price or demand spike when an energy trader, utility analyst or large buyer asks what caused it. |
| `pre-call-account-brief` | Use before a discovery or sales call. |
| `pre-travel-clinic-country-health-brief` | Use when a travel medicine nurse or travel clinic physician prepares for a pre-travel consult. |
| `prediction-market-game-price-check` | Use before a big game when a bettor or sports analyst wants to know if a Polymarket price looks right. |
| `priority-account-direct-dials` | Use when a short list of top accounts needs phone numbers for a calling block. |
| `produce-recall-traceback-exposure` | Use when a grower, packer or fresh-produce buyer hears of a foodborne outbreak or recall in a crop they handle. |
| `product-name-clearance-check` | Use before a team commits to a new product, brand or app name. |
| `product-signup-lead-scoring` | Use when a product-led company wants to know which free sign-ups to route to sales. |
| `provider-address-and-exclusion-field-check` | Use when a health plan special investigations unit analyst gets a tip about a suspicious provider. |
| `referral-specialist-vetting` | Use when a practice manager or care coordinator is deciding whether to add a specialist to a referral list. |
| `refinancing-wall-check` | Use when a credit analyst, lender or corporate treasurer needs to know whether a company can refinance its upcoming maturities. |
| `release-weekend-clash-check` | Use when a film distributor, marketing lead or exhibitor is choosing or defending a release date. |
| `repertory-season-programmer` | Use when a cinema programmer, festival curator or film society is building a retrospective around a director or actor. |
| `rooftop-solar-payback-screen` | Use when a solar installer, commercial property owner or energy consultant wants a quick payback screen for a rooftop system at one US address before a site visit. |
| `rv-park-acquisition-demand-check` | Use when an investor or operator is evaluating the purchase of an RV park or private campground. |
| `salvage-auction-rebuild-economics` | Use when a rebuilder, exporter or used-car dealer is deciding whether to bid on a damaged or salvage-title car at auction. |
| `satellite-crop-stress-scouting-plan` | Use when, mid-season, an agronomist, crop consultant or farm manager wants to know which parts of a field to scout first. |
| `school-lunch-product-vetting-for-a-food-service-director` | Use when a school district food service director is vetting branded products for the menu cycle. |
| `school-menu-sodium-and-allergen-check` | Use when a school nutrition director reviews a vendor's menu cycle before the term. |
| `search-first-prospect-list` | Use when a team needs contacts for a role at a set of companies and has no names yet. |
| `search-season-paid-plan` | Use before planning a paid search or paid social budget for a product category. |
| `seasonal-content-calendar-from-search-history` | Use when an SEO lead or content strategist plans next quarter's editorial calendar and needs to know when each topic really peaks. |
| `self-storage-demand-check-from-moving-truck-prices` | Use when a self-storage developer is testing a market for a new facility. |
| `service-lane-recall-outreach-plan` | Use when a dealership service director is planning recall outreach to fill shop capacity. |
| `short-seller-report-triage` | Use when a short seller publishes a report on a stock you own or cover and you need a view before the next open. |
| `short-term-rental-registration-gap-count` | Use when a city housing policy analyst is estimating how many short-term rentals operate without registering. |
| `smart-money-convergence` | Use when a portfolio manager wants idea generation from a fund they respect. |
| `solar-fleet-underperformance-diagnosis` | Use when a solar asset manager sees a site producing below budget and needs to know whether weather explains it. |
| `specialty-crop-export-container-plan` | Use when an export sales manager for pulses, hay or other specialty crops is planning container bookings. |
| `specialty-practice-roll-up-target-screen` | Use when a healthcare private equity associate builds a target list for a physician practice roll-up in one specialty and state. |
| `sports-card-buy-low-screen` | Use when a sports card collector or dealer wants to buy a player's cards before the market catches up with his performance. |
| `sportsbook-prop-line-market-check` | Use when a sportsbook trader is posting NFL player prop lines and wants to check them against the market before they go live. |
| `stale-contact-refresh` | Use when a CRM contact list has decayed. |
| `startup-offer-runway-check` | Use when a candidate, or a recruiter trying to close one, needs to judge the real risk in a startup job offer. |
| `state-bid-sweep-with-last-award-pricing` | Use when a state and local government account executive plans the week's bids. |
| `streaming-library-licensing-gap-finder` | Use when a streaming service's content acquisition or programming team wants well-loved titles that no subscription service carries in their market. |
| `subrecipient-risk-check-before-a-pass-through-award` | Use before a grants compliance officer at a state agency or university issues a federal pass-through subaward. |
| `sugar-levy-reformulation-audit` | Use when a public-health nutritionist, policy analyst or food campaigner wants to know whether a sugar levy or labelling rule is changing what is on shelves. |
| `supplement-claim-evidence-check` | Use when a dietitian, pharmacist, health journalist or retail buyer needs to know whether a dietary supplement's claims hold up. |
| `supplier-recall-and-inspection-sweep-for-a-restaurant-group` | Use when a food safety or QA manager at a multi-unit restaurant group runs the weekly compliance sweep. |
| `sync-placement-track-shortlist` | Use when a music supervisor needs licensable tracks for a scene set in a specific era, genre or place. |
| `table-tennis-rising-prospect-scout` | Use when a national federation coach, equipment sponsor or agent wants to find youth table tennis players moving up fast. |
| `talk-show-guest-booking-heat-check` | Use when a talent booker for a talk show or morning program is deciding whether to lock a guest this week. |
| `teaming-partner-finder-from-prime-subawards` | Use when a small-business capture manager needs a prime to team with, or a prime needs proven subs, for an upcoming federal requirement. |
| `technical-candidate-sourcing` | Use when a recruiter needs engineers with specific skills. |
| `tee-sheet-rate-benchmark` | Use when a golf course general manager or head pro is setting weekend green fees and wants to know what nearby courses charge. |
| `territory-assignment` | Use when sales operations needs to assign accounts to territories by region and size. |
| `tile-selection-and-installer-shortlist-for-a-kitchen-designe` | Use when a kitchen and bath designer is specifying tile for a client and needs price per square foot, local stock and a licensed installer. |
| `traffic-intent-account-scoring` | Use when a team wants to prioritise accounts showing growth or spend. |
| `treasury-auction-preview` | Use before a US Treasury coupon auction, when a rates strategist or dealer desk analyst writes the preview. |
| `trend-jacking-content-brief` | Use when a social or content team wants to ride a breaking search trend this week. |
| `trial-site-population-diversity-check` | Use when a clinical trial diversity officer or feasibility lead checks whether a study's sites can enrol a population that reflects who has the disease. |
| `tropical-storm-county-readiness-brief` | Use when a county emergency manager must brief commissioners as a tropical system approaches. |
| `trucking-carrier-safety-vetting` | Use when a shipper, freight broker or fleet buyer is about to hire or acquire a motor carrier. |
| `turo-host-fleet-addition-pick` | Use when a Turo host running a small rental business is deciding which car to buy next. |
| `tv-series-renewal-signal-check` | Use when a showrunner's agent, a rival network's development team or an entertainment reporter wants to judge whether a streaming or network series is likely to be renewed. |
| `un-tender-go-or-no-go-with-past-winners` | Use when an international development business developer decides whether to bid on a UN tender. |
| `underpriced-used-car-finder` | Use when a car buyer, flipper or used-car manager wants to find listings priced below market without hidden problems. |
| `unsigned-artist-a-r-check` | Use when an A&R scout at a record label is deciding whether an electronic or indie artist is worth a meeting. |
| `urgent-care-site-demand-and-drive-time-check` | Use when an ambulatory network planner or urgent care development lead tests a proposed clinic address. |
| `used-car-fair-price-and-hidden-history` | Use when someone is buying a specific used car from a dealer listing and wants to know if the price is fair and what the listing does not say. |
| `used-combine-and-tractor-trade-quote` | Use when a used equipment manager at a farm equipment dealership is quoting a trade-in on a tractor or combine. |
| `used-equipment-bid-sheet-across-auction-houses` | Use when a contractor, farmer or fleet manager is buying a used excavator, tractor, loader or truck at auction. |
| `used-vinyl-collection-buy-offer` | Use when an independent record store buyer is pricing a used vinyl collection brought in by a seller. |
| `vaping-policy-impact-snapshot` | Use when a tobacco control policy analyst at a health department or charity assesses vaping regulation for a briefing. |
| `vineyard-harvest-timing-and-smoke-risk` | Use when, late in the season, a winemaker, vineyard manager or grape buyer must time harvest around ripeness and wildfire smoke risk. |
| `webinar-topic-validation` | Use when a B2B demand generation manager must choose next quarter's webinar or virtual event topics and wants proof buyers care. |
| `website-seo-health-check` | Use when a marketer or founder asks how a website is doing in search, where its traffic comes from and what to fix, without access to its Search Console. |
| `weekly-crude-balance-and-positioning` | Use when a crude oil trader or oil analyst is reading the weekly EIA petroleum status numbers and wants them in one view with prices and positioning. |
| `wildfire-shutoff-exposure-for-a-utility` | Use when, during fire season, a utility risk analyst, insurer or investor needs to know how exposed a utility's territory is to a public-safety power shutoff or fire liability. |
| `wildfire-smoke-sensitive-site-alert-list` | Use when a county environmental health director decides which schools, care homes and clinics to warn as wildfire smoke arrives. |
| `win-back-offer-benchmark` | Use when a lifecycle or CRM marketer is designing a win-back or cancellation-save offer for a subscription product and wants to know what rivals already offer lapsed users. |
| `wind-lease-prospect-screen` | Use when a wind developer's land agent is deciding which landowners to approach for lease options. |
| `winning-funnel-teardown` | Use when a marketer asks how a competitor's paid social actually converts, or wants to copy a funnel that works. |
| `work-email-waterfall` | Use when a list of names and companies needs verified work emails. |
| `wow-forever-guide-consensus-check` | Use when a World of Warcraft Forever content creator, guild officer or theorycrafter is writing a class guide and wants to know where the fan databases agree. |
| `yc-batch-founder-outreach` | Use when a company sells to startups and wants a contact list for a Y Combinator batch, industry or hiring cohort: each company with its founders' verified work emails. |

### [跨境电商 DTC 技能库（cross-border-ecommerce-skills）](linked/cross-border-ecommerce-skills.md)

58 个跨境电商/DTC skill：亚马逊、SEO/GEO、广告归因、红人、WhatsApp/LinkedIn 找客户；数据不足时会直说。 · [上游仓库](https://github.com/noique/cross-border-ecommerce-skills) · CC BY-NC 4.0（禁止商用）

| Skill | 作用 |
|---|---|
| `api-pacer` | Polite request pacing for any scraping or API-hitting skill: a zero-dependency Python pacer (Pacer, polite_get) that paces off the server's own rate-limit response headers (x-ratelimit-remaining / reset, with reddit / gi… |
| `backlink-kol-extractor` | Extract KOL, influencer, media, and partnership prospects from Semrush competitor backlink/refdomains/competitors xlsx data. |
| `browser-fetch` | A shared, pluggable real-browser rendering backend (default engine Selenium, headless, optional proxy) that mounts as fetchlib's L3 tier, so multiple skills stop each writing their own Selenium — returns (status, html, h… |
| `contact-extractor` | Multi-source contact email extraction for KOL / media prospect rows. |
| `fetchlib` | A compliance-first page-fetch waterfall for the repo's scraping skills: tiered backends that escalate only when the current tier is genuinely blocked — L1 curl_cffi (TLS/JA3 impersonation, no JS) → L2 r.jina.ai (JS rende… |
| `google-whatsapp-prospecting` | Find B2B buyers' WhatsApp contacts at scale by Google-dorking product + region + WhatsApp signals, then validate, enrich, and run a compliant cold outreach sequence. |
| `linkedin-prospecting` | Find overseas B2B decision-makers via Google/Bing reverse-search of LinkedIn profiles, enrich with email/phone via legitimate SaaS tools, then run a 4-touch outreach sequence (connection request → accepted-DM → follow-up… |
| `linktree-expander` | Expand a list of Linktree handles (e.g. |
| `media-press-discovery` | Build a journalist-level press outreach database from a list of media outlet domains. |
| `reddit-voc` | Mine Reddit for pre-purchase Voice-of-Customer (VOC) insights for a DTC brand or Amazon product. |
| `security-precommit-check` | Pre-commit security scanner for git repos — blocks API keys, proxy credentials, private keys, and project-specific secrets before they reach a remote. |
| `serp-content-teardown` | Reverse-engineer what content shape wins a Google / AI-search niche from LOCAL Semrush xlsx exports + competitor HTML — fully deterministic, no LLM, no paid API. |

### [营销调研技能（claude-marketing-research-skill）](collections/marketing-research-ishwarjha/README.md)

结构化营销调研：竞品分析、客户画像、定位。 · [上游仓库](https://github.com/ishwarjha/claude-marketing-research-skill) · Apache-2.0

| Skill | 作用 |
|---|---|
| `marketing-research` | Use this skill for any marketing research, product positioning, copywriting research, or audience profiling task. |

### [亚马逊 Listing 生成（amazon-listing-skill）](linked/amazon-listing-skill.md)

上传商品图，生成亚马逊标题、五点描述和套图提示词。 · [上游仓库](https://github.com/OnestarQQ/amazon-listing-skill) · 未声明许可证

| Skill | 作用 |
|---|---|
| `amazon-image-skill` | 亚马逊Listing全案生成技能。上传商品图片，自动识别产品特征、提取卖点、推断受众，输出完整Listing文案（标题+五点描述+基础信息）和套图设计Prompt。触发词：商品套图、产品图片、listing图、A+图片、电商视觉、生图提示词、商品标题、五点描述、about this item。 |

### [竞品分析报告（中文）](linked/competitor-analysis-skill.md)

中文竞品研究 skill，输出结构化的竞品和机会报告。 · [上游仓库](https://github.com/LunaGeller/competitor-analysis-skill) · 未声明许可证

| Skill | 作用 |
|---|---|
| `competitor-analysis` | 为公司、产品、SaaS 工具、平台、App、电商商品、项目或市场进入方案生成结构化竞品分析。适用于用户要求竞品研究、竞争格局、替代方案、标杆对比、定位分析、功能/定价/渠道对比、SWOT、市场机会、差异化策略，或希望基于名称、URL、文档、笔记、截图、原始调研材料比较“我们 vs 竞争对手”的场景。 |

## ② 品牌与产品素材

整理产品资料、做视觉和设计规范

### [外贸网站设计助手](collections/b2b-design-kit/README.md)

把网站视觉实验室里拖好的页面结构，做成能点开、能改的整页 HTML 预览，确认后交给 WordPress Builder 建站。 · [上游仓库](https://github.com/Miraclemin/b2b-design-kit) · 群鱼学院版权所有

| Skill | 作用 |
|---|---|
| `b2b-design-kit` | 外贸 B2B 网站的设计助手，是 WordPress Builder 的外挂补丁，只接管"定视觉、出设计稿"这一段（用整页 HTML 预览代替整页生图）。只在三种情况下使用：① 用户粘贴了「网站视觉实验室」复制的提示词（开头是【网站视觉实验室 · …】，旧版是【设计实验室 · …】）；② 网站项目里已有 design/design-spec.md，用户要改设计或说"太乱了/太空了/不好看"；③ 用户用实验室编号改设计（如"首屏换成 X0… |

### [UI/UX Pro Max 设计技能（ui-ux-pro-max-skill）](collections/ui-ux-pro-max-skill/README.md)

16 万星的 UI/UX 设计 skill：配色、字体、组件、设计系统。让独立站不再像模板。 · [上游仓库](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · MIT

| Skill | 作用 |
|---|---|
| `banner-design` | Design banners for social media, ads, website heroes, creative assets, and print. |
| `brand` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. |
| `design` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, MuAPI, or UberLLM AI), corporate identity program (50 deliverables, CIP mockups), HTML presentations… |
| `design-system` | Token architecture, component specifications, and slide generation. |
| `slides` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| `ui-styling` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual designs. |
| `ui-ux-pro-max` | UI/UX design intelligence for web, mobile, and desktop. |

### [宝玉内容创作技能（baoyu-skills）](collections/baoyu-skills/README.md)

宝玉的 23 个内容 skill：文章配图、封面、漫画、图表、X 推文转 Markdown、发布到公众号/X。 · [上游仓库](https://github.com/JimLiu/baoyu-skills) · MIT

| Skill | 作用 |
|---|---|
| `baoyu-article-illustrator` | Analyzes article structure, identifies positions requiring visual aids, generates illustrations with Type × Style × Palette three-dimension approach. |
| `baoyu-comic` | Knowledge comic creator supporting multiple art styles and tones. |
| `baoyu-compress-image` | Compresses images to WebP (default) or PNG with automatic tool selection. |
| `baoyu-cover-image` | Generates article cover images with 5 dimensions (type, palette, rendering, text, mood) combining 11 color palettes and 7 rendering styles. |
| `baoyu-danger-gemini-web` | Generates images and text via reverse-engineered Gemini Web API. |
| `baoyu-danger-x-to-markdown` | Converts X (Twitter) tweets and articles to markdown with YAML front matter. |
| `baoyu-diagram` | Create professional diagrams with configurable dark/light theme via CSS custom properties. |
| `baoyu-electron-extract` | Extracts resources and JavaScript from any installed Electron app (`.asar` bundle), restoring original sources from `.js.map` files when available or formatting minified code with Prettier otherwise. |
| `baoyu-format-markdown` | Formats plain text or markdown files with frontmatter, titles, summaries, headings, bold, lists, and code blocks. |
| `baoyu-image-gen` | AI image generation with OpenAI GPT Image 2.5, Azure OpenAI, Google, OpenRouter, DashScope, Z.AI GLM-Image, MiniMax, Jimeng, Seedream, Replicate and Agnes APIs. |
| `baoyu-infographic` | Generate professional infographics with 21 layout types and 22 visual styles. |
| `baoyu-markdown-to-html` | Converts Markdown to styled HTML with WeChat-compatible themes. |
| `baoyu-podcast-summary` | Summarizes podcasts, interviews, panels, and other conversation transcripts into an objective, reader-first summary written in the user's preferred language. |
| `baoyu-post-to-wechat` | Posts content to WeChat Official Account (微信公众号) via API or Chrome CDP. |
| `baoyu-post-to-weibo` | Posts content to Weibo (微博). Supports regular posts with text, images, and videos, and headline articles (头条文章) with Markdown input via Chrome CDP. |
| `baoyu-post-to-x` | Posts content and articles to X (Twitter). |
| `baoyu-slide-deck` | Generates professional slide deck images from content. |
| `baoyu-translate` | This skill should be used when the user asks to "translate", "翻译", "精翻", "translate article", "translate to Chinese", "translate to English", "改成中文", "改成英文", "convert to Chinese", "localize", "本地化", "refined translation"… |
| `baoyu-url-to-markdown` | Fetch any URL and convert to markdown using baoyu-fetch CLI (Chrome CDP with site-specific adapters). |
| `baoyu-wechat-summary` | Summarizes WeChat group chat highlights into a structured digest using the local wx-cli binary (https://github.com/jackwener/wx-cli). |
| `baoyu-xhs-images` | Generates infographic image card series with 12 visual styles, 8 layouts, and 3 color palettes. |
| `baoyu-youtube-transcript` | Downloads YouTube video transcripts/subtitles and cover images by URL or video ID. |
| `release-skills` | Universal release workflow. Auto-detects version files and changelogs. |

## ③ 独立站建站

规划、搭建、部署外贸网站

### [极速外贸建站（站群）](collections/b2b-fast-builder/README.md)

用 AI 建设和维护多个细分产品站、小语种站：完整静态 HTML、无需 CMS，询盘先存档再邮件通知，可从免费额度起步。 · [上游仓库](https://github.com/QunYu-Academy/b2b-fast-builder) · 群鱼学院版权所有

| Skill | 作用 |
|---|---|
| `b2b-fast-builder` | 极速规划、构建、部署或审计以 Google 自然流量和询盘为目标的静态外贸 B2B 网站。 |

### [B2B 询盘网站全流程建站](collections/b2b-builder/README.md)

研究、设计、构建到发布一个带 CMS 的外贸 B2B 询盘网站：Next.js + Payload CMS，Vercel、Supabase、R2 交付。 · [上游仓库](https://github.com/QunYu-Academy/b2b-builder-skill) · 群鱼学院版权所有

| Skill | 作用 |
|---|---|
| `b2b-builder` | 研究、设计、构建、改造、审计、测试或发布以询盘为目标的外贸 B2B 网站，覆盖原创视觉、 Next.js、Payload CMS、产品目录、RFQ、SEO、安全和 Vercel/Supabase/R2 交付。仅使用既有字段 上传或修改普通内容时不使用；应改用该网站专属内容工具。 |

### [Vercel 官方技能（agent-skills）](collections/vercel-labs-agent-skills/README.md)

Vercel 官方：React 最佳实践、网页设计规范、部署到 Vercel。 · [上游仓库](https://github.com/vercel-labs/agent-skills) · MIT

| Skill | 作用 |
|---|---|
| `deploy-to-vercel` | Deploy applications and websites to Vercel. |
| `vercel-cli-with-tokens` | Deploy and manage projects on Vercel using token-based authentication. |
| `vercel-composition-patterns` | React composition patterns that scale. |
| `vercel-optimize` | Use for Vercel cost and performance optimization on deployed projects, especially Next.js, SvelteKit, Nuxt, and limited Astro apps. |
| `vercel-react-best-practices` | React and Next.js performance optimization guidelines from Vercel Engineering. |
| `vercel-react-native-skills` | React Native and Expo best practices for building performant mobile apps. |
| `vercel-react-view-transitions` | Guide for implementing smooth, native-feeling animations using React's View Transition API (`<ViewTransition>` component, `addTransitionType`, and CSS view transition pseudo-elements). |
| `web-design-guidelines` | Review UI code for Web Interface Guidelines compliance. |
| `writing-guidelines` | Review docs/prose for Writing Guidelines compliance. |

### [WordPress 官方技能（agent-skills）](collections/wordpress-agent-skills/README.md)

WordPress 官方 skill：区块、主题、插件开发。 · [上游仓库](https://github.com/WordPress/agent-skills) · GPL-2.0-or-later

| Skill | 作用 |
|---|---|
| `blueprint` | Use when the deliverable is WordPress Playground Blueprint JSON or a Blueprint bundle, including creating, editing, reviewing, validating schema keys, choosing steps/resources, and debugging Blueprint files. |
| `wordpress-router` | Use when the user asks about WordPress codebases (plugins, themes, block themes, Gutenberg blocks, WP core checkouts) and you need to quickly classify the repo and route to the correct workflow/skill (blocks, theme.json,… |
| `wp-abilities-api` | Use when working with the WordPress Abilities API (wp_register_ability, wp_register_ability_category, /wp-json/wp-abilities/v1/*, @wordpress/abilities) including defining abilities, categories, meta, REST exposure, and p… |
| `wp-abilities-audit` | Audit a WordPress plugin's REST surface and produce a standardized audit document proposing Abilities API registrations. |
| `wp-abilities-verify` | Verify a WordPress plugin's Abilities API registrations: enumerate abilities, check that callback behavior matches each annotation's claim (the adversarial readonly-but-writes detection), validate permissions and schemas… |
| `wp-ability-development` | Use when designing, updating, or reviewing the schemas or behavior of a WordPress ability. |
| `wp-block-development` | Use when developing WordPress (Gutenberg) blocks: block.json metadata, register_block_type(_from_metadata), attributes/serialization, supports, dynamic rendering (render.php/render_callback), deprecations/migrations, vie… |
| `wp-block-themes` | Use when developing WordPress block themes: theme.json (global settings/styles), templates and template parts, patterns, style variations, and Site Editor troubleshooting (style hierarchy, overrides, caching). |
| `wp-env` | Use when setting up, configuring, or troubleshooting local WordPress development environments with @wordpress/env (wp-env). |
| `wp-interactivity-api` | Use when building or debugging WordPress Interactivity API features (data-wp-* directives, @wordpress/interactivity store/state/actions, block viewScriptModule integration, wp_interactivity_*()) including performance, hy… |
| `wp-patterns` | Pattern: create or update WordPress block patterns (starter pages, templates, template parts, Query Loop layouts), review pattern registration, block markup, categories, accessibility, or i18n/escaping, or improve patter… |
| `wp-performance` | Use when investigating or improving WordPress performance (backend-only agent): profiling and measurement (WP-CLI profile/doctor, Server-Timing, Query Monitor via REST headers), database/query optimization, autoloaded op… |
| `wp-phpstan` | Use when configuring, running, or fixing PHPStan static analysis in WordPress projects (plugins/themes/sites): phpstan.neon setup, baselines, WordPress-specific typing, and handling third-party plugin classes. |
| `wp-playground` | Use as the WordPress Playground routing wrapper for ambiguous Playground work, local CLI runs with @wp-playground/cli, playground.wordpress.net share links, browser previews, WebMCP site tools, snapshots, mounts, version… |
| `wp-plugin-development` | Use when developing WordPress plugins: architecture and hooks, activation/deactivation/uninstall, admin UI and Settings API, data storage, cron/tasks, security (nonces/capabilities/sanitization/escaping), and release pac… |
| `wp-plugin-directory-guidelines` | Use when reviewing WordPress plugins for GPL compliance, checking license headers or compatibility, evaluating upsell/freemium/trialware patterns, validating plugin naming or trademark rules, checking plugin slugs, runni… |
| `wp-project-triage` | Use when you need a deterministic inspection of a WordPress repository (plugin/theme/block theme/WP core/Gutenberg/full site) including tooling/tests/version hints, and a structured JSON report to guide workflows and gua… |
| `wp-rest-api` | Use when building, extending, or debugging WordPress REST API endpoints/routes: register_rest_route, WP_REST_Controller/controller classes, schema/argument validation, permission_callback/authentication, response shaping… |
| `wp-wpcli-and-ops` | Use when working with WP-CLI (wp) for WordPress operations: safe search-replace, db export/import, plugin/theme/user/content management, cron, cache flushing, multisite, and scripting/automation with wp-cli.yml. |
| `wpds` | Use when building UIs leveraging the WordPress Design System (WPDS) and its components, tokens, patterns, etc. |

### [Shopify 官方 AI 工具包（Shopify-AI-Toolkit）](collections/shopify-ai-toolkit/README.md)

Shopify 官方 AI 工具包，23 个 skill：后台管理、主题、Hydrogen、Functions、自定义数据。 · [上游仓库](https://github.com/Shopify/Shopify-AI-Toolkit) · MIT

| Skill | 作用 |
|---|---|
| `shopify` | Build on Shopify: Flow workflows, Use Shopify CLI, Admin API, ShopifyQL, Storefront GraphQL API, Partner API, Customer Account API, Payments Apps API, Shopify Functions, Polaris App Home, Polaris Admin Extensions, Polari… |
| `ucp` | Use when the user wants to use the UCP CLI to find, compare, buy, or track products from online merchants, or to set up and troubleshoot the local UCP profile required for merchant-scoped operations. |

### [外贸 B2B 快速建站（jackzhang 版）](linked/jackzhang1314-b2b-fast-builder.md)

外贸 AI 建站 skill：按搜索需求规划页面，生成静态 HTML，接询盘邮件，支持小语种站和站群。 · [上游仓库](https://github.com/jackzhang1314/b2b-fast-builder) · 未声明许可证

| Skill | 作用 |
|---|---|
| `b2b-fast-builder` | 极速规划、构建、部署或审计以 Google 自然流量和询盘为目标的静态外贸 B2B 网站。 |

## ④ SEO 规划与站内优化

关键词分页、标题正文、内链、技术审计

### [网站架构规划](collections/b2b-seo-site-architecture/README.md)

把产品目录、关键词原表和同行页面交给 Codex，规划外贸网站要建哪些页、每页承接哪些采购词，交付可逐页确认的工作台。 · [上游仓库](https://github.com/QunYu-Academy/b2b-seo-site-architecture) · 群鱼学院版权所有

| Skill | 作用 |
|---|---|
| `b2b-seo-site-architecture` | 为外贸 B2B 独立站登记或读取项目的「网站架构资料数据」，从企业资料、种子拓词、同行名单、排名词和 Top Pages 规划商业页面。可查找同行、引导补数，交付可逐页确认建站、安排 SEO 和追踪发布的工作台、关键词归属与设计简报。 |

### [页面 SEO 优化（On-page）](collections/b2b-seo-onpage/README.md)

把已分给某页的采购关键词，落实到 SEO Title、H1、首屏和各节正文，可以只改一个标题，也可以整站按工作台优化。 · [上游仓库](https://github.com/QunYu-Academy/b2b-seo-onpage) · 群鱼学院版权所有

| Skill | 作用 |
|---|---|
| `b2b-seo-onpage` | 按网站架构工作台的 SEO 选择或小语种站重构后的采用版 C 优化外贸 B2B 独立站的整站或指定 URL。按词库、竞品排名页和采购属性研究重写商业页 Title、H1、分节与正文，通过 WordPress Builder Harness 在获准的本地或线上目标保存并回读。 |

### [网站内链优化](collections/b2b-seo-internal-links/README.md)

从网站现有内容里找出值得加的那一条链接：来源页、原句、锚文本、目标页，以及读者点过去能解决什么问题。 · [上游仓库](https://github.com/QunYu-Academy/b2b-seo-internal-links) · 群鱼学院版权所有

| Skill | 作用 |
|---|---|
| `b2b-seo-internal-links` | 分轮维护外贸 B2B 网站内链。首次梳理 WordPress Builder Harness 站点每个页面和模块的编辑入口与全站链接关系。网站发布新内容或定期复查时，对照上轮找新增、失去和仍缺的正文链接，在原字段小批更新并验收。 |

### [Claude SEO 全能审计（claude-seo）](collections/agricidaniel-seo/README.md)

SEO 领域星最多的 skill：40 个子 skill + 子 agent，覆盖技术 SEO、E-E-A-T、Schema、GEO、电商 SEO、外链、内容 brief、Ahrefs/DataForSEO 对接。 · [上游仓库](https://github.com/AgriciDaniel/claude-seo) · MIT

| Skill | 作用 |
|---|---|
| `seo` | Comprehensive SEO analysis for any website or business type. |
| `seo-agentic` | Audit and fix agent readiness: the Lighthouse Agentic Browsing fraction, accessibility tree for agents, robots.txt and Content-Signal for AI agents, WAF treatment of agent traffic, llms.txt, Markdown delivery, ai-catalog… |
| `seo-ahrefs` | Ahrefs API analyst (extension). |
| `seo-audit` | Run a full-site SEO audit and return a scored, prioritized report. |
| `seo-backlinks` | Analyze a site's backlink profile, anchors, toxic signals, competitors, gaps, and disavow candidates. |
| `seo-bing` | Bing Webmaster Tools + IndexNow extension. |
| `seo-cluster` | Cluster keywords by SERP overlap and design hub-and-spoke content architecture with internal links. |
| `seo-competitor-pages` | Generate SEO-optimized competitor comparison and alternatives pages. |
| `seo-content` | Evaluate page content for usefulness, E-E-A-T, readability, thinness, and AI citation readiness, plus last-mile draft cleanup (AI-typical phrasing and invisible Unicode watermark characters). |
| `seo-content-brief` | Generate competitive SEO content briefs with per-section word counts, competitor scoring, keyword placement guidance, and page-type templates. |
| `seo-dataforseo` | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), backlink profiles, on-page analysis, competitor and content analysis, business listings, AI visibility (LLM m… |
| `seo-drift` | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes, and track regressions over time. |
| `seo-ecommerce` | Analyze ecommerce SEO across product pages, product schema, Shopping visibility, marketplace signals, and keyword gaps. |
| `seo-firecrawl` | Full-site crawling, scraping, and site mapping via Firecrawl MCP. |
| `seo-flow` | FLOW framework integration: evidence-led SEO using the Find → Leverage → Optimize → Win loop. |
| `seo-geo` | Audit and improve content for AI Overviews and answer engines, including citability, entity clarity, crawler access, brand signals, and passage structure. |
| `seo-google` | Google SEO APIs: Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX field data with 25-week history, Indexing API v3, and GA4 organic traffic. |
| `seo-hreflang` | Hreflang and international SEO audit, validation, and generation. |
| `seo-image-gen` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photography, infographics. |
| `seo-images` | Image optimization analysis for SEO and performance. |
| `seo-local` | Audit local SEO, including Google Business Profile, NAP consistency, citations, reviews, local schema, location pages, and multi-location structure. |
| `seo-maps` | Maps intelligence for local SEO: geo-grid rank tracking, GBP profile auditing via API, review intelligence across Google/Tripadvisor/Trustpilot, cross-platform NAP verification, competitor radius mapping, and LocalBusine… |
| `seo-matomo` | Matomo Reporting API extension. |
| `seo-page` | Analyze one supplied URL across on-page, content, technical metadata, schema, images, and performance. |
| `seo-plan` | Strategic SEO planning for new or existing websites. |
| `seo-posthog` | PostHog MCP extension. PostHog analytics as a GA4 alternative or complement. |
| `seo-profound` | Profound LLM citation tracker (extension). |
| `seo-programmatic` | Programmatic SEO planning and analysis for pages generated at scale from data sources. |
| `seo-schema` | Detect, validate, or generate Schema.org JSON-LD for a supplied page or entity. |
| `seo-seranking` | SE Ranking AI visibility analyst (extension). |
| `seo-shopify` | Uncapped, sitemap-complete crawl of a Shopify storefront using the merchant's Crawler Access signature from a project-local .shopify-env, feeding the standard seo-audit pipeline. |
| `seo-sitemap` | Analyze existing XML sitemaps or generate new ones with industry templates. |
| `seo-sxo` | Diagnose search-experience and intent mismatches using SERP page types, user stories, and persona scoring. |
| `seo-technical` | Audit technical SEO across crawlability, indexability, security, URLs, mobile, Core Web Vitals, rendering, structured data, and IndexNow. |
| `seo-unlighthouse` | Multi-page Lighthouse audit via the MIT-licensed Unlighthouse CLI. |

### [Ryze SEO 审计与排名技能（open-seo-mcp-claude-skills）](collections/open-seo-ryze/README.md)

8 个 SEO skill：审计、关键词、排名追踪、外链、竞品差距、AI 可见度、SEO 与广告对比。 · [上游仓库](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills) · MIT

| Skill | 作用 |
|---|---|
| `ai-visibility` | Measure real AI-engine visibility - traffic from ChatGPT, Perplexity, Claude, Gemini and which pages they cite - from actual GA4 referral data, not prompt sampling. |
| `backlink-check` | Backlink profile for any domain - referring domains, authority, anchors, new/lost links, and a side-by-side vs a competitor. |
| `competitor-gap` | Find keywords a competitor ranks for that the user's site doesn't - the content gap, prioritized by volume and winnability. |
| `content-brief` | SERP-driven content brief for a target keyword - what ranks, what to cover, headings, questions, internal links from your own data. |
| `keyword-research` | Keyword research from a seed topic - ideas, real Google volume/CPC, intent, difficulty, clustered into a plan. |
| `rank-tracking` | Rank tracking without a tracker subscription - position movers between any two periods from real Search Console data. |
| `seo-audit` | Full SEO audit of a site from its real Search Console + GA4 data - indexation health, CTR anomalies, decaying pages, striking-distance keywords, quick wins. |
| `seo-vs-ads` | Find money leaking between search ads and SEO - queries you pay for while already ranking organically, and paid queries with no organic coverage. |

### [30 个开源 SEO 技能（seo-skills）](collections/illyism-seo-skills/README.md)

30 个 SEO skill：技术 SEO 吐槽式审计、Ahrefs 调研、AI SEO 报告、博客翻新、内容覆盖、屏蔽 AI 爬虫等。 · [上游仓库](https://github.com/Illyism/seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `ahrefs-research` | Pulls Ahrefs data through the official MCP server or API v3 and ships a competitor gap Kanban with scaffolded pages, a clean link-replication CSV, Reddit-mined page specs, and exact link-insertion target URLs. |
| `ai-seo-report` | Write the AI SEO Tracker report brief from live MCP data. |
| `aiseotracker` | AI SEO Tracker setup skill. Use when the user wants AI search visibility, ChatGPT or Perplexity rankings, citation tracking, or MCP connection help. |
| `awesome-tools` | Submit a software tool to Awesome Tools using the JSON API or browser WebMCP tools, and complete the free backlink path or review the paid listing options. |
| `blitz-copy` | Writes high-converting landing pages, hero headlines, cold outreach emails, social hooks, video intros, and SERP titles using the Hook, Spike, and Payoff copywriting system. |
| `blitz-seo` | Runs a focused 30-day SEO sprint that concentrates search-intent alignment, internal link equity, first-hand proof, and targeted backlinks onto a single money page to push it into the Top 3. |
| `block-ai-scrapers` | Block AI coding agents (Claude Code, Cursor, OpenCode, Grok, Codex, ChatGPT, Perplexity), WebFetch tools, CLI scrapers, and headless browsers from scraping your website or API while keeping verified Googlebot SEO indexin… |
| `blog-refresher` | Refresh and improve existing blog posts to outrank competitors using a 6-phase content audit and SERP gap analysis. |
| `content-coverage` | Plan and write blog posts that cover missing AI search prompts from live MCP data. |
| `customer-journey` | Map how customers discover, evaluate, and choose a product across Google, AI chatbots (ChatGPT, Claude, Perplexity), and social platforms, using the 5-stage awareness journey. |
| `dataforseo-serp` | Pulls live Google SERPs, keyword volume and CPC, AI Overview references, and LLM answer citations from DataForSEO (MCP or REST v3) and ships keyword-clusters.json, a content map, tool build specs with a scaffolded route,… |
| `diff-marketing` | Generate customer-focused marketing content from recent git changes, commits, merged pull requests, and shipped features. |
| `directory-submissions` | Launch and submit a startup, SaaS, AI tool, or MCP server across 50+ high-DR software review sites, startup launchpads, MCP registries, and GitHub Awesome lists using a single Product Manifest and guided browser/PR submi… |
| `domain-migration` | Executes a domain rebrand, subdomain-to-subfolder merge, or blog URL consolidation with zero ranking loss, shipping a verified 1-to-1 redirect config, `scripts/verify-redirects.sh`, canonical and schema cutover edits, an… |
| `google-search-console` | Query Google Search Console via the 4 free read-only Search Console tools on LinkDR's hosted MCP (https://linkdr.com/mcp, no GCP project or service account JSON) for Search Analytics, URL Inspection, and sitemaps. |
| `honest-link-outreach` | Generate a vetted backlink outreach batch (`seo/outreach-batch-YYYY-MM-DD.md`) with a SEND/CUT prospect table, ranking target URLs, and structurally varied plain-text email drafts for partners, customers, and niche blog… |
| `internal-linking` | Runs reverse internal linking ("traffic-to-money routing") in the user's repo, editing high-traffic informational posts in place to pass contextual links and prefilled tool callouts to `/pricing`, `/use-cases/*`, `/vs/*`… |
| `intro` | Write short, Semrush-style blog post intros with journey teasers, practical relevance, and reader intent matching. |
| `linkdr` | Plan and quote managed backlink orders on LinkDR (linkdr.com) and build a prefilled /agent/checkout URL. |
| `on-page` | Run a fast technical + on-page SEO check and ship structural fixes (SSR HTML, indexability, title, H1, direct lead, Q&A H2s, HTML table, site focus, AI citation readiness). |
| `parasite-and-pr` | Generate a ready-to-publish third-party syndication bundle (`marketing/distribution/<slug>/`) with a privacy-audited wire press release, a canonicalized Dev.to/Hashnode teardown, and an AI-crawler-optimized LinkedIn/para… |
| `proof-kb` | Build and maintain an atomic First-Hand Proof Knowledge Base (seo/kb/) inside a repository, draft or upgrade pages with Consensus + Proof Card architecture, and propagate new benchmarks or facts across every matching pag… |
| `reddit-serp` | Finds unlocked Reddit threads that already rank on Google page 1 or get cited by AI Overviews and ChatGPT for bottom-of-funnel keywords, and writes `seo/reddit-serp-queue.md` with ranked thread URLs, subreddit rule notes… |
| `scribiz` | Get the transcript, on-screen text, summary, and chapters of any video or audio with Scribiz. |
| `seo-autopilot` | Runs end-to-end daily SEO for a product inside its repository with persistent state in seo/, covering site health checks, commit fact-checks, Page 2 to Page 1 pushes, AI answer tracking, competitor sitemap diffs, monthly… |
| `seo-blog-images` | Plan, generate, compress, verify, and wire high-CTR cover images and inline proof visuals into blog posts (MDX, Astro, Next.js, Hugo, HTML) with strict image SEO checks. |
| `seo-roast` | Runs a brutal, revenue-first SEO teardown of a site and its codebase, kills fatal crawl, programmatic, layout, authority, and AI-visibility blockers in a fix PR, and ships a revenue-ordered seo/roast-roadmap.md (plus an… |
| `seo-title-optimization` | Rewrite and audit SEO page titles, title tags, MDX frontmatter titles, H1 alignment, and bulk title improvements. |
| `understand-customers` | Builds a buyer-psychology research brief covering customer pains, switching triggers, objections, inner monologue, and verbatim phrasing before writing a word of copy. |
| `unslop-seo` | Run an in-place editorial de-slopping and structural Answer-Engine (GEO / LLM citation) HTML pass across MDX blog posts, landing pages, and documentation. |
| `vs-and-alternatives` | Ships `/vs/[competitor]`, `/[competitor]-alternative`, and `Best [Category] for [Persona]` listicle routes built on verified public switching triggers, real seat-based pricing math, and migration steps, plus the internal… |
| `youtube-seo` | Turns a product demo, tutorial, or audit recording into 2 YouTube title options, a Key Moments description with `00:00` chapters phrased as searchable sub-steps, a matching X and LinkedIn launch post, and a `VideoObject`… |

### [160 个营销与页面 SEO 技能（marketing-skills）](collections/kostja94-marketing-skills/README.md)

160+ 营销 skill，SEO 部分最细：40+ 类页面（关于我们、404、对比页、FAQ…）各有写法，还有社媒、红人、联盟营销。 · [上游仓库](https://github.com/kostja94/marketing-skills) · MIT

| Skill | 作用 |
|---|---|
| `404-page-generator` | Deprecated compatibility entry for 404 Page construction. |
| `about-page-generator` | Deprecated compatibility entry for About Page construction. |
| `affiliate-marketing` | When the user wants to plan, implement, or optimize affiliate marketing strategy. |
| `affiliate-page-generator` | Deprecated compatibility entry for Affiliate Program Page construction. |
| `ai-traffic-tracking` | Compatibility pointer for AI assistant referrals and generative search visibility; maintained in Open Analytics. |
| `alternatives-page-generator` | Deprecated compatibility entry for Alternatives Page construction. |
| `analytics-tracking` | Compatibility pointer for GA4 event, key-event and User-ID tracking; maintained in Open Analytics. |
| `api-page-generator` | Deprecated compatibility entry for API Page construction. |
| `app-ads` | When the user wants to run app install ads, user acquisition (UA), or promote mobile apps. |
| `article-content` | When the user wants to write, generate, or create article body content—blog post body, long-form content, how-to guide, listicle. |
| `article-page-generator` | Deprecated compatibility entry for Article Page construction. |
| `backlink-analysis` | When the user wants to analyze backlinks, audit link profile, or identify link issues. |
| `blog-page-generator` | Deprecated compatibility entry for Blog Index construction. |
| `brand-monitoring` | When the user wants to monitor brand mentions, detect trademark infringement, or set up brand monitoring. |
| `brand-protection` | When the user faces brand impersonation, fake websites, phishing sites, or trademark infringement. |
| `brand-visual-generator` | When the user wants to define, audit, or apply visual identity (typography, colors, spacing, design tokens, frontend aesthetics). |
| `branding` | When the user wants to define, audit, or apply brand strategy—purpose, values, positioning, storytelling, voice, narrative (not only visuals). |
| `breadcrumb-generator` | Deprecated compatibility entry for Breadcrumb construction. |
| `canonical-tag` | Audit and fix duplicate-page canonicalization across protocol, host, slash, default-document, extension, case, and tracking-parameter URL variants. |
| `card` | Deprecated compatibility entry for Card construction. |
| `careers-page-generator` | Deprecated compatibility entry for Careers Page construction. |
| `carousel` | Deprecated compatibility entry for Carousel construction. |
| `category-page-generator` | Deprecated compatibility entry for Commerce Category Page construction. |
| `changelog-page-generator` | Deprecated compatibility entry for Changelog Page construction. |
| `cold-start-strategy` | When the user wants to plan cold start, get first users, or launch a new product with zero traction. |
| `community-forum` | When the user wants to promote via forums, communities, or invite users to join a community. |
| `comparison-table-generator` | Deprecated compatibility entry for Comparison Table construction. |
| `competitor-research` | When the user wants to find competitors for a product or website, assess substitutes, or analyze competition for content, search visibility, backlinks or positioning. |
| `contact-page-generator` | Deprecated compatibility entry for Contact Page construction. |
| `content-marketing` | When the user wants to plan content marketing across channels, define content types and formats, or create a content repurposing strategy. |
| `content-optimization` | Optimizes on-page SEO content for search intent, information gain, natural topical coverage, scannable structure, and semantic formatting. |
| `content-strategy` | When the user wants to plan content for SEO, create content calendar, or build topic clusters. |
| `contest-page-generator` | Deprecated compatibility entry for Contest Page construction. |
| `conversion-optimization` | When the user wants to improve conversion rates, run A/B tests, optimize funnels, or reduce friction. |
| `cookie-policy-page-generator` | Deprecated compatibility entry for Cookie Policy Page construction. |
| `copywriting` | When the user wants to write or optimize short-form marketing copy—headlines, CTAs, ad copy, landing page copy, email copy. |
| `core-web-vitals` | When the user wants to optimize Core Web Vitals, fix LCP, INP, or CLS issues. |
| `creator-program` | When the user wants to plan, implement, or optimize creator program strategy. |
| `cta-generator` | Deprecated compatibility entry for Call to Action construction. |
| `ctv-ads` | When the user wants to run CTV, OTT, or streaming TV ads. |
| `customer-stories-page-generator` | Deprecated compatibility entry for Customer Story Page construction. |
| `directory-listing-ads` | When the user wants to run paid ads within directories or marketplaces. |
| `directory-submission` | When the user wants to submit a product or app to directories, curated lists, launch platforms, or app stores—and needs ready-to-paste copy per platform. |
| `disclosure-page-generator` | Deprecated compatibility entry for Disclosure Page construction. |
| `discount-marketing-strategy` | When the user wants to plan, implement, or optimize discount and promotional pricing strategy. |
| `display-ads` | When the user wants to run display, banner, or ad network campaigns. |
| `distribution-channels` | When the user wants to plan product distribution via marketplaces, app stores, or third-party platforms. |
| `docs-page-generator` | Deprecated compatibility entry for Documentation Page construction. |
| `domain-architecture` | When the user wants to decide domain structure for multiple products or brands—subfolder vs subdomain vs independent domain. |
| `domain-selection` | When the user wants to choose an SEO-friendly domain for a new site—brand vs keyword domain, TLD selection, or domain best practices. |
| `download-page-generator` | Deprecated compatibility entry for Download Page construction. |
| `education-program` | When the user wants to plan, implement, or optimize student and education discount programs. |
| `eeat-signals` | When the user wants to improve E-E-A-T, add trust signals, or optimize for expertise and authority. |
| `email-marketing` | Audits, designs, and implements lifecycle email, newsletters, deliverability (SPF/DKIM/DMARC), and cold-email compliance boundaries. |
| `employee-generated-content` | When the user wants to plan, implement, or optimize employee-generated content (EGC) or employee advocacy. |
| `entity-seo` | Audits and strengthens brand, product, and author entity recognition via Entity Home alignment, reciprocal sameAs corroboration, and Knowledge Panel hygiene. |
| `faq-page-generator` | Deprecated compatibility entry for FAQ Page construction. |
| `favicon-generator` | When the user wants to implement, optimize, or audit favicon and app icons. |
| `featured-snippet` | When the user wants to optimize for Featured Snippets, Position Zero, or snippet extraction. |
| `features-page-generator` | Deprecated compatibility entry for Feature Page construction. |
| `feedback-page-generator` | Deprecated compatibility entry for Feedback Page construction. |
| `footer-generator` | Deprecated compatibility entry for Footer construction. |
| `generative-engine-optimization` | When the user wants to optimize for AI search visibility (ChatGPT, Claude, Perplexity, AI Overviews). |
| `github` | When the user wants to use GitHub for SEO, parasite SEO, GEO, open source marketing, README optimization, or curated Awesome lists. |
| `glossary-page-generator` | Deprecated compatibility entry for Glossary Page construction. |
| `google-ads` | Audits, structures, and optimizes Google Ads across Search, Performance Max, Display, and YouTube. |
| `google-search-console` | Compatibility pointer for Search Console performance and indexing analysis; maintained in Open Analytics. |
| `grid` | Deprecated compatibility entry for Grid construction. |
| `grokipedia-recommendations` | Drafts neutral factual corrections, error reports, and encyclopedic topic suggestions for Grokipedia using verifiable third-party sources. |
| `growth-funnel` | When the user wants to plan growth using the AARRR framework, diagnose growth bottlenecks, or map actions across the customer lifecycle. |
| `gtm-strategy` | When the user wants to plan go-to-market strategy, GTM framework, or market entry. |
| `heading-structure` | When the user wants to write or optimize H1-H6, fix heading hierarchy, improve content structure, rewrite an H1, or align headings with page intent. |
| `hero-generator` | Deprecated compatibility entry for Hero construction. |
| `homepage-generator` | Deprecated compatibility entry for Homepage construction. |
| `howto-section-generator` | Deprecated compatibility entry for How-to Section construction. |
| `image-optimization` | When the user wants to optimize images for search engines and performance. |
| `indexing` | When the user wants to fix indexing issues from Search Console, use noindex, or implement Google Indexing API. |
| `indexnow` | When the user wants to implement IndexNow, notify search engines of new/updated URLs, or speed up Bing indexing. |
| `indie-hacker-strategy` | When the user wants indie hacker or bootstrapping founder strategy—growth, channels, Build in Public, or solo founder tactics. |
| `influencer-marketing` | When the user wants to plan, implement, or optimize influencer marketing strategy. |
| `integrated-marketing` | When the user wants to plan integrated marketing, coordinate channels, or clarify program vs channel vs campaign. |
| `integrations-page-generator` | Deprecated compatibility entry for Integration Page construction. |
| `internal-links` | Audits and designs internal links for a site, page family or article. |
| `keyword-clustering` | Groups candidate keywords by user task and tests whether one page can satisfy them. |
| `keyword-discovery` | Finds long-tail search expressions from a seed, competitor sites, search suggestions and customer language. |
| `keyword-mapping` | Maps keyword clusters to existing website assets and recommends reuse, improvement, consolidation review or a new page. |
| `keyword-opportunity` | Prioritizes keyword clusters for a stated business goal using demand evidence, product fit, competition and delivery cost. |
| `keyword-research` | Coordinates keyword research from a seed or existing keyword data through discovery, intent clustering, opportunity assessment and page mapping. |
| `landing-page-generator` | Deprecated compatibility entry for Landing Page construction. |
| `legal-page-generator` | Deprecated compatibility entry for Legal Page construction. |
| `link-building` | When the user wants to build backlinks, acquire links, or improve off-page SEO. |
| `linkedin-ads` | When the user wants to set up, optimize, or manage LinkedIn Ads. |
| `linkedin-posts` | When the user wants to create LinkedIn post copy or optimize for LinkedIn. |
| `list` | Deprecated compatibility entry for List construction. |
| `local-seo` | When the user wants to optimize for local search, set up Google Business Profile, or build local citations. |
| `localization-strategy` | Plan, audit, implement, migrate, or validate localization for multilingual products and websites, including locale scope, market readiness, URL architecture, content coverage, hreflang coordination, rollout, and producti… |
| `logo-generator` | Deprecated compatibility entry for Logo construction. |
| `masonry` | Deprecated compatibility entry for Masonry construction. |
| `media-kit-page-generator` | Deprecated compatibility entry for Media Kit Page construction. |
| `medium-posts` | When the user wants to write, publish, republish, or optimize posts on Medium.com (canonical tags, distribution, Medium SEO). |
| `meta-ads` | Audits, structures, and optimizes Meta (Facebook and Instagram) Ads campaigns. |
| `meta-description` | When the user wants to write, audit, or optimize a meta description, SEO description, SERP snippet candidate, duplicate description, description length, or description rewrite issue. |
| `migration-page-generator` | Deprecated compatibility entry for Migration Page construction. |
| `mobile-friendly` | Audits mobile-first indexing parity, responsive viewport setup, tap/readability hygiene, and intrusive interstitial compliance. |
| `multi-domain-brand-seo` | When the user wants to optimize brand search for a company with multiple domains (e.g. |
| `native-ads` | Plans and optimizes native ad campaigns on content-recommendation networks like Taboola and Outbrain. |
| `navigation-menu-generator` | Deprecated compatibility entry for Navigation Menu construction. |
| `newsletter-signup-generator` | Deprecated compatibility entry for Newsletter Signup construction. |
| `open-graph` | When the user wants to add, audit, implement, or optimize Open Graph metadata for social sharing, including og:title, og:description, og:image, og:url, Facebook previews, LinkedIn previews, or social share previews. |
| `open-source-strategy` | When the user wants open source strategy, OSS commercialization, or open source growth. |
| `outbound-links` | Selects and audits third-party citations, action links and embeds in Blog articles. |
| `page-metadata` | When the user wants a full-page metadata audit or implementation across discovery, search intent, title, description, canonical, robots, hreflang, Open Graph, Twitter Cards, code or CMS changes, build validation, rendere… |
| `paid-ads-strategy` | When the user wants to plan paid ads strategy, allocate ad budget, or choose paid channels. |
| `parasite-seo` | Evaluates and plans third-party hosted publishing where pages rank or earn citations on external host domains, while avoiding Google Site Reputation Abuse. |
| `pinterest-posts` | When the user wants to create Pinterest Pins, optimize Pin descriptions, or grow Pinterest presence. |
| `pmf-strategy` | When the user wants to validate product-market fit, measure PMF, or plan before scaling. |
| `podcast-marketing` | When the user wants to plan, create, or market a podcast. |
| `popup-generator` | Deprecated compatibility entry for Modal construction. |
| `press-coverage-page-generator` | Deprecated compatibility entry for Press Coverage Page construction. |
| `pricing-page-generator` | Deprecated compatibility entry for Pricing Page construction. |
| `pricing-strategy` | When the user wants to plan, design, or optimize pricing strategy and structure. |
| `privacy-page-generator` | Deprecated compatibility entry for Privacy Policy Page construction. |
| `product-hunt-launch` | When the user wants to launch on Product Hunt, prepare a PH submission, or plan launch day (hunter, first comment, timing, upvotes). |
| `product-launch` | When the user wants to plan a product launch, execute launch channels, or create a launch checklist. |
| `products-page-generator` | Deprecated compatibility entry for Commerce Product Page construction. |
| `programmatic-seo` | Audits, designs, and scales programmatic SEO page systems from structured data. |
| `public-relations` | When the user wants to plan PR, write a press release, or manage media relations. |
| `rebranding-strategy` | When the user wants to plan or execute a rebrand—domain change, 301 redirects, migration, or announcement. |
| `reddit-ads` | When the user wants to set up, optimize, or manage Reddit Ads. |
| `reddit-posts` | When the user wants to create Reddit post copy, comments, or optimize for Reddit. |
| `referral-program` | When the user wants to plan, implement, or optimize referral program strategy. |
| `refund-page-generator` | Deprecated compatibility entry for Refund Policy Page construction. |
| `rendering-strategies` | Audits and selects web rendering strategies (SSG, SSR, ISR, RSC, CSR) for search engine and AI crawler visibility. |
| `research-sources` | When the user wants to find information sources for content ideation, competitor monitoring, or industry tracking. |
| `resources-page-generator` | Deprecated compatibility entry for Resource Page construction. |
| `retention-strategy` | When the user wants to reduce churn, improve customer retention, or plan lifecycle marketing. |
| `robots-txt` | Audits, designs, and implements robots.txt for search engine and AI crawler access control. |
| `schema-markup` | Audits, designs, and implements Schema.org JSON-LD for pages and sites. |
| `seo-audit` | When the user wants to run an SEO audit, technical SEO audit, or site health check. |
| `seo-monitoring` | Compatibility pointer for recurring SEO monitoring; maintained in Open Analytics. |
| `seo-strategy` | When the user wants to plan SEO strategy, prioritize SEO work, or understand the SEO workflow. |
| `serp-features` | Audits SERP feature layouts, rich-result eligibility, AI answer summaries, and zero-click tradeoffs to guide keyword and page strategy. |
| `services-page-generator` | Deprecated compatibility entry for Service Page construction. |
| `shipping-page-generator` | Deprecated compatibility entry for Shipping Policy Page construction. |
| `showcase-page-generator` | Deprecated compatibility entry for Showcase Page construction. |
| `sidebar-generator` | Deprecated compatibility entry for Sidebar construction. |
| `signup-login-page-generator` | Deprecated compatibility entry for Authentication Page construction. |
| `site-crawlability` | Audits crawlability, redirects, HTTP status codes, pagination, faceted navigation, orphan pages, and crawl budget for search and AI crawlers. |
| `social-share-generator` | Deprecated compatibility entry for Social Share construction. |
| `solutions-page-generator` | Deprecated compatibility entry for Solution Page construction. |
| `startups-page-generator` | Deprecated compatibility entry for Startup Program Page construction. |
| `status-page-generator` | Deprecated compatibility entry for Status Page construction. |
| `tab-accordion` | Deprecated compatibility entry for Tabs and Accordion construction. |
| `template-page-generator` | Deprecated compatibility entry for Template Page construction. |
| `terms-page-generator` | Deprecated compatibility entry for Terms Page construction. |
| `testimonials-generator` | Deprecated compatibility entry for Testimonials construction. |
| `tiktok-ads` | When the user wants to set up, optimize, or manage TikTok Ads. |
| `tiktok-captions` | When the user wants to create TikTok video captions, scripts, or optimize for TikTok. |
| `title-tag` | When the user wants to write, audit, or optimize an HTML title tag, SEO title, page title, SERP title, browser-tab title, duplicate title, or title rewrite issue. |
| `toc-generator` | Deprecated compatibility entry for Table of Contents construction. |
| `tools-page-generator` | Deprecated compatibility entry for Tool Page construction. |
| `top-banner-generator` | Deprecated compatibility entry for Top Banner construction. |
| `traffic-analysis` | Compatibility pointer for source, UTM and direct-traffic analysis; maintained in Open Analytics. |
| `translation` | Translate, transcreate, review, or maintain multilingual product and marketing content, including source locking, glossary decisions, language style, machine-assisted workflows, legal-content safeguards, QA, and source-c… |
| `trust-badges-generator` | Deprecated compatibility entry for Trust Signals construction. |
| `twitter-cards` | When the user wants to add, audit, implement, or optimize Twitter Card metadata for X link previews, including twitter:card, twitter:title, twitter:description, twitter:image, or X previews. |
| `twitter-x-posts` | When the user wants to create X (Twitter) post copy, threads, or optimize for X platform. |
| `url-slug-generator` | When the user wants to create, optimize, or validate URL slugs for content pages. |
| `url-structure` | When the user wants to optimize URL structure, fix URL issues, or plan URL hierarchy. |
| `use-cases-page-generator` | Deprecated compatibility entry for Use Case Page construction. |
| `video-marketing` | When the user wants to plan video marketing, create video scripts, or optimize for short-form or long-form video. |
| `video-optimization` | When the user wants to optimize videos for Google Search, video sitemap, VideoObject schema, or video SEO on websites. |
| `visual-content` | When the user wants to plan, create, or repurpose visual content (images, infographics, social post images) across channels. |
| `website-structure` | When the user wants to plan website structure, decide which pages to build, or prioritize pages for a new or existing site. |
| `xml-sitemap` | Audits, designs, and implements XML sitemaps and sitemap indexes for search engine URL discovery. |
| `youtube-ads` | When the user wants to run YouTube ads, set up TrueView or Bumper campaigns, or optimize video ad creative. |
| `youtube-seo` | When the user wants to optimize YouTube videos for search, create video descriptions, or improve channel visibility. |

### [全球多市场 SEO/GEO 套件（seo-skills）](collections/everyinfra-seo-skills/README.md)

全球 SEO/GEO skill，带 18 个国家市场入口、56 个脚本，适合做多国家、多语言站。 · [上游仓库](https://github.com/everyinfra/seo-skills) · Apache-2.0

| Skill | 作用 |
|---|---|
| `seo-suite` | 统一的 SEO / GEO 工作台(在网站仓库里改页面 title、meta 描述、robots.txt、canonical、重定向、sitemap 这类搜索引擎看得到的东西时也要先读它:改动要上分支、开草稿 PR):关键词研究、搜索意图与 SERP 分析、内容缺口、竞品与替代方案页规划、内容与标题描述优化、AI 搜索可见度(GEO)、技术审计(检查抓取、收录、跳转、死链、站内链接)、Schema、内链与架构、实体信号、Programm… |

### [一键 SEO/GEO 审计报告（Seo-Promt-Master）](collections/seo-promt-master/README.md)

零依赖的 SEO/GEO 审计 CLI，同时是 agent skill，可直接生成 Markdown 报告。 · [上游仓库](https://github.com/umutxyp/Seo-Promt-Master) · MIT

| Skill | 作用 |
|---|---|
| `seo-audit` | Audit and fix a website's technical SEO and AI-search (GEO) readiness against Google's official guidance (plus Bing, Yandex, Apple and the AI crawlers), page by page, ending in a computed SEO/GEO score. |

### [SEO/GEO/AEO 综合审计（SEO-GEO-AEO-Skill）](linked/seo-geo-aeo-skill.md)

单个 SEO/GEO/AEO 综合审计 skill，结构清晰。 · [上游仓库](https://github.com/SNLabat/SEO-GEO-AEO-Skill) · 未声明许可证

| Skill | 作用 |
|---|---|
| `seo-geo-aeo` | Full-featured SEO, GEO, and AEO website audit tool. |

### [反推同行 SEO 技能（seo-party-skills）](collections/seo-party-skills/README.md)

10 个实验性 SEO skill：反推对手 SEO/GEO、找客户用的关键词、免费工具引流、钱页。 · [上游仓库](https://github.com/every-app/seo-party-skills) · MIT

| Skill | 作用 |
|---|---|
| `chatgpt-business-setup` | Gets a business ready to claim its profile in ChatGPT (OpenAI's Businesses in ChatGPT, managed in Business Hub). |
| `competitor-strategy` | Finds a site's competitors, then turns their top pages and backlinks into keywords to track, pages to create, and link themes, using OpenSEO data. |
| `customer-keywords` | Finds the keywords and pages a site should target from who its ideal customer is and their search intent (what they're trying to get done when they search), using OpenSEO keyword and search result data. |
| `free-tool` | Finds the free tool a site should build to earn search traffic, such as a calculator, generator, checker or template, using OpenSEO keyword, search result and backlink data, then writes a spec your agent can build from. |
| `keyword-gap` | Finds keywords one or more competitors rank for that your site doesn't, using OpenSEO ranking data. |
| `money-pages` | Finds the pages a SaaS needs for the searches buyers make right before they pay, using OpenSEO keyword and search result data. |
| `rank-on-ai` | Asks ChatGPT, Perplexity, Gemini and Claude the questions a site's buyers ask, using OpenSEO, then shows where the brand ranks in each answer, which brands rank above it, and the pages those answers cite that it should g… |
| `reverse-engineer-geo` | Reverse-engineers how any website gets into AI answers, using OpenSEO data. |
| `reverse-engineer-seo` | Reverse-engineers how any website gets its Google traffic, using OpenSEO ranking and backlink data. |
| `seo-manager-agent` | Sets up an SEO manager in OpenAI's dots, xAI's Grok Bot or Meta's Muse, an always-on agent that checks one or more sites every week with OpenSEO (Search Console clicks, tracked rankings, mentions in AI answers) and sends… |

### [30x SEO 技能包（30x-seo）](collections/30x-seo/README.md)

23 个 SEO skill：架构、内链蚕食、内容审计、外链、AI 可见度，命名统一、说明完整。 · [上游仓库](https://github.com/norahe0304-art/30x-seo) · MIT

| Skill | 作用 |
|---|---|
| `30x-seo-ai-visibility` | Monitor brand visibility across AI platforms (Google AI Overview, ChatGPT, Claude, Gemini, Perplexity). |
| `30x-seo-architecture` | Website architecture planning: page hierarchy, navigation, URL structure, internal linking strategy. |
| `30x-seo-backlinks` | Comprehensive backlink analysis using DataForSEO API. |
| `30x-seo-cannibalization` | Detect keyword cannibalization - multiple pages competing for the same keyword. |
| `30x-seo-competitor-pages` | Generate SEO-optimized competitor comparison and alternatives pages. |
| `30x-seo-content-audit` | Content quality audit for both traditional SEO (E-E-A-T) and AI search (citability, structure, authority). |
| `30x-seo-content-brief` | Generate content briefs by analyzing top-ranking SERP results. |
| `30x-seo-content-decay` | Detect content decay - old content losing rankings/traffic that needs refresh. |
| `30x-seo-content-writer` | SEO-optimized content generation. |
| `30x-seo-geo-technical` | Technical SEO for AI search engines. |
| `30x-seo-hreflang` | Hreflang and international SEO audit, validation, and generation. |
| `30x-seo-images` | Image optimization analysis for SEO and performance. |
| `30x-seo-internal-links` | Internal link analysis AND generation. |
| `30x-seo-keywords` | Comprehensive keyword research and analysis using DataForSEO API. |
| `30x-seo-local` | Local SEO audit and optimization for Google Business Profile, Google Maps, and Gemini Ask Maps. |
| `30x-seo-monitor` | Monitor your own website's SEO performance using Google Search Console data. |
| `30x-seo-page` | Deep single-page SEO analysis covering on-page elements, content quality, technical meta tags, schema, images, and performance. |
| `30x-seo-plan` | SEO strategy planning: competitor analysis, keyword strategy, content calendar, and implementation roadmap. |
| `30x-seo-programmatic` | Programmatic SEO planning and analysis for pages generated at scale from data sources. |
| `30x-seo-redirects` | Redirect chain audit and analysis. |
| `30x-seo-schema` | Detect, validate, and generate Schema.org structured data. |
| `30x-seo-serp` | Track SERP rankings, monitor position changes, analyze SERP features, and identify ranking opportunities using DataForSEO. |
| `30x-seo-sitemap` | Analyze existing XML sitemaps or generate new ones with industry templates. |
| `30x-seo-technical` | Technical SEO audit across 8 categories: crawlability, indexability, security, URL structure, mobile, Core Web Vitals, structured data, JS rendering. |
| `seo` | Master SEO orchestrator with 24 specialized sub-skills across 9 categories. |

### [SEO 运营系统插件（agentic-seo-skills）](collections/agentic-seo-skills/README.md)

把 SEO 做成一套运营系统：项目 Wiki、DataForSEO 流程、内容 brief、E-E-A-T、内链、关键词。 · [上游仓库](https://github.com/conversion-agency/agentic-seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `agentic-seo` | Load Agentic SEO's canonical runtime context and route broad, ambiguous, or compound Agentic SEO requests through the right gates and downstream skills. |
| `autoresearch` | When the user wants a rigorous iteration loop for an artifact, prompt, briefing, content structure, or Agentic SEO skill. |
| `backlink-analysis` | When the user wants backlink, referring-domain, anchor, link-quality, link-gap, link-intersect, anchor-diff, link-velocity, brand-mention, or competitor link-profile analysis for one target domain or URL. |
| `brain-keeper` | When the user wants to ingest sources, change brain pages, register decisions, catalog content publications, or lint brain pages for provenance and link integrity. |
| `competitive-analysis` | When the user wants to compare domains or URLs against competitors across SEO footprint, share of voice, keyword/content gap, head-to-head pages, off-page link gap (via backlink-analysis), and brand positioning. |
| `content-import` | When the user wants to bulk-import existing public content from a website (via sitemap or a list of URLs) into project/contents/<origin>/<slug>.md as the starting point for editorial work in this brain. |
| `content-seo` | When the user wants to brief, write, review, optimize, or publish public SEO content. |
| `data-setup` | When the user wants to configure, validate, or troubleshoot DataForSEO or another SEO data provider securely. |
| `eeat` | When the user wants to audit, strengthen, or prepare evidence for Experience, Expertise, Authoritativeness, and Trust. |
| `internal-links` | When the user wants internal link opportunities, contextual link recommendations, anchor text improvements, or validation before applying internal links. |
| `keyword-research` | When the user wants keyword research, keyword expansion, search volume, CPC, competition, long-tail opportunities, or clustering inputs for a market. |
| `page-report` | Shared report-page contract for Agentic SEO modules that render editable, human-first Markdown reports in the Web Companion. |
| `project-init` | When the user wants to create, initialize, or prepare one Agentic SEO project with the standard local project structure, blank brain templates, content directories, and initial log entry. |
| `seo-analysis` | When the user wants a keyword SERP analysis with competitor comparison, target page gaps, or player-score interpretation. |
| `seo-skills-creator` | When the user wants to create, rewrite, evaluate, or improve an Agentic SEO skill. |
| `seo-tools-creator` | When the user wants to create, port, fork, or review deterministic provider tools for Agentic SEO. |
| `serp-extract` | When the user wants to capture SERP evidence, search result snapshots, competitor URLs, or SERP features for specific keywords without doing SEO analysis. |
| `spec-driven` | MUST USE PROACTIVELY before executing a user request with two or more distinct deliverables, downstream skills, Agentic SEO pillars, dependencies, or decision/evidence/check gates. |
| `start` | Friendly first-run alias that routes new Agentic SEO users to the canonical agentic-seo and project-init workflow without duplicating process rules. |
| `technical-seo` | When the user wants a deterministic technical SEO audit, page-template validation, JSON audit interpretation, or repair-priority report for a rendered page or site URL. |
| `topic-cluster` | When the user wants to build, refresh, or promote an SEO topic cluster (pillar + satellites) backed by keyword and SERP evidence. |

### [SEO 审计修复发布一条龙（seo-turbo）](collections/seo-turbo/README.md)

审计→修复→发布一条龙的 12 个 skill，接真实 Google 数据。 · [上游仓库](https://github.com/BoxiBoxi/seo-turbo) · MIT

| Skill | 作用 |
|---|---|
| `audit` | SEO audit of a website or a single page with a prioritized fix list. |
| `backlinks` | Backlink analysis - domain authority, backlink list, anchor texts, gap vs competitors, broken backlinks to redirect, link prospects and an outreach plan. |
| `keywords` | Keyword research - expand seed keywords, classify search intent, group keywords by page, build a topic silo and priority list. |
| `outline` | SEO content outline for one keyword from the live search results - competitor headings, gaps, H1-H3 structure with writing notes, meta title and description, FAQ and a writer brief. |
| `plan` | Build a 30-day (up to 90) SEO content plan around a pillar keyword - topic cluster, schedule, titles and keywords - and optionally create it in Wriai to write articles on schedule. |
| `publish` | Publish a Wriai article to the website's CMS, submit it to Google Indexing and share it on connected social channels - with a preview and confirmation before every step. |
| `refresh` | Find posts that are losing Google clicks or impressions and plan how to refresh each one - what changed in the search results, what to update, cut or add. |
| `report` | Client-ready SEO report for a website - traffic and Search Console summary, authority, top issues, opportunities and a 30-day action plan - as Markdown, and DOCX or PDF when file tools exist. |
| `setup` | Connect SEO Turbo to Wriai and check it works. |
| `social` | Turn an article or URL into posts for each social network (Facebook, LinkedIn, Threads, Bluesky, Telegram and more), and publish them to connected channels through Wriai after your approval. |
| `striking` | Find keywords ranking at positions 4-20 in Google Search Console and give each page a concrete plan to reach the top 3 - title, meta, content and internal links. |
| `write` | Write an SEO article from an outline or a keyword - answer-first sections, sources for every number, human tone, schema JSON-LD and a self-check. |

### [StudioHawk 主题权威技能（claude-seo-skills）](collections/studiohawk-seo-skills/README.md)

SEO 代理商 StudioHawk 出品，公开了主题权威地图、评价证明整理两个 skill。 · [上游仓库](https://github.com/lhitches/claude-seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `ai-clicks-sorter` | Checks which pages AI answers (Google AI Overviews and AI Mode) actually send clicks to, from the Search Console Generative AI performance report export, and sorts every page into five groups with one thing to do for eac… |
| `review-proof-sorter` | Turns a business's Google reviews into proof for its service pages. |
| `topical-authority-map` | Builds a 4-cluster Topical Authority Map from a seed keyword. |

### [SEOJuice 深度 SEO 技能（seojuice-skills）](collections/seojuice-skills/README.md)

14 个 SEO skill：诊断、提速、建主题群、内链修复、网站迁移、本地排名、AI 优化。 · [上游仓库](https://github.com/calm-north/seojuice-skills) · MIT

| Skill | 作用 |
|---|---|
| `audit` | Run a comprehensive SEO audit on a website covering technical health, on-page optimization, content quality, and backlink profile. |
| `audit-speed` | Deep Core Web Vitals and page speed audit. |
| `beat-competitors` | Turn competitor SEO data into a prioritized attack plan. |
| `brief` | Produce an editor-ready content brief for a target keyword or topic. |
| `build-clusters` | Build a topical authority cluster from a seed keyword or topic. |
| `build-links` | Design a link building campaign with prospect identification, asset creation, and outreach strategy. |
| `diagnose-seo` | Structured diagnostic for technical SEO problems. |
| `find-keywords` | Build a prioritized keyword list for a website, topic, or campaign. |
| `fix-linking` | Design or audit internal link structure for a website. |
| `migrate-site` | Guide a website migration without losing rankings — domain moves, CMS switches, URL restructures, HTTP to HTTPS, or redesigns. |
| `optimize-for-ai` | Optimize content for AI search engines — ChatGPT, Perplexity, Claude, Gemini, Google AI Overviews. |
| `rank-local` | Build a local SEO strategy covering Google Business Profile, local citations, reviews, and NAP consistency. |
| `recover-content` | Diagnose and reverse traffic loss on existing pages. |
| `target-serp` | Identify and capture SERP features for target keywords — featured snippets, People Also Ask boxes, knowledge panels, and rich results. |

### [Ahrefs 与 GSC SEO 命令集（claude-seo-skills）](collections/lionkiii-seo-skills/README.md)

42 个 SEO 命令，大量对接 Ahrefs（外链、断链、DR 历史、内容差距）和 GSC。 · [上游仓库](https://github.com/lionkiii/claude-seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `seo` | Comprehensive SEO analysis for any website or business type. |
| `seo-ahrefs-anchor-analysis` | Analyze a domain's anchor text distribution from Ahrefs: see the breakdown of anchor text used across all backlinks and assess link profile health. |
| `seo-ahrefs-backlinks` | Analyze a domain's backlink profile using Ahrefs: see who links to the domain, source Domain Rating, anchor text, link type, and when each link was first seen. |
| `seo-ahrefs-broken-links` | Find broken backlinks pointing to a domain using Ahrefs: links targeting 404 pages that can be reclaimed. |
| `seo-ahrefs-competitors` | Discover a domain's top organic competitors from Ahrefs: competing domains, keyword overlap count, shared keywords, and unique competitor keywords. |
| `seo-ahrefs-content-gap` | Find keywords that competitors rank for but the target domain does not, using Ahrefs data. |
| `seo-ahrefs-dr-history` | Show a domain's Domain Rating trend over time from Ahrefs. |
| `seo-ahrefs-keywords` | Get a domain's top organic keyword rankings from Ahrefs: keyword, position, search volume, CPC, estimated traffic, and traffic share. |
| `seo-ahrefs-new-links` | See recently acquired and lost backlinks for a domain using Ahrefs. |
| `seo-ahrefs-overview` | Get Ahrefs domain overview: Domain Rating, total backlinks, referring domains, organic keywords, estimated monthly traffic, and traffic value. |
| `seo-ahrefs-top-pages` | Find a domain's best performing pages by organic traffic from Ahrefs. |
| `seo-ai-content-check` | Detect AI-generated content using pure text analysis (no external API calls). |
| `seo-ai-optimization` | Audit a site or page against Google's OFFICIAL AI optimization guidance — readiness for AI Overviews and AI Mode, grounded in Google's published ai-optimization-guide and ai-features docs (not third-party GEO theory). |
| `seo-audit` | Full website SEO audit with parallel subagent delegation. |
| `seo-brand-radar` | Monitor brand visibility in AI search and traditional search. |
| `seo-competitor-pages` | Generate SEO-optimized competitor comparison and alternatives pages. |
| `seo-content` | Content quality and E-E-A-T analysis with AI citation readiness assessment. |
| `seo-content-brief` | Generate a structured SEO content brief for a keyword using live Ahrefs SERP data and optional GSC overlay. |
| `seo-core-web-vitals` | Dedicated Core Web Vitals deep-dive: pull field data (CrUX / PageSpeed Insights), fall back to Lighthouse lab data, score LCP, INP, and CLS against Google's thresholds at the 75th percentile, and run per-metric diagnosis… |
| `seo-eeat-audit` | Standalone E-E-A-T scoring rubric for a URL or content draft. |
| `seo-geo` | Optimize content for AI Overviews (formerly SGE), ChatGPT web search, Perplexity, and other AI-powered search experiences. |
| `seo-gsc-brand-vs-nonbrand` | Analyze branded vs non-branded traffic split using Google Search Console data. |
| `seo-gsc-cannibalization` | Detect keyword cannibalization by identifying queries where multiple pages are competing for the same ranking. |
| `seo-gsc-compare` | Compare Google Search Console performance between two time periods to identify trends and changes. |
| `seo-gsc-content-decay` | Detect content decay by identifying pages that are losing both clicks and impressions over a 90-day comparison window in Google Search Console. |
| `seo-gsc-drops` | Detect ranking drops and lost traffic using Google Search Console data. |
| `seo-gsc-indexing` | Identify indexing problems and coverage issues using Google Search Console URL inspection data. |
| `seo-gsc-new-keywords` | Discover newly ranking keywords using Google Search Console data. |
| `seo-gsc-opportunities` | Find quick SEO wins by identifying high-impression, low-CTR keywords using Google Search Console data. |
| `seo-gsc-overview` | Show a Google Search Console performance dashboard for the last 28 days. |
| `seo-helpful-content` | Pre-publish (or retroactive) content-quality gate implementing Google's official self-assessment questions from the creating-helpful-content doc, plus 2024 spam-policy red flags. |
| `seo-hreflang` | Hreflang and international SEO audit, validation, and generation. |
| `seo-images` | Image optimization analysis for SEO and performance. |
| `seo-internal-links` | Analyze internal link structure by crawling a domain. |
| `seo-lighthouse-audit` | Run a Lighthouse audit against any URL via the local Lighthouse CLI or the PageSpeed Insights API fallback, parse category scores and failed audits, and map every failed audit ID to its official Chrome docs page plus a o… |
| `seo-llms-txt` | Generate, validate, or audit llms.txt files for AI search visibility. |
| `seo-local` | Local SEO audit covering NAP consistency, local schema markup, Google Business Profile signals, local content, citations, review signals, and mobile optimization. |
| `seo-log-analysis` | Analyze server log files for crawl budget insights. |
| `seo-markdown-audit` | Audit markdown files for SEO before publishing. |
| `seo-migration-check` | Validate SEO preservation during site migrations. |
| `seo-obsidian-kb` | Build an Obsidian knowledge base from a sitemap — bulk-fetch pages via Python, generate Obsidian-optimized MD notes with parallel agents |
| `seo-page` | Deep single-page SEO analysis covering on-page elements, content quality, technical meta tags, schema, images, and performance. |
| `seo-page-experience` | Holistic page-experience self-assessment mirroring Google's own question list: Core Web Vitals, HTTPS, intrusive interstitials, mobile usability, content prominence, and ad distinguishability. |
| `seo-plan` | Strategic SEO planning for new or existing websites. |
| `seo-programmatic` | Programmatic SEO planning and analysis for pages generated at scale from data sources. |
| `seo-report` | Generate and save a complete SEO report to disk. |
| `seo-rich-results` | Per-type rich result eligibility checker. |
| `seo-robots-ai` | Audit robots.txt for AI crawler access policies. |
| `seo-schema` | Detect, validate, and generate Schema.org structured data with Ahrefs traffic prioritization. |
| `seo-serp` | Analyze SERP for a keyword using Ahrefs live data: ranking pages, DR scores, traffic estimates, and content angle analysis. |
| `seo-site-audit-pro` | Flagship comprehensive SEO audit combining Ahrefs and GSC data in sequential waves with checkpoint saves. |
| `seo-sitemap` | Analyze existing XML sitemaps or generate new ones with GSC indexing cross-reference. |
| `seo-technical` | Technical SEO audit across 8 categories: crawlability, indexability, security, URL structure, mobile, Core Web Vitals, structured data, and JavaScript rendering. |

### [Semrush 官方 SEO 技能（skills）](collections/semrush-skills/README.md)

Semrush 官方 8 个 skill：外链审计、竞品差距、内容 brief、内链、关键词、Schema、SERP、技术审计。 · [上游仓库](https://github.com/semrush/skills) · Apache-2.0

| Skill | 作用 |
|---|---|
| `backlink-audit` | Audit a domain's backlink profile — anchor distribution, referring domains, toxic patterns, competitor link gaps, and broken-link recovery — and produce an evidence-labeled action plan. |
| `competitor-gap` | Identify a domain's real search competitors from shared rankings, then map keyword, content, backlink, and traffic-channel gaps with a prioritised closing plan. |
| `content-brief` | Turn one target keyword into a content brief a writer can ship — intent, audience and angle, SERP context, title and meta description, outline, FAQs, scope guidance, and an internal linking plan. |
| `internal-link-audit` | Audit internal linking to find orphan pages, broken internal links, crawl-depth problems, and weak anchor distribution, then plan the hub-and-spoke structure that fixes them. |
| `keyword-research` | Run a keyword research workflow on a topic or domain — existing rankings, keyword ideas from a seed, intent classification, filtering by volume, difficulty, CPC and business value, then clustering by topic. |
| `schema-markup` | Audit the structured data a page actually declares, decide which entities belong on it, and draft validated JSON-LD from verified facts only, separating Schema.org validity from Google rich-result eligibility. |
| `serp-analysis` | Analyse the current Google top 10 for one keyword — keyword metrics, search intent, SERP features, the winning content format, and the gap the user can realistically win. |
| `technical-seo-audit` | Audit crawlability, indexability, HTTPS and redirects, Core Web Vitals, mobile parity, metadata, canonicals, structured data, and internal architecture using Semrush Site Audit data, separating confirmed defects from ana… |

### [50 个 SEO/AEO/GEO 技能（seo-skills）](collections/romeoseo-seo-skills/README.md)

50 个免费 SEO/AEO/GEO skill，有 AI 购物可见度、品牌事实、AI 流量分析等新方向。 · [上游仓库](https://github.com/RomeoSEO/seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `ai-agent-readiness` | Make a site readable and usable by AI crawlers and browsing agents. |
| `ai-brand-facts` | Find what ChatGPT, Gemini, Perplexity, Copilot, Claude and Google AI Overviews get wrong about your business, trace each claim to its source and fix it there. |
| `ai-citable-pages` | Restructure one page passage by passage so ChatGPT, Perplexity, Copilot, Claude and Google AI Overviews can lift accurate, self-contained answers that name your brand. |
| `ai-prompt-research` | Find and prioritise the prompts buyers actually type into ChatGPT, Gemini, Perplexity, Copilot and Google AI Mode, mapped to the page that should be cited. |
| `ai-search-visibility` | The AEO, LLM SEO and GEO hub. Get a brand cited and recommended in Google AI Overviews and AI Mode, ChatGPT, Perplexity, Copilot, Claude and Gemini. |
| `ai-shopping-visibility` | Get products shown, with the right price and merchant, in ChatGPT shopping, Google AI Mode and Gemini, and Perplexity. |
| `ai-traffic-analytics` | Measure what AI search really sends the business (visits, signups, revenue) with free tools. |
| `backlink-profile-review` | Review a site's backlinks for health, risk and realistic new link opportunities. |
| `best-of-list-inclusion` | Earn a fair, accurate place on the third-party "best X", comparison and review articles that ChatGPT, Perplexity and Google AI Overviews cite for your buying prompts. |
| `chatgpt-business-profile` | Get a business ready to claim its profile in ChatGPT (OpenAI's Businesses in ChatGPT, managed in Business Hub). |
| `cms-publishing-adapter` | Turn QA-approved content into a CMS draft, document, static-site file or manual handoff package, with permission checks, validation and readback. |
| `comparison-page-writer` | Write honest "best X", "X vs Y" and "X alternatives" pages from research, with the verdict first, stated criteria, real drawbacks for every option, dated and sourced competitor facts, a compact table and a fact-check she… |
| `dataforseo-ai-tracker` | Track brand mentions and citations in ChatGPT, Gemini, Google AI Overviews and AI Mode, Copilot, Claude and Perplexity at scale through the DataForSEO API, with a cost estimate and spending cap before every run. |
| `ecommerce-seo-audit` | Audit an online shop's category and product pages, Product and Offer markup, merchant listings, faceted navigation, out-of-stock items and variant URLs. |
| `eeat-trust-review` | Review a page and its site for experience, expertise, authoritativeness and trust the way a Google quality rater would. |
| `google-ai-overviews-audit` | Find out what Google AI Overviews and AI Mode are doing to your clicks and conversions, page by page. |
| `hreflang-international` | Check or plan language and country versions of a site so search engines show each market the right page. |
| `image-seo` | Audit and fix a page's images for search, speed and accessibility. |
| `internal-linking-plan` | Find orphan pages, buried pages, links to redirects or 404s, nofollowed links and weak anchors, then get an exact list of links to add (source, target, anchor, sentence, reason). |
| `keyword-cannibalization-check` | Find pages on your own site competing for the same search with the same intent, and decide per conflict to merge, differentiate, canonicalize, de-optimize or leave it, with evidence. |
| `landing-page-seo-audit` | Audit one landing page for its two readers, the buyer and Google plus AI answer engines (ChatGPT, Perplexity, AI Overviews, Copilot), section by section, and hand back a scorecard plus exact Before → After fixes. |
| `landing-page-writer` | Plan, write or fill out a product, feature or service landing page so it is complete and true to the product, building from the site's own proof, pricing and screenshots first, with every claim sourced. |
| `linkedin-for-ai-search` | Write LinkedIn articles and posts, from a real person's profile, that ChatGPT search, Google AI Mode and Perplexity cite. |
| `local-ai-visibility` | Get a local business recommended when people ask ChatGPT, Gemini, Copilot, Siri or Google's AI Overviews and AI Mode for a service "near me". |
| `local-seo-audit` | Audit how a local business shows up in Google Maps and the map pack. |
| `mcp-directory-publisher` | Research, prepare, submit, and track MCP servers, agent skills, and plugins across relevant registries and marketplaces. |
| `on-page-seo-review` | Review one URL against its target query and hand back exact Before → After edits for the title, headings, opening, content gaps, links, images, schema and CTA. |
| `page-to-social-posts` | Turn one page or blog post into genuinely different, platform-native posts for your own X, LinkedIn, Facebook, Instagram, Threads, Pinterest, Bluesky, YouTube and Google Business Profile accounts. |
| `parasite-seo-plan` | Plan parasite SEO (barnacle SEO) that lasts. |
| `posthog-change-impact` | Create a PostHog report for each completed website change, mark verified production releases, and review whether business outcomes improved. |
| `programmatic-seo-plan` | Plan template pages at scale (integrations, locations, use cases, data pages) only where real search demand meets unique data for every page, with quality gates, URL and hub structure, batch rollout and spam-policy check… |
| `query-fan-out-coverage` | Map the sub-questions AI search engines look up behind a money prompt (query fan-out) to your pages and sections, find the gaps, and fill them without thin pages. |
| `reddit-quora-answers` | Earn honest mentions in Reddit and Quora threads that already rank in Google or get cited by ChatGPT, Perplexity and AI Overviews. |
| `reviews-for-ai-answers` | Build an honest review presence on the platforms AI engines check before recommending a business, such as G2, Capterra, Trustpilot, Yelp, Google, app stores and Amazon. |
| `schema-markup` | Detect, validate and write JSON-LD structured data. |
| `search-intent-match` | Check whether a page is the kind of page Google ranks for its query (page type, format, angle, depth, freshness, SERP features) and say exactly what to change, or which page to build instead. |
| `seo-blog-writer` | Write an SEO blog post, how-to, listicle, comparison, refresh or localized article from an approved brief, answer-first and without generic AI prose. |
| `seo-change-monitor` | Catch SEO regressions after a deploy by snapshotting key URLs (status, redirects, canonical, robots, titles, schema, hreflang, robots.txt, sitemaps) and diffing against a saved baseline. |
| `seo-content-brief` | Turn a chosen SEO opportunity into a precise content brief (create vs refresh, intent, outline, title/meta policy, product facts, links, assets, schema, QA criteria) before anyone writes. |
| `seo-content-qa` | Score an SEO draft before it ships against its brief, checking intent, structure, human voice, product facts, competitor claims, links, images, schema and publishing readiness, with a PASS/FAIL verdict out of 40. |
| `seo-opportunity-research` | Find and score SEO opportunities from your own rankings, keyword data, SERPs, competitors and site inventory, then decide create, refresh, consolidate, link or skip. |
| `seo-performance-audit` | Audit organic search performance from Search Console and analytics data to explain what rose, dropped or stalled, the likely cause, and what to do next. |
| `seo-start-here` | Not sure where to start with SEO? |
| `seo-strategy-plan` | Build a 90-day SEO plan for one specific business that diagnoses the site's stage, puts money pages first, sets content pillars from real customer problems, lists what to skip, and fits the hours you have. |
| `site-content-inventory` | Map every page on a site with its intent, keywords, performance, status and next action, so research, audits and briefs never duplicate work. |
| `site-migration-check` | Plan and verify a domain move, HTTPS switch, URL restructure, platform change, redesign or site merge without losing search traffic. |
| `sponsored-placement-vetting` | Vet a sponsored post, guest post, syndication or press release before you pay or publish, the parasite SEO safety check. |
| `technical-seo-audit` | Check whether search engines can reach, render, index and pick the right URL for your pages, and whether they are fast on a phone. |
| `title-meta-ctr` | Find pages with impressions but weak clicks in Search Console, compare their CTR with your own site's CTR-by-position baseline, check what Google really displays, and write 3 title and meta description variants per page… |
| `topic-cluster-map` | Group a keyword list into pages by the search results they share (not similar wording), pick a hub and spokes per cluster, and map each to create, refresh or merge with a link pattern. |
| `xml-sitemap-check` | Validate your XML sitemaps against the pages that should actually be indexed, and generate a clean one from a page inventory. |
| `youtube-for-ai-answers` | Make YouTube videos that Perplexity, Google AI Overviews and AI Mode cite. |

## ⑤ 内容与多语种文案

写博客和产品页，去 AI 味、去翻译腔

### [多语种外贸文案去 AI 味（Humanizer Multilingual）](collections/humanizer-multilingual/README.md)

20 种语言的外贸博客和网页去 AI 味、去套话、去翻译腔，参数、认证和关键词一个不改。 · [上游仓库](https://github.com/QunYu-Academy/humanizer-multilingual) · MIT

| Skill | 作用 |
|---|---|
| `humanizer-multilingual` | Polish AI-written or machine-translated export (B2B foreign-trade) blog posts and web pages in 20 languages so they read like a native industry writer wrote them, without changing facts, specs, or SEO targets. |

### [中文文本去 AI 味（Humanizer-zh）](collections/humanizer-zh/README.md)

删掉中文文章里的空话、套话和模板腔，让文字读起来像人写的，同时不改事实、数字和作者的态度。 · [上游仓库](https://github.com/op7418/Humanizer-zh) · MIT

| Skill | 作用 |
|---|---|
| `humanizer-zh` | 编辑中文文章、评论和文档中的空话、重复及模板化表达，让文字更自然，同时保留事实、确定程度和作者声音。适用于润色已有文本，不用于判断作者身份或保证通过 AI 检测器。 |

### [英文文本去 AI 味（Humanizer 英文原版）](collections/humanizer/README.md)

把 AI 写的英文改得像人写的，不改原意。Humanizer-zh 参考的英文原版，GitHub 上 7 万多星。 · [上游仓库](https://github.com/blader/humanizer) · MIT

| Skill | 作用 |
|---|---|
| `humanizer` | Rewrite AI-sounding text so it reads like the writer without changing what it says. |

### [营销技能全家桶（marketingskills）](collections/marketingskills/README.md)

营销类星最多：53 个 skill，CRO、文案、SEO、AI SEO、广告、冷邮件、定价、落地页、竞品、分析。 · [上游仓库](https://github.com/coreyhaines31/marketingskills) · MIT

| Skill | 作用 |
|---|---|
| `ab-testing` | When the user wants to plan, run, or read A/B tests, or asks a judgement call on one: is the result real, can we stop, which version won, is this worth testing at all: sample size, duration, significance, hypotheses, and… |
| `ad-creative` | When the user wants to write or judge ad creative, or asks which ad, hook, or angle to run or kill: headlines, primary text, and variations for Google, Meta, LinkedIn, and TikTok, fresh angles when creative fatigues. |
| `ads` | When the user wants to plan, run, or fix paid ads on Google, Meta, and LinkedIn, or asks a judgement call on them: are ads worth it, which channel or budget split, why CPA rose, kill or keep a campaign. |
| `ai-seo` | When the user wants to get cited and recommended in AI answers (ChatGPT, Perplexity, AI Overviews), or asks why AI cites a competitor, which content gets cited, or whether llms.txt or a page format is worth it: AEO, GEO,… |
| `analytics` | When the user wants to set up or audit analytics, or asks whether a metric or number is calculated right, what to track, or how to name events: tracking plans, GA4, GTM, Mixpanel, PostHog, UTMs. |
| `aso` | When the user wants to audit or optimize an App Store or Google Play listing, or asks which title, keywords, or screenshots to pick or why downloads are low: subtitle, description, ratings, and comparing listings with co… |
| `attribution` | When the user wants to work out which marketing drives revenue, or asks whether a channel is really working, which numbers to trust, or how to credit podcasts and dark social: attribution models, platforms that over-clai… |
| `churn-prevention` | When the user wants to reduce churn, or asks why customers cancel, whether to offer a discount or pause: cancellation flows, exit surveys, save offers, dunning and failed-payment recovery. |
| `co-marketing` | When the user wants co-marketing partners or joint campaigns, or asks whether a partner fits, a size mismatch matters, or how to split work and leads: integration partners, cross-promotion, co-branded content, joint webi… |
| `cold-email` | When the user wants to write or run B2B cold outbound, or asks whether an opener, reason to reach out, or email works or why nobody replies: cold emails, follow-ups, sending domains, deliverability, LinkedIn, cadences. |
| `community-marketing` | When the user wants to build or grow an online community, or asks whether a community is worth it, where to host it, or why members stay quiet: Discord, Slack, forums, participation, community-led growth, advocates. |
| `competitor-profiling` | When the user wants to research competitors into dated profiles, or asks what a rival charges, claims, or is doing, or whether a conclusion about them is fair: positioning, pricing, features, reviews, SEO, observed facts… |
| `competitors` | When the user wants to create or audit comparison and alternative pages ('X vs Y', 'X alternative', 'best X alternatives'), or asks what a public page may say about a competitor: page formats, fair claims, and outdated p… |
| `content-strategy` | When the user wants to plan content, or asks which topic or piece to prioritize, what to write about, or why posts bring no customers: topic clusters, editorial calendars, roadmaps tied to customers and search. |
| `conversion-tracking` | When the user wants to set up, audit, or fix conversion tracking to Google Ads, Meta, GA4, LinkedIn, and TikTok, or asks why conversions are missing or doubled: GTM, pixels, CAPI, Enhanced Conversions, offline imports. |
| `copy-editing` | When the user wants to edit, tighten, proofread, or refresh existing copy, or asks whether to keep, cut, or change a line in it, without rewriting from scratch. |
| `copywriting` | When the user wants to write or rewrite page copy (homepage, landing, pricing, feature), or asks which headline, promise, or message to lead with. |
| `cro` | When the user wants more conversions from a page or form, or asks why a page isn't converting, what to change first, or whether to add or remove a field or element: landing and pricing pages, lead forms, or a URL shared… |
| `customer-research` | When the user wants to run or synthesize customer research, or asks what customer quotes, reviews, or feedback really mean, what is safe to conclude, and what to ask next: interviews, surveys, voice of customer, personas… |
| `directory-submissions` | When the user wants to list a product in startup, SaaS, AI, MCP, and review directories, or asks which directories are worth it or whether listings are working: Product Hunt, G2, Capterra, AlternativeTo, MCP registries,… |
| `emails` | When the user wants to create or improve automated email sequences, or asks what to send, when, or whether an email or flow is working: welcome, onboarding, nurture, and win-back flows. |
| `events` | When the user wants to plan, run, sponsor, or speak at events, or asks whether an event or booth is worth the money: webinars, conferences, booths, meetups, show-up rates, and follow-up into pipeline. |
| `free-tools` | When the user wants to plan or build a free tool as marketing, or asks whether a tool idea is worth building or which one to pick: calculators, graders, generators, and other interactive tools for leads, SEO, and links. |
| `image` | When the user wants to create, generate, edit, or optimize marketing images, or asks which approach to take (generate, design, or photograph): blog heroes, social graphics, product mockups, banners, OG images. |
| `influencer-marketing` | When the user wants creator, influencer, or ambassador partnerships, or asks which creators fit, what to pay, which rights to buy, or whether a sponsorship worked: vetting, contracts, briefs, UGC, newsletter and podcast… |
| `launch` | When the user wants to plan a product or feature launch, or asks whether it's ready, when to announce, or how to get noticed: Product Hunt, beta and early access, waitlists, release go-to-market, launch checklists, relea… |
| `lead-magnets` | When the user wants to plan or improve a lead magnet, or asks what to give away for emails or how much to ask in return (gating, form fields): checklists, templates, ebooks, gated guides, content upgrades. |
| `link-building` | When the user wants backlinks and mentions that lift rankings and AI citations, or asks how to get sites to link, whether a link tactic is safe, or where to buy placements: link gaps, unlinked mentions, broken links, gue… |
| `marketing-council` | When the user wants several expert takes on a marketing decision, or asks what a famous marketer would say about it: a simulated board (Seth Godin, David Ogilvy, April Dunford, Byron Sharp, and more), each grounded in th… |
| `marketing-ideas` | When the user wants marketing ideas or growth tactics for a software product, or asks what to try to get attention or the next customers with little time or budget, or after the obvious channels. |
| `marketing-loops` | When the user wants a recurring marketing job an AI agent runs on a cadence or trigger, or asks what a weekly or daily automated check should do, remember, and when it should stop: SEO and ads checks, churn watches, outb… |
| `marketing-plan` | When the user wants a full marketing or go-to-market plan for a client, an advised company, or their own product, or asks how to sequence or prioritize several initiatives with a fixed team and budget: channels, budget,… |
| `marketing-psychology` | When the user wants to apply psychology to marketing, or asks why buyers behave or value things as they do, or whether a persuasion tactic is honest: biases, mental models, anchoring, social proof, scarcity, loss aversio… |
| `offers` | When the user wants to design or improve the offer itself, or asks why it isn't selling or how to add urgency honestly: value stacking, bonuses, guarantees, scarcity, payment plans, upsells. |
| `onboarding` | When the user wants better onboarding and activation, or asks why new users don't stick or what the first session should do: first-run experience, aha moments, checklists, empty states, time to value. |
| `paywalls` | When the user wants to create or improve in-app paywalls and upgrade moments, or asks when or how hard to ask free users to pay (after they've seen value): upgrade screens, upsell modals, feature gates, limit-reached and… |
| `popups` | When the user wants to create or improve popups, modals, slide-ins, sticky bars, and banners, or asks whether one will help or annoy and when to show it: exit intent, email capture, scroll and time triggers, announcement… |
| `pricing` | When the user wants to set pricing and packaging, or asks what to charge, whether to raise prices, or how to move existing customers: tiers, value metrics, per-seat vs usage, freemium and trials, willingness to pay, pric… |
| `product-marketing` | When the user wants to create or update the product marketing context doc (.agents/product-marketing.md), or asks what belongs in it or whether positioning or ICP is clear enough: product, ICP, positioning, competitors,… |
| `programmatic-seo` | When the user wants SEO pages at scale from templates and data, or asks whether a page set will rank or look thin: location, integration, comparison, directory, and '[X] for [Y]' pages, each useful rather than thin. |
| `prospecting` | When the user wants to find and qualify prospects for outbound, or asks who to target first, which signal to prioritize, or where to spot buyers with the problem: buying signals, enrichment, verification, account researc… |
| `public-relations` | When the user wants press and media coverage, or asks what to say to a reporter, whether a story is newsworthy, or how to handle a crisis: pitches, press releases, media lists, HARO, op-eds, podcast guest prep, newsjacki… |
| `referrals` | When the user wants referral and affiliate programs or word of mouth, or asks what to reward, how much to pay, or which loop to start with: refer-a-friend incentives, commissions and payouts, partner programs, 'made with… |
| `reverse-engineer-marketing` | When the user wants to know how another company grew and what to copy, or asks what a competitor did and when: a dated log of their moves against their traffic from public data, archives, job posts, reviews, and their fu… |
| `revops` | When the user wants to design revenue operations, or asks when a lead is ready for sales or why sales and marketing disagree on lead quality: lifecycle stages, MQL and SQL, scoring, routing, handoff, pipeline stages, CRM… |
| `sales-enablement` | When the user wants sales collateral, or asks what to give a champion or rep, or how to answer an objection or make the case: decks, one-pagers, objection handling, demo scripts, talk tracks, battle cards, proposals, win… |
| `schema` | When the user wants to add, fix, or validate schema markup (JSON-LD), or asks which type fits a page or whether some markup is allowed: product, review, recipe, FAQ, rich result eligibility (FAQ no longer earns Google ri… |
| `seo-audit` | When the user wants to audit or diagnose SEO, or asks why traffic dropped, a page won't rank, or whether a setup like canonicals, hreflang, or redirects is right: technical SEO, indexing, Google updates, on-page and titl… |
| `signup` | When the user wants better signup, registration, and trial start flows, or asks which fields or steps to cut or whether to require a card: SSO and drop-off before an account exists. |
| `site-architecture` | When the user wants to plan or restructure a website, or asks which pages they need or where something belongs: hierarchy, navigation, URL structure, internal linking, website builders and migrations. |
| `sms` | When the user wants SMS, MMS, or WhatsApp marketing, or asks whether texting is worth it or a message is allowed: abandoned cart, win-back, and promo texts, WhatsApp templates and windows, TCPA and A2P 10DLC compliance,… |
| `social` | When the user wants organic social content for LinkedIn, X, Instagram, TikTok, or Facebook, or asks what to post, which format to favor, or from which account: posts, threads, carousels, short-form video scripts, calenda… |
| `video` | When the user wants to create video with AI tools or code, or asks which approach to use (screen recording, AI avatar, generated, or templated) or how to make videos repeatably: product demos, AI generation (Veo, Sora, H… |

### [SEO 长文写作工作台（seomachine）](collections/seomachine/README.md)

一个专门写长篇 SEO 博客的 Claude Code 工作区，含调研、写作、优化、发布命令和 26 个营销 skill。 · [上游仓库](https://github.com/TheCraigHewitt/seomachine) · MIT

| Skill | 作用 |
|---|---|
| `ab-test-setup` | When the user wants to plan, design, or implement an A/B test or experiment. |
| `analytics-tracking` | When the user wants to set up, improve, or audit analytics tracking and measurement. |
| `competitor-alternatives` | When the user wants to create competitor comparison or alternative pages for SEO and sales enablement. |
| `content-strategy` | When the user wants to plan a content strategy, decide what content to create, or figure out what topics to cover. |
| `copy-editing` | When the user wants to edit, review, or improve existing marketing copy. |
| `copywriting` | When the user wants to write, rewrite, or improve marketing copy for any page — including homepage, landing pages, pricing pages, feature pages, about pages, or product pages. |
| `email-sequence` | When the user wants to create or optimize an email sequence, drip campaign, automated email flow, or lifecycle email program. |
| `form-cro` | When the user wants to optimize any form that is NOT signup/registration — including lead capture forms, contact forms, demo request forms, application forms, survey forms, or checkout forms. |
| `free-tool-strategy` | When the user wants to plan, evaluate, or build a free tool for marketing purposes — lead generation, SEO value, or brand awareness. |
| `growth-lead` | Your senior growth advisor who gives direct, data-driven guidance on sales, marketing, and growth strategy. |
| `launch-strategy` | When the user wants to plan a product launch, feature announcement, or release strategy. |
| `marketing-ideas` | When the user needs marketing ideas, inspiration, or strategies for their SaaS or software product. |
| `marketing-psychology` | When the user wants to apply psychological principles, mental models, or behavioral science to marketing. |
| `onboarding-cro` | When the user wants to optimize post-signup onboarding, user activation, first-run experience, or time-to-value. |
| `page-cro` | When the user wants to optimize, improve, or increase conversions on any marketing page — including homepage, landing pages, pricing pages, feature pages, or blog posts. |
| `paid-ads` | When the user wants help with paid advertising campaigns on Google Ads, Meta (Facebook/Instagram), LinkedIn, Twitter/X, or other ad platforms. |
| `paywall-upgrade-cro` | When the user wants to create or optimize in-app paywalls, upgrade screens, upsell modals, or feature gates. |
| `popup-cro` | When the user wants to create or optimize popups, modals, overlays, slide-ins, or banners for conversion purposes. |
| `pricing-strategy` | When the user wants help with pricing decisions, packaging, or monetization strategy. |
| `product-marketing-context` | When the user wants to create or update their product marketing context document. |
| `programmatic-seo` | When the user wants to create SEO-driven pages at scale using templates and data. |
| `referral-program` | When the user wants to create, optimize, or analyze a referral program, affiliate program, or word-of-mouth strategy. |
| `schema-markup` | When the user wants to add, fix, or optimize schema markup and structured data on their site. |
| `seo-audit` | When the user wants to audit, review, or diagnose SEO issues on their site. |
| `signup-flow-cro` | When the user wants to optimize signup, registration, account creation, or trial activation flows. |
| `social-content` | When the user wants help creating, scheduling, or optimizing social media content for LinkedIn, Twitter/X, Instagram, TikTok, Facebook, or other platforms. |

### [AI 营销团队 120 技能（aaron-marketing-skills）](collections/aaron-marketing-skills/README.md)

120 个营销 skill，覆盖品牌叙事、SEO/GEO、社媒、邮件、付费广告、红人、新品发布 7 个方向，每个方向配审核关卡（如 CORE-EEAT 内容质量、CITE 域名可信度）。原 seo-geo-claude-skills 的… · [上游仓库](https://github.com/aaron-he-zhu/aaron-marketing-skills) · Apache-2.0

| Skill | 作用 |
|---|---|
| `ad-account-auditor` | Use when auditing a paid ad account for incremental contribution, wasted spend, or measurement integrity before scaling; runs a typed 20-item ROAS profile with verified vetoes and a SHIP/FIX/BLOCK/UNDECIDED gate on own e… |
| `ad-creative-builder` | Use when the user asks to "write ad copy", "generate RSA headlines", or "build ad creative at volume"; produces ad units — RSA headlines/descriptions, hooks, and an angle matrix — message-matched to the destination landi… |
| `ad-test-designer` | Use when the user asks to "design an A/B test", "set up a creative/landing test", "run an incrementality test", or "is this result statistically and practically material?"; produces a hypothesis, variant matrix, sample-s… |
| `advocacy-program-designer` | Use when the user asks to "design an employee advocacy program", "set up founder-led sharing", or "build a share kit for the team"; produces an advocacy program blueprint in two modes — participation-driven opt-in (defau… |
| `attribution-reconciler` | Use when platform-reported conversions disagree with GA4/ecommerce, when you suspect Meta and Google are double-counting the same sales, or for a standing (monthly) reconciliation workbook that de-dups stacked credit aga… |
| `audience-belief-mapper` | Use when the user asks to "map what our buyers believe", "capture the objections we keep hearing", or "find the switching forces that move the beachhead"; produces a belief map of the beachhead — held beliefs and mental… |
| `audience-mapper` | Use when the user asks to "analyze my target audience", "build an audience profile for influencer targeting", "research a niche community", or "deep-dive a subculture before partnering with creators"; in audience mode pr… |
| `audience-segment-builder` | Use when the user asks to "build audience segments from my customer list", "make value-based / lookalike seed lists", "set up exclusion / suppression segments", or "map audiences to funnel stages across platforms"; turns… |
| `bid-strategy-planner` | Use when the user asks to "pick a bid strategy", "set a tCPA/tROAS target", or "plan the learning-phase entry"; produces a bid-strategy choice (tCPA / tROAS / max-conversions / manual CPC), the starting target math, a po… |
| `brand-language-codifier` | Use when the user asks to "codify our brand voice", "define naming rules for our products and tiers", or "write the tone-of-voice guide with banned phrases"; produces the brand-level voice canon (register, tone spectrum,… |
| `brief-generator` | Use when the user asks to "create an influencer brief" or "write a campaign brief"; produces a structured creator brief with deliverables, key messages, creative direction, timeline, disclosure rules, and compensation te… |
| `budget-optimizer` | Use when the user asks to "allocate my influencer budget", "optimize spend across tiers", or "compare budget scenarios"; produces a tier/platform/content allocation table, ROI and CPM/CPE projections, scenario comparison… |
| `budget-pacing-monitor` | Use when the user asks to "check pacing", "am I over/under-spending", "is this campaign on track to hit budget", or "why did spend spike/stall mid-flight"; returns a spend-vs-target-curve read, learning-phase status, an… |
| `campaign-architect` | Use when the user asks to "plan my paid account structure", "pick Search vs PMax", "lay out ad groups / asset groups", or "audit paid-vs-organic cannibalization"; designs campaign-type selection, ad-group/asset-group lay… |
| `campaign-planner` | Use when the user asks to "plan an influencer campaign", "build a campaign blueprint", "track or close a creator campaign", or "record a late campaign correction"; produces the plan and, when requested, a non-canonical e… |
| `category-narrative-mapper` | Use when the user asks to "map the category narrative", "tear down how competitors tell their story", or "find the language conventions in our market"; produces a category narrative map — the dominant stories and points… |
| `channel-portfolio-planner` | Use when the user asks to "pick which social channels to run", "should we be on X platform or 小红书", or "plan our organic social channel portfolio"; produces an audience/objective-first portfolio with capability/access ma… |
| `channel-registry` | Use when the user asks to register/query a social channel, record channel state, cadence, governance, voice adaptation, UGC permission, or advocacy facts; curates them through the append-only channels event stream and de… |
| `cold-outbound-sequencer` | Use when the user asks to "build a B2B cold-outbound sequence", "design reply-triage branching", "plan a domain warmup / sending throttle", or "make my outbound CAN-SPAM / opt-in compliant"; produces a multi-step outboun… |
| `community-launch-runner` | Use when the user asks to "launch on Product Hunt / Hacker News", "prepare community or directory launch submissions", or "plan the launch submission waves"; produces per-platform submission packages — a Product Hunt tag… |
| `competitor-analysis` | Use when the user asks to "analyze competitors" or "竞品分析"; benchmarks competitor keywords, content, backlinks, AI citations, and traffic share into strengths, weaknesses, and an action plan. |
| `competitor-tracker` | Use when the user asks to "track competitor influencer marketing", "see who my rivals partner with", or "benchmark my influencer program"; produces a competitor partnership roster, campaign and content-strategy breakdown… |
| `consent-registry` | Use when the user asks to "log this subscriber''s opt-in", record unsubscribes/complaints, or query lawful basis; curates pseudonymous consent facts through the append-only consent stream and applies suppression/erasure… |
| `content-amplifier` | Use when the user asks to "amplify influencer content with paid media", "set up whitelisting or Spark Ads", "decide which posts to boost", "repurpose influencer content", "turn one video into multiple ads", or "build a U… |
| `content-gap-analysis` | Use when the user asks to "find content gaps", "竞品写了什么", or "还应该写什么"; builds a competitor-relative coverage map of missing topics, keyword gaps, and editorial-calendar opportunities. |
| `content-quality-auditor` | Use when auditing content quality, E-E-A-T, or publish readiness; runs a typed 80-item CORE-EEAT profile with evidence coverage, veto checks, and a fix plan. |
| `content-writer` | Use when the user asks to "write SEO content", "draft a blog post / landing page", "update outdated content", or "fix traffic/ranking decay"; two modes — new drafts pages with keywords, headers, snippets, and evidence bo… |
| `contract-helper` | Use when the user asks to "draft an influencer contract", "review these agreement terms", or "build a partnership template"; produces a full influencer agreement framework (scope, compensation, usage rights, exclusivity,… |
| `conversion-signal-qa` | Use when the user asks to "QA my conversion tracking before launch", "check my UTMs / pixel / event firing", "set up a tracking pre-flight", or "set the dedup rule so Meta and Google stop double-counting"; builds and fix… |
| `conversion-value-mapper` | Use when the user asks to "set up conversion values so tROAS optimizes profit not orders", "map margin onto my purchase value", "build value rules for lead / phone / signup conversions", or "stop bidding to revenue when… |
| `creator-content-auditor` | Use when the user asks to "review this influencer content" or "check if this post meets brand guidelines"; runs the typed STAR pre-publish gate, scores Trust and Appeal on the deliverable, folds in the creator Suitabilit… |
| `creator-registry` | Use when the user asks "what did we pay this creator last time" or to "update the creator roster"; curates creator identity, rate, rights, exclusivity, compliance-event, and performance facts through the append-only crea… |
| `crisis-response-planner` | Use when the user asks to "build our social crisis protocol", "mentions are exploding — what do we do first", or "when do we pause the posting queue"; produces a 1-5 severity ladder with tunable Estimated trigger thresho… |
| `dark-social-attributor` | Use when the user asks to "figure out where our direct traffic really comes from", "measure dark social", "add a how-did-you-hear-about-us field", or "show social drives signups without click data"; produces a share-link… |
| `deliverability-qa` | Use when the user asks to "run a deliverability pre-flight before I send", "check my SPF/DKIM/DMARC/BIMI", "why am I landing in spam / promotions", or "score my sender reputation and list hygiene"; runs the ONE-TIME pre-… |
| `domain-authority-auditor` | Use when auditing domain authority, trust, or citation credibility; runs a peer-relative 40-item CITE profile with evidence coverage and verified manipulation/penalty veto checks. |
| `dynamic-content-personalizer` | Use when the user asks to "personalize the email", "add merge tags / dynamic content", "set up conditional blocks per segment", or "make first-name and product-recommendation fields fall back safely"; produces a merge-ta… |
| `early-access-designer` | Use when the user asks to "design an early access program", "set up a waitlist and beta stages", or "define beta graduation criteria"; produces a waitlist→concept→alpha→beta→GA stage ladder with per-stage purpose and opt… |
| `email-creative-builder` | Use when the user asks to "write the email", "draft subject lines", or "build email creative"; produces the pre-click unit — subject-line variants + preheader, body copy, one clear CTA, and a plain-text alt — message-mat… |
| `email-quality-auditor` | Use when the user asks to "audit an email program" or "is this campaign safe to send"; runs a typed 20-item SEND profile with authentication, consent, opt-out, and claim veto checks on own evidence. |
| `email-render-builder` | Use when the user asks to "build the email HTML", "make this email responsive", "fix dark-mode rendering", or "QA the email across clients"; produces the coded HTML build — a responsive table layout, dark-mode + accessib… |
| `email-sequence-designer` | Use when the user asks to "design a welcome flow", "set up an abandoned-cart sequence", "build a light re-engagement branch inside a lifecycle flow", or "plan a cold-outbound sequence"; produces general lifecycle automat… |
| `engagement-inbox-manager` | Use when the user asks to "triage our comments, DMs, and mentions", "draft replies to this thread", "can we repost this fan post", or "set up inbox SLAs and an escalation path"; produces a ranked triage queue with regist… |
| `entity-registry` | Use when the user asks to "optimize entity presence", reconcile an entity identity, or update canonical Knowledge Graph facts; audits and maintains machine-facing identity, sameAs, schema, disambiguation, and AI-recognit… |
| `fatigue-frequency-manager` | Use when the user asks to "is my ad fatiguing", "why is CTR dropping at scale", or "should I rotate creative / widen the audience"; reads frequency, CTR and CVR decay against an early-flight baseline and returns Rotate-c… |
| `fit-scorer` | Use when the user asks to "score this influencer", "rank these creators for our campaign", or "tell me which influencer is the best fit"; produces the typed STAR Suitability (S) read plus a separately labeled campaign-fi… |
| `geo-content-optimizer` | Use when the user asks to "optimize for AI citations"; improves citation readiness for ChatGPT, Perplexity, AI Overviews, Gemini, and Claude. |
| `inbox-placement-monitor` | Use when the user asks to "track where my emails are actually landing after I send", "read my seed-list inbox vs spam vs promotions results", "trend my Gmail Postmaster / Microsoft SNDS reputation", or "did placement dro… |
| `influencer-discovery` | Use when the user asks to "find influencers", "build an influencer list", or "discover creators in [niche]"; produces a multi-platform candidate pool, per-influencer evidence profiles, authenticity red-flag screening, an… |
| `keyword-research` | Use when the user asks to "find keywords", "挖词", or "搜什么词"; prioritizes search volume, keyword difficulty, intent, and topic clusters from provided or connected data. |
| `landing-experience-checker` | Use when the user asks to "pre-launch check the landing page", "run a Quality-Score preflight", or "verify ad-to-page message match before launch"; produces an ad↔page continuity report — message-match gaps, above-the-fo… |
| `landing-optimizer` | Use when the user asks to "optimize our landing page for influencer traffic", "fix our promo-code landing page", or "improve conversion from a creator campaign"; produces a message-match audit, page-structure and social-… |
| `launch-asset-packager` | Use when the user asks to "package the launch assets", "build a press kit", or "prep the store listing and go-live checklist"; produces a tier-scoped launch asset manifest with production status — a press kit spec (facts… |
| `launch-day-conductor` | Use when the user asks to "run my launch day", "build a launch day runbook / war room", or "decide CONTINUE or ROLLBACK after the push"; produces a pre-conditions gate check (launch-readiness-auditor SHIP verdict + the a… |
| `launch-feedback-synthesizer` | Use when the user asks to "triage launch feedback", "cluster reviews, comments, and board posts into themes", or "set up a you asked, we shipped loop"; produces a feedback theme digest (frequency, severity, representativ… |
| `launch-monitor` | Use when the user asks to "monitor my launch", "track our Product Hunt / Hacker News ranking", or "watch the launch window"; runs the T-0 to T+30 window watch — pre-launch instrumentation verification (UTM/event checks,… |
| `launch-readiness-auditor` | Use when the user asks to "audit our launch plan", "are we ready to launch", or evaluate launch execution/outcomes; runs one typed RAMP preflight, execution, or outcome profile without mixing time horizons. |
| `launch-registry` | Use when the user asks to "log this launch", query a launch date/embargo, record a stage transition, or update submissions/outcomes; curates launch facts through the append-only launches event stream with optimistic revi… |
| `launch-retro-analyzer` | Use when the user asks to "run a launch retro / post-mortem", "compare launch results vs targets by channel", or "decide what to keep or kill for the next launch"; produces a structured D1/W1/M1 retrospective — a per-cha… |
| `launch-tier-planner` | Use when the user asks to "plan my launch tier", "how big should this launch be", or "build a launch risk register with kill criteria"; produces a tier decision (Tier 1 flagship all-channel / Tier 2 targeted / Tier 3 cha… |
| `launch-window-planner` | Use when the user asks to "pick a launch date", "plan the launch window", or "set the embargo and lift time"; produces a candidate-window comparison table (conflict / tailwind / risk per window) built from industry-event… |
| `list-growth-designer` | Use when the user asks to "grow my email list", "design a lead magnet / signup incentive", "set up double opt-in", or "plan a referral / recommendation loop"; produces a list-growth plan — acquisition channels, lead-magn… |
| `list-hygiene-monitor` | Use when the user asks to "watch my list health over time", "flag decaying / unengaged subscribers on a schedule", "why is my open rate drifting down / bounces creeping up", or "build me a re-permission and prune worklis… |
| `list-segment-builder` | Use when the user asks to "build email segments from my list", "make engaged / lapsed / RFM segments", "set up cart-abandoner or lifecycle-stage audiences", or "build a suppression list of unsubscribes and bounces"; turn… |
| `memory-management` | Use when the user asks to "remember project context", review saved findings, initialize runtime memory, archive stale work, reconcile notes, or erase a subject; manages authorized HOT/WARM/COLD working memory across all… |
| `message-house-builder` | Use when the user asks to "build a message house", "write a PR-FAQ for our launch", or "define the launch narrative and value pillars"; derives from the positioning canvas a message house — tagline, one-liner, three valu… |
| `message-system-architect` | Use when the user asks to "author our durable brand message hierarchy", "build the brand message house that seeds the canon", or "define the main narrative, three pillars, and tagline for the whole brand"; produces the D… |
| `message-test-designer` | Use when the user asks to "test our messaging before we scale it", "design a message-market-fit panel", or "run a 5-second comprehension test on our new tagline"; produces a message-test design spec — hypothesis, panel a… |
| `momentum-planner` | Use when the user asks to "keep the launch momentum going after launch week", "plan a changelog / release-notes cadence as GTM", or "is this update worth a relaunch"; produces a T+1→T+30 momentum plan — a launch-moment c… |
| `narrative-baseline-mapper` | Use when the user asks to "map what our surfaces say today", "inventory our current messaging", or "find the gap between what we say and what we mean"; produces the narrative baseline — a surface-by-surface inventory of… |
| `narrative-cascade-planner` | Use when the user asks to "plan how our narrative lands on every surface", "write per-surface message-match specs", or "brief each creative builder from the canon"; maps the narrative-registry canon onto every flagship s… |
| `narrative-drift-monitor` | Use when the user asks to "check if our surfaces have drifted from the canon", "watch for competitor repositioning", or "define when we should reposition"; produces a drift report — self-drift per flagship surface vs the… |
| `narrative-enablement-kit` | Use when the user asks to "make everyone tell the same story", "write our elevator pitch ladder", or "build a spokesperson Q&A and approved boilerplate pack"; derives from the narrative-registry canon, message house, and… |
| `narrative-quality-auditor` | Use when the user asks to "audit our brand narrative" or "is this message on-canon"; runs separate typed TALE truth, system, or effectiveness profiles and never averages them into one composite. |
| `narrative-registry` | Use when the user asks to record/query the brand narrative canon, tagline, message hierarchy, voice/naming rules, or a canon re-version; curates complete versioned canon events through the append-only narrative stream an… |
| `narrative-resonance-monitor` | Use when the user asks to "measure how our narrative is landing", "track echo rate against our canon lexicon", or "check how AI answer engines describe our brand"; produces a resonance report — echo rate (overlap of mark… |
| `newsletter-monetization-planner` | Use when the user asks to "monetize my newsletter", "build a sponsorship rate card", or "model paid-subscription revenue"; produces a revenue model (paid tiers, ad/sponsorship inventory + CPM/flat rate card, referral/boo… |
| `offer-claims-registry` | Use when the user asks to "register this claim", "log our current offers", or "where is the proof for this figure"; curates claim wording, evidence, disclosures, terms, review dates, and live offers through the append-on… |
| `offsite-signal-analyzer` | Use when the user asks to "analyze backlinks", "analyze my off-site signals", or "track AI traffic / ChatGPT / Perplexity referrals"; profiles referring domains, anchor-text mix, toxic links, and disavow candidates (back… |
| `on-page-seo-checker` | Use when the user asks to "audit on-page SEO" or "diagnose why a single page dropped"; scores titles, meta, header structure, keyword placement, links, and images with prioritized fixes. |
| `outreach-manager` | Use when the user asks to "write influencer outreach", "follow up with a creator", "pitch a journalist, hunter, or launch partner", or "negotiate partnership terms"; produces personalized pitches, multi-touch follow-up s… |
| `page-play-builder` | Use when the user asks to "build programmatic SEO pages", "generate pages at scale", "rank on a high-authority third-party site", "borrow domain authority", "build a vs / alternative page", "do local SEO", "optimize a Go… |
| `paid-measurement-loop` | Use when the user asks to "read back" a paid campaign change, "did this ad change work", or "compare ROAS/CPA before and after"; reads ROAS/CPA against a control over a fixed readback window and returns a Promote / Keep-… |
| `participation-warmup-planner` | Use when the user asks to "plan the participation ramp before we promote", "how much account history or karma do we need in this community", or "design entry incentives and member lifecycle for our own Discord"; produces… |
| `performance-analyzer` | Use when the user asks to "analyze influencer campaign performance", "compare influencers", or "find what content worked"; produces metric scorecards vs target and benchmark, platform/influencer/content rankings, engagem… |
| `performance-monitor` | Use when the user asks to "generate an SEO report", "出月报", "set SEO alerts", or "排名掉了提醒我"; two modes — report builds multi-metric traffic/ranking/authority/content dashboards, and alert configures threshold notifications… |
| `pitch-narrative-builder` | Use when the user asks to "build our pitch deck narrative", "write a fundraising story", or "structure the sales pitch narrative"; derives from the narrative canon a company pitch/deck narrative — problem → the undeniabl… |
| `placement-exclusion-manager` | Use when the user asks to "build my brand-safety exclusion lists", "set placement / topic / content exclusions before launch", "add network and audience exclusions", or "prep the A1 brand-safety evidence for the auditor"… |
| `platform-norm-profiler` | Use when the user asks to "build the norm card for this platform", "what are the char limits and visible-fold cutoffs here", "is the LinkedIn link-in-first-comment thing documented or folklore", or "which of our platform… |
| `positioning-mapper` | Use when the user asks to "map our positioning", "name our competitive alternatives", or "pick a beachhead segment for the launch"; produces a Dunford-style positioning canvas — named competitive alternatives (including… |
| `positioning-truth-tracer` | Use when the user asks to "check our positioning against what we can actually ship", "trace which differentiators we can defend", or "reconcile the positioning canvas with the claims ledger"; reconciles the reused positi… |
| `preference-frequency-manager` | Use when the user asks to "build a preference center", "set up a frequency opt-down ladder", "give people a step-down instead of unsubscribe", or "design a topic/cadence preference page"; produces a preference-center fie… |
| `press-media-relations` | Use when the user asks to "build a media list for my launch", "write a launch press release", or "pitch press under embargo"; produces a three-tier media and analyst list (Tier 1 exclusive candidates, Tier 2 vertical pre… |
| `pricing-packaging-planner` | Use when the user asks to "plan launch pricing", "design pricing tiers / packaging", or "set up a launch discount / early-bird offer"; produces a launch pricing and packaging plan — tier structure and naming, a value-to-… |
| `product-feed-optimizer` | Use when the user asks to "optimize my Shopping feed", "fix product disapprovals", "improve product titles/attributes", or "build feed-driven PMax asset groups"; audits and rewrites the Shopping/Performance Max product f… |
| `proof-point-packager` | Use when the user asks to "package our proof points", "build reusable stat cards and case snippets", or "put proof where each pillar makes its claim"; turns claims-ledger-approved proofs into reusable proof modules — sta… |
| `rank-tracker` | Use when the user asks to "track rankings" or "查排名"; measures keyword and SERP-position deltas over time from provided exports or connected tools, including AI-response checks. |
| `reactivation-specialist` | Use when the user asks to "build a win-back campaign", "re-engage lapsed subscribers", "run a re-permission / re-consent sweep", or "sunset my dead list"; produces a closed-loop reactivation program — a lapsed-cohort def… |
| `report-generator` | Use when the user asks to "create a campaign report", "build an executive summary", or "deliver client results"; produces audience-tailored influencer marketing reports (executive, client, internal team) with data tables… |
| `roi-calculator` | Use when the user asks to "calculate influencer ROI", "prove campaign value", or "what was our ROAS"; produces direct ROI/ROAS, earned media value, attribution-modeled revenue, LTV-based ROI, and a stakeholder-ready summ… |
| `sales-enablement-kit` | Use when the user asks to "build battle cards", "prep the sales team for launch", or "write the internal launch FAQ"; produces the internal enablement kit for a sales-led launch — battle cards vs each named alternative (… |
| `search-term-miner` | Use when the user asks to "mine my search terms", "find new keywords from converting queries", "build a negative-keyword list", or "cut wasted paid spend"; harvests converting queries into new keywords/ad-groups, builds… |
| `send-experiment-designer` | Use when the user asks to "design an email A/B test", "set up a multivariate subject/CTA test", "run a send-time test", "build a hold-out group", or "is this email result statistically and practically material?"; produce… |
| `serp-analysis` | Use when the user asks to "analyze the SERP" or "SERP分析"; maps SERP features, layout, ranking factors, search intent, AI Overviews, and snippet opportunities for a query. |
| `serp-markup-builder` | Use when the user asks to "optimize meta tags", "write title tags / meta descriptions", "add Open Graph or Twitter cards", or "generate schema / JSON-LD" for FAQ, HowTo, Article, Product, or LocalBusiness rich-result can… |
| `share-of-voice-tracker` | Use when the user asks to "track our share of voice", "what share of the conversation do we own vs competitors", or "trend our SOV this quarter"; computes SOV% = brand mentions ÷ (brand + competitor panel mentions) per p… |
| `short-video-scripter` | Use when the user asks to "script this short video", "write a TikTok / Reels / Shorts script", "给这条抖音或视频号视频写脚本", or "fix the hook — viewers drop off in the first seconds"; produces timestamped beat-sheet scripts on the r… |
| `site-structure-optimizer` | Use when the user asks to "plan my site structure", "design the page hierarchy / navigation / URL taxonomy", "fix internal linking", or "find orphan pages"; runs two modes — architecture (hierarchy, nav, URL patterns, hu… |
| `social-calendar-builder` | Use when the user asks to "build our social posting calendar", "set weekly slots and queue depth per channel", or "plan the evergreen recycle rotation"; produces the always-on brand calendar — pillar allocation with hero… |
| `social-creative-builder` | Use when the user asks to "turn this idea into posts for every platform", "write the X thread / LinkedIn post / 小红书 note", or "spec the carousel slides"; turns one idea into N platform-native ready-to-paste packages — po… |
| `social-measurement-loop` | Use when the user asks to "run the weekly social readout", "which denominator does our engagement rate use", or "which posts won this week and what changes next cycle"; produces the organic-social metric dictionary (ever… |
| `social-pulse-monitor` | Use when the user asks to "monitor brand mentions", "set up social listening", "did anything spike about us this week", or "watch these accounts for buying triggers"; runs always-on keyless listening — a versioned listen… |
| `social-quality-auditor` | Use when the user asks to "audit our social presence" or "is this batch safe to publish"; runs either the typed ECHO asset gate or a separate program-maturity profile, with channel-truth, claim, disclosure, manipulation,… |
| `social-selling-planner` | Use when the user asks to "set up my founder social-selling routine", "build a daily engagement block for target accounts", or "turn funding / hiring signals into selling plays"; produces the founder/seller daily operati… |
| `story-bank-builder` | Use when the user asks to "build a story bank", "collect our origin and customer stories", or "assemble reusable proof stories for the message"; assembles reusable narrative units — origin, founder, customer, transformat… |
| `strategic-narrative-designer` | Use when the user asks to "design our change narrative", "build the old-world-to-new-game story arc", or "frame the shift our category is undergoing"; produces a Raskin-style strategic narrative arc — old world → the und… |
| `subject-line-lab` | Use when the user asks to "generate subject line variants", "pre-score my subject lines", or "will this subject get truncated / trigger spam filters"; produces a labeled subject + preheader variant set and a per-variant… |
| `technical-seo-checker` | Use when the user asks to "check technical SEO"; audits crawlability, indexing, Core Web Vitals, robots.txt, sitemaps, canonicals, redirects, and migrations. |
| `trend-spotter` | Use when the user asks to "find trending topics", "what trends should my brand jump on", or "time a campaign around a cultural moment"; produces a ranked trend report with brand-fit scores, format calls (rising/peak/decl… |
| `voice-dossier-builder` | Use when the user asks to "codify how our founder sounds", "build a founder voice dossier", or "set our content pillars"; runs an 80%-extraction interview over the user''s OWN posts, emails, and decks (never competitor s… |

## ⑥ GEO / AI 搜索

让 ChatGPT、Perplexity、AI Overviews 引用你

### [GEO 优先的 AI 搜索优化（geo-seo-claude）](collections/geo-seo-zubair/README.md)

GEO 星最多的 skill：AI 引用度打分、品牌提及、AI 爬虫检查、llms.txt 生成、各 AI 平台优化、出提案报告。 · [上游仓库](https://github.com/zubair-trabzada/geo-seo-claude) · MIT

| Skill | 作用 |
|---|---|
| `geo` | GEO-first SEO analysis tool. Optimizes websites for AI-powered search engines (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews) while maintaining traditional SEO foundations. |
| `geo-audit` | Full website GEO+SEO audit with parallel subagent delegation. |
| `geo-brand-mentions` | Brand mention and authority scanner for AI visibility. |
| `geo-citability` | AI citability scoring and optimization. |
| `geo-compare` | Monthly delta tracking and progress reporting for GEO clients. |
| `geo-content` | Content quality and E-E-A-T assessment for AI citability — evaluate experience, expertise, authoritativeness, trustworthiness, and content structure |
| `geo-crawlers` | AI crawler access analysis. Checks robots.txt, meta tags, and HTTP headers to determine which AI crawlers can access the site. |
| `geo-llmstxt` | Analyzes and generates llms.txt files -- the emerging standard for helping AI systems understand website structure and content. |
| `geo-platform-optimizer` | Platform-specific AI search optimization — audit and optimize for Google AI Overviews, ChatGPT, Perplexity, Gemini, and Bing Copilot individually |
| `geo-proposal` | Auto-generate a professional, client-ready GEO service proposal from audit data. |
| `geo-prospect` | CRM-lite for managing GEO agency prospects and clients. |
| `geo-report` | Generate a professional, client-facing GEO report combining all audit results into a single deliverable with scores, findings, and prioritized actions |
| `geo-report-pdf` | Generate a professional PDF report from a GEO audit using pandoc + Chrome headless. |
| `geo-schema` | Schema.org structured data audit and generation optimized for AI discoverability — detect, validate, and generate JSON-LD markup |
| `geo-technical` | Technical SEO audit with GEO-specific checks — crawlability, indexability, security, performance, SSR, and AI crawler access |
| `geo-update` | Pull the latest GEO-SEO skill updates from the upstream repository. |

### [GEO 内容优化（中文）](collections/geo-content-optimizer-skill/README.md)

中文 GEO 方法论 skill：让内容更容易被 ChatGPT、Perplexity 引用，带内容优化和 GEO 检查。 · [上游仓库](https://github.com/liangdabiao/GEO-Content-Optimizer-Skill) · MIT

| Skill | 作用 |
|---|---|
| `geo` | 完整的 GEO（生成式引擎优化）服务流水线：给一个产品官网 URL 和介绍材料， 做站点诊断与 AI 答案采样、生成带验收标准的执行工单、产出可直接部署的资产 （llms.txt / JSON-LD / 定义块 / FAQ / 内容大纲与初稿）、自动验收工单是否闭环、 并打包成可直接发给客户的交付物。可按周期复跑，做长期 GEO 运营与月报。 |
| `geo-content-optimizer` | AI 驱动的网页内容优化分析工具。输入 URL，自动抓取页面标题，通过 Google 搜索进行查询扩展， 获取 Google AI 概览，对比有机搜索覆盖与 AI 生成概览，生成中文优化建议报告。 |
| `geo-optimizer` | GEO (Generative Engine Optimization) 全流程优化工具。帮助品牌内容被 ChatGPT、Perplexity、Gemini 等 AI 搜索引擎引用。 |

### [eGEO 生成式搜索优化工具包（eGEOagents）](collections/egeoagents/README.md)

GEO/AEO 工具包：内容打分、Schema 生成、竞品分析、循环优化。 · [上游仓库](https://github.com/mverab/eGEOagents) · MIT

| Skill | 作用 |
|---|---|
| `competitive-analysis` | Analyze AI-search competitors for a query and recommend ranking strategy. |
| `content-scoring` | Score content against the 10 GEO criteria with evidence and prioritized fixes. |
| `geo-loop` | Run one bounded eGEOagents loop iteration over a workspace domain - read the charter and fresh collector data, do ONE unit of work, write substrate artifacts, append one Timeline entry and one LOG line. |
| `schema-generator` | Generate JSON-LD schema markup for pages and content types with an implementation checklist. |
| `validation-doctor` | Check Brave Search and Chrome DevTools MCP availability and provide exact setup snippets. |

### [AEO.js 网站 AI 可读性工具](collections/aeo-js/README.md)

让网站被 ChatGPT、Claude、Perplexity 读懂：检查并生成 llms.txt 等文件。 · [上游仓库](https://github.com/rubenmarcus/aeo.js) · MIT

| Skill | 作用 |
|---|---|
| `aeo` | Make a website discoverable by AI answer engines (ChatGPT, Claude, Perplexity, Gemini). |

### [AI 可见度体检（orangeo-ai-visibility-skill）](collections/orangeo-ai-visibility-skill/README.md)

AI 可见度体检：robots.txt、llms.txt、Schema、引用信号逐项检查。 · [上游仓库](https://github.com/OranAi-Ltd/orangeo-ai-visibility-skill) · MIT

| Skill | 作用 |
|---|---|
| `orangeo-ai-visibility-skill` | Audit brand AI visibility readiness and prepare OranGEO-style GEO, AEO, LLM SEO, and AI search optimization action plans. |

### [SEO+GEO 打分审计（ultimate-seo-geo）](collections/ultimate-seo-geo/README.md)

SEO+GEO 打分审计，覆盖 AI Overviews 等 AI 搜索可见度。 · [上游仓库](https://github.com/mykpono/ultimate-seo-geo) · MIT

| Skill | 作用 |
|---|---|
| `ultimate-seo-geo` | Audits and optimizes websites for search engine visibility (SEO) and AI search citation (GEO, also called AEO or answer engine optimization), covering technical health, E-E-A-T content scoring, domain authority, structur… |

### [GEO 与知识图谱技能（geo-seo-skills）](collections/geo-seo-skills/README.md)

11 个 GEO/AEO skill：实体差距、llms.txt 校验、AI 爬虫审计、GA4 里的 ChatGPT 流量、Reddit AI 可见度。 · [上游仓库](https://github.com/zhuyansen/geo-seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `aeo-answer-index` | Build a reproducible monthly AI Answer Index across ChatGPT, Perplexity, Gemini, and Claude. |
| `ga4-chatgpt-ai-traffic` | Set up accurate organic ChatGPT, Perplexity, Claude, Gemini, and Copilot referral tracking in GA4 via custom Channel Groups, Explorations, and BigQuery SQL—excluding paid traffic and vanity pageviews. |
| `geo-entity-gap-audit` | Audit a brand or founder's Knowledge Graph footprint, Schema.org @id graph, disambiguation risks, and off-site co-citation gaps. |
| `gsc-genai-branded-halo` | Measure AI search attribution without vanity metrics by combining Google Search Console native brandedClassification, the Search Console Generative AI performance report, and GA4 AI referral channel groups. |
| `llms-txt-validator` | Generate and validate a spec-compliant /llms.txt index, /llms-full.txt archive, RFC 8288 discovery headers, and clean Markdown (.md) twins for LLM retrieval and coding agents. |
| `reddit-ai-visibility-playbook` | Execute a rule-respecting, non-spammy Reddit co-citation strategy to increase brand mentions in ChatGPT, Perplexity, and Google AI Overviews using verifiable buyer evidence and high-ranking thread discovery. |
| `robots-ai-crawler-audit` | Audit robots.txt and edge WAF behavior across all major AI search and training user-agents. |
| `schema-org-graph-builder` | Generate and audit interconnected Schema.org @graph JSON-LD blocks using stable @id references across WebSite, Organization, Person, Article, SoftwareApplication, and Dataset pages. |
| `seo-content-factory-audit` | Run a disciplined, file-based SEO & GEO content factory with deterministic CSV handoffs (brief.md -> inventory.csv -> technical.csv -> plan.csv -> links.csv), anti-cannibalization KEEP/IMPROVE/MERGE/CREATE/CUT/FROZEN_HOL… |
| `seo-image-chisel` | Audit and upgrade technical blog posts and landing pages for maximum information gain per token (Content Chisel) and strict image SEO hygiene (real screenshots, deterministic SVG charts, <=220KB WebP, no image layout shi… |
| `technical-seo-crawl-budget` | Run an engineering-grade technical SEO and crawl-budget audit on Next.js, Astro, or programmatic SaaS sites. |

### [国内 AI 引擎 GEO 优化（china-geo-optimizer）](collections/china-geo-optimizer/README.md)

针对国内 AI（Kimi、豆包、DeepSeek、文心、通义）的 GEO 优化 skill。 · [上游仓库](https://github.com/esncy/china-geo-optimizer) · MIT

| Skill | 作用 |
|---|---|
| `china-geo-optimizer` | 中国AI引擎GEO优化 / Chinese AI GEO Optimizer v1.0。优化内容以被中国AI引擎引用：Kimi、豆包、DeepSeek、文心一言、通义千问、智谱AI、讯飞星火、腾讯混元、天工AI、秘塔AI搜索、知乎直答、百度AI搜索、360AI搜索、夸克AI、微信搜一搜AI、腾讯元宝、字节小悟空、百川AI、海螺AI、万知AI、开搜AI、问小白等。适用场景：(1) 让品牌/产品在中国AI搜索中被引用 (2) 优化公众号/知… |

### [AEO 答案引擎优化技能（aeo-skills）](collections/aeo-skills/README.md)

23 个 AEO（答案引擎优化）skill：AI Overview 模拟、引用差距、竞品监控、实体。 · [上游仓库](https://github.com/psyduckler/aeo-skills) · MIT

| Skill | 作用 |
|---|---|
| `aeo-ai-overview-simulator` | Simulate Google AI Overviews by running prompts through Gemini 3 Flash with Google Search grounding. |
| `aeo-analytics-free` | Track AI visibility — measure whether a brand is mentioned and cited by AI assistants (Gemini, ChatGPT, Perplexity) for target prompts. |
| `aeo-baseline` | Take an atomic AI visibility baseline for a brand. |
| `aeo-cannibalization-detector` | Detect when a brand's own pages compete against each other for the same AI prompt citations. |
| `aeo-citation-gap-finder` | Compare what different AI models cite for the same prompts. |
| `aeo-competitor-monitor` | Track competitor citations in AI Overviews over time. |
| `aeo-content-free` | Create or refresh AEO-optimized content that gets cited by AI assistants (Gemini, ChatGPT, Perplexity) using only free tools. |
| `aeo-entity-extractor` | Extract the specific entities (brands, people, statistics, tools, URLs) that Gemini mentions in its grounded responses for a given prompt. |
| `aeo-freshness-decay-tracker` | Monitor how citation rates change as content ages. |
| `aeo-grounding-query-mapper` | Map the exact search queries Gemini 3 Flash fires when answering prompts. |
| `aeo-init` | Initialize an AEO workspace by writing aeo.config.json — the workspace configuration file that every other v2 skill (aeo-baseline, aeo-track, aeo-report, aeo-optimize) reads. |
| `aeo-multi-prompt-strategy` | Find pages that win across multiple prompts — authority hubs that enter the recurring retrieval set for many query patterns at once. |
| `aeo-optimize` | Turn an AEO visibility baseline into a concrete content work queue. |
| `aeo-pack-ai-tools` | Curated prompt pack for AI tool brands tracking their visibility in AI answer engines. |
| `aeo-pack-b2b-saas` | Curated prompt pack for B2B SaaS AEO visibility tracking. |
| `aeo-pack-local-services` | Curated prompt pack for local service businesses (plumbers, dentists, lawyers, mechanics, restaurants, contractors, etc.) tracking AEO visibility. |
| `aeo-prompt-frequency-analyzer` | Analyze what search queries Gemini uses when answering a prompt, by running it multiple times with Google Search grounding and reporting frequency distribution. |
| `aeo-prompt-question-finder` | Find question-based Google Autocomplete suggestions for any topic. |
| `aeo-prompt-research-free` | Discover which AI prompts and topics matter for a brand's Answer Engine Optimization (AEO) using only free tools. |
| `aeo-report` | Read accumulated aeo-baseline evidence files and produce a visibility trend report. |
| `aeo-schema` | Analyze web pages and generate structured data (JSON-LD) optimized for AI citation. |
| `aeo-source-authority-profiler` | Analyze WHY certain sources get cited by Gemini over others. |
| `aeo-track` | Schedule recurring aeo-baseline runs without standing up Airflow, cron-monitor, or any external service. |

### [OpenClaw SEO/AEO 技能包（openclaw-seo-aeo-skills）](collections/openclaw-seo-aeo-skills/README.md)

OpenClaw 用的 14 个 SEO/AEO skill：网站健康、从 Reddit/Quora 挖长尾问题、月报。 · [上游仓库](https://github.com/jrr996shujin-png/openclaw-seo-aeo-skills) · MIT

| Skill | 作用 |
|---|---|
| `aeo-content-strategy` | AEO/GEO content strategy skill that combines Reddit and Quora monitoring, long-tail question mining, and content topic recommendations into one actionable report. |
| `seo-aeo-diagnostics` | 网站 SEO/AEO 基础诊断技能。当用户要求对网站做 SEO 基础诊断、技术审计、AEO 可访问性检查、或想了解网站在搜索引擎和 AI 引擎面前的健康状况时，使用此技能。即使用户只是说'帮我看看这个网站有什么问题'或'检查一下我的网站'，也应触发。此技能编排 7 个子模块执行完整诊断：技术基础、搜索引擎可访问性、结构化数据、内容结构、多媒体可访问性、内容质量信号、站内架构。 |
| `seo-competitive-intel` | 品牌 vs 竞品 SEO/AEO 竞争情报监测系统。将关键词排名追踪、内容表现分析、竞品内容监测、月度汇总报告整合为一个 composition skill。当用户提到'关键词排名''竞品监测''内容表现''排名掉了''竞品发了什么新文章''月度 SEO 报告''流量下降了''帮我看看我们的 SEO 状况''跟竞品比一下''生成本月报告'时触发。数据源：SEMrush API + Google Search Console API +… |
| `seo-competitor-content` | 竞品内容监测子模块。每周扫描竞品网站的新发布内容（Blog、Docs、Learning、Updates、Help Center），追踪竞品文章排名趋势和估算流量，对排名上升的文章做深度分析。当用户提到'竞品发了什么新东西''竞品的博客''对手最近在做什么内容''竞品排名上升了'时触发。数据源：SEMrush API + web_fetch。 |
| `seo-content-performance` | 品牌内容表现追踪子模块。每周追踪品牌网站每篇文章的排名、流量、用户行为数据，自动标记流量持续下降的衰退内容，生成更新提醒。当用户提到'文章表现怎么样''哪篇文章流量掉了''需要更新的内容''内容衰退''上周发的文章怎么样了'时触发。数据源：Google Search Console API + Google Analytics API + SEMrush API。 |
| `seo-content-quality-signals` | 内容质量信号诊断子模块。检查页面的作者信息（E-E-A-T 信号）、发布/更新日期、页面内容字数和可读性。当用户提到"内容质量""E-E-A-T""作者权威性""内容新鲜度""可读性分析"时触发。这些信号在 AI 引擎选择引用来源时权重越来越高。 |
| `seo-content-structure` | 内容结构诊断子模块。检查页面的 Meta 标签（title/description）质量、H1-H4 标题层级、列表独立性、结构化表格、FAQ 格式。当用户提到"标题标签""meta description""内容结构""heading 层级""FAQ 优化"时触发。这些检查直接影响 AI 引擎对页面内容的解析和引用能力。 |
| `seo-keyword-ranking` | 关键词监测与排名追踪子模块。追踪品牌和竞品在目标关键词上的 Google 和 Bing 排名变化，按类别分组管理关键词，排名大幅下滑时自动报警。当用户提到'排名掉了''关键词排名''竞品排在哪''加个新关键词''哪些词我们还没覆盖'时触发。数据源：SEMrush API + Google Search Console API。 |
| `seo-monthly-report` | 月度 SEO 竞争情报汇总报告子模块。汇总当月的关键词排名、内容表现、竞品动态数据，生成 React 交互看板，包含月环比对比和行动建议清单。当用户提到'生成月度报告''本月 SEO 总结''出报告''月度看板'时触发。输出格式为 React 交互看板（.jsx 文件）。 |
| `seo-multimedia-accessibility` | 多媒体可访问性诊断子模块。检查图片 alt 文本覆盖率和质量、视频转录文字/字幕可用性。当用户提到"图片 SEO""alt 标签""视频 SEO""无障碍访问""图片替代文字"时触发。这直接影响 AI 引擎对多媒体内容的理解能力。 |
| `seo-search-accessibility` | 搜索引擎可访问性诊断子模块。检查网站对搜索引擎爬虫和 AI 引擎（GPTBot、Bingbot、Googlebot）的可访问性，包括 Robots.txt 配置、XML Sitemap、HTML vs JS 渲染方式、Canonical 标签设置。当用户提到"爬虫抓不到""robots.txt""sitemap""网站没被收录""AI 搜索找不到我的网站"时触发。 |
| `seo-site-architecture` | 站内架构诊断子模块。检查网站的内部链接健康度和核心页面点击深度。当用户提到"内部链接""网站架构""页面深度""链接结构""孤岛页面""导航结构"时触发。良好的站内架构帮助搜索引擎和 AI 引擎高效地发现和理解网站全部内容。 |
| `seo-structured-data` | 结构化数据诊断子模块。检查网站的 Schema Markup（Organization、Article、FAQ 等）、Open Graph 标签、Twitter Card 标签、hreflang 多语言标签。当用户提到"结构化数据""schema""rich snippet""社交分享卡片""og 标签""多语言 SEO"时触发。 |
| `seo-technical-foundation` | SEO/AEO 技术基础诊断子模块。检查网站的技术健康状况，包括死链扫描、页面加载速度分析、移动端适配检测、HTTPS 安全配置。当用户提到"网站打不开""页面很慢""手机上显示不对""SSL 证书"或任何技术层面的网站问题时触发。也可作为完整诊断流程的第一个子模块被编排器调用。 |

## ⑦ 搜索数据与排名监测

接 Search Console、Ahrefs、Semrush 看数据找机会

### [DataForSEO 官方 MCP（mcp-server-typescript）](collections/dataforseo-mcp-skill/README.md)

DataForSEO 官方 MCP：关键词、SERP、外链、站内审计数据，按量计费，便宜。 · [上游仓库](https://github.com/dataforseo/mcp-server-typescript) · Apache-2.0

| Skill | 作用 |
|---|---|
| `dataforseo-mcp-server` | Run DataForSEO API tasks via the CLI in a shell (docs index, docs search, request). |

### [SE Ranking 官方 SEO 技能（seo-skills）](collections/seranking-seo-skills/README.md)

SE Ranking 官方 33 个 skill：内容 brief、AI 搜索占有率、本地 GMB、SEO+广告、代理商提案。 · [上游仓库](https://github.com/seranking/seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `ai-search-gaps-to-social-campaign` | Find the AI-search prompts and topics where a brand is invisible (or losing to competitors) in SE Ranking, then turn those gaps into a social campaign in Planable and set up before/after tracking. |
| `client-onboarding-proposal` | Build a data-backed client onboarding proposal for an agency starting a new engagement, combining an SE Ranking SEO + AI-search audit with a Planable analysis of the client's current social performance. |
| `local-gmb-visibility` | Build and track local search visibility with SE Ranking city-level rank tracking and turn it into local social content in Planable, including Google Business Profile posts. |
| `seo-ads` | Paid-search competitive landscape for a domain or keyword. |
| `seo-agency-landing-page` | Generate a demand-gen landing page for an SEO agency, complete with pain-point hook, proof, a free-audit lead magnet flow, and CTAs tuned for cold traffic. |
| `seo-ai-search-share-of-voice` | Measure AI Search share of voice for a target domain versus competitors across ChatGPT, Perplexity, Gemini, Google AI Overview, and AI Mode. |
| `seo-ai-social-report` | Generate one unified performance report that brings together SEO rankings, AI-search visibility (SE Ranking) and social engagement (Planable) — delivered as a short text summary in chat plus a self-contained interactive… |
| `seo-api` | SE Ranking API integration architect. |
| `seo-backlink-gap` | Find referring domains that link to multiple competitors but not to your site, then enrich with authority, anchor samples, and outreach angle per row. |
| `seo-backlinks-profile` | Full backlink profile for a domain — referring domains, anchor text distribution, authority distribution, IP and subnet diversity, growth/decay trend, toxic-candidate flagging. |
| `seo-competitor-gap-analysis` | Compare a target domain to its top organic competitors and surface keywords the competitors rank for that the target does not, filtered by intent, volume, and difficulty. |
| `seo-competitor-pages` | Generate SEO-optimized "X vs Y" comparison and "alternatives to X" landing pages targeting comparative-intent keywords. |
| `seo-content-audit` | E-E-A-T + CITE quality audit for an EXISTING piece of content. |
| `seo-content-brief` | Generate a writer-ready SEO content brief from a target domain and topic. |
| `seo-drift` | Capture an SEO baseline snapshot for a domain or URL, then on later runs compare the current state and surface regressions. |
| `seo-firecrawl` | Ad-hoc web scraping, site mapping, and full-site crawling via Firecrawl MCP. |
| `seo-gaps-to-social-campaign` | Turn SE Ranking search-opportunity insights into a ready-to-publish social campaign in Planable. |
| `seo-geo` | URL-level Generative Engine Optimization (GEO) analysis. |
| `seo-google` | Direct access to Google's own SEO data via Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX field data with 25-week history, Indexing API v3, GA4 organic traffic, YouTube video sea… |
| `seo-hreflang` | Hreflang and international SEO audit for multi-language and multi-region sites. |
| `seo-images` | Image SEO audit for a URL or domain. |
| `seo-keyword-cluster` | Build a content cluster plan from seed keywords — intent-grouped clusters, pillar+spokes architecture with H1/H2 suggestions per spoke, prioritised build order, and an internal-linking map. |
| `seo-keyword-niche` | Mine longtail keywords + question keywords for a topic at scale to surface niche content opportunities. |
| `seo-local` | Local SEO audit for brick-and-mortar, service-area, and multi-location businesses. |
| `seo-page` | URL-level SEO intelligence — which keywords this page ranks for, traffic captured, position history, SERP context, and AI Search citation status. |
| `seo-plan` | Build a phased SEO roadmap for a domain — quarter-by-quarter, tied to the site's competitive position, content gaps, technical debt, and AI Search readiness. |
| `seo-schema` | Detect existing JSON-LD structured data on a page, validate against Google's rich-result requirements, and generate missing schema markup (Article, Product, LocalBusiness, FAQPage, BreadcrumbList). |
| `seo-sitemap` | Pull a domain's XML sitemap (and sitemap-of-sitemaps), then compare against the most recent SE Ranking website audit. |
| `seo-subdomain` | Subdomain ownership map for a domain. |
| `seo-sxo` | Diagnose why a page is not ranking by reading the SERP backwards. |
| `seo-technical-audit` | Focused one-shot technical SEO audit for a domain. |
| `site-audit-to-social-distribution` | Find weak pages, technical issues, and content gaps in SE Ranking, then coordinate the fix end-to-end in Planable — drafting the rewritten page copy in a Universal content page for feedback and approval, and scheduling t… |

### [DataForSEO 关键词与外链分析（dataforseo-claude）](collections/dataforseo-zubair/README.md)

基于 DataForSEO 数据的 13 个 skill + 5 个子 agent：关键词、外链、排名、竞品、内容差距、出报告。 · [上游仓库](https://github.com/zubair-trabzada/dataforseo-claude) · MIT

| Skill | 作用 |
|---|---|
| `seo` | Full SEO toolkit for Claude Code, powered by the DataForSEO API. |
| `seo-audit` | Full SEO audit powered by the DataForSEO API. |
| `seo-backlinks` | Backlink profile audit via the DataForSEO Backlinks API. |
| `seo-compare` | Head-to-head SEO comparison of two domains powered by the DataForSEO API. |
| `seo-competitors` | Identify true SEO competitors and quantify the gap, powered by the DataForSEO Labs API. |
| `seo-content` | Content topical authority and gap analysis powered by the DataForSEO Labs API. |
| `seo-content-gap` | Find keywords competitors rank for that you don't, via the DataForSEO Labs domain_intersection endpoint. |
| `seo-email` | Draft a personalized cold email to a prospect based on the SEO audit findings. |
| `seo-keywords` | Keyword research and opportunity scoring via the DataForSEO Keywords Data and Labs APIs. |
| `seo-prospect` | Find local-business SEO prospects in a single command. |
| `seo-quick` | 60-second SEO snapshot powered by the DataForSEO API. |
| `seo-rankings` | On-demand rank checking via the DataForSEO SERP API. |
| `seo-report` | Generate a markdown SEO report deliverable from a saved DataForSEO-powered audit. |
| `seo-report-pdf` | Generate a professional, client-ready PDF SEO report from a saved DataForSEO-powered audit. |
| `seo-technical` | Technical SEO site audit via the DataForSEO On-Page API. |
| `seo-watchlist` | Track multiple domains and keywords across runs using the DataForSEO SERP API. |

### [本地 SEO 技能包（localseoskills）](collections/localseoskills/README.md)

40 个本地 SEO skill：Google 商家资料优化、Bing Places、Apple 商家、本地 AI 搜索。 · [上游仓库](https://github.com/garrettjsmith/localseoskills) · MIT

| Skill | 作用 |
|---|---|
| `ahrefs-tool` | When the user wants backlink analysis, link gap analysis, competitor link profiles, referring domain data, or link building research. |
| `ai-local-search` | When the user wants to optimize for AI-powered local search results including Google AI Overviews, AI Mode, ChatGPT, Gemini, Perplexity, or Grok. |
| `apple-business-connect` | When the user wants to optimize their Apple Maps listing, set up Apple Business Connect, or improve visibility in Apple's ecosystem. |
| `bing-places` | When the user wants to optimize their Bing Maps listing, set up Bing Places for Business, or improve visibility in Microsoft's search ecosystem. |
| `brief` | Manages persistent work state (briefs) for local SEO engagements. |
| `brightlocal-tool` | When the user wants citation audits, citation building, review monitoring across platforms, GBP audit scoring, or white-label local SEO reports. |
| `client-deliverables` | When the user needs to create a client-facing document such as an SEO audit, proposal, scope of work, competitive analysis report, onboarding document, or market intelligence report. |
| `dataforseo-tool` | When the user needs bulk SERP data, local pack data at scale, keyword volumes for hundreds of terms at once, Google Maps business data programmatically, or is building custom local SEO tools/dashboards. |
| `dispatch` | Quick-reference for which skills to load together based on what the user is asking. |
| `gbp-api-automation` | When the user wants to programmatically manage Google Business Profiles at scale via API, automate GBP updates, build GBP management tools, or integrate GBP data into their systems. |
| `gbp-optimization` | When the user wants to set up, optimize, or manage a Google Business Profile, or improve visibility in Google's local map pack. |
| `gbp-posts` | When the user wants to create, schedule, or optimize Google Business Profile posts. |
| `gbp-suspension-recovery` | When the user's Google Business Profile has been suspended, disabled, or is under review. |
| `geogrid-analysis` | When the user wants to analyze local ranking data using geogrid scans, interpret map pack rankings across a geographic area, or understand ARP/ATRP/SoLV metrics. |
| `google-analytics-tool` | When the user wants traffic data, conversion tracking, user behavior on location pages, GBP traffic attribution, or geographic traffic patterns. |
| `google-search-console-tool` | When the user wants to know what queries drive traffic to their site, which pages are indexed, click-through rates, organic search performance, or technical indexing issues. |
| `local-citations` | When the user wants to build citations, fix NAP inconsistencies, manage business directory listings, or audit citation presence. |
| `local-competitor-analysis` | When the user wants to analyze local search competitors, benchmark against map pack rivals, or understand why competitors outrank them. |
| `local-content-briefs` | Generate complete semantic content briefs for local SEO content — location pages, service pages, blog posts, FAQ content, and pillar pages. |
| `local-content-strategy` | Build a complete local content strategy from keyword research output. |
| `local-falcon-tool` | When the user wants to run a geogrid scan, check existing scan reports, track ranking trends over time, monitor GBP changes via Falcon Guard, or analyze reviews. |
| `local-keyword-research` | When the user wants to research keywords for a local business, find local search opportunities, build a keyword map for location pages, or understand local search intent. |
| `local-landing-pages` | When the user wants to create location pages, service-area pages, city pages, or locally-relevant content for SEO. |
| `local-link-building` | When the user wants to build local backlinks, earn links from community organizations, or develop a local link building strategy. |
| `local-markets` | Country-specific local SEO facts for businesses outside the United States. |
| `local-ppc-ads` | When the user wants to run geographically targeted Google Ads (PPC) campaigns for a local business. |
| `local-reporting` | When the user wants to create local SEO reports, track local ranking performance, set up reporting dashboards, or communicate results to clients. |
| `local-schema` | When the user wants to implement LocalBusiness structured data, location schema, or local-specific JSON-LD markup. |
| `local-search-ads` | When the user wants to run ads that appear inside the Google Maps local pack / map pack results. |
| `local-seo-audit` | When the user wants to audit, review, or diagnose a business's local search presence. |
| `localseodata-tool` | When the user wants to pull local SEO data — SERP results, local pack rankings, business profile data, reviews, citations, audits, geogrid scans, keyword research, AI visibility, competitor analysis, or any local search… |
| `lsa-ads` | When the user wants help with Google Local Services Ads (LSAs), the pay-per-lead ad format with the Google Verified badge. |
| `lsa-spy-tool` | When the user wants to check Local Services Ads rankings, see who's ranking in LSA results, monitor LSA competitive landscape, or track LSA ranking changes. |
| `multi-location-seo` | When the user manages SEO across multiple business locations (10-500+). |
| `review-management` | When the user wants to generate more reviews, respond to reviews, build a review strategy, or manage online reputation. |
| `screaming-frog-tool` | When the user wants a technical site audit, crawl data analysis, location page quality checks, duplicate content detection, schema validation at scale, or internal linking analysis. |
| `semrush-tool` | When the user wants keyword research with search volume, competitive keyword analysis, site audit data, position tracking, or competitor organic analysis. |
| `serpapi-tool` | When the user wants to check live SERP results for a keyword, see what's in the local pack right now, check People Also Ask, see AI Overviews, verify SERP features, or do a quick spot-check of local search results. |
| `service-area-seo` | When the user operates a service-area business (SAB) without a public storefront. |
| `whitespark-tool` | When the user wants citation gap analysis, managed citation building, review generation campaigns, or local rank tracking. |

### [Search Console MCP（含分析技能）](collections/surendranb-gsc-mcp-skills/README.md)

Google Search Console MCP，附 5 个分析 skill（品牌可见度、意图分段、引用机会）。 · [上游仓库](https://github.com/surendranb/google-search-console-mcp) · MIT

| Skill | 作用 |
|---|---|
| `brand-visibility` | Analyzes Branded vs Non-Branded performance from the native Search Console classification to see if you are a Reference or a Destination. |
| `citation-opportunities` | Identifies 'Information Gaps' where your site ranks #1 but has low CTR. |
| `intent-efficiency` | Aggregates metrics by 'User Intent' (Informational vs. |
| `intent-segmentation` | Segments traffic into 'Searchers' (Keyword-based) vs. |
| `search-appearance-audit` | Contrast standard vs. featured results bypassing GSC API limitations. |

### [Semrush 数据 MCP（semrush-mcp）](collections/semrush-cli-skill/README.md)

Semrush API 的 MCP 服务。 · [上游仓库](https://github.com/mrkooblu/semrush-mcp) · MIT

| Skill | 作用 |
|---|---|
| `semrush-cli` | SEMrush keyword research, domain analytics, backlinks, and competitive intelligence via the local semrush CLI tool |

### [用 Search Console 找增长机会（product-seo）](collections/product-seo/README.md)

用你自己的 Search Console 数据找增长机会，目标是从搜索带来注册/询盘。 · [上游仓库](https://github.com/tipsai/product-seo) · MIT

| Skill | 作用 |
|---|---|
| `product-seo` | Grows search traffic that turns into signups for a product website, working from real Search Console data instead of guesses. |

### [GSC+Bing+GA4 96 工具 MCP（google-search-console-mcp）](collections/florianbruniaux-google-search-console-mcp/README.md)

96 个工具：GSC、Bing、GA4、CrUX，附 31 个审计 skill（蚕食、索引、内链、AI Overviews 影响）。 · [上游仓库](https://github.com/FlorianBruniaux/google-search-console-mcp) · MIT

| Skill | 作用 |
|---|---|
| `ai-overviews-impact` | Assess evidence limits for Google AI Overview exposure and investigate |
| `cannibalization-check` | Review same-query Google Search pages for evidence of harmful intent competition before considering consolidation. |
| `content-opportunities` | Review content optimization candidates from observed Google query/page rows. |
| `crawl-import` | Import and paginate local SiteOne crawl exports as versioned site-owned snapshots, reconcile exact URLs with supplied GSC page rows, and explain coverage and cleanup. |
| `crawl-log-audit` | Audit a selected local Apache common or combined access log for SEO crawl requests, HTTP errors, declared Googlebot/Bingbot and explicit time coverage. |
| `heading-audit` | Audit the heading structure of a page. |
| `indexing-audit` | Inspect Google URL indexing states for a bounded sample, with raw coverage and fetch evidence. |
| `internal-linking-audit` | Review anchors and link placement on a single public page. |
| `link-equity-map` | Review a bounded site-wide internal-link graph sample and its coverage. |
| `onpage-audit` | Review one public page with fetched heading, link, technical, content and schema checks plus optional provider context. |
| `page-deep-dive` | Full diagnostic for a single URL combining indexing status, search performance, |
| `python-clean-code` | Review Python code in the gsc-mcp codebase for clean code violations. |
| `schema-audit` | Review fetched JSON-LD with local required-field rules, preserving unassessed Google eligibility. |
| `seo-weekly-report` | Generate a complete weekly SEO performance report for a site, including |
| `sitemap-audit` | Audit submitted sitemap status and compare sitemap URLs with Search Analytics visibility. |
| `traffic-drop-diagnosis` | Diagnose a Google Search traffic decline with dated property totals, query and page changes, and explicit evidence limits. |

### [Local Falcon 本地排名 MCP](collections/local-falcon-skills/README.md)

Local Falcon 本地 SEO 网格排名 MCP。 · [上游仓库](https://github.com/local-falcon/mcp) · MIT

| Skill | 作用 |
|---|---|
| `local-falcon` | Use when a user asks about local-business SEO, Google Business Profile optimization, local Maps or AI visibility, Local Falcon reports and metrics, or multi-location visibility strategy. |
| `local-falcon-mcp` | Use when a user works with their Local Falcon account through connected tools: local rankings, map pack and Scan Reports, AI visibility (ChatGPT, Gemini, AI Overviews, AI Mode), competitors, trends, campaigns, Falcon Gua… |

### [Mangools 关键词调研流水线（seo-skills）](collections/mangools-seo-skills/README.md)

Mangools 官方的关键词调研流水线：关键词、竞品差距、按优先级排的内容计划。 · [上游仓库](https://github.com/mangools/seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `kw-research-pipeline` | Run a complete 9-step SEO keyword-research pipeline for a seed keyword and domain — seed metrics, real organic competitors, long-tail discovery, competitor gap analysis, People-Also-Ask questions, topic + page-type clust… |

### [Ahrefs 官方 API 技能（ahrefs-api-skills）](collections/ahrefs-api-skills/README.md)

Ahrefs 官方 skill，教 AI 正确调用 Ahrefs API 和 Python SDK。 · [上游仓库](https://github.com/ahrefs/ahrefs-api-skills) · Apache-2.0

| Skill | 作用 |
|---|---|
| `ahrefs-python` | Manages Ahrefs API usage in Python using `ahrefs-python` library. |

## ⑧ 广告投放

Meta / Google 账户诊断和广告创意

### [49 个投放营销技能（marketing-engineering-skills）](collections/marketing-engineering-skills/README.md)

49 个营销 skill，偏投放：账户结构审查、广告文案变体、预算分配、归因、异常检测、AI 可见度。 · [上游仓库](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills) · MIT

| Skill | 作用 |
|---|---|
| `ab-test-analyzer` | Designs A/B tests before launch and judges them after, from baselines and per-arm results (Google Ads experiments, Meta A/B tests, GA4 or a testing tool). |
| `account-structure-review` | Reviews how a Google Ads or Meta account is split into campaigns, ad groups and ad sets, and says where to consolidate or separate, from campaign and ad group exports. |
| `ad-copy-variant-generator` | Writes new Google responsive search ad assets and |
| `ad-extension-audit` | Audits Google Ads assets (formerly ad extensions: sitelinks, callouts, structured snippets, images, business name and logo, call, location, price, promotion) for coverage, approval, performance and staleness, and drafts… |
| `ad-spend-allocator` | Reallocates a fixed budget between campaigns inside one ad platform (Google Ads or Meta) using marginal ROAS, budget limitation and learning status from a campaign-level export. |
| `ai-visibility-audit` | Measures where a brand stands against named competitors in ChatGPT, |
| `anomaly-detection` | Flags Google Ads and Meta campaigns whose latest day breaks from their own 14-day baseline on spend, CPC, CTR, conversion rate, CPA or impressions, from daily campaign exports. |
| `attribution-model-comparison` | Compares how much credit each campaign and channel gets under platform-reported attribution (Google Ads, Meta 7-day click / 1-day view), GA4 data-driven and GA4 last click, and uses lift tests or MMM as the tie-breaker. |
| `audience-overlap-analysis` | Measures overlap between Meta ad sets that still |
| `bid-strategy-recommendations` | Recommends a Google Ads bid strategy and target for each campaign from campaign history, conversion volume and tracking health. |
| `brand-answer-monitoring` | Tracks on a fixed schedule what ChatGPT, Perplexity, Gemini, Claude |
| `budget-scenario-planner` | Models conversions, CPA and ROAS for one channel at 75%, 100%, 125%, 150% and 200% of its current budget, from a diminishing-returns curve fitted on the account's own spend and conversion history. |
| `campaign-naming-convention-builder` | Builds a filterable naming convention for campaigns, ad groups or ad sets and ads across Google Ads and Meta from a name export, then maps every live name to the new format. |
| `channel-mix-optimizer` | Recommends how to split a fixed total budget across channels (Google Search, Performance Max, Meta prospecting, Meta retargeting, TikTok, Microsoft and others) by equalising marginal ROAS from each channel's own spend-re… |
| `citation-source-gap-finder` | Finds the third-party pages that ChatGPT, Perplexity, Gemini, Claude |
| `client-report-narratives` | Writes the client-facing summary paragraph for a Google Ads and Meta report from the period's results against the previous period and the client's goal, in plain business language. |
| `competitor-creative-analysis` | Catalogues competitors' live Meta ads from the |
| `competitor-teardown` | Tears down competitor websites (homepage, pricing and paid landing pages) on positioning, offer, proof, objection handling and CTA, side by side with your own page. |
| `content-aeo-optimizer` | Rewrites one page so ChatGPT, Perplexity, Gemini, Claude and Google |
| `content-repurposer` | Turns one long piece (article, webinar transcript, report, podcast transcript) into a fixed set of channel posts, email teasers, ad hooks and a short video script that use only claims from the source. |
| `conversion-path-analysis` | Maps the touchpoint sequences, path length and time to conversion from GA4 conversion path data, and classifies each channel as opener, assister, closer or solo. |
| `cpa-diagnostics` | Explains a Google Ads and Meta CPA change between two periods by splitting CPA into CPM, CTR, CPC and conversion rate and tracing it to campaigns, ad sets and ads. |
| `creative-fatigue-detection` | Finds Meta ads that are wearing out, from an |
| `day-hour-performance-breakdown` | Finds the days of week and hours of day where Google Ads and Meta convert well or badly, from day and hour segmented exports, and recommends ad schedule bid adjustments with the spend and conversions at stake. |
| `device-performance-split` | Compares mobile, desktop and tablet performance per campaign on Google Ads and Meta from device-segmented exports, says whether a gap comes from the ad, the landing page or intent, and recommends device bid adjustments o… |
| `e2e-seo-assistant` | Runs a full SEO pass on one site from Search Console, a crawl export |
| `email-sequence-writer` | Writes a triggered email sequence (welcome, lead magnet, trial or demo nurture) with subject lines, preview text and body, from a supplied ICP, offer, objections and proof. |
| `frequency-cap-recommendations` | Finds the frequency at which extra Meta impressions |
| `geo-performance-analysis` | Ranks the countries, regions, metros or cities in Google Ads and Meta by CPA or ROAS against the account's own average, from location exports, and recommends location bid adjustments, exclusions or separate campaigns. |
| `google-ads-audit` | Audits a whole Google Ads account (Search, Performance Max, Shopping) from standard Google Ads exports and ranks every issue by dollars at stake. |
| `icp-research-assistant` | Builds an ideal customer profile and up to three buyer personas from your own customer list, lost deals and call notes. |
| `keyword-cannibalization-check` | Finds where a Google Ads account competes with itself, from the search terms and keyword reports: duplicate keywords, one query served by several ad groups or campaigns, and Performance Max taking Search traffic. |
| `landing-page-audit` | Audits a landing page against its ads, from the URL or screenshots, the ad copy, PageSpeed Insights and GA4. |
| `linkedin-ads-audit` | Audits a LinkedIn Ads account from Campaign Manager exports, campaign performance plus the demographics report and lead form metrics. |
| `meta-ads-audit` | Audits a Meta (Facebook and Instagram) ads account |
| `microsoft-ads-search-audit` | Audits a Microsoft Advertising (Bing Ads) |
| `pacing-monitor` | Projects month-end spend for each Google Ads and Meta campaign from month-to-date daily spend and the monthly budget, flags campaigns pacing off target, and gives the daily budget that lands each one on target. |
| `performance-benchmarking` | Benchmarks an account's CTR, CPC, CPM, conversion rate, CPA and ROAS against its own history and against peer accounts the user supplies, segment by segment. |
| `programmatic-seo-builder` | Builds the page template, data map, URL and title rules, internal |
| `programmatic-seo-playbook` | Chooses which of 7 proven programmatic SEO plays (entity, pair, |
| `quality-score-breakdown` | Explains low Google Ads Quality Scores from the keyword report, names the weak component for each keyword (expected CTR, ad relevance, landing page experience) and groups fixes by ad group and landing page. |
| `reddit-ads-audit` | Audits a Reddit Ads account from a Reddit Ads Manager export with community and placement breakdowns. |
| `retargeting-window-analysis` | Sets retargeting audience windows on Meta from |
| `roas-forecasting` | Forecasts ROAS and revenue for the next 30, 60 and 90 days as a conservative, expected and best-case range, from daily spend and revenue history, seasonality and the planned budget. |
| `search-term-mining` | Finds converting Google Ads search terms that are not yet keywords, groups them into themes and says where each belongs, from the search terms report and Performance Max search terms insights. |
| `tiktok-ads-audit` | Audits a TikTok Ads account from a TikTok Ads |
| `utm-tracking-generator` | Generates UTM-tagged URLs and platform tracking templates that land in the right GA4 default channel group, and audits existing source/medium values for unassigned and inconsistent traffic. |
| `wasted-spend-finder` | Finds Google Ads and Meta spend with no return from search term, placement, location and ad exports, and turns it into exclusion lists. |
| `weekly-account-summary` | Writes the internal Monday briefing for the people running Google Ads and Meta accounts, from last week's daily exports compared with the week before and the trailing 4 weeks, listing what broke, what improved and what t… |

### [Meta 广告专家技能（meta-ads-skill）](linked/meta-ads-skill.md)

教 AI 当 Meta 广告专家，配合 Meta Ads MCP 做投放编排。 · [上游仓库](https://github.com/Varnan-Tech/meta-ads-skill) · 未声明许可证

| Skill | 作用 |
|---|---|
| `meta-ads-expert` | Use when interacting with the Meta Ads MCP server to manage accounts, campaigns, ads, insights, and targeting, or to troubleshoot OAuth token authentication. |

### [Meta 广告防封起步包（meta-ads-claude-starter）](collections/meta-ads-starter/README.md)

Meta 广告 + Claude Code 起步包：防封号、新账号预热、App 审核。 · [上游仓库](https://github.com/thaleslaray/meta-ads-claude-starter) · MIT

| Skill | 作用 |
|---|---|
| `meta-ads-compliance` | Regras de compliance e prevenção de ban para operar Meta Ads via AI. |
| `meta-ads-warmup` | Acumula chamadas de API para desbloquear Advanced Access na Meta. |
| `meta-app-review-approval` | Use whenever the user is preparing or submitting a Meta App Review for Marketing API features (Ads Management Standard Access, ads_read, ads_management, business_management, Page-related permissions). |

### [广告创意生成技能（ads-creative-skill）](collections/ads-creative-skill/README.md)

自动生成广告创意：品牌 DNA、模板生成。 · [上游仓库](https://github.com/aidityasadhakim/ads-creative-skill) · MIT

| Skill | 作用 |
|---|---|
| `brand-dna` | Research a brand and create a comprehensive Brand DNA document. |
| `template-builder` | Fill ad creative prompt templates with brand DNA context for a specific product. |
| `template-generate` | Generate an image from a filled prompt template using viostudio.id API (nano-banana-2). |

## ⑨ 社媒与视频

小红书、YouTube 等平台的内容和运营

### [小红书运营技能（xiaohongshu-mcp-skills）](collections/xiaohongshu-mcp-skills/README.md)

配合上面 MCP 的 9 个 skill：内容规划、搜索、互动、发布。 · [上游仓库](https://github.com/autoclaw-cc/xiaohongshu-mcp-skills) · MIT

| Skill | 作用 |
|---|---|
| `post-to-xhs` | 发布内容到小红书，支持图文笔记和视频笔记。自动判断发布类型，校验标题和素材，用户确认后发布。 |
| `setup-xhs-mcp` | 安装部署 xiaohongshu-mcp 服务并配置 MCP 连接，引导用户完成从零到可用的全流程。 |
| `xhs-content-plan` | 小红书内容策划助手：搜索分析热门内容和竞品，帮助规划内容方向、选题、标签策略。 |
| `xhs-explore` | 浏览小红书推荐流、查看笔记详情和评论。 当用户想看推荐内容、刷首页、查看某条笔记的详情/评论、或已有 feed_id 想获取完整内容时使用。 |
| `xhs-interact` | 对小红书笔记进行互动：点赞/取消点赞、收藏/取消收藏、发表评论、回复评论。 |
| `xhs-login` | 管理小红书登录状态：检查是否已登录、二维码扫码登录、重置登录切换账号。 |
| `xhs-profile` | 查看小红书用户主页：基本信息、粉丝/关注/获赞数据、发布的笔记列表。 |
| `xhs-search` | 搜索小红书笔记，支持关键词搜索和多维度筛选（排序、内容类型、时间范围、位置等）。 |
| `xiaohongshu` | 小红书（RED/XHS）自动化助手。提供完整的小红书操作能力：登录、发布图文/视频、搜索笔记、浏览详情、点赞收藏评论、查看博主主页、内容策划。 |

### [小红书封面生成（xiaohongshu-skills）](linked/xiaohongshu-skills.md)

按主题生成小红书封面图。 · [上游仓库](https://github.com/freestylefly/xiaohongshu-skills) · 未声明许可证

| Skill | 作用 |
|---|---|
| `xiaohongshu-cover-generator` | Generate Xiaohongshu (小红书) style cover images based on user topics. |

### [小红书调研技能（xhs-research）](collections/xhs-research/README.md)

小红书调研 skill，基于 last30days 和 xiaohongshu-mcp。 · [上游仓库](https://github.com/kunhai1994/xhs-research) · MIT

| Skill | 作用 |
|---|---|
| `xhs-research` | 小红书调研工具 — 搜索小红书笔记，AI 合成调研报告。 |

### [YouTube SEO 技能包（youtube-seo-skills）](collections/youtube-seo-skills/README.md)

YouTube SEO 8 个 skill：频道审计、关键词、标题描述优化、缩略图、竞品。 · [上游仓库](https://github.com/deeployCO/youtube-seo-skills) · MIT

| Skill | 作用 |
|---|---|
| `youtube-seo` | Advanced YouTube SEO analysis and optimization for channels and videos. |
| `youtube-seo-audit` | Advanced full YouTube channel audit with parallel sub-skill delegation. |
| `youtube-seo-channel` | Advanced channel-level YouTube SEO: identity, about, channel keywords, topical authority, playlist session chains, bingeable series structure, channel trailer, community tab strategy, translated metadata, and premiere/up… |
| `youtube-seo-competitor` | Advanced YouTube competitor intelligence. |
| `youtube-seo-keywords` | Advanced YouTube keyword and topic research with search-intent classification, Knowledge Graph entity coverage, seasonality curves, refined difficulty scoring, and topic-cluster planning for topical authority. |
| `youtube-seo-optimize` | Advanced YouTube metadata optimizer. |
| `youtube-seo-thumbnail` | Advanced thumbnail CTR analysis using computer vision, face/emotion detection, CLIP-embedding SERP similarity, Gestalt composition rules, and YouTube native Test & Compare planning. |
| `youtube-seo-video` | Advanced single-video SEO analysis covering retention curve diagnosis, intro hook strength, APV vs niche benchmark, entity/semantic coverage, title/description/tags, chapters with Key Moments schema, thumbnail, captions,… |

## ⑩ 主动开发与客户背调

找进口商、做背调、识别骗子客户

### [ColdIQ 获客外联技能（ColdIQ-s-GTM-Skills）](linked/coldiq-s-gtm-skills.md)

98 个 GTM skill：137 个销售触发信号、34 个邮件模板、ABM、Clay 工作流。 · [上游仓库](https://github.com/Cold-IQ/ColdIQ-s-GTM-Skills) · 未声明许可证

| Skill | 作用 |
|---|---|
| `abm-strategy` | LinkedIn Ads ABM strategy including campaign structure, budget math, ad formats for ABM, and ads-to-outbound signaling. |
| `account-selection` | ABM account selection framework for building, scoring, staging, and managing target account lists. |
| `ai-personalization-prompts` | 6 AI personalization prompts (lemlist style) plus 2 email templates - ICP Identification, Company Description, Similar Product, Top 3 Problems, Subject Line, Case Study Reference, and Similar Company Approach. |
| `atl-btl-messaging` | Above-the-Line (ATL) and Below-the-Line (BTL) messaging framework for targeting executives vs end-users. |
| `atl-messaging` | Writes cold emails targeted at VP, C-Level, and Director personas (Above-the-Line). |
| `bridgebound-firmographic-15` | 15 Firmographic Bridgebound triggers from Flip The Script - Financial Events, M&A Activity, Growth Signals, and Product/Marketing moves. |
| `bridgebound-history-16` | 16 history-based Bridgebound triggers from Flip The Script - Demo Pipeline, Closed-Lost, Executive Churn, Email Engagement, and Reciprocity. |
| `bridgebound-in-market-20` | 20 "In Market" Bridgebound triggers from Flip The Script - Adjacent Vendors, Competitors, and Time-Based signals. |
| `bridgebound-relationship-39` | 39 relationship-based Bridgebound triggers from Flip The Script - Common VCs, Customers, C-Suite, Employees, VC Partners, Advisors, Board Members, Sponsored Companies, and Your Network. |
| `bridgebound-symptoms-11` | 11 Symptoms & Signs Bridgebound triggers from Flip The Script - Overt Negatives, Lacking Positives, and Industry Influencers. |
| `btl-messaging` | Writes cold emails targeted at Managers and Individual Contributors (Below-the-Line). |
| `buying-signals-6` | 6 buying signals ranked by purchase correlation - Former Customers, New Leadership, High-Intent Website, Tech Stack Change, Expansion, and Hiring/Downsizing. |
| `clean-validate` | Verify emails and phone numbers, spot-check a batch, deduplicate and merge records, manage bounce rates, and maintain list hygiene. |
| `cold-call-scripts` | 1-minute cold call script (5 steps) and no-show phone script. |
| `cold-email` | Expert cold email strategist for B2B outbound campaigns. |
| `cold-email-4-sequence` | Standard 4-email cold outreach sequence framework. |
| `cold-email-templates-34` | Complete library of 34 cold email templates - 23 First Touch, 4 Follow-Up, 4 Re-Engagement, plus key principles. |
| `coldiq-messaging-templates` | 6 ColdIQ messaging templates - Ask Before Pitch, Not Too Different Persona, Upfront Value, Leverage Content, and Why Are You Paying. |
| `company-events` | Company event signal tracking for B2B outbound. |
| `competitor-signals` | Competitor engagement signal tracking for B2B outbound. |
| `content-engagement` | Content engagement signal tracking for B2B outbound. |
| `copywriting` | Cold email copywriting frameworks, principles, and sequence structure. |
| `deduplicate` | Deduplicate prospect lists, merge data from multiple sources, and ensure data quality across columns. |
| `define-icp` | Define Ideal Customer Profile with firmographic, technographic, and behavioral criteria plus scoring tiers. |
| `design-director` | Use when designing anything OUTSIDE the ColdIQ brand — client demos, lead magnets, side projects, experiments, post visuals — and the work involves visual/UI decisions. |
| `design-packages` | Use when choosing an art direction, visual style, or complete design system for a new page, landing, or site — or when the user asks to browse, compare, or apply one of the 44 local design packages (frosted glass, retro… |
| `design-stack` | Use when the user wants a polished UI component, animation, chart, or design pattern for a web app and it could come from an existing design gallery instead of being written from scratch — or when they ask how to browse,… |
| `design-studio` | Interactive launcher for design work. |
| `devils-advocate` | Adversarially reviews whatever you bring it — prompts, strategies, plans, arguments, decisions, or workflows — and returns a structured, honest critique with scored dimensions and specific improvements. |
| `drawing-analyzer` | Pre-process and analyze construction drawing PDFs (architectural, structural, MEP, civil) so Claude can answer questions and run quantity takeoffs accurately and cheaply. |
| `email-1-variations-7` | 7 Email 1 variations from ColdIQ core framework plus Email 2 and Email 3 templates. |
| `email-infra` | Complete cold email infrastructure setup, DNS configuration, warmup, and troubleshooting. |
| `email-metrics-benchmarks` | Email metrics to track, 2X levers, and structure checklist for cold outreach. |
| `email-writing-frameworks` | 5 proven email writing frameworks for cold outreach - Do the Maths, Short-Trigger, Challenge of Similar Companies, Neutral Insight, and Leader Responsibilities. |
| `find-contacts` | Find contacts and decision makers at target companies with Prospeo search_person, smart job title expansion and bulk enrichment. |
| `first-touch` | Writes first cold emails for B2B outbound campaigns. |
| `follow-up` | Writes follow-up emails for B2B cold email sequences. |
| `funding` | Funding round signal tracking for B2B outbound. |
| `gtm-philosophy` | Core GTM philosophy principles and multi-channel coordination strategy. |
| `gtm-plays-11` | 11 GTM plays with detailed execution - New Team Members, Skills-Targeting, Role-Targeting, Industry Research, Resources for ICs, Leaving Employees, No Dedicated Role, Bad Reviews, AI Ideas, ServiceBell Allbound, Inbound… |
| `hiring` | Hiring signal tracking for B2B outbound. |
| `inbound-triggers-30` | 30 inbound premises from Flip The Script - Content & Events, Product Interest, Social & Intent, and Sponsored Influencers. |
| `job-changes` | Job change signal tracking for B2B outbound. |
| `josh-braun-copywriting` | Josh Braun's 5 cold email writing principles plus personalization best practices. |
| `lead-sources-guide` | Lead sources by use case with a data workspace delivery-ready templates - Apollo, LinkedIn Sales Navigator, a data workspace, Ocean.io, Openmart, and Local Directories. |
| `linkedin-ads` | Expert LinkedIn Ads strategist for B2B companies. |
| `linkedin-ads-audiences` | Build and manage LinkedIn Ads audiences, targeting, exclusions, and ABM account lists. |
| `linkedin-ads-bidding` | Configure LinkedIn Ads bidding strategies, budget allocation, and cost optimization. |
| `linkedin-ads-campaign-setup` | Set up LinkedIn Ads campaign architecture with proper funnel layers, retargeting segments, and pre-launch checklists. |
| `linkedin-ads-copy` | Write high-converting LinkedIn Ads copy using proven B2B frameworks. |
| `linkedin-ads-creative` | Design LinkedIn Ads creative strategy including format selection, visual best practices, Thought Leader Ads, and refresh cadence. |
| `linkedin-ads-measurement` | Set up LinkedIn Ads measurement, attribution, KPIs, and conversion tracking. |
| `linkedin-ads-optimization` | Troubleshoot and optimize LinkedIn Ads campaigns for better performance. |
| `linkedin-ads-outbound-sync` | Synchronize LinkedIn Ads engagement with outbound sales for coordinated ABM plays. |
| `linkedin-campaign-complete` | Complete LinkedIn campaign guide - targeting strategy, copywriting rules, human-like campaign steps, and message templates. |
| `linkedin-content` | Expert LinkedIn organic content strategist for B2B founders and GTM leaders. |
| `linkedin-cta` | Design LinkedIn call-to-actions, drive saves/comments/follows, and optimize profiles for conversion. |
| `linkedin-engagement` | LinkedIn engagement strategy including comment tactics, DM sequences, dwell time optimization, and platform limits. |
| `linkedin-formats` | Select the optimal LinkedIn content format and follow format-specific guidelines. |
| `linkedin-hooks` | Write high-converting LinkedIn hooks and first lines. |
| `linkedin-limits-warmup` | LinkedIn limits for 2024-2026 with warm-up protocol for inactive accounts. |
| `linkedin-repurposing` | Repurpose LinkedIn content across formats and leverage creator tools. |
| `linkedin-scheduling` | Optimize LinkedIn posting times, frequency, and the Golden Hour routine. |
| `linkedin-storytelling` | Structure LinkedIn post bodies using proven storytelling frameworks. |
| `linkedin-success-factors` | 7 key LinkedIn success factors and campaign takeaways. |
| `list-building` | Expert B2B list building orchestrator for outbound sales campaigns. |
| `list-building-prospeo` | ColdIQ x Prospeo edition. Expert B2B list building orchestrator for outbound sales campaigns, with Prospeo as the data layer. |
| `list-building-tips` | Pro tips for B2B list building - source mixing, enrichment workflow, template usage, and efficiency principles. |
| `multi-signal` | Multi-signal stacking and scoring framework for B2B outbound. |
| `n8n` | Expert n8n workflow automation consultant for B2B sales and GTM teams. |
| `n8n-crm-automation` | Build CRM automations with n8n for HubSpot, Salesforce, lead routing, and Slack notifications. |
| `n8n-error-handling` | Implement error handling, retries, and monitoring in n8n workflows. |
| `n8n-self-hosting` | Deploy and scale self-hosted n8n with Docker, PostgreSQL, and queue mode. |
| `n8n-triggers-webhooks` | Configure n8n triggers and webhooks for real-time and scheduled automations. |
| `n8n-workflow-design` | Design n8n workflow architectures for B2B GTM automations. |
| `outbound-triggers-6` | 6 Outbound premises from Flip The Script - CXO Passdown, Groundswell strategies, Multi-Persona, and Cold Outbound. |
| `outreach-4-categories` | The 4 categories of outreach from Flip The Script - Inbound, Postbound, Bridgebound, and Outbound. |
| `persona-mapping` | Map buying committee personas within target accounts for ABM and outbound campaigns. |
| `personalization` | Builds personalization strategies and AI prompts for cold email at scale. |
| `personalization-6-buckets` | Complete 6 Buckets of Personalization framework from Flip The Script - Self-Authored Content, Engaged Content, Self-Identified Traits, Junk Drawer, Background Centric, and Company Level. |
| `personalization-hooks` | Personalization Hooks to Relevance - Strong Hook vs Lite Hook patterns with examples. |
| `personalization-playbooks` | Camp Personalization vs No Personalization playbooks by outreach category - Inbound, Postbound, Bridgebound, and Outbound. |
| `qualify-accounts` | Qualify and score target accounts using ICP scoring matrices, ABM tier assignment, intent data layering, and lookalike building. |
| `re-engagement` | Writes re-engagement emails to revive cold or lost leads. |
| `sdr-master-prompts` | ColdIQ SDR master prompts - What ColdIQ Does and Default Lead Messaging prompts for sales/SDR assistants. |
| `sdr-outbound-rules` | SDR outbound writing rules, 8 allowed messaging frameworks, and tone guidelines by offer type. |
| `signal-sourcer` | Expert signal-based selling strategist for B2B outbound teams. |
| `source-companies` | Find target companies with Prospeo search_company using reverse ICP, Company Lookalike, Key Customers, integrations and website filters. |
| `subject-lines` | Writes and optimizes subject lines for cold emails. |
| `tech-changes` | Technology stack change signal tracking for B2B outbound. |
| `website-visitors` | Website visitor identification and tracking for B2B outbound. |

### [Firmable 账户情报技能（firmable-mcp-gtm-skills）](collections/firmable-mcp-gtm-skills/README.md)

22 个 GTM skill：账户简报、找相似客户、采购委员会、拓展信号。 · [上游仓库](https://github.com/Firmable/firmable-mcp-gtm-skills) · MIT

| Skill | 作用 |
|---|---|
| `abm-lookalike-targeting` | Build a tiered ABM target list by taking the top closed-won accounts from whichever CRM is connected (HubSpot, Salesforce, Pipedrive, MS Dynamics 365 Sales), finding lookalike companies in Firmable, scoring them for fit,… |
| `account-brief` | A full structured overview of an account: description, size, tech footprint, org registers, and ICP fit, in one call. |
| `account-expansion-mapper` | Use when the user manages an existing customer and wants to find expansion opportunities: untapped departments and personas to grow into. |
| `account-expansion-signals` | Find expansion signals on managed CRM accounts this quarter (headcount growth, new office openings, or funding raised) using Firmable signal data. |
| `annual-account-job-change-check` | Check whether contacts on closed-won annual accounts have changed jobs or left their company in the last 90 days, using the connected CRM (contacts, accounts, deal flags) and Firmable (current employment data) to detect… |
| `build-prospecting-list` | Build and save a targeted account list from Firmable's database by industry, size, location and more. |
| `buying-committee-mapper` | Use when the user is working a deal and needs the full stakeholder map at a target account. |
| `crm-gap-finder` | Find records in a Firmable list that are missing key data like email or phone before you push to CRM. |
| `crm-push-prep` | Use when the user wants to push a finished Firmable list to their connected CRM. |
| `find-lookalike-accounts` | Find more companies like a strong customer or recent win, using Firmable's similarity engine. |
| `hiring-based-sales-motion` | Find companies hiring for roles that signal they need what you sell, an active buying motion without waiting for signal agents. |
| `icp-drift-detector` | See how many accounts in a list still fit your ICP and which have drifted out. |
| `list-to-crm-readiness` | Check which records in a Firmable list have email or phone, and which are missing critical fields, before a CRM push or bulk outreach. |
| `low-hanging-fruit-finder` | Pick the easiest, highest-fit wins to work first, from a list or a segment. |
| `meeting-prep-brief` | Use when the user has a meeting booked and names a person AND a company. |
| `persona-coverage-audit` | Use when the user wants to know which target personas they have (and are missing) across the accounts in a list. |
| `personalized-outreach` | Draft a personalized first-touch message grounded in real company and contact context. |
| `recommend-contacts` | Get a shortlist of the right people to contact at an account, by seniority and department, matched to what you sell. |
| `signal-agent-explainer` | Understand which Firmable signal agents are configured, what each monitors, and what action a hit calls for. |
| `tam-market-sizer` | Get a defensible market-size number for a territory plan or business case: a real count from Firmable's database, not an AI estimate. |
| `tech-stack-snapshot` | See the full technology stack a company runs, by category, with grounded conversation hooks. |
| `territory-white-space` | See the ICP-fit accounts in your territory that are not already in any of your Firmable lists: your uncovered market. |

### [外贸全流程 AI 助手（45 技能）](collections/smart-trade-ai/README.md)

45 个外贸 B2B skill：找客户、OSINT 背调、开发信、单证、合规，覆盖全流程。 · [上游仓库](https://github.com/chefroger/smart-trade-ai) · AGPL-3.0

| Skill | 作用 |
|---|---|
| `auto-smtp-email` | (已禁用) SMTP 邮件发送 — 此 skill 已被禁用，不会被系统触发 |
| `auto-trade-customer-development` | 外贸客户开发编排器 — 搜索/背调/评分/写信/交付草稿/入库端到端流水线 |
| `b2b-buyer-persona` | 买家画像与角色分层 — 按决策角色（采购/技术/老板）定制价值主张和沟通策略 |
| `b2b-china-leads` | 国内企业线索挖掘 — 找货源厂家/挖竞品/找国内客户，免费公开渠道 |
| `b2b-cold-outreach` | B2B 冷 outreach 邮件撰写（产品推广信、开发信、跟进信），基于公司产品数据与目标市场情报生成个性化邮件 |
| `b2b-customer-finder` | 傻瓜式客户开发向导 — 三问启动，自动搜索客户 + 生成开发信 |
| `b2b-customer-intel` | 单一客户深度画像 — 基于合法、公开或用户提供的业务信息分析决策链、采购偏好和沟通策略 |
| `b2b-customer-mgmt` | 客户档案与分级管理 — A/B/C 分级、客户详情、文档库关联、CSV 批量导入 |
| `b2b-customs-data` | 海关数据分析 — 进出口记录查询、采购商筛选、市场趋势分析 |
| `b2b-daily-automation` | 定时任务自动化 — 早安简报、日报/周报、LinkedIn/社媒文案生成（本地交付）、自动化工作流 |
| `b2b-data-directory` | 数据目录管理 — 结构化知识库初始化、档案维护 |
| `b2b-doc-generation` | 外贸单证生成 — 生成报价单/PI/合同/商业提案等外贸专用文档（DOCX/XLSX/PPTX） |
| `b2b-document` | 外贸文档分析 — 读取报价单/合同/PI/装箱单等贸易单据，提取报价、条款、规格等关键数据 |
| `b2b-email-imitation` | 开发信仿写与再创作 — 分析优秀邮件样本的结构、语气和 Hook，应用到自家产品生成个性化开发信 |
| `b2b-email-intel` | 邮箱背景调查 — 120+ 平台注册检测、社交档案发现、真实性评估 |
| `b2b-exhibition` | 展会全流程管理 — 展前邀约、展位设计、展中跟进、展后转化 |
| `b2b-guarantee-proposal` | 商业提案生成器 — 多Agent协作生成战略建议书/商业计划书/投资回报方案 |
| `b2b-inquiry-meeting` | 询盘分析会主持 — 周度询盘复盘会，输出销售主管可直接用于开会的材料 |
| `b2b-inquiry-training` | 询盘回复与 Top Sales 训练 — 双AI对抗训练法，模拟买家场景反复打磨回复质量 |
| `b2b-kol-imitation` | LinkedIn/社媒 KOL 风格模仿 — 分析行业意见领袖的内容风格并应用到自家品牌 |
| `b2b-lead-generation` | 多通道客户开发 — 搜索/开发信/询盘首响/报价异议与谈判 |
| `b2b-linkedin-marketing` | LinkedIn 营销 — Profile 优化、内容策略、客户开发六步流水线（免费/付费会员能力分级） |
| `b2b-market-analysis` | 市场分析与作战地图 — 目标国市场认证要求、关税政策、关键词武器库、3 秒 Hook 等系统化市场进入策略 |
| `b2b-onboarding` | 新用户部署 — 公司介绍 + 产品定位 + 目标客户画像 + 营销策略全套方案 |
| `b2b-osint` | 客户背景调查 — 6 层验证：邮箱注册检测/WHOIS/邮箱验证/制裁名单/技术栈/LinkedIn |
| `b2b-platform` | B2B 平台诊断 — 阿里国际站/MIC/独立站产品页分析与优化建议 |
| `b2b-product-description` | 产品高转化描述生成器 — 基于 FAB 方法生成产品描述、销售资料、邮件内容 |
| `b2b-reddit-engagement` | Reddit 外贸社区互动 — 通过专业评论建立信任、引流 B2B 客户 |
| `b2b-sales-pipeline` | 销售管线策略 — 客户旅程 5 阶段动作映射、30 天跟进时间表、KPI 追踪、客户状态分层与优化 |
| `b2b-sales-playbook` | 销冠经验封装器 — 沉淀销售SOP/话术库，并对单个客户做逼单前提判断与推进动作 |
| `b2b-seo-aeo` | SEO + AEO 文章生成 — 面向 Google 搜索与 AI 搜索引擎优化内容 |
| `b2b-short-video` | 外贸 B2B 短视频脚本生成 — TikTok/YouTube Shorts/Instagram Reels 等平台 |
| `b2b-six-thinking-hats` | 六顶思考帽决策教练 — 用 Edward de Bono 的方法论辅助复杂外贸决策 |
| `b2b-skill-generator` | 根据用户需求描述自动生成符合 smart-trade-ai 规范的新 B2B Skill |
| `b2b-social-media` | 社媒营销 — Facebook/Instagram/TikTok/YouTube 内容策略与日历 |
| `b2b-tech-drawing` | 工程图纸分析（实验性） — 从 PDF 图纸提取结构化信息，结果仅供初步参考，不可直接用于生产报价 |
| `b2b-tender-archive` | 批量解压与归档清理 — 覆盖 7z/rar/zip/gz，嵌套包多轮解压到 0 残留，删包一律进回收站 |
| `b2b-tender-doc-match` | 招标文件匹配归档 — 按清单编号/名称匹配本地文件库，规范编号、成套打包、匹配率低不改阈值 |
| `b2b-tender-download` | 招标大文件下载 — 对象清单 → 分块断点续传 → 大小与校验值双对上才算完成，带单实例锁 |
| `b2b-tender-info` | 招标发现 — 在公开采购平台实时找标、结构化提取、机会评估，只给有来源 URL 与发布日期的条目 |
| `b2b-tender-mail` | 招标/询价邮件抓取归档 — 用 IMAP 只读把时间窗口内的业务邮件连同附件按天归档，支持增量监控与补附件 |
| `b2b-tender-processing` | 招标整理与询价单 — 读主招标文件、建标准项目文件夹、附件编号、生成 11 列询价单并逐项验证 |
| `b2b-trade-compliance` | 外贸合规 & 规范校验 — 文化禁忌、缩写解释、ICC术语、翻译二审、投标招标、跨境电商上架 |
| `b2b-trade-ops` | 外贸履约与售后 — 催款/索赔/展会/验厂/样品/物流/满意度调查 |
| `chat-memory` | 对话历史长期记忆查询 — 按时间段调取以往谈过的内容与结论 |

### [Extruct 外联邮件技能（gtm-skills）](linked/extruct-ai-gtm-skills.md)

21 个外联 skill：账户调研、邮件生成、回复模拟、竞品监控、发送。 · [上游仓库](https://github.com/extruct-ai/gtm-skills) · 未声明许可证

| Skill | 作用 |
|---|---|
| `account-research` | Deep-research a single target account into a decision-ready dossier: the entity tree, the buying units and decision-makers, live signals (open/closed roles, leadership moves, news, tech stack), and the entry angle. |
| `atomic-message` | Draft ONE cold-outreach message from a signal + persona + channel: a single cold email, a LinkedIn note, or a follow-up. |
| `campaign-sending` | Upload finalized emails for sequencing and sending. |
| `competitor-monitoring` | Set up and run competitive intelligence monitoring. |
| `context-building` | Build and maintain a global company context file that all other GTM skills read from. |
| `email-generation` | Render a cold-outreach email sequence from a fixed template set and a contact CSV whose input fields are already filled. |
| `email-prompt-building` | Design a cold-outreach email sequence as a FIXED TEMPLATE SET — real, human-approved copy with {{input_field}} placeholders and variant-routing rules. |
| `email-response-simulation` | Deep persona simulation and skeptical buyer review for cold emails. |
| `email-search` | Get verified emails and phones for contacts found by people-search. |
| `email-verification` | Validate email addresses before campaign sending. |
| `enrichment-design` | Design enrichment columns that bridge research hypotheses to list enrichment. |
| `extruct-api` | Run explicit Extruct API tasks through the bundled Extruct CLI. |
| `hypothesis-building` | Generate testable pain hypotheses from the company context file (ICP, win cases, product knowledge) and user input. |
| `inbox-reply` | Manage and reply to lead responses in Instantly unibox. |
| `list-building` | Build targeted company lists for outbound campaigns using Extruct. |
| `list-enrichment` | Add research-powered enrichment columns to Extruct company tables. |
| `list-segmentation` | Take an enriched Extruct table and a hypothesis set, then segment companies by hypothesis fit and assign tiers based on data richness and signal strength. |
| `market-research` | Research a target vertical's pain points using deep research APIs and distill findings into a numbered hypothesis set. |
| `people-search` | Find LinkedIn profiles of decision makers at target companies using Extruct's company_people_finder. |
| `post-engagers` | Extract people who engage (comment, react, repost) on a LinkedIn post, enrich their profile / email / company data, and land them in a local SQLite CRM (content.db → crm.db) as the source of truth. |
| `table-creation` | Create an Extruct company table from user-provided data, upload rows, and optionally add enrichment columns. |

### [SuperLeads 外贸客户开发](linked/superleads.md)

外贸客户开发技能包：批量找客户、单客户背调、市场分析；不编造邮箱，标出待核实。 · [上游仓库](https://github.com/fleixweb/superleads) · PolyForm 非商用

| Skill | 作用 |
|---|---|
| `analyzing-product-outbound-market` | Use for objective analysis of a specified product entering a target country or region. |
| `researching-customer-background` | Use when a user provides one specific company, brand, website/domain, Lead, address, phone, email, or user material and asks for customer background research, deep investigation, due diligence, parent/operating/actual pu… |
| `using-superleads` | Use for a concrete batch discovery request with product or keyword, target market, and customer type. |

### [外贸主动获客 Agent（foreign-trade-lead-agent）](linked/foreign-trade-lead-agent.md)

外贸主动获客 skill：一句话或一张产品图找客户，线索质检，批量写个性化开发信。 · [上游仓库](https://github.com/zhangruiying12138-web/foreign-trade-lead-agent) · 未声明许可证

| Skill | 作用 |
|---|---|
| `foreign-trade-lead-agent` | Specialized foreign-trade proactive lead generation and outreach workflow. |

### [Apollo 官方获客插件（apollo-mcp-plugin）](collections/apollo-mcp-plugin/README.md)

Apollo 官方插件：找潜客、补全联系人、加进序列、分析。 · [上游仓库](https://github.com/apolloio/apollo-mcp-plugin) · MIT

| Skill | 作用 |
|---|---|
| `analytics` | Answer read-only Apollo sales analytics questions about email, calls, meetings, tasks, opportunities, sequences, and conversations. |
| `enrich-lead` | Resolve and enrich a lead with Apollo using staged approvals. |
| `gtm-strategist` | Turns a sales or pipeline goal into an opinionated, executable GTM play using Apollo. |
| `onboarding` | Connect and verify Apollo MCP with OAuth, explain safety boundaries, and route to a public workflow. |
| `prospect` | Find and rank Apollo prospects from an ideal customer profile with search-first results and staged approvals. |
| `sequence-load` | Prepare and load Apollo contacts into a sequence with staged approvals. |

### [外贸防骗与背调情报（osint-agent）](collections/osint-agent/README.md)

外贸防骗和背调：识别骗子客户、皮包供应商，一条命令出 OSINT 调查报告。 · [上游仓库](https://github.com/FONGBEE/osint-agent) · MIT

| Skill | 作用 |
|---|---|
| `b2b-global-strategy` | B2B制造业全球化市场战略规划。五步流程：多平台竞品识别→竞争格局分析→市场切入策略→区域市场开发→数字推广战略。智能检测产品渠道（纯B2B/B2B+B2C），自动跳过不相关分析。触发词：b2b-gtm, 出海战略, 全球化布局, market entry, go-to-market。 |
| `osint` | Run the osint-agent B2B commercial OSINT workflow for company research, competitor intelligence, supplier checks, Amazon seller investigation, industry scans, buyer personas, psychographic research, and general business… |
| `strategic-growth-advisor` | AI-powered strategic growth advisor applying Rumelt, Hormozi, Helmer 7 Powers, Porter, Roger Martin, Harnish, and Dan Sullivan frameworks. |

### [外贸客户深度背调（foreign-trade-dev-skill）](linked/foreign-trade-dev-skill.md)

4 阶段 B2B 客户背调，生成 HTML 报告。README 带作者推广信息。 · [上游仓库](https://github.com/hongjunte/foreign-trade-dev-skill) · 未声明许可证

| Skill | 作用 |
|---|---|
| `foreign-trade-dev-skill` | 外贸开发skill：基于4阶段框架（全景画像/渠道动态/竞争环境/开发信决策人）深挖海外B2B客户，最终输出一份与高端B2B商务UI风格一致的HTML客户背调报告文件。本skill不连接LLM，由AI调用工具自行调查并填充HTML模板输出。Invoke when user wants to research a foreign trade prospect company, conduct overseas client backgro… |

### [外贸主动开发技能合集（trade-skills-collection）](collections/trade-skills-collection/README.md)

外贸主动开发 skill 合集：客户搜索、线索整理、背调、开发信、竞品监控、组合链路。 · [上游仓库](https://github.com/FloydTang/trade-skills-collection) · MIT

| Skill | 作用 |
|---|---|
| `trade-active-outreach-combo` | Run or resume a deliverable active-outreach workflow across lead discovery, screening, customer intel, and outreach email. |
| `trade-customer-intel` | Build bilingual, evidence-backed, SIEGER v2 customer intelligence reports for foreign-trade leads. |
| `trade-customer-intel-for-openclaw` | OpenClaw-native SIEGER-aligned customer intelligence. |
| `trade-lead-discovery` | Find the first batch of foreign-trade prospect companies from public web, LinkedIn, and user-authorized data sources such as customs exports, trade show lists, association directories, CRM/Excel files, or historical cust… |
| `trade-lead-discovery-openclaw` | Discover prospect companies from a structured OpenClaw search brief, including public search and user-authorized data sources, then output a conservative candidate list ready for lead screening. |
| `trade-lead-screening` | Normalize and screen scattered foreign-trade leads into a conservative, structured lead pool that can flow into customer-intel research. |
| `trade-lead-screening-openclaw` | Normalize an OpenClaw lead bundle into a conservative lead-screening package with missing-field warnings, manual-review reasons, and customer-intel-ready payloads. |
| `trade-outreach-email` | Generate conservative, editable English outreach drafts for foreign-trade sales from structured lead inputs and customer-intel signals. |
| `trade-outreach-email-for-openclaw` | OpenClaw-native version of the foreign-trade outreach email skill. |

### [B2B 客户背调评级（b2b-lead-intel）](collections/b2b-lead-intel/README.md)

客户背调与开发情报 skill：8 阶段流程、5 维 100 分评级、客户速览卡。 · [上游仓库](https://github.com/thetu385-creator/b2b-lead-intel) · MIT

| Skill | 作用 |
|---|---|
| `b2b-lead-intel` | 全球 B2B 外贸客户背调与开发情报分析师。面向中国制造工厂/品牌商的海外获客场景，对提供的潜在客户线索（官网 URL / 公司名+国家 / 公开资料截图 / 询盘 BOQ）执行 8 阶段深度背调：全域检索排雷、客户类型精准定位、业务基本盘画像、决策链测绘（拍板人/影响者/守门人/使用者与触达顺序）、产品线契合度交叉比对、准入认证与技术规格门槛判定、5 维度 100 分制开发优先级评级（含评分明细表），并输出含 3 个确认问题、7 天行… |

### [客户背调写入飞书（foreign-trade-customer-background-check）](linked/foreign-trade-customer-background-check.md)

有证据支撑的外贸客户背调，结果写回飞书多维表格。 · [上游仓库](https://github.com/Elvinaskill/foreign-trade-customer-background-check) · PolyForm 非商用

| Skill | 作用 |
|---|---|
| `foreign-trade-customer-background-check` | 对海外客户、进口商、经销商、批发商、品牌商或供应商做完整背景调查，并把标准化结果写入飞书多维表格。输入公司名、官网、域名、邮箱、电话、联系人或国家，调查公司产品范围、成立与发展历史、注册地址和实际经营/工厂地址、制造商/贸易商/经销商属性、电话、邮箱、WhatsApp、老板/创始人/CEO/采购负责人、工商状态、关联公司、规模、认证、进出口活动及风险信号；先建立或读取固定字段，再按一家公司一条记录写入 Base 并回读核验。当用户说“客… |

## ⑪ 开发信与邮件跟进

冷邮件、邮件序列、发信

### [邮件营销圣经（email-marketing-bible）](collections/email-marketing-bible/README.md)

SmartrMail 创始人写的邮件营销 skill：规划、写、审计、发送。 · [上游仓库](https://github.com/CosmoBlk/email-marketing-bible) · MIT

| Skill | 作用 |
|---|---|
| `email-marketing-bible` | Email marketing operating manual for AI agents, with hard send-safety gates. |

### [Resend 官方邮件技能（resend-skills）](collections/resend-skills/README.md)

Resend 官方：发收邮件、React Email 模板、邮件最佳实践。独立站询盘通知可用。 · [上游仓库](https://github.com/resend/resend-skills) · MIT

| Skill | 作用 |
|---|---|
| `agent-email-inbox` | Use when building any system where email content triggers actions — AI agent inboxes, automated support handlers, email-to-task pipelines, or any workflow processing untrusted inbound email. |
| `email-best-practices` | Use when building email features, emails going to spam, high bounce rates, setting up SPF/DKIM/DMARC authentication, implementing email capture, ensuring compliance (CAN-SPAM, GDPR, CASL), handling webhooks, retry logic,… |
| `react-email` | Use when building HTML email templates with React components, adding a visual email editor to an application using the React Email visual editor, rendering emails to HTML, or sending emails with Resend. |
| `resend` | Use when working with the Resend email API — sending transactional emails (single or batch), receiving inbound emails via webhooks, managing email templates, tracking delivery events, managing domains, contacts, broadcas… |
| `resend-cli` | Operate the Resend platform from the terminal — send emails (including React Email .tsx templates via --react-email), manage domains, contacts, broadcasts, templates, webhooks, API keys, logs, automations, and events via… |

### [邮件营销专家技能（email-marketing-skills）](collections/email-marketing-skills/README.md)

Poptin 出品的 21 个邮件营销 skill，按行业和职能分（电商、自动化、分群）。 · [上游仓库](https://github.com/email-marketing-skills-hub/email-marketing-skills) · MIT

| Skill | 作用 |
|---|---|
| `automotive-email-marketing-specialist` | Plan automotive dealership and service email campaigns, website lead capture, follow-up journeys and segments using verified inventory and appointment data. |
| `ecommerce-email-marketing-specialist` | Plan, draft, audit, and improve permission-based ecommerce email marketing, including promotional campaigns, signup popups and forms, coupon offers, lifecycle automations, segmentation, and performance experiments. |
| `education-email-marketing-specialist` | Plan education email campaigns, program-inquiry capture, enrollment-information journeys and audience segmentation for schools, training providers and courses. |
| `email-automation-specialist` | Design, audit, and prepare event-triggered email journeys, lifecycle automation, onboarding, nurture, cart recovery, retention, and reactivation flows. |
| `email-campaign-specialist` | Plan, write, review, and measure broadcast email campaigns and newsletters on any email platform. |
| `email-deliverability-specialist` | Diagnose email authentication, bounces, spam placement, sender reputation, consent and unsubscribe problems. |
| `email-segmentation-specialist` | Design, audit, and preview email audience segments using consent, lifecycle, interests, behavior, and purchase signals across email providers. |
| `events-email-marketing-specialist` | Plan event-marketing campaigns, registration-interest capture, attendee journeys and audience segments for conferences, webinars and live events. |
| `financial-services-marketing-specialist` | Design financial-services campaigns, lead capture, consent-aware segmentation and nurture for banks, advisers, insurers, lenders and fintech. |
| `fitness-email-marketing-specialist` | Plan fitness-studio and gym email campaigns, trial-interest capture, membership journeys and segmentation using declared preferences and verified booking data. |
| `food-restaurants-email-marketing-specialist` | Plan restaurant and food-business email campaigns, diner-interest capture, reservation or order follow-up and audience segmentation. |
| `healthcare-marketing-specialist` | Plan healthcare and medical-service campaigns, public education, privacy-conscious lead capture and patient-versus-marketing journeys. |
| `hr-recruitment-marketing-specialist` | Plan employer-brand, job-alert and recruiting-agency marketing campaigns, capture forms, audience segments and nurture journeys. |
| `lead-generation-popup-specialist` | Plan, write, audit, and improve website lead-capture popups and forms, including offers, coupons, targeting, timing, experiments, and subscriber email follow-up. |
| `nonprofit-engagement-specialist` | Design nonprofit fundraising, volunteer and supporter campaigns with capture, segmentation and email journeys. |
| `poptin-mcp-email-campaigns` | Create and manage email campaigns through Poptin MCP, using a pre-made or saved template or user-provided HTML, previewing and saving the right audience, and leaving a verified draft or explicitly confirmed send or sched… |
| `publisher-audience-growth-specialist` | Design publisher newsletter, membership and subscription-growth campaigns, capture, audience segments and lifecycle email journeys. |
| `real-estate-marketing-specialist` | Plan property inquiry, viewing, listing-alert and real-estate service marketing with capture forms, consent-based segments and follow-up journeys. |
| `saas-email-marketing-specialist` | Plan, draft, audit, and improve permission-based SaaS email marketing, including campaigns, signup forms and popups, approved incentives, segmentation, onboarding, activation, trial conversion, adoption, retention, and e… |
| `security-services-marketing-specialist` | Design campaigns, lead capture, segmentation and nurture for cybersecurity, managed security, physical security and alarm services. |
| `travel-marketing-specialist` | Design travel inspiration, quote-request and booking-related marketing campaigns with capture, segmentation and lifecycle journeys. |

## ⑫ 询盘、报价与成交

回复询盘、出报价单、推进成交

### [DeepSeek 外贸获客插件（dsh-waimao）](collections/dsh-waimao/README.md)

DeepSeek Harness 的外贸插件：Google 三层搜客、WhatsApp 客服、邮件跟进、报价 PDF。 · [上游仓库](https://github.com/shine-233/dsh-waimao) · MIT

| Skill | 作用 |
|---|---|
| `waimao` | 外贸获客方法论：三层搜索→线索加工(提取/过滤/ICP评分)→邮箱验证→开发信→跟进序列→CRM→SOP阶段机(人工审批)→知识库→定时任务→WhatsApp。何时用哪个工具、标准作业流程。 |
