# CMS 与内容契约

用于 Payload Collections/Globals、页面绑定、前端编辑、多语言、Draft/Preview、Content Contract 和网站专属内容工具。具体 API 必须以项目 lockfile、`node_modules` 官方类型和匹配版本的 Payload 官方能力为准。

## 所有权边界

- 结构、组件组合、route pattern、固定 UI 文案和业务规则归代码。
- 产品、分类、应用、案例、文章、媒体、SEO、可运营导航和公司内容归 Payload。
- Payload 是业务内容唯一写入口；不要直接向 Postgres 写业务记录。
- 固定模板优先。只有同类实例结构经常由非开发者改变并且不能等待代码发布时，才评估 Blocks。

常见模型包括：Product Categories、Product Families、Products/Models、必要时的 Variants、Applications/Solutions、Capabilities、Case Studies、Resources/Posts、Media、Form Builder Forms/Submissions，以及 Site/Header/Footer/SEO/Inquiry Settings 等 Globals。只创建已被页面或运营流程消费的 owner，不为“以后也许用到”增加 Collection。

具体 SKU 产品详情是 Products owner 的主要 schema 输入，但四个校准页本身还不足以开始正式建模。先沿同一个 Next.js 应用完成范围内全部唯一核心模板，再把真实页面中稳定消费的名称、slug、图库、规格/变体、能力或认证证据、下载资料、关联分类/应用和 RFQ 上下文建成字段。provisional fixture 只证明候选内容形状，不得把虚构参数、认证或文件迁入正式内容。

A/B/C 静态方向图、四个真实交互校准页和其余核心模板扩展都不需要 Payload。先用最小类型化 fixture 完成 `SITE.md` 中全部唯一模板、一级导航、共享区域、desktop/mobile 关键状态和主要转化路径，再通过页面—CMS 矩阵确认结构归代码、内容归 Payload，以及每个 owner 的维护任务。只有这次 CMS 建模准备回顾通过后，才创建或绑定网站最终 Supabase Postgres 与 R2，并安装/配置 Payload、四个官方插件、schema、migration 和 Media。接入后，公开页、Admin 与 API 仍由同一个 Next.js 应用提供，并可经同一透明代理在产品前端预览。标准站不建立 SQLite/local-media Payload 过渡 profile，也不执行从临时 CMS 到最终云资源的二次迁移；隔离单元测试可以使用短生命周期替身，但不能冒充开发、Preview 或验收环境。

建模完成后仍允许用户修改。仅改变颜色、字体、间距、裁切、组件外观或不改变内容职责的布局时，只更新 `DESIGN.md`、Token、组件和视图模型；新增/删除可运营内容、改变关系或发布责任时，才同步 schema、migration、生成类型、Content Contract、编辑器、内容工具、缓存和测试。CMS 阶段不是视觉冻结点，但任何结构性回退都必须使受影响的下游证据失效并定向重验。

## 初始管理员与凭据交付

首次 Payload 接入必须同时交付一个真正可登录的初始管理员，不让非技术用户理解或手工完成 first-user bootstrap：

1. 先确认实际 auth Collection、登录字段、角色、已安装 Payload 版本和最终 Supabase 目标，再通过该版本支持的初始化状态或只读用户计数判断是否已经初始化。不得仅凭登录页外观判断，也不得直接查询或写入 Payload adapter 内部表。
2. 只有 auth Collection 尚无首用户时，才通过当前版本的官方 first-user/Admin 流程创建一个 `admin` 角色账号。使用网站专属、可识别且不依赖用户真实邮箱的初始登录标识和强随机密码；该账号不是每次部署都会过期的“临时账号”，除非用户后来主动禁用或删除，否则可持续使用。
3. 创建后立即用官方 login 与 current-user/access 能力验证：身份属于预期网站和 auth Collection、角色能进入 Admin、不能越过项目定义的 access。不要把 `initialized: true`、数据库有一行或 HTTP 200 当成登录已经通过。
4. 明文密码不写入代码、Git、CMS 字段、数据库 seed、migration、项目文档、截图、日志、测试产物或 Content Contract。若当前运行环境提供经回读确认可恢复的受控凭据存储，则保存网站标识、登录 URL、登录标识和密码，并可在网站所有者询问时准确交付；若没有这种能力，创建验证后必须一次性把登录 URL、账号和密码交付给用户，不能只依赖当前会话记忆却承诺以后可以找回。
5. 用户以后索要账号时，先只读确认目标网站、Admin URL 和账号仍存在。只有受控存储中有经验证的原值才能再次发送旧密码；Payload 中的密码散列不能反查。原值不可恢复时如实说明，并在用户明确同意后重置为新密码、验证登录并重新交付，不猜测、不静默轮换。
6. auth Collection 已初始化时不重复创建、不覆盖现有管理员、不因新 Preview 或 Production 部署重置密码。需要真实业务邮箱时，在现有初始管理员登录后新增并验证业务管理员；初始管理员默认保留，只有用户明确要求且至少有另一个可登录管理员时才禁用或删除。

