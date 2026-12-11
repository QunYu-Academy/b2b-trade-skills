# 多语言营销 CMS 架构

用于多语言、市场版本、营销页面、Payload 内容模型、Next 路由/SEO/缓存、翻译工作流，或 Token/Block 组件契约。它规定可复用的架构边界；实际 Payload、Next.js、next-intl 和 Tailwind API 必须以项目已安装版本、官方类型和官方文档为准。

## 1. 先判断是否真的需要多语言

标准新站先建立 `en` 与 `zh-CN` 两个公开 locale，再确认 source locale、英文作为默认公开 route 是否需要调整、翻译审核者、slug 策略和逐语言发布权。用户明确要求其他语言组合，或真实目标市场形成硬约束时，才替换这套默认。随后区分：

- 同一业务事实的翻译：内容字段可本地化。
- 跨市场的真实差异：型号、证书、MOQ、价格/币种、Incoterm、交期、下载资料、法规和 CTA 必须有 `market` 或等价业务模型，不能翻译字符串了事；标准站的询盘通知仍发送到一个站点级收件邮箱，不按 locale 或 market 分配。
- 应用 UI：登录、错误、语言切换器、通用按钮等由应用 i18n message catalog 管理，不塞入 CMS。

不要因多语言默认复制一整份文档、自由化页面结构或让每个市场自带一套 CSS。

### 首发语言默认

用户没有指定首发语言时，标准外贸站默认同时公开 `en` 与 `zh-CN`，并以英语作为默认公开 route；用户无需在单语/双语技术方案之间选择。若真实目标市场明确要求其他语言组合，Agent 直接采用目标市场语言并在范围摘要中说明。双语默认不允许把中文源资料或机器翻译直接冒充已审核公开内容：两个 locale 都必须经过内容、SEO、导航和发布验证。

视觉方向图、四页交互校准和其余核心模板先使用一套完整、可比较的 source-locale fixture，同时用真实长度的英语、中文、超长产品型号和适用时的 RTL 测试字符串做排版压力检查；fixture 本身不要求 Payload，也不等于双语内容已发布。完成全部唯一核心模板和页面—CMS 矩阵后再接入 CMS；接入后，`en` 与 `zh-CN` 继续消费同一个 Next.js renderer、组件、Token、CSS 和 typed page model，并分别接入 message catalog、Payload localized 内容、SEO 和发布状态；禁止浏览器实时翻译、只翻译按钮或维护两套页面。

沙盒集成候选阶段在网站最终 Supabase/R2 上把相同 UI 接到 message catalog 和 Payload localized 内容。locale/route registry 必须配置驱动，使未来新增语言不需要复制组件或改造 schema 结构；但新增语言仍包含真实内容翻译、术语、SEO、媒体、审核/发布、长文本以及适用时的 RTL 测试，不能把“代码可扩展”说成“语言已经上线”。

## 2. 内容、结构与市场的四层边界

| 层 | 典型字段 | 规则 |
| --- | --- | --- |
| 本地化内容 | 标题、正文、CTA label、FAQ、alt、SEO 文案 | Payload localized 字段；只有安装版本明确支持且正确启用 localized status 时，才宣称可逐语言草稿、审核和发布。 |
| 共享结构 | Block 类型/顺序、稳定 row ID、组件 recipe、关系形状 | 不翻译；结构变更必须兼容所有启用语言。 |
| 共享业务 | SKU、稳定 slug、媒体身份、发布日期、规格代码 | 默认不翻译；按明确规则允许 override。 |
| 市场承诺 | 价格、货币、MOQ、交期、认证、法规、下载、RFQ | 由 market-aware owner 管理，必须有证据与适用范围。 |

字段契约额外记录 `localeScope`、`marketScope`、`translationPolicy`、`localePublication` 与 `routeKey`。详见 [CMS 绑定契约](cms-binding-contract.md)。

### 2.1 三个多语言平面不能混成一个

