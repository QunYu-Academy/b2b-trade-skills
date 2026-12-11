# 调研与网站定义

用于从产品名启动新站、重大改造、信息架构重做或范围不清的任务。先完成研究与综合，只把会改变商业结果的决定交给用户。

## 从最小输入开始

唯一必要输入可以只是产品或工业服务名称。先读取已有品牌资料、网站代码和内容，再扩展：

- 英文行业词、产品同义词、材料/工艺词、应用词；
- `supplier / manufacturer / OEM / custom / wholesale / distributor` 等采购修饰词；
- 目标市场和买家角色的任务、风险、采购证据与常见异议；
- 产品类别、规格维度、应用、能力、质量和询盘路径。

用户提供竞品、Ahrefs/Semrush 导出、品牌规范或历史询盘是增强项，不提供也继续。搜索样本不足或结果不相关时明确限制，不编造确定性。

## 竞争研究的边界

快速扫描约十个高相关自然结果，深研少量真正同类的业务/内容对标；数量根据行业稀缺度调整，不为凑数加入目录站或零售站。每个深研对象只回答：

- 它服务哪些买家任务；
- 有哪些独立页面模板和内容实例；
- 页面以什么证据降低采购风险；
- CTA、RFQ 和内容路径如何衔接；
- 有什么缺口值得用原创方案解决。

竞争站只能作为内容和 IA 证据，不能成为本站配色、字体、卡片、布局、组件几何或视觉 diff 真源。第一方旧站/Figma 只有在用户确认所有权或迁移授权后，才可作为高保真设计证据。

## 从 URL 归纳模板

不要把每个 URL 当成一个页面实现。先按结构、交互和买家任务聚类：

- Home；
- Product index/category 与 Product detail；
- Application/Solution；
- Capability/Factory/Quality；
- Case study；
- Resources/Article；
- About/Trust；
- Contact/RFQ；
- 共享 Header、导航、搜索和 Footer。

产品、文章、案例和方案通常是 Payload 内容实例，由共享 route pattern 渲染。只有结构或行为确实不同才增加模板。

## 首版范围

首版应“小而完整”：买家能理解产品、验证供应商、找到适用性并提交合格询盘。对每个候选页面登记：

`buyer job → required evidence → primary action → measurement → code template / CMS instance`

删除没有独立买家任务、证据或转化作用的页面。一级导航目的地必须进入首版实现或明确排除，不能长期指向 `#`、404 或标题占位页。

## `SITE.md` 持久合同

新站或重大改造在研究收敛后维护仓库根 `SITE.md`。它保存网站本身需要长期维护的事实，不保存临时工作笔记。

建议结构：

```markdown
# Site Definition

## Business
- company / product / service
- confirmed facts and prohibited claims

## Buyers and markets
- roles, markets, buying jobs, objections

## Conversion
- primary CTA, qualified inquiry definition, exclusions

## Scope
- locales, must templates, route patterns, navigation destinations
- Payload content instances and code-owned structure

## Evidence and content
- available proof, missing proof, placeholder/noIndex policy

## Acceptance
- observable site, CMS, RFQ, Preview and release outcomes

## Non-goals and decisions
- excluded work and high-impact confirmed decisions
```

把未确认假设标为 `provisional`，用户确认后再改为事实。范围、买家、主转化、locale 或可公开证据发生重大改变时，更新受影响章节并重新验证相关页面。

清晰的小改动若已有 README、代码和 Content Contract 足以表达事实，不创建 `SITE.md`。该文件只记录网站长期事实，不收录临时工作记录、密钥或聊天摘要。

## 用户确认

研究后一次集中确认：目标买家和市场、首版 must 模板、可公开事实、locale、主 CTA、有效询盘口径、非目标和原创视觉的抽象方向。每轮最多询问三个真正改变结果的问题，并给推荐、理由和安全默认值；不要让用户代替专业实现者设计 Schema 或技术架构。

## 专项技术手册

- 搜索 query matrix、Top 10 扫描、Top 5 深挖、模板/实例区分和研究证据：读 [B2B 竞品研究、网站规划与获客架构](competitive-research-and-site-planning.md)。
- 页面级采购任务、证据、CTA、信任、文案和 Production 后 CRO：读 [外贸 B2B 网站转化与页面最佳实践](b2b-conversion-optimization-and-page-best-practices.md)。
