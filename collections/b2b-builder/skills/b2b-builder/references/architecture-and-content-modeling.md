# 信息架构与内容建模

用于新站、MVP、改版和新增页面类型。目标是先确定“哪些模板为何存在”，用最小内容完成视觉确认，再确定内容归谁并设计 schema。

## 1. 先做小而完整的首版

B2B 外贸站首版通常只需要最短转化闭环：

1. 首页：定位、人群、价值、信任与主 CTA。
2. 产品/服务目录：帮助访客筛选。
3. 产品/服务详情：回答适用场景、能力、证据、流程、限制和 CTA。
4. Blog 列表与文章：承接 SEO、教育和案例。
5. Contact/RFQ：收集产品、规格、数量、国家、时间与文件等合格询盘信息。
6. Header/Footer：导航、联系与合规。

根据真实业务再逐步加入行业频道、解决方案组合、案例、培训、资源中心和独立落地页。标准新站首发默认同时交付 `en` 与 `zh-CN`，但不因为“未来可能有更多语言或市场”而首版建设完整翻译自动化或所有市场模型。

竞品研究以 PRD 的模板类型为范围，不以竞品 URL 数量为范围。首页、Contact、行业解决方案、产品详情/列表/类型、Blog 列表/详情是否进入本轮逐项确认；同一模板下的大量内容实例由后续 CMS 上传，不需要在 mock 阶段重建。竞品只决定内容能力与 IA，不决定视觉。

## 2. 页面清单模板

每条路由先填写：

| 项目 | 要回答的问题 |
| --- | --- |
| route | URL 和动态参数是什么？ |
| audience | 谁为什么来到这里？ |
| job | 用户要完成什么判断？ |
| primary CTA | 唯一主动作是什么？ |
| template | 固定页、列表页、详情模板还是特殊落地页？ |
| owner | 主 Collection / Global 是什么？ |
| shared content | Header/Footer/站点设置从哪里来？ |
| SEO | title、description、canonical、OG、JSON-LD 来源是什么？ |
| empty state | 没内容时隐藏、提示还是 404？ |
| expansion | 下一阶段可能增加什么，但本阶段不做什么？ |

竞品规划还要增加：`contentEvidence`、`viewport/state`、`requiredSections`、`fixtureCount` 和 `visualApproval`；原创视觉另由 design brief、Token 与组件合同管理。用户只要 3 个产品类别时，`fixtureCount` 就是 3；不要为了卡片铺满而生成额外业务实体。

## 3. Collection、Global 与代码常量

| 选择 | 条件 | B2B 示例 |
| --- | --- | --- |
| Collection | 多条、独立 slug、详情页、关系、独立发布周期 | products、services、applications、case-studies、posts、Form Builder submissions |
| Global | 全站只有一份，或固定页面只有一份 | header、footer、site-settings、blog-settings |
| 代码 | 不是业务内容，不应由运营或外部系统修改 | 栅格、组件顺序、图标几何、breakpoints、固定演示 UI |

不要因为现在只有一条服务就错误使用 Global；如果业务语义上可重复，使用 Collection。也不要把所有页面文案塞进一个巨大 `site-settings`。

## 4. 固定模板还是 Blocks

默认选择固定代码模板。只有以下三项同时成立才评估 Blocks：

1. 同一页面类型的不同实例需要显著不同的区块结构。
2. 非技术人员必须频繁自行改变结构，而不仅是改内容。
3. 改结构不能等待代码发版。

标准产品、服务、文章、案例、频道、导航和页脚通常不满足三项。大量一次性营销活动页可能满足。

Blocks 一旦引入会增加 schema、versions、migration、renderer registry、拖拽 UI、响应式约束、可访问性和测试成本。不要把“能拖拽”误当成“更容易维护”。

## 5. 什么应该进入 CMS

视觉校准和整站模板扩展期间只记录候选 owner、内容形状与未知项，不创建正式 Payload 字段。正式字段判断要等 `SITE.md` 范围内全部唯一模板、一级导航、共享区域、desktop/mobile 关键状态和主要转化路径已经在真实 Next.js 应用中完成，并做过一次整站回顾。这里的“全部”按模板类型而不是内容实例数量计算：每种模板使用最小代表 fixture 即可，不要求先制作每个 SKU、方案或文章页面。

进入 CMS 建模前必须同时满足：页面/共享区域的职责明确；客户需要反复维护的内容与留在代码的结构已经能逐项说明；产品分类、具体 SKU、解决方案、导航、媒体和 RFQ 的关系形状不再随普通视觉微调改变；仍未确定的内容职责已显式记录而不是靠猜字段补齐。满足后再从页面—CMS 矩阵反推 schema，并直接在网站最终 Supabase Postgres 与 R2 上建立 Payload、migration 和 Media，不创建 SQLite/local-media 过渡站。

应该进入：

- 客户会反复改的定位、标题、说明、CTA 和联系信息。
- 每条产品、服务、案例或文章不同的数据。
- 分类、标签、作者、关系、发布日期和发布状态。
- 图片、视频、alt、封面、OG 图。
- SEO title、description、canonical、noIndex。
- 需要 CLI、导入任务或第三方系统维护的数据。