| 平面 | 负责什么 | 真源 | 不负责什么 |
| --- | --- | --- | --- |
| 代码 UI i18n | 导航通用按钮、表单标签、校验、错误、登录与应用界面 | 版本库中的类型化 message catalog，例如 `messages/<locale>/*.json` | 产品正文、案例、SEO 文案或发布状态 |
| Payload 内容 localization | 产品、解决方案、案例、博客、CTA、Media alt、SEO 等运营内容 | Payload localized 字段与版本；数据由 Payload adapter 保存到 Supabase Postgres | 通用组件文案、代码错误消息、市场承诺 |
| 翻译控制面 | 谁在何时从哪个 source revision 生成哪个目标语言草稿，以及 stale、审核、失败、成本和重试 | Payload 中独立的 workflow Collections/Jobs | 不能替代 Payload `_status`，也不能直接成为公开内容真源 |

Payload Admin 自己的界面语言属于第四个独立概念：Payload `i18n` 只翻译后台菜单和字段界面，不等于网站内容 localization，也不等于 Next.js message catalog。任何实现和文档都必须使用这四个准确名称，避免用“CMS 已支持中文”同时指四件不同的事。

### 2.2 代码控制还是 CMS 控制

判断原则不是“这句话会不会变化”，而是谁拥有业务语义、是否需要运营发布，以及它是否必须与文档版本一起回滚。

| 内容例子 | 默认 owner | 原因 |
| --- | --- | --- |
| `Submit RFQ`、必填提示、404、登录错误、分页按钮 | 代码 message catalog | 属于产品界面行为，随代码版本发布 |
| Header/Footer 的营销导航 label、首页 Hero、产品正文、FAQ、案例、博客、SEO title/description | Payload localized 字段 | 运营需要预览、审核、发布和历史版本 |
| SKU、技术规格代码、Block 类型、关系 ID、媒体 object key | 共享字段 | 身份和结构不能被翻译 |
| MOQ、交期、价格、认证适用范围、下载文件 | market-aware owner | 是市场事实，不是语言字符串 |
| RFQ 通知收件邮箱 | 受保护的站点级设置 | 标准站只有一个经过测试的收件人；locale/market 只进入 submission 上下文，不参与分配 |
| Payload Admin 菜单与后台组件提示 | Payload Admin `i18n` | 只改善编辑者界面，不影响公开网站 |

同一个视觉组件可以同时消费两种字符串：例如 RFQ 标题来自 CMS，而“邮箱格式错误”来自代码 catalog。组件只接收已组装的 view model，不直接访问数据库、翻译 provider 或散落的 JSON 路径。

### 2.3 数据实际存在哪里

| 数据 | 存储位置 | 约束 |
| --- | --- | --- |
| 支持的 locale、默认 locale、路由策略 | 项目中一个类型化 locale registry | Next 路由、Payload config、语言切换、SEO、CLI 和测试共同消费；不维护第二份数组 |
| 代码 UI 翻译 | Git 中的 message catalog，随应用构建产物发布 | 每个 locale 做 key parity 与缺失检查；不能由 Payload fallback 掩盖 |
| 当前语言偏好 | URL locale 为请求真源；cookie 只保存用户偏好 | cookie 不保存翻译内容，也不能取代 canonical URL |
| CMS localized 内容与 SEO | Supabase Postgres，由 Payload adapter 管理 localized/versions 表 | 只能经 Payload API 和生成类型读写；禁止业务代码直接写 adapter 内部 `*_locales` 表 |
| 媒体二进制 | Cloudflare R2 | Payload/Postgres 只保存 Media 文档、object key、关系及本地化 alt/caption；不把图片写入 Postgres |
| 翻译运行、source hash、stale、审核与失败 | Payload workflow Collections 与 Jobs/Tasks | 与公开内容和发布状态分开，支持审计和重试 |
| provider key | 服务端环境变量或受控 secret store | 不进数据库、Git、浏览器或 evidence；确需用户交接的值只按当前运行环境允许的本步骤输入方式接收，使用后不复述 |