账号文档存在于所连接的 Supabase 数据库。沙盒集成候选、Vercel Preview 与 Production 按标准基线连接同一最终数据库时，复用同一账号和密码；若项目明确使用不同数据库或分支，则每个独立 auth 数据集都要单独初始化。浏览器会按 origin 隔离 Payload Cookie，所以同一账号可能需要在右侧代理入口、Preview 域名和 Production 域名分别登录，不能把“会话未共享”误判为账号丢失。

## 字段生命链

任何字段必须能追踪：

`Payload field → generated type → query/DTO → view model → component → editor/CLI mutation → cache invalidation → tests`

修改 schema 前先查所有消费者；修改后生成类型并修复完整链路。新增 Collection/Global 不等于完成接入，还要验证 access、localization、draft、query、render、mutation、revalidation 和 migration。

Payload Local API 默认可以绕过 access control。凡是代表真实用户、编辑器或内容工具执行的读写，都必须传入实际 `user` 并显式设置 `overrideAccess: false`，同时使用字段白名单和写后回读；只有明确的系统任务、migration 或受限后台流程才可有意使用系统权限。不要用 HTTP 200、Local API 返回对象或数据库行数替代最终页面验证。

## Content Contract

为页面、前端编辑器、CLI/MCP 和网站专属内容 Skill 生成同一机器可读合同，至少包含：

- `contractVersion`、`schemaHash`、Payload/应用兼容版本；
- locales、Collections、Globals 和 route registry；
- 字段类型、required/localized/read-only、关系与数组约束；
- Draft/Publish、权限、mutation 允许项；
- RichText、Media 和 SEO 的序列化规则；
- 保存后的 revalidation 与可观察后置条件。

`schemaHash` 来自规范化 schema/contract 输入，不包含时间戳或环境秘密。CI 比较生成类型、合同与实现是否漂移。Schema 改变时同步生成物、消费者和测试，并沿真实依赖链检查影响。

## Draft、Preview 与编辑器

- Draft、审核与发布是不同状态；公开查询只能返回符合访问规则的发布内容。
- Preview/Live Preview 使用 Payload 官方机制和真实 route registry，退出 Preview 后确认缓存不会继续泄露草稿。
- Tier 1 可内联编辑短文本/简单媒体；Tier 2 使用结构化表单；复杂 RichText、关系、数组和结构编辑回到 Payload Admin。
- 服务端再次验证用户、文档、字段、locale 和版本；不要信任浏览器传入的 collection/field/path。
- 不从 DOM 或 HTML 反推 Lexical JSON。RichText 和 Media 使用明确 serializer、上传和关系流程。

## 校准图片的 CMS 接管

视觉校准阶段生成的图片是页面设计输入。全部唯一核心模板完成并通过 CMS 建模准备回顾后，为实际出现的图片职责建立 Payload Media 关系或字段，并把它们纳入生成类型和 Content Contract：

- 至少表达图片用途、Media 关系、alt、locale、focal point/crop、尺寸约束和 provisional/approved 状态；
- 把校准阶段选定的生成图片导入 Payload Media，再绑定到对应产品、分类、具体 SKU、方案或 Global；产品列表与该 SKU 详情的主图应指向同一源资产，详情图库中确有独立职责的细节或应用图再使用额外 Media 关系。完成接管后，公开页面不得长期依赖硬编码预览路径；
- 同一产品跨列表和 locale 复用同一 Media 关系或源资产，不为每个卡片复制 Media 记录；视觉身份不同的产品使用不同 Media。多个 provisional 产品共用一张预览图时，用户替换某个产品应上传新 Media 并更新该产品的关系，不直接覆盖会影响其他产品的共享文件；
- 用户可以在 Payload Admin 或允许的前端编辑器中替换、重新上传和调整裁切，而不需要修改页面组件或布局；
- 替换后重新生成必要尺寸、触发缓存失效，并回读 desktop/mobile、locale、alt 和实际公开页面；
- AI 产品图在用户确认前不能充当真实 SKU、认证、案例或工厂证据。用户上传的第一方图片替换后，更新来源与审核状态，不保留会误导运营人员的旧标记。

