---
name: b2b-builder
description: >-
  研究、设计、构建、改造、审计、测试或发布以询盘为目标的外贸 B2B 网站，覆盖原创视觉、
  Next.js、Payload CMS、产品目录、RFQ、SEO、安全和 Vercel/Supabase/R2 交付。仅使用既有字段
  上传或修改普通内容时不使用；应改用该网站专属内容工具。
---

# B2B Builder

交付“买家决策路径 + 原创设计系统 + 固定代码模板 + Payload 内容真源 + 可验证询盘 + 可维护发布”。默认适用于制造商、供应商、OEM/ODM、工业服务商和出口企业。

## 先判断任务

- **新建或重大改造**：先用小白语言说明完整旅程，再研究业务、定义范围、完成视觉、整站、CMS、Preview 和交接。
- **局部工程变更**：追踪 route、owner、schema、类型、消费者和测试，只修改受影响链路。
- **审计或事故**：先读取真实代码、运行状态、日志和复现证据；诊断不自动扩展为修复或发布。
- **内容运营**：仅使用既有字段发布产品、文章或文案时，改用网站专属内容工具；schema、模板、权限或契约变化才使用本 Skill。

新站和重大改造把长期网站事实写入 `SITE.md`，把可复用视觉意图写入 `DESIGN.md`。小改动不为形式完整新建文件。

## 标准交付基线

除非用户明确要求不同方案，或现有系统形成无法兼容的硬约束，不向非技术用户抛出技术选型：

- **Web**：Next.js App Router、严格 TypeScript、Tailwind CSS v4、shadcn/ui；公开页面使用原创领域组件，后台优先使用 Payload 官方 Admin 组件。
- **CMS**：Payload，固定模板优先；标准安装与核心 `payload` 精确同版本的 Form Builder、SEO、Redirects 和 S3 Storage 官方插件；首发默认同时交付 `en` 与 `zh-CN` 两个公开 locale。首次接入最终 Supabase 时由 Agent 幂等初始化一个可长期使用的初始管理员，不把 first-user 建号转嫁给用户，也不在每次部署时重建。
- **数据与媒体**：A/B/C 静态方向图、四个真实交互校准页和其余核心模板先在最终 Next.js 项目中用最小类型化 fixture 完成；正式 Payload 字段要等范围内全部唯一模板、导航、关键状态和内容职责完成一次整站回顾后再建模。首次接入即创建或绑定网站最终 Supabase Postgres 与一个最终 R2 `public-media` bucket，不建立 SQLite/local-media 过渡站，也不默认建设第二媒体备份桶；接管后的业务内容只通过 Payload 写入。
- **询盘**：Form Builder submission collection 是标准站唯一询盘写入真源；前台使用品牌化类型安全 renderer，并统一经过 Turnstile、服务端校验、幂等、限速、归因、Consent、业务状态和 outbox。默认一个客户收件邮箱，通过 Payload 邮件适配器与 Resend 异步通知。
- **交付**：Vercel 承载 Preview 与 Production；正式发布前验证真实数据库恢复点、R2 媒体持久化与清理边界、Turnstile、询盘后台、测试邮件、SEO 和安全。

Agent 负责技术决策、配置和验证。只有业务事实、审美反馈、必要授权、测试收信确认和 Production 发布需要用户参与；每次只给用户一个明确动作。发生硬约束时，先说明原因和推荐替代，不给用户罗列无关方案。

## 按任务加载