通常留在代码：

- 页面区块顺序、布局、视觉、动效和响应式。
- 固定信息图、演示终端、文件树、比较示意和品牌 Logo 几何。
- 从真实数据计算出的计数、步骤编号和状态文案。
- 运营没有修改需求的技术交互提示。

判断标准不是“它是不是文字”，而是“它是不是业务内容，谁维护，是否需要版本与发布”。

## 6. B2B 内容模型建议

详情实体通常拆成：

- identity：名称、slug、短描述、状态、主图。
- positioning：目标人群、问题、结果、限制。
- proof：来源、证据链接、验证日期、案例、指标的证据口径。
- usage：前置条件、步骤、交付物、FAQ。
- conversion：主 CTA、次 CTA、联系或询盘路径。
- relationships：频道、相关内容、相关产品/服务。
- SEO：meta title、description、canonical、OG image、noIndex。

询盘实体通常拆成：

- contact：姓名、公司、工作邮箱、电话/WhatsApp、国家。
- requirement：产品/服务、规格、数量、应用、目标时间和补充说明。
- attachments：图纸、规格书或照片的 Media relationship。
- consent：隐私同意、营销同意及其时间/版本。
- attribution：服务端生成的版本化 first/last/last-non-direct、来源页面、UTM/referrer、Consent 与提交上下文快照；创建后只读，详细契约见 [First-party 询盘归因与 Payload 询盘收件箱](first-party-lead-attribution-and-inquiry-inbox.md)。
- qualification：负责人、内部状态、有效/合格判断和跟进记录；这些字段只允许授权销售角色修改，不对匿名提交者开放。

Form Builder submission collection 是标准询盘唯一 owner。匿名访客只能经过受控 endpoint 的验证、防滥用和归因快照链写入；read/update/delete 仅授权员工。通知、CRM 同步和病毒扫描等慢操作进入 jobs queue，不在请求中阻塞。Payload Admin 按 [Payload Admin 业务页面扩展规范](payload-admin-business-ui-extension.md) 使用官方 List/Edit/Custom View 与 `@payloadcms/ui` 提供询盘收件箱，不另建第二套后台身份和数据真源。

不要把整个详情页做成一段无法复用的大 RichText；也不要把每句静态提示拆成一个字段。结构化程度应服务于筛选、复用、验证和多渠道分发。

## 7. 页面—CMS 矩阵交付物

完成建模后必须输出：

| 页面/区域 | Payload 来源 | 前台直接编辑 | Payload Admin | 留在代码 |
| --- | --- | --- | --- | --- |
| Header | header Global | logo、导航标签 | URL、关系、版本 | 布局、移动菜单行为 |
| 首页 | homepage Global 或主频道文档 | 标题、说明、CTA、图片 | SEO、关系、版本 | 区块顺序、品牌视觉 |
| 详情页 | 对应 Collection doc | 高频标量、小数组、媒体 | RichText、relationship、SEO | 固定章节与栅格 |
| Blog | posts + blog-settings | 标题、摘要、封面 | 正文、作者、SEO | 文章模板 |
| Contact/RFQ | contact-settings + Form Builder forms/submissions | 联系说明与表单提示 | 收件人、隐私文案、询盘工作流 | 表单交互、反滥用策略 |

矩阵要写真实 owner，不能同时让首页从 `homepage` 与某个频道读取同一段 hero。

## 8. 实施顺序

1. 研究业务、买家和页面范围，使用最小 fixture 完成 A/B/C 三套四页视觉方向图。
2. 把用户愿意继续的方向直接实现为最终 Next.js 应用中的四个交互校准页，并通过直接入口或透明代理在产品前端展示；首次预览可使用最小 fixture。
3. 沿同一 Next.js 应用用 fixture 完成范围内全部唯一模板、一级导航、共享区域、desktop/mobile 关键状态和主要转化路径；此阶段继续接受视觉和结构修改，只维护候选 owner，不安装或运行正式 Payload。
4. 执行 CMS 建模准备回顾，形成页面—CMS 矩阵；从已稳定的真实页面和运营任务反推固定模板、Collection/Global、Media、双语字段、RFQ 与 Content Contract。缺少模板或内容职责仍在变化时留在第 3 步，不用空字段预占未来。
5. 创建或绑定网站最终 Supabase Postgres 与 R2，安装 Payload 与四个官方插件，并在最终资源上执行 migration、Media、初始管理员和双语内容验证；接入后的公开页、Admin 与 API 继续走同一 Next.js 入口。
6. 完成前端编辑、角色、并发保护、询盘、邮件、SEO、安全和沙盒集成候选，再部署 Vercel Preview。
7. Preview 可用后让用户配置一个询盘收件邮箱并确认测试邮件；强化测试通过且获得明确授权后才进入 Production。Preview 稳定后生成网站专属内容工具候选，Production contract/hash 对账后定版；CRM、更多语言和高级翻译自动化只有实际业务触发时再加入。

只有满足三条件时才为特定落地页加入 Blocks，不把全站画布化。每一步只声明已有真实证据的结果；用户后续修改可使下游 schema、内容或验证失效并定向重做。