## 多语言

固定 UI 文案使用代码 message catalog；业务内容、媒体、SEO、关系和发布状态使用 Payload localization。Route registry 是 locale URL 真源。

机器翻译只写目标 locale 草稿，并记录 source revision/hash；人工审核后独立发布。源内容变化只标记译文 stale，不覆盖人工译文。新增 locale 是涉及 route、SEO、content completeness、navigation、缓存和测试的小型发布，不是后台即时开关。

## Payload 基线

标准站固定启用 Payload 官方 Form Builder、SEO、Redirects 和 S3 Storage，并与核心 `payload` 精确同版本。Form Builder 的 submission collection 是询盘唯一写入真源；通过 collection override、hooks 和受控 Admin 视图加入产品上下文、归因、Consent、销售状态和通知状态，不再默认创建第二个 `inquiries` Collection。R2 在 Vercel/Node 环境使用兼容 S3 adapter。

主 RFQ 使用一份由代码保护业务字段身份、由 Payload 管理标签和成功文案的标准 Form 定义。前台将允许的 Form Builder field types 映射为品牌化 shadcn 组件；提交统一经过服务端 Turnstile、字段白名单、幂等、限速和写后回读。插件存在不代表直接暴露官方示例 endpoint 或未经审计的任意动态字段。

Admin 业务页先使用 Payload 原生列表、filter、access 和 `@payloadcms/ui`；只有原生能力无法表达稳定业务任务时才加自定义页面，shadcn 仅作为最后一级 UI 补充。

## 内容工具交接

稳定 Preview 后才生成网站专属内容 CLI/Skill 候选，Production `schemaHash` 对账后定版。工具只暴露合同允许的内容操作，使用最小权限、可轮换、可撤销的 integration identity，并验证创建/更新/发布/媒体/locale/冲突/权限失败路径。

纯内容任务路由到该工具；发生 schema、route、模板、权限或合同变化时再回到 B2B Builder。

## 专项技术手册

- 页面模板、Collection/Global/代码边界和页面—CMS 矩阵：读 [信息架构与内容建模](architecture-and-content-modeling.md)。
- 分类、系列、型号、SKU、规格、筛选、比较和批量导入：读 [工业产品目录模型](industrial-product-catalog-model.md)。
- 字段生命链、owner、生成类型、Content Contract、`schemaHash` 和安全 migration：读 [CMS 绑定契约](cms-binding-contract.md)。
- Payload 版本、官方类型、首用户初始化、Local API、Access、Jobs 和资料入口：读 [Payload 官方能力与版本核验](payload-official-guide.md)。
- Form Builder、SEO、Redirects 和 S3 Storage 的选择与验收：读 [Payload B2B 核心插件基线](payload-b2b-plugin-baseline.md)。
- Payload + Next 的 drafts、Preview、cache、SEO、migration、Media、RichText 和托管：读 [Payload + Next 生产规则](payload-next-production.md)。
- 询盘收件箱、官方 Admin 扩展点、`@payloadcms/ui` 与自定义组件边界：读 [Payload Admin 业务页面扩展规范](payload-admin-business-ui-extension.md)。
- 前端编辑 Tier、owner 绑定、Route Handler、权限、草稿和发布：读 [前端编辑器模块](frontend-editor-module.md)。
- locale registry、route、fallback、翻译草稿、SEO、缓存和逐语言发布：读 [多语言营销 CMS 架构](marketing-multilingual-architecture.md)。
- 网站专属内容 CLI/Skill 的生成、最小权限、写后回读和漂移处理：读 [CLI 与网站专属内容 Skill 交接契约](cli-handoff-contract.md)。
- URL、canonical、sitemap、Redirects 和旧站内容迁移：读 [SEO、URL 与旧站迁移](seo-url-and-existing-site-migration.md)。
- PII、权限、日志、保留、删除和备份边界：读 [安全、隐私与数据生命周期](security-privacy-and-data-lifecycle.md)。