- 开场路线、阶段定位和小白引导：读 [用户旅程与阶段导航](references/user-journey-and-guidance.md)。
- 市场、买家、竞品内容、页面范围和 `SITE.md`：读 [调研与网站定义](references/discovery-and-site-definition.md)。
- A/B/C 方向图、四页校准、AI 配图、`DESIGN.md` 和组件系统：读 [视觉设计与 WebView](references/visual-design-and-webview.md)。
- 工业产品族、型号、SKU、规格、筛选、比较和导入：读 [工业产品目录模型](references/industrial-product-catalog-model.md)。
- Payload、官方插件、初始管理员、页面绑定、编辑、多语言、内容契约和内容工具：读 [CMS 与内容契约](references/cms-and-content-contract.md)。
- 表单、Turnstile、归因、Consent、询盘后台和测量：读 [询盘转化与测量](references/conversion-rfq-and-measurement.md)。
- 单收件人、Resend、域名认证、Jobs、重试和交接：读 [邮件送达与通知运维](references/email-deliverability-and-notification-operations.md)。
- Vercel、Supabase、R2、Turnstile、Resend 的账号、资源、连接授权、官方用户入口和自动配置：读 [云服务默认配置与自动化](references/cloud-provider-bootstrap.md)。
- SEO、URL、Redirects 和旧站迁移：读 [SEO、URL 与旧站迁移](references/seo-url-and-existing-site-migration.md)。
- PII、权限、保留、删除和安全响应：读 [安全、隐私与数据生命周期](references/security-privacy-and-data-lifecycle.md)。
- 类型、测试、Preview、Provider、Production、监控和恢复：读 [测试、预览与发布](references/testing-preview-and-release.md)。

只读当前任务直接需要的 reference。具体 API 以项目 lockfile、`node_modules` 官方类型和匹配版本官方文档为准；reference 保存跨版本的领域判断，不充当“最新版 API 目录”。

## 建站结果依赖

`买家与范围 → 三套×四页视觉方向图 → 最终 Next.js 中的四个真实交互校准页 → 用 fixture 完成全部唯一核心模板与整站回顾 → 从稳定页面责任反推 schema → 接入最终 Supabase/R2/Payload → 双语内容/询盘/SEO/安全 → Vercel Preview → 获授权的 Production`

- 开场先展示七阶段地图和当前一步；它是用户导航，不是运行时状态机或七次强制审批。
- A/B/C 每套使用相同内容和最小产品 fixture，完整展示 Home、产品类目/列表、具体 SKU 产品详情和行业解决方案。用户可全部否决、选择后继续修改或随时回退；方向图不是三套已开发网站。
- 四个真实校准页面从第一版就具备完整摄影型栅格配图。按产品身份而非卡片数生成：同一产品跨列表与详情复用源图，不同外观产品分别生成；不用 SVG、渐变或灰框冒充产品照和 Banner。
- 这些校准源图不是一次性占位：进入最终 Payload/R2 后，将仍被采用的图片导入 Payload Media，绑定到相应产品、页面或 Banner 字段；此后用户通过 CMS 替换、重传或调整裁切，前台继续消费同一字段。
- 用户可用文字、截图、图片、页面选择或批注修改。定位真实 owner；影响可复用原则时同步 `DESIGN.md`、Token、组件和消费者，局部内容变化不污染设计合同。
- 页面和运营需求决定 Payload schema，不用预建字段限制设计。结构归代码，内容归 Payload；标准站使用固定模板和四个官方插件，不要求用户参与插件选择。
- A/B/C 方向图是静态比较材料；从四个真实交互校准页开始，页面、路由、组件、Token、交互与后续整站都只存在于最终 Next.js 应用。运行环境能直接展示 Next.js 时直接预览；只能通过其他开发服务器展示时，使用可丢弃的透明代理把完整请求和 WebSocket 转发到同一个 Next.js 进程，不在代理壳中复制 JSX、CSS、路由或业务逻辑。
- 首次可交互预览及其后的核心模板扩展由 Next.js 内的最小类型化 fixture 驱动，不让 CMS 阻塞视觉反馈，也不因用户想尽早看到后台就提前猜字段。完成 `SITE.md` 范围内全部唯一模板、一级导航、共享区域、desktop/mobile 关键状态和主要转化路径后，执行一次 CMS 建模准备回顾并形成页面—CMS 矩阵：页面责任与可运营内容归属明确、剩余视觉调整不再改变内容形状，才从真实页面反推 schema。随后一次性接入最终 Supabase/R2/Payload，禁止建立稍后迁移的 SQLite/local-media Payload profile；接入后的 Admin、API 和公开页继续通过同一个 Next.js 入口预览。隔离单元测试可以使用临时替身，但不能把它声明为项目开发、Preview 或验收环境。
- 初始管理员属于最终 Supabase 中的持久认证数据：只在 auth Collection 尚未初始化时通过当前 Payload 版本支持的 first-user 流程创建并验证；同库的沙盒、Vercel Preview 和 Production 复用同一账号记录，不因部署重复创建。不同 origin 的登录 Cookie 不共享，因此各入口可以要求分别登录。账号密码不得写入仓库或 CMS；按 [CMS 与内容契约](references/cms-and-content-contract.md) 完成受控保存、用户交付和丢失后的重置。
- 进入 CMS 媒体接入时，Agent 通过已授权 Cloudflare CLI/API 自动命名、创建、配置并回读网站最终 R2 public-media bucket；不让用户创建或选择 bucket。只有 Provider 无法自动签发 Payload 所需的限桶 S3 凭据时，才在 bucket 已确认后交接一个人工动作。
- Preview 通过不等于获准 Production。缺少外部授权或配置时，暂停在当前步骤，只告诉用户完成一个必要动作；必须由用户进入 Provider 页面时，在对话消息中给出可点击官方深链和当前页面内的唯一操作，不让用户自行寻找菜单。回验后继续。