Postgres adapter 可能生成 `pages_locales`、`posts_locales`、嵌套 Block locale 表和版本 locale 表；它们是 Payload 的内部持久化实现，不是新的业务 API。schema 变化必须通过 Payload config、生成类型与 migration 推进。

## 3. SiteConfig、locale 与发布

每个站点有一个可审计的 SiteConfig 或等价配置，至少定义品牌/域名、source locale、enabled locales、公开 fallback、市场策略和翻译开关。locale 集合只维护一次；Payload、路由、中间件、语言切换器、revalidation、CLI 和测试都从它消费，禁止硬编码第二份 locale 数组。

Payload localization 的字段 fallback 只解决取值，不说明目标语言已经译完或可公开。若项目和版本支持 localized status，按官方要求同时配置全局开关、各 owner 的 drafts/versions 选项和 migration；否则要在产品设计中明确不能独立发布语言。发布状态仍由 Payload 管理，翻译状态不得复制成第二个发布真相。

Payload 的 localization 是字段级本地化，不是为每个语言复制一份完整文档。把标题、正文、CTA、alt 和 SEO leaf 标为 localized；Block 类型/顺序、稳定 row ID、关系形状、SKU 和媒体身份默认共享。若 slug 共享，则 URL 只通过 locale prefix 区分；若 slug 本地化，则 route registry 必须维护稳定文档身份与逐 locale slug/redirect，不能靠字符串替换猜路径。

当前 Payload 3.x 的逐语言 `_status` 能力必须按安装版本重新核对。若官方版本仍要求 `experimental.localizeStatus` 与 Collection/Global 的 `versions.drafts.localizeStatus` 同时启用，就必须完整启用、生成 migration 并做逐语言 publish/unpublish 测试；缺少任何一项时，不得把单一文档 `_status` 描述成“每个语言独立发布”。

公开策略必须明确为 strict 404/redirect 或受控 fallback。无论何种策略，未在目标语言发布的内容不得进入该语言的 hreflang 或 sitemap，也不能把 fallback 误标为本地化 SEO 页面。翻译和 QA 查询关闭 fallback，以发现真实缺口。

### 3.1 新增语言是小型发布流程，不是后台即时开关

Payload Admin 只能从已配置的 locale 中选择；`filterAvailableLocales` 只过滤可见列表，不能运行时创建新 locale。新增语言至少执行：

1. 在唯一 locale registry 中增加 code、label、方向、fallback/strict 策略和市场映射。
2. 增加代码 message catalog，并通过 key parity、类型、长文本和 RTL（适用时）检查。
3. 让 Next route/middleware、Payload `localization.locales`、Admin 可见性、route registry、SEO 和 CLI 消费该配置。
4. 生成并审查 Payload 类型与 migration；首次上线前在网站最终 Supabase 数据库验证读写和版本表，上线后的变更则在 branch/副本或临时资源验证。
5. 为 CMS 内容生成或人工录入目标语言草稿，完成术语、媒体、SEO、审核和逐语言发布。
6. 运行匿名/Preview、canonical/hreflang/sitemap、缓存、RFQ、响应式和可访问性回归，再构建和部署。

架构正确时这个流程不需要复制组件或 schema，但仍是一次受 gate 管理的代码与内容发布。

### 3.2 请求时的读取顺序

```text
URL locale
→ 在唯一 locale registry 中校验
→ 加载代码 message catalog
→ 用相同 locale 查询 Payload localized 内容
→ 关闭 fallback 做发布/QA 判断
→ adapter 组装类型化 view model
→ 同一 React 组件渲染
→ route registry 输出 canonical / hreflang / sitemap / revalidation
```

公开页面可以按产品策略对普通展示字段使用受控 fallback，但 SEO、翻译完整性、发布门和 QA 必须以 `fallbackLocale: false` 或等价严格查询检查真实目标 locale。缺失内容不能被 200 和 source-locale 文案伪装为已发布翻译。

### 3.3 最新 Payload 的官方优先级

