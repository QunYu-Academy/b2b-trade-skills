# AI 营销团队 120 技能（aaron-marketing-skills）

> 120 个营销 skill，覆盖品牌叙事、SEO/GEO、社媒、邮件、付费广告、红人、新品发布 7 个方向，每个方向配审核关卡（如 CORE-EEAT 内容质量、CITE 域名可信度）。原 seo-geo-claude-skills 的…

- 来源：[github.com/aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills)（开源社区，作者 aaron-he-zhu）
- 收录版本：[`64e7704`](https://github.com/aaron-he-zhu/aaron-marketing-skills/tree/64e7704e7695e851974900481604d32f6474e998)，2026-12-11
- 许可证：Apache-2.0
- 外贸环节：⑤ 内容与多语种文案
- 群鱼学院介绍页：https://qunyuai.com/skills/aaron-marketing-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install aaron-marketing-skills@b2b-trade-skills
```

## 包含的 Skill（120 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `ad-account-auditor` | Use when auditing a paid ad account for incremental contribution, wasted spend, or measurement integrity before scaling; runs a typed 20-item ROAS pro… | `ad/activate/ad-account-auditor` |
| `ad-creative-builder` | Use when the user asks to "write ad copy", "generate RSA headlines", or "build ad creative at volume"; produces ad units — RSA headlines/descriptions,… | `ad/orchestrate/ad-creative-builder` |
| `ad-test-designer` | Use when the user asks to "design an A/B test", "set up a creative/landing test", "run an incrementality test", or "is this result statistically and p… | `ad/orchestrate/ad-test-designer` |
| `advocacy-program-designer` | Use when the user asks to "design an employee advocacy program", "set up founder-led sharing", or "build a share kit for the team"; produces an advoca… | `social/craft/advocacy-program-designer` |
| `attribution-reconciler` | Use when platform-reported conversions disagree with GA4/ecommerce, when you suspect Meta and Google are double-counting the same sales, or for a stan… | `ad/scale/attribution-reconciler` |
| `audience-belief-mapper` | Use when the user asks to "map what our buyers believe", "capture the objections we keep hearing", or "find the switching forces that move the beachhe… | `narrative/trace/audience-belief-mapper` |
| `audience-mapper` | Use when the user asks to "analyze my target audience", "build an audience profile for influencer targeting", "research a niche community", or "deep-d… | `influencer/scout/audience-mapper` |
| `audience-segment-builder` | Use when the user asks to "build audience segments from my customer list", "make value-based / lookalike seed lists", "set up exclusion / suppression… | `ad/research/audience-segment-builder` |
| `bid-strategy-planner` | Use when the user asks to "pick a bid strategy", "set a tCPA/tROAS target", or "plan the learning-phase entry"; produces a bid-strategy choice (tCPA /… | `ad/orchestrate/bid-strategy-planner` |
| `brand-language-codifier` | Use when the user asks to "codify our brand voice", "define naming rules for our products and tiers", or "write the tone-of-voice guide with banned ph… | `narrative/architect/brand-language-codifier` |
| `brief-generator` | Use when the user asks to "create an influencer brief" or "write a campaign brief"; produces a structured creator brief with deliverables, key message… | `influencer/target/brief-generator` |
| `budget-optimizer` | Use when the user asks to "allocate my influencer budget", "optimize spend across tiers", or "compare budget scenarios"; produces a tier/platform/cont… | `influencer/target/budget-optimizer` |
| `budget-pacing-monitor` | Use when the user asks to "check pacing", "am I over/under-spending", "is this campaign on track to hit budget", or "why did spend spike/stall mid-fli… | `ad/scale/budget-pacing-monitor` |
| `campaign-architect` | Use when the user asks to "plan my paid account structure", "pick Search vs PMax", "lay out ad groups / asset groups", or "audit paid-vs-organic canni… | `ad/research/campaign-architect` |
| `campaign-planner` | Use when the user asks to "plan an influencer campaign", "build a campaign blueprint", "track or close a creator campaign", or "record a late campaign… | `influencer/target/campaign-planner` |
| `category-narrative-mapper` | Use when the user asks to "map the category narrative", "tear down how competitors tell their story", or "find the language conventions in our market"… | `narrative/trace/category-narrative-mapper` |
| `channel-portfolio-planner` | Use when the user asks to "pick which social channels to run", "should we be on X platform or 小红书", or "plan our organic social channel portfolio"; pr… | `social/explore/channel-portfolio-planner` |
| `channel-registry` | Use when the user asks to register/query a social channel, record channel state, cadence, governance, voice adaptation, UGC permission, or advocacy fa… | `protocol/channel-registry` |
| `cold-outbound-sequencer` | Use when the user asks to "build a B2B cold-outbound sequence", "design reply-triage branching", "plan a domain warmup / sending throttle", or "make m… | `email/deliver/cold-outbound-sequencer` |
| `community-launch-runner` | Use when the user asks to "launch on Product Hunt / Hacker News", "prepare community or directory launch submissions", or "plan the launch submission… | `launch/mobilize/community-launch-runner` |
| `competitor-analysis` | Use when the user asks to "analyze competitors" or "竞品分析"; benchmarks competitor keywords, content, backlinks, AI citations, and traffic share into st… | `seo-geo/survey/competitor-analysis` |
| `competitor-tracker` | Use when the user asks to "track competitor influencer marketing", "see who my rivals partner with", or "benchmark my influencer program"; produces a… | `influencer/target/competitor-tracker` |
| `consent-registry` | Use when the user asks to "log this subscriber''s opt-in", record unsubscribes/complaints, or query lawful basis; curates pseudonymous consent facts t… | `protocol/consent-registry` |
| `content-amplifier` | Use when the user asks to "amplify influencer content with paid media", "set up whitelisting or Spark Ads", "decide which posts to boost", "repurpose… | `influencer/activate/content-amplifier` |
| `content-gap-analysis` | Use when the user asks to "find content gaps", "竞品写了什么", or "还应该写什么"; builds a competitor-relative coverage map of missing topics, keyword gaps, and e… | `seo-geo/survey/content-gap-analysis` |
| `content-quality-auditor` | Use when auditing content quality, E-E-A-T, or publish readiness; runs a typed 80-item CORE-EEAT profile with evidence coverage, veto checks, and a fi… | `seo-geo/tune/content-quality-auditor` |
| `content-writer` | Use when the user asks to "write SEO content", "draft a blog post / landing page", "update outdated content", or "fix traffic/ranking decay"; two mode… | `seo-geo/implement/content-writer` |
| `contract-helper` | Use when the user asks to "draft an influencer contract", "review these agreement terms", or "build a partnership template"; produces a full influence… | `influencer/activate/contract-helper` |
| `conversion-signal-qa` | Use when the user asks to "QA my conversion tracking before launch", "check my UTMs / pixel / event firing", "set up a tracking pre-flight", or "set t… | `ad/activate/conversion-signal-qa` |
| `conversion-value-mapper` | Use when the user asks to "set up conversion values so tROAS optimizes profit not orders", "map margin onto my purchase value", "build value rules for… | `ad/activate/conversion-value-mapper` |
| `creator-content-auditor` | Use when the user asks to "review this influencer content" or "check if this post meets brand guidelines"; runs the typed STAR pre-publish gate, score… | `influencer/activate/creator-content-auditor` |
| `creator-registry` | Use when the user asks "what did we pay this creator last time" or to "update the creator roster"; curates creator identity, rate, rights, exclusivity… | `protocol/creator-registry` |
| `crisis-response-planner` | Use when the user asks to "build our social crisis protocol", "mentions are exploding — what do we do first", or "when do we pause the posting queue";… | `social/host/crisis-response-planner` |
| `dark-social-attributor` | Use when the user asks to "figure out where our direct traffic really comes from", "measure dark social", "add a how-did-you-hear-about-us field", or… | `social/observe/dark-social-attributor` |
| `deliverability-qa` | Use when the user asks to "run a deliverability pre-flight before I send", "check my SPF/DKIM/DMARC/BIMI", "why am I landing in spam / promotions", or… | `email/setup/deliverability-qa` |
| `domain-authority-auditor` | Use when auditing domain authority, trust, or citation credibility; runs a peer-relative 40-item CITE profile with evidence coverage and verified mani… | `seo-geo/evaluate/domain-authority-auditor` |
| `dynamic-content-personalizer` | Use when the user asks to "personalize the email", "add merge tags / dynamic content", "set up conditional blocks per segment", or "make first-name an… | `email/engage/dynamic-content-personalizer` |
| `early-access-designer` | Use when the user asks to "design an early access program", "set up a waitlist and beta stages", or "define beta graduation criteria"; produces a wait… | `launch/research/early-access-designer` |
| `email-creative-builder` | Use when the user asks to "write the email", "draft subject lines", or "build email creative"; produces the pre-click unit — subject-line variants + p… | `email/engage/email-creative-builder` |
| `email-quality-auditor` | Use when the user asks to "audit an email program" or "is this campaign safe to send"; runs a typed 20-item SEND profile with authentication, consent,… | `email/deliver/email-quality-auditor` |
| `email-render-builder` | Use when the user asks to "build the email HTML", "make this email responsive", "fix dark-mode rendering", or "QA the email across clients"; produces… | `email/engage/email-render-builder` |
| `email-sequence-designer` | Use when the user asks to "design a welcome flow", "set up an abandoned-cart sequence", "build a light re-engagement branch inside a lifecycle flow",… | `email/nurture/email-sequence-designer` |
| `engagement-inbox-manager` | Use when the user asks to "triage our comments, DMs, and mentions", "draft replies to this thread", "can we repost this fan post", or "set up inbox SL… | `social/host/engagement-inbox-manager` |
| `entity-registry` | Use when the user asks to "optimize entity presence", reconcile an entity identity, or update canonical Knowledge Graph facts; audits and maintains ma… | `protocol/entity-registry` |
| `fatigue-frequency-manager` | Use when the user asks to "is my ad fatiguing", "why is CTR dropping at scale", or "should I rotate creative / widen the audience"; reads frequency, C… | `ad/scale/fatigue-frequency-manager` |
| `fit-scorer` | Use when the user asks to "score this influencer", "rank these creators for our campaign", or "tell me which influencer is the best fit"; produces the… | `influencer/scout/fit-scorer` |
| `geo-content-optimizer` | Use when the user asks to "optimize for AI citations"; improves citation readiness for ChatGPT, Perplexity, AI Overviews, Gemini, and Claude. | `seo-geo/implement/geo-content-optimizer` |
| `inbox-placement-monitor` | Use when the user asks to "track where my emails are actually landing after I send", "read my seed-list inbox vs spam vs promotions results", "trend m… | `email/deliver/inbox-placement-monitor` |
| `influencer-discovery` | Use when the user asks to "find influencers", "build an influencer list", or "discover creators in [niche]"; produces a multi-platform candidate pool,… | `influencer/scout/influencer-discovery` |
| `keyword-research` | Use when the user asks to "find keywords", "挖词", or "搜什么词"; prioritizes search volume, keyword difficulty, intent, and topic clusters from provided or… | `seo-geo/survey/keyword-research` |
| `landing-experience-checker` | Use when the user asks to "pre-launch check the landing page", "run a Quality-Score preflight", or "verify ad-to-page message match before launch"; pr… | `ad/orchestrate/landing-experience-checker` |
| `landing-optimizer` | Use when the user asks to "optimize our landing page for influencer traffic", "fix our promo-code landing page", or "improve conversion from a creator… | `influencer/report/landing-optimizer` |
| `launch-asset-packager` | Use when the user asks to "package the launch assets", "build a press kit", or "prep the store listing and go-live checklist"; produces a tier-scoped… | `launch/assemble/launch-asset-packager` |
| `launch-day-conductor` | Use when the user asks to "run my launch day", "build a launch day runbook / war room", or "decide CONTINUE or ROLLBACK after the push"; produces a pr… | `launch/mobilize/launch-day-conductor` |
| `launch-feedback-synthesizer` | Use when the user asks to "triage launch feedback", "cluster reviews, comments, and board posts into themes", or "set up a you asked, we shipped loop"… | `launch/prove/launch-feedback-synthesizer` |
| `launch-monitor` | Use when the user asks to "monitor my launch", "track our Product Hunt / Hacker News ranking", or "watch the launch window"; runs the T-0 to T+30 wind… | `launch/prove/launch-monitor` |
| `launch-readiness-auditor` | Use when the user asks to "audit our launch plan", "are we ready to launch", or evaluate launch execution/outcomes; runs one typed RAMP preflight, exe… | `launch/mobilize/launch-readiness-auditor` |
| `launch-registry` | Use when the user asks to "log this launch", query a launch date/embargo, record a stage transition, or update submissions/outcomes; curates launch fa… | `protocol/launch-registry` |
| `launch-retro-analyzer` | Use when the user asks to "run a launch retro / post-mortem", "compare launch results vs targets by channel", or "decide what to keep or kill for the… | `launch/prove/launch-retro-analyzer` |
| `launch-tier-planner` | Use when the user asks to "plan my launch tier", "how big should this launch be", or "build a launch risk register with kill criteria"; produces a tie… | `launch/research/launch-tier-planner` |
| `launch-window-planner` | Use when the user asks to "pick a launch date", "plan the launch window", or "set the embargo and lift time"; produces a candidate-window comparison t… | `launch/research/launch-window-planner` |
| `list-growth-designer` | Use when the user asks to "grow my email list", "design a lead magnet / signup incentive", "set up double opt-in", or "plan a referral / recommendatio… | `email/setup/list-growth-designer` |
| `list-hygiene-monitor` | Use when the user asks to "watch my list health over time", "flag decaying / unengaged subscribers on a schedule", "why is my open rate drifting down… | `email/setup/list-hygiene-monitor` |
| `list-segment-builder` | Use when the user asks to "build email segments from my list", "make engaged / lapsed / RFM segments", "set up cart-abandoner or lifecycle-stage audie… | `email/setup/list-segment-builder` |
| `memory-management` | Use when the user asks to "remember project context", review saved findings, initialize runtime memory, archive stale work, reconcile notes, or erase… | `protocol/memory-management` |
| `message-house-builder` | Use when the user asks to "build a message house", "write a PR-FAQ for our launch", or "define the launch narrative and value pillars"; derives from t… | `launch/assemble/message-house-builder` |
| `message-system-architect` | Use when the user asks to "author our durable brand message hierarchy", "build the brand message house that seeds the canon", or "define the main narr… | `narrative/architect/message-system-architect` |
| `message-test-designer` | Use when the user asks to "test our messaging before we scale it", "design a message-market-fit panel", or "run a 5-second comprehension test on our n… | `narrative/evaluate/message-test-designer` |
| `momentum-planner` | Use when the user asks to "keep the launch momentum going after launch week", "plan a changelog / release-notes cadence as GTM", or "is this update wo… | `launch/prove/momentum-planner` |
| `narrative-baseline-mapper` | Use when the user asks to "map what our surfaces say today", "inventory our current messaging", or "find the gap between what we say and what we mean"… | `narrative/trace/narrative-baseline-mapper` |
| `narrative-cascade-planner` | Use when the user asks to "plan how our narrative lands on every surface", "write per-surface message-match specs", or "brief each creative builder fr… | `narrative/land/narrative-cascade-planner` |
| `narrative-drift-monitor` | Use when the user asks to "check if our surfaces have drifted from the canon", "watch for competitor repositioning", or "define when we should reposit… | `narrative/evaluate/narrative-drift-monitor` |
| `narrative-enablement-kit` | Use when the user asks to "make everyone tell the same story", "write our elevator pitch ladder", or "build a spokesperson Q&A and approved boilerplat… | `narrative/land/narrative-enablement-kit` |
| `narrative-quality-auditor` | Use when the user asks to "audit our brand narrative" or "is this message on-canon"; runs separate typed TALE truth, system, or effectiveness profiles… | `narrative/evaluate/narrative-quality-auditor` |
| `narrative-registry` | Use when the user asks to record/query the brand narrative canon, tagline, message hierarchy, voice/naming rules, or a canon re-version; curates compl… | `protocol/narrative-registry` |
| `narrative-resonance-monitor` | Use when the user asks to "measure how our narrative is landing", "track echo rate against our canon lexicon", or "check how AI answer engines describ… | `narrative/evaluate/narrative-resonance-monitor` |
| `newsletter-monetization-planner` | Use when the user asks to "monetize my newsletter", "build a sponsorship rate card", or "model paid-subscription revenue"; produces a revenue model (p… | `email/nurture/newsletter-monetization-planner` |
| `offer-claims-registry` | Use when the user asks to "register this claim", "log our current offers", or "where is the proof for this figure"; curates claim wording, evidence, d… | `protocol/offer-claims-registry` |
| `offsite-signal-analyzer` | Use when the user asks to "analyze backlinks", "analyze my off-site signals", or "track AI traffic / ChatGPT / Perplexity referrals"; profiles referri… | `seo-geo/evaluate/offsite-signal-analyzer` |
| `on-page-seo-checker` | Use when the user asks to "audit on-page SEO" or "diagnose why a single page dropped"; scores titles, meta, header structure, keyword placement, links… | `seo-geo/tune/on-page-seo-checker` |
| `outreach-manager` | Use when the user asks to "write influencer outreach", "follow up with a creator", "pitch a journalist, hunter, or launch partner", or "negotiate part… | `influencer/activate/outreach-manager` |
| `page-play-builder` | Use when the user asks to "build programmatic SEO pages", "generate pages at scale", "rank on a high-authority third-party site", "borrow domain autho… | `seo-geo/implement/page-play-builder` |
| `paid-measurement-loop` | Use when the user asks to "read back" a paid campaign change, "did this ad change work", or "compare ROAS/CPA before and after"; reads ROAS/CPA agains… | `ad/scale/paid-measurement-loop` |
| `participation-warmup-planner` | Use when the user asks to "plan the participation ramp before we promote", "how much account history or karma do we need in this community", or "desig… | `social/explore/participation-warmup-planner` |
| `performance-analyzer` | Use when the user asks to "analyze influencer campaign performance", "compare influencers", or "find what content worked"; produces metric scorecards… | `influencer/report/performance-analyzer` |
| `performance-monitor` | Use when the user asks to "generate an SEO report", "出月报", "set SEO alerts", or "排名掉了提醒我"; two modes — report builds multi-metric traffic/ranking/auth… | `seo-geo/evaluate/performance-monitor` |
| `pitch-narrative-builder` | Use when the user asks to "build our pitch deck narrative", "write a fundraising story", or "structure the sales pitch narrative"; derives from the na… | `narrative/land/pitch-narrative-builder` |
| `placement-exclusion-manager` | Use when the user asks to "build my brand-safety exclusion lists", "set placement / topic / content exclusions before launch", "add network and audien… | `ad/activate/placement-exclusion-manager` |
| `platform-norm-profiler` | Use when the user asks to "build the norm card for this platform", "what are the char limits and visible-fold cutoffs here", "is the LinkedIn link-in-… | `social/explore/platform-norm-profiler` |
| `positioning-mapper` | Use when the user asks to "map our positioning", "name our competitive alternatives", or "pick a beachhead segment for the launch"; produces a Dunford… | `launch/research/positioning-mapper` |
| `positioning-truth-tracer` | Use when the user asks to "check our positioning against what we can actually ship", "trace which differentiators we can defend", or "reconcile the po… | `narrative/trace/positioning-truth-tracer` |
| `preference-frequency-manager` | Use when the user asks to "build a preference center", "set up a frequency opt-down ladder", "give people a step-down instead of unsubscribe", or "des… | `email/nurture/preference-frequency-manager` |
| `press-media-relations` | Use when the user asks to "build a media list for my launch", "write a launch press release", or "pitch press under embargo"; produces a three-tier me… | `launch/mobilize/press-media-relations` |
| `pricing-packaging-planner` | Use when the user asks to "plan launch pricing", "design pricing tiers / packaging", or "set up a launch discount / early-bird offer"; produces a laun… | `launch/assemble/pricing-packaging-planner` |
| `product-feed-optimizer` | Use when the user asks to "optimize my Shopping feed", "fix product disapprovals", "improve product titles/attributes", or "build feed-driven PMax ass… | `ad/research/product-feed-optimizer` |
| `proof-point-packager` | Use when the user asks to "package our proof points", "build reusable stat cards and case snippets", or "put proof where each pillar makes its claim";… | `narrative/land/proof-point-packager` |
| `rank-tracker` | Use when the user asks to "track rankings" or "查排名"; measures keyword and SERP-position deltas over time from provided exports or connected tools, inc… | `seo-geo/evaluate/rank-tracker` |
| `reactivation-specialist` | Use when the user asks to "build a win-back campaign", "re-engage lapsed subscribers", "run a re-permission / re-consent sweep", or "sunset my dead li… | `email/nurture/reactivation-specialist` |
| `report-generator` | Use when the user asks to "create a campaign report", "build an executive summary", or "deliver client results"; produces audience-tailored influencer… | `influencer/report/report-generator` |
| `roi-calculator` | Use when the user asks to "calculate influencer ROI", "prove campaign value", or "what was our ROAS"; produces direct ROI/ROAS, earned media value, at… | `influencer/report/roi-calculator` |
| `sales-enablement-kit` | Use when the user asks to "build battle cards", "prep the sales team for launch", or "write the internal launch FAQ"; produces the internal enablement… | `launch/assemble/sales-enablement-kit` |
| `search-term-miner` | Use when the user asks to "mine my search terms", "find new keywords from converting queries", "build a negative-keyword list", or "cut wasted paid sp… | `ad/research/search-term-miner` |
| `send-experiment-designer` | Use when the user asks to "design an email A/B test", "set up a multivariate subject/CTA test", "run a send-time test", "build a hold-out group", or "… | `email/deliver/send-experiment-designer` |
| `serp-analysis` | Use when the user asks to "analyze the SERP" or "SERP分析"; maps SERP features, layout, ranking factors, search intent, AI Overviews, and snippet opport… | `seo-geo/survey/serp-analysis` |
| `serp-markup-builder` | Use when the user asks to "optimize meta tags", "write title tags / meta descriptions", "add Open Graph or Twitter cards", or "generate schema / JSON-… | `seo-geo/implement/serp-markup-builder` |
| `share-of-voice-tracker` | Use when the user asks to "track our share of voice", "what share of the conversation do we own vs competitors", or "trend our SOV this quarter"; comp… | `social/observe/share-of-voice-tracker` |
| `short-video-scripter` | Use when the user asks to "script this short video", "write a TikTok / Reels / Shorts script", "给这条抖音或视频号视频写脚本", or "fix the hook — viewers drop off i… | `social/craft/short-video-scripter` |
| `site-structure-optimizer` | Use when the user asks to "plan my site structure", "design the page hierarchy / navigation / URL taxonomy", "fix internal linking", or "find orphan p… | `seo-geo/tune/site-structure-optimizer` |
| `social-calendar-builder` | Use when the user asks to "build our social posting calendar", "set weekly slots and queue depth per channel", or "plan the evergreen recycle rotation… | `social/craft/social-calendar-builder` |
| `social-creative-builder` | Use when the user asks to "turn this idea into posts for every platform", "write the X thread / LinkedIn post / 小红书 note", or "spec the carousel slide… | `social/craft/social-creative-builder` |
| `social-measurement-loop` | Use when the user asks to "run the weekly social readout", "which denominator does our engagement rate use", or "which posts won this week and what ch… | `social/observe/social-measurement-loop` |
| `social-pulse-monitor` | Use when the user asks to "monitor brand mentions", "set up social listening", "did anything spike about us this week", or "watch these accounts for b… | `social/observe/social-pulse-monitor` |
| `social-quality-auditor` | Use when the user asks to "audit our social presence" or "is this batch safe to publish"; runs either the typed ECHO asset gate or a separate program-… | `social/host/social-quality-auditor` |
| `social-selling-planner` | Use when the user asks to "set up my founder social-selling routine", "build a daily engagement block for target accounts", or "turn funding / hiring… | `social/host/social-selling-planner` |
| `story-bank-builder` | Use when the user asks to "build a story bank", "collect our origin and customer stories", or "assemble reusable proof stories for the message"; assem… | `narrative/architect/story-bank-builder` |
| `strategic-narrative-designer` | Use when the user asks to "design our change narrative", "build the old-world-to-new-game story arc", or "frame the shift our category is undergoing";… | `narrative/architect/strategic-narrative-designer` |
| `subject-line-lab` | Use when the user asks to "generate subject line variants", "pre-score my subject lines", or "will this subject get truncated / trigger spam filters";… | `email/engage/subject-line-lab` |
| `technical-seo-checker` | Use when the user asks to "check technical SEO"; audits crawlability, indexing, Core Web Vitals, robots.txt, sitemaps, canonicals, redirects, and migr… | `seo-geo/tune/technical-seo-checker` |
| `trend-spotter` | Use when the user asks to "find trending topics", "what trends should my brand jump on", or "time a campaign around a cultural moment"; produces a ran… | `influencer/scout/trend-spotter` |
| `voice-dossier-builder` | Use when the user asks to "codify how our founder sounds", "build a founder voice dossier", or "set our content pillars"; runs an 80%-extraction inter… | `social/explore/voice-dossier-builder` |