## 不可破坏的领域边界

- 不伪造认证、产能、客户、案例、流量或业务效果；临时内容标记 provisional，外部 Preview 防索引。
- Form Builder submission 是标准询盘唯一 owner；不要再双写第二个询盘 Collection。写入成功、通知成功和用户看到成功提示是三个独立状态。
- 标准站不注册 RFQ 附件 Collection、字段、生成类型、storage adapter 或环境变量。未来确有图纸上传需求时，作为“schema + 私有 R2 + 扫描 + 授权下载 + 保留/删除 + 测试”的完整受控升级实施，不保留隐藏半成品开关。
- 标准站只有一个最终 R2 `public-media` bucket；不默认增加第二桶、备份 Worker、对象锁、版本保留或每日漏备巡检。客户明确提出归档或灾难恢复目标时才单独设计高级媒体备份。
- 写入服务端重新鉴权、白名单校验、遵循 Payload access 并写后回读；不得直接写 Postgres 绕过 Payload。
- 页面、编辑器和内容工具消费同一版本化 Content Contract 与 `schemaHash`；schema 变化同步完整字段生命链。
- Draft、翻译审核和发布分开；复杂 RichText、关系与结构编辑回到 Payload Admin，不从 DOM 反推 Lexical。
- 生产操作、付费资源和破坏性数据变更需要明确授权；首次上线可使用最终 Supabase/R2，已有生产数据时使用隔离副本或分支，禁止 reset/fresh。

## 完成定义

- 范围中的全部唯一模板、一级导航目的地和关键状态真实存在；四个校准页不是整站替身。
- `SITE.md`、`DESIGN.md`、代码、Payload schema、生成类型和 Content Contract 一致；`en` 与 `zh-CN` 的公开路由、内容、SEO 和切换均有真实证据。
- 初始管理员只创建一次；登录地址、账号和密码已向网站所有者可靠交付，且在实际使用的 Admin origin 完成登录与权限回读。
- Form Builder、SEO、Redirects、R2、Turnstile、单收件邮箱、邮件域名、Jobs、询盘后台、归因和 Consent 在 Preview 真实验证。
- 已运行与风险相称的 typecheck、lint、测试、build、浏览器、Provider 回读、安全、SEO 和恢复检查，并明确未运行项。
- Preview、Production、CMS、RFQ、Media、locale、SEO 和通知只在各自获得真实证据后声明通过。