每个项目先以 lockfile、安装包类型和对应稳定版官方文档确认能力，不把旧项目实现或 Payload 4 canary 当默认。当前稳定 3.x 的优先采用顺序是：

1. Payload core `localization` 与字段 `localized: true` 负责内容本地化。
2. 需要逐语言发布时，使用当前稳定版提供的 localized status；它仍是 Beta/实验性能力，必须同时启用全局与 owner 级开关、运行 migration 并验证。
3. Payload `i18n` 与 `@payloadcms/translations` 只用于 Admin 界面和项目后台 label。
4. Payload 官方 Jobs / Tasks / Workflows 负责异步翻译执行、重试、并发和运行记录；在 Vercel 上明确配置受保护 runner/cron。
5. 如果客户账户确实有 Payload Enterprise Translation Plugin 权益，先核对官方合同、安装说明、当前 Payload 精确版本兼容、provider、权限、草稿、人工保护和运行环境；全部满足后优先评估它，避免重建已购买能力。
6. 官方公开插件目录目前不包含开源自动翻译插件。没有 Enterprise 能力时，只在官方 core/Jobs 之上实现最薄的领域翻译 adapter；社区 translator 必须经过来源、版本、权限、数据外传、维护和迁移审计，不能默认自动安装。

所谓“官方优先”不是盲装插件，而是先复用 core localization、localized status、Admin i18n、Jobs/Workflows 和官方 access/draft 语义；自建部分只保留 provider adapter、B2B 字段 allowlist、术语、审核和业务证据规则。

## 4. Route registry 是 URL 真源

定义 server-safe、类型化的 route registry。它接收 `owner`、稳定标识、locale 和可选 anchor，输出 pathname、canonical、Preview URL、内部链接、列表/详情依赖、sitemap 包含条件与 revalidation paths/tags。

所有 Preview、redirect、metadata、hreflang、sitemap、语言切换、CMS internal link 和缓存失效只调用此 registry；不分别维护 prefix map、rewrites、Preview switch 或手写字符串。内部 CMS 链接保存 reference/owner/anchor，由 registry 解析 locale URL；外链才保存经校验 URL。

## 5. 缓存、SEO 与预览

CMS 查询、metadata 和结构化数据保留在 Server Components；只把局部交互放进 Client Components。发布时按依赖图刷新详情、列表、首页聚合、Globals、metadata 和 sitemap；草稿只影响 Preview，不污染公开缓存。错误降级必须可观测，不能用静态 fallback 悄悄掩盖 CMS 或数据库失败。

每个可索引 owner 定义 canonical、OG、noindex、JSON-LD、sitemap 和所有已发布语言的 alternates。匿名与 Preview 分别验证每个 enabled locale，不能把 HTTP 200 或后台语言切换当作通过。

## 6. 翻译是受控异步工作流

Payload Localization 存内容；翻译控制面管理工作流；Jobs/Tasks/queue 只负责可靠执行。不要在 autosave hook 同步调用翻译服务。

建议独立记录：

- `translation-runs`：一次翻译意图、源版本/hash、目标语言、操作者、provider、术语表、成本/错误和重试证据。
- `content-locale-states`：内容 × 目标语言的 machine-draft、human-edited、stale、needs-review 或 failed；它不复制 published 状态。

只允许 source locale 的可译 segment hash 变化入队；使用稳定 block/item ID、去重键、静默窗口和 hook context 防止重复与回环。adapter 显式列出可译 leaf（例如 Hero title/label、FAQ question/answer），永远不盲译 URL、SKU、枚举、关系、品牌词或市场承诺。机器译文先为草稿；人工编辑或已发布译文只标记 stale，除非编辑者明确选择再生成。

任务、队列、runner、重试、超时、成本上限和 provider secrets 都需要分别验收；在 serverless 环境先核对当前官方 runner 方案。

