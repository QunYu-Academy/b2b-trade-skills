# 49 个投放营销技能（marketing-engineering-skills）

> 49 个营销 skill，偏投放：账户结构审查、广告文案变体、预算分配、归因、异常检测、AI 可见度。

- 来源：[github.com/Ryze-AI-Adgent/marketing-engineering-skills](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills)（开源社区，作者 Ryze-AI-Adgent）
- 收录版本：[`07b4751`](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills/tree/07b47516f77d92e174a1069629e15297bdb07b58)，2026-12-11
- 许可证：MIT（依据：README）
- 外贸环节：⑧ 广告投放
- 群鱼学院介绍页：https://qunyuai.com/skills/marketing-engineering-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install marketing-engineering-skills@b2b-trade-skills
```

## 包含的 Skill（49 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `ab-test-analyzer` | Designs A/B tests before launch and judges them after, from baselines and per-arm results (Google Ads experiments, Meta A/B tests, GA4 or a testing to… | `skills/ab-test-analyzer` |
| `account-structure-review` | Reviews how a Google Ads or Meta account is split into campaigns, ad groups and ad sets, and says where to consolidate or separate, from campaign and… | `skills/account-structure-review` |
| `ad-copy-variant-generator` | Writes new Google responsive search ad assets and | `skills/ad-copy-variant-generator` |
| `ad-extension-audit` | Audits Google Ads assets (formerly ad extensions: sitelinks, callouts, structured snippets, images, business name and logo, call, location, price, pro… | `skills/ad-extension-audit` |
| `ad-spend-allocator` | Reallocates a fixed budget between campaigns inside one ad platform (Google Ads or Meta) using marginal ROAS, budget limitation and learning status fr… | `skills/ad-spend-allocator` |
| `ai-visibility-audit` | Measures where a brand stands against named competitors in ChatGPT, | `skills/ai-visibility-audit` |
| `anomaly-detection` | Flags Google Ads and Meta campaigns whose latest day breaks from their own 14-day baseline on spend, CPC, CTR, conversion rate, CPA or impressions, fr… | `skills/anomaly-detection` |
| `attribution-model-comparison` | Compares how much credit each campaign and channel gets under platform-reported attribution (Google Ads, Meta 7-day click / 1-day view), GA4 data-driv… | `skills/attribution-model-comparison` |
| `audience-overlap-analysis` | Measures overlap between Meta ad sets that still | `skills/audience-overlap-analysis` |
| `bid-strategy-recommendations` | Recommends a Google Ads bid strategy and target for each campaign from campaign history, conversion volume and tracking health. | `skills/bid-strategy-recommendations` |
| `brand-answer-monitoring` | Tracks on a fixed schedule what ChatGPT, Perplexity, Gemini, Claude | `skills/brand-answer-monitoring` |
| `budget-scenario-planner` | Models conversions, CPA and ROAS for one channel at 75%, 100%, 125%, 150% and 200% of its current budget, from a diminishing-returns curve fitted on t… | `skills/budget-scenario-planner` |
| `campaign-naming-convention-builder` | Builds a filterable naming convention for campaigns, ad groups or ad sets and ads across Google Ads and Meta from a name export, then maps every live… | `skills/campaign-naming-convention-builder` |
| `channel-mix-optimizer` | Recommends how to split a fixed total budget across channels (Google Search, Performance Max, Meta prospecting, Meta retargeting, TikTok, Microsoft an… | `skills/channel-mix-optimizer` |
| `citation-source-gap-finder` | Finds the third-party pages that ChatGPT, Perplexity, Gemini, Claude | `skills/citation-source-gap-finder` |
| `client-report-narratives` | Writes the client-facing summary paragraph for a Google Ads and Meta report from the period's results against the previous period and the client's goa… | `skills/client-report-narratives` |
| `competitor-creative-analysis` | Catalogues competitors' live Meta ads from the | `skills/competitor-creative-analysis` |
| `competitor-teardown` | Tears down competitor websites (homepage, pricing and paid landing pages) on positioning, offer, proof, objection handling and CTA, side by side with… | `skills/competitor-teardown` |
| `content-aeo-optimizer` | Rewrites one page so ChatGPT, Perplexity, Gemini, Claude and Google | `skills/content-aeo-optimizer` |
| `content-repurposer` | Turns one long piece (article, webinar transcript, report, podcast transcript) into a fixed set of channel posts, email teasers, ad hooks and a short… | `skills/content-repurposer` |
| `conversion-path-analysis` | Maps the touchpoint sequences, path length and time to conversion from GA4 conversion path data, and classifies each channel as opener, assister, clos… | `skills/conversion-path-analysis` |
| `cpa-diagnostics` | Explains a Google Ads and Meta CPA change between two periods by splitting CPA into CPM, CTR, CPC and conversion rate and tracing it to campaigns, ad… | `skills/cpa-diagnostics` |
| `creative-fatigue-detection` | Finds Meta ads that are wearing out, from an | `skills/creative-fatigue-detection` |
| `day-hour-performance-breakdown` | Finds the days of week and hours of day where Google Ads and Meta convert well or badly, from day and hour segmented exports, and recommends ad schedu… | `skills/day-hour-performance-breakdown` |
| `device-performance-split` | Compares mobile, desktop and tablet performance per campaign on Google Ads and Meta from device-segmented exports, says whether a gap comes from the a… | `skills/device-performance-split` |
| `e2e-seo-assistant` | Runs a full SEO pass on one site from Search Console, a crawl export | `skills/e2e-seo-assistant` |
| `email-sequence-writer` | Writes a triggered email sequence (welcome, lead magnet, trial or demo nurture) with subject lines, preview text and body, from a supplied ICP, offer,… | `skills/email-sequence-writer` |
| `frequency-cap-recommendations` | Finds the frequency at which extra Meta impressions | `skills/frequency-cap-recommendations` |
| `geo-performance-analysis` | Ranks the countries, regions, metros or cities in Google Ads and Meta by CPA or ROAS against the account's own average, from location exports, and rec… | `skills/geo-performance-analysis` |
| `google-ads-audit` | Audits a whole Google Ads account (Search, Performance Max, Shopping) from standard Google Ads exports and ranks every issue by dollars at stake. | `skills/google-ads-audit` |
| `icp-research-assistant` | Builds an ideal customer profile and up to three buyer personas from your own customer list, lost deals and call notes. | `skills/icp-research-assistant` |
| `keyword-cannibalization-check` | Finds where a Google Ads account competes with itself, from the search terms and keyword reports: duplicate keywords, one query served by several ad g… | `skills/keyword-cannibalization-check` |
| `landing-page-audit` | Audits a landing page against its ads, from the URL or screenshots, the ad copy, PageSpeed Insights and GA4. | `skills/landing-page-audit` |
| `linkedin-ads-audit` | Audits a LinkedIn Ads account from Campaign Manager exports, campaign performance plus the demographics report and lead form metrics. | `skills/linkedin-ads-audit` |
| `meta-ads-audit` | Audits a Meta (Facebook and Instagram) ads account | `skills/meta-ads-audit` |
| `microsoft-ads-search-audit` | Audits a Microsoft Advertising (Bing Ads) | `skills/microsoft-ads-search-audit` |
| `pacing-monitor` | Projects month-end spend for each Google Ads and Meta campaign from month-to-date daily spend and the monthly budget, flags campaigns pacing off targe… | `skills/pacing-monitor` |
| `performance-benchmarking` | Benchmarks an account's CTR, CPC, CPM, conversion rate, CPA and ROAS against its own history and against peer accounts the user supplies, segment by s… | `skills/performance-benchmarking` |
| `programmatic-seo-builder` | Builds the page template, data map, URL and title rules, internal | `skills/programmatic-seo-builder` |
| `programmatic-seo-playbook` | Chooses which of 7 proven programmatic SEO plays (entity, pair, | `skills/programmatic-seo-playbook` |
| `quality-score-breakdown` | Explains low Google Ads Quality Scores from the keyword report, names the weak component for each keyword (expected CTR, ad relevance, landing page ex… | `skills/quality-score-breakdown` |
| `reddit-ads-audit` | Audits a Reddit Ads account from a Reddit Ads Manager export with community and placement breakdowns. | `skills/reddit-ads-audit` |
| `retargeting-window-analysis` | Sets retargeting audience windows on Meta from | `skills/retargeting-window-analysis` |
| `roas-forecasting` | Forecasts ROAS and revenue for the next 30, 60 and 90 days as a conservative, expected and best-case range, from daily spend and revenue history, seas… | `skills/roas-forecasting` |
| `search-term-mining` | Finds converting Google Ads search terms that are not yet keywords, groups them into themes and says where each belongs, from the search terms report… | `skills/search-term-mining` |
| `tiktok-ads-audit` | Audits a TikTok Ads account from a TikTok Ads | `skills/tiktok-ads-audit` |
| `utm-tracking-generator` | Generates UTM-tagged URLs and platform tracking templates that land in the right GA4 default channel group, and audits existing source/medium values f… | `skills/utm-tracking-generator` |
| `wasted-spend-finder` | Finds Google Ads and Meta spend with no return from search term, placement, location and ad exports, and turns it into exclusion lists. | `skills/wasted-spend-finder` |
| `weekly-account-summary` | Writes the internal Monday briefing for the people running Google Ads and Meta accounts, from last week's daily exports compared with the week before… | `skills/weekly-account-summary` |