后台“自动翻译”按钮只能创建翻译意图，不能在浏览器或匿名路由中直接完成整批写入。服务端必须重新验证已登录用户与角色，使用当前 `user`、`overrideAccess: false` 和明确的 draft 写入语义；若安装版本支持 lock 覆盖策略，也要按交互场景显式决定。机器译文必须先保存为草稿，写后回读目标 locale，并记录 source hash、去重键、失败与重试。

禁止以下实现：公开 `/api/translate`；依赖 Payload Local API 默认的 `overrideAccess: true`；同步 HTTP 循环翻译整篇内容；省略 draft 参数而直接更新主文档；用浏览器 localStorage 保存翻译状态；源内容变化时覆盖人工译文。localStorage 最多保存编辑器个人的目标语言偏好，不能成为翻译任务或审核真源。

## 7. Token 与 Block 契约

Token 只有三层：primitive 值、semantic token、有限 component recipe。CMS 写内容、媒体、引用和受限 enum；React 写语义、布局、ARIA、响应式和 recipe 映射；Token factory 写颜色、字体、间距、阴影和主题变量。禁止 CMS 写 class、任意 style、CSS、HTML/JSX 或动态 Tailwind 片段。

每个 Block 同时有 Payload schema/校验/本地化决定、生成类型、穷尽 type-safe renderer、React view、翻译 leaf adapter、route/缓存/SEO 影响说明和测试。Block 可服务于受限页面模板或明确 allowedBlocks policy；它不是默认拖拽画布。Tailwind class 必须静态可见，有限变体和网格数使用 class map；RichText 使用当前 Payload 官方 renderer。

## 8. 最小交付与验收

标准双语 B2B 站至少交付：SiteConfig/locale policy、route registry、页面—内容—市场矩阵、字段 contract、Token/组件映射、`en`/`zh-CN` message catalog 与 localized 内容、Preview/SEO/cache mapping、migration/恢复方案和测试矩阵。只有内容量、频率或业务确实需要自动翻译时，才增加翻译控制面、provider adapter 与异步 Jobs；不把它们作为每个小白用户网站的默认前置。

验收覆盖：每语言 anonymous 与 Preview、独立 draft/publish/unpublish、strict/fallback 行为、内部链接/语言切换、canonical/hreflang/sitemap、详情/列表/Global revalidation、市场 RFQ/承诺、翻译去重和人工保护、长德语/CJK/RTL（若启用）、窄屏、键盘、Token 静态输出与类型检查。

## 9. 实施顺序

1. 在页面阶段锁定 SiteConfig、英语主 route + `zh-CN` 双语公开基线和类型化 message catalog，并用 fixture 验证长文本、移动端和 route 结构；有明确市场约束时调整组合。
2. 完成范围内全部唯一核心模板和页面—CMS 矩阵，再从稳定内容职责设计 localized 字段、市场 owner 与发布责任。
3. 接入 Payload localization、逐语言发布和 route registry，并用 Preview/SEO/cache E2E 验证；不得以视觉方向或页面 fixture 代替 Payload 内容与发布证据。
4. 接入 Product/Category/Solution/Case/RFQ/Market 等业务真相，避免塞进自由 Block；Token factory 与领域组件继续使用页面阶段已经验证的同一实现。
5. 只有实际内容规模触发时，最后才实现翻译控制面和异步 Jobs；证明机器草稿、人工保护、失败恢复与成本边界。

官方核对入口：[Payload Localization](https://payloadcms.com/docs/configuration/localization)、[Payload I18n（后台界面）](https://payloadcms.com/docs/configuration/i18n)、[Payload Drafts](https://payloadcms.com/docs/versions/drafts)、[Payload Local API](https://payloadcms.com/docs/local-api/overview)、[Payload Jobs Queue](https://payloadcms.com/docs/jobs-queue/overview)、[Next.js Internationalization](https://nextjs.org/docs/app/guides/internationalization)、[Next.js Sitemap](https://nextjs.org/docs/app/api-reference/file-conventions/metadata/sitemap)、[Tailwind Theme Variables](https://tailwindcss.com/docs/theme)。
