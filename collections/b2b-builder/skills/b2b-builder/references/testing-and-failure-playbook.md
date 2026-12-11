# 测试与事故手册

用于实现后验收、线上故障、schema/页面/编辑器/CLI 漂移审计。先按 [测试、预览与发布](testing-preview-and-release.md) 选择与风险相称的验证层，再从本手册读取对应的技术检查和故障模式。

## 1. 分层验证

### WebView 视觉门（视觉方向与校准阶段）

- A/B/C 静态方向图之后，四个真实校准页必须从第一版就在最终 Next.js 应用中运行。WebView 直接显示该应用，或经网站仓库之外的透明代理转发；不把“代理端口可见”写成 Payload、Provider 或 Vercel 通过。
- 第一轮优先让代表性入口页的 Header、首屏、核心内容段、主 CTA 和移动端基本布局可见并可批注；全模板、长尾状态和完整文案不阻塞首次展示。
- 每个纳入模板覆盖 desktop/mobile 与当前范围必需状态；首次预览采用 Next.js 内最小代表 fixture。标准新站在范围内全部唯一核心模板、一级导航、共享区域、关键状态、主要转化路径和页面—CMS 矩阵完成前不接入 Payload；按模板类型验收，不要求先制作所有内容实例。
- 每个纳入模板使用 source-locale 完整 fixture，并用真实长度的英语、中文、超长型号及适用时的 RTL 字符串做排版压力检查；测试字符串不等于公开 locale 已上线。接入 CMS 后再验证 `en`/`zh-CN` 完整语言切换、正文、CTA、表单错误和路径状态。
- 可交互预览直接显示 Next.js renderer。若运行环境只接受另一类开发服务器，临时壳必须只代理完整 HTTP 与 WebSocket，不包含业务 JSX、组件、Token、CSS、路由、fixture、数据转换或手写 Next shims；网站仓库不得维护第二个 Vite app。
- 透明代理的 entry、配置和缓存只作为可再生运行制品，保存在运行环境指定的临时位置。静态审查确认客户项目不依赖它，壳中没有第二份业务代码。
- 展示前验证代理指向当前 Next.js 进程和当前源码标识；检查深层路由、查询参数、`/_next` 资源、客户端导航、热更新和目标进程退出后的明确失败。不得把旧 Server、旧缓存或只返回 200 的空壳当作最新页面。
- Payload 接入后，从同一入口增加 `/admin`、相关 API、登录 Cookie、Origin/Host、CORS/CSRF、iframe/CSP 与写后回读检查；只允许当前预览来源，不全局关闭安全校验。
- 静态扫描确认没有复制的 Header/Footer/Hero/Product/RFQ 等业务 JSX，也没有第二份样式/Token owner。
- 视觉重构时静态扫描目标 route 是否仍 import 旧 page/shell，目标 DOM 是否仍出现旧 class namespace；若靠文件末尾覆盖旧 selector 才呈现新方向，只能记为 workaround，不能宣称视觉校准完成。
- 浏览器按 desktop/mobile、首发语言和已启用 locale 检查 landmark 数量、标题真实行盒、横向溢出、图片滚动后 `complete/naturalWidth` 与裁切；全页截图里的 blur placeholder 不能误报为真实缺图，也不能在未滚动验证前宣称图片通过。
- 用户确认的是原创视觉 baseline，不负责验证 schema、数据库、权限或 RFQ。
- 视觉阶段记录 source-locale 页面以及英语/中文排版压力截图；进入 CMS 后才记录真实双语切换的 desktop/mobile 截图和关键 DOM。两类视觉证据都不得冒充 Payload localization 或翻译发布通过。

### 静态

- 核对 Payload/Next/React 与全部 `@payloadcms/*` 版本和 peerDependencies。
- 生成 Payload types 与 Admin import map。两条命令都会加载完整 Payload config；开始 Payload 后，沙盒验证必须经与 build/start 相同的最终 Supabase/R2 配置 owner，不能因缺 R2 凭据而临时放宽 fail-closed，也不能只检查旧生成物存在。
- TypeScript typecheck，零 `as any`。
- lint 与格式检查。
- 检查 import map 和 Payload config 可加载。

### Integration

- access：anonymous/editor/admin。
- draft/published 隔离。
- schema validation、hooks 和 relationship。
- 前端 field/array/media/publish endpoints。
- 409 并发冲突、非法 path/type、CSRF、文件限制。
- revalidation 映射。
- content contract hash 与 route/editor/CLI/内容 Skill 映射一致。
- content contract 由真实 schema 生成；owners、route resolver、editor registry、revalidation、CLI resources 和内容 Skill hash 做双向集合比较，生成器或发现端点缺失时不能把设计文档标为通过。
- 前端编辑允许 owner 逐一覆盖 read/save/publish/adminURL/revalidation；未知 Collection/Global 失败关闭，不存在旧 owner fallback。
- 网站专属 CLI 的 create、scalar/group、array、RichText、Media、publish/unpublish、delete 都有独立 postcondition；回读失败、wrong locale/draft 或 contract mismatch 均非零退出。
- API Key 用专用最小权限 identity；另一 identity 无法读取其凭据，撤销/轮换生效，日志没有 key。
- Form Builder submission 只允许经过受控 endpoint 的预期匿名 create，PII 不从 public/普通内容工具泄露。
- 归因 snapshot 由服务端生成并在创建后只读；客户端篡改 channel、cookie、hidden field、owner 或 sales status 不生效。

### E2E

- 核心路由的真实内容与 CTA。
- RFQ/询盘必须从真实浏览器填写并提交，既断言服务端写入/回读，也断言用户在页面上看到成功或失败结果；接口 `201` 不能证明客户端提交后的状态更新、表单重置和提示没有崩溃。
- 询盘归因必须覆盖“首次广告进入但未提交 → 新 session direct 回访 → 提交”：first touch 保留广告，last touch 为 direct，last non-direct 保留广告；同时覆盖 organic/referral、unknown、Consent 拒绝、cookie 过期/清除/篡改和 URL allowlist 清洗。
- Payload 登录、Admin Bar、Draft Mode、抽屉、保存、发布。
- 前端编辑使用数据驱动 owner matrix 覆盖每个允许 Collection/Global；至少加入一个“新增 owner 但漏接 publish/save”的编译或测试失败探针。
- RichText 验证真实 field editor config、正确 locale/draft、当前输入 save-and-publish、409、unsupported custom node、round-trip 与写后回读。
- 匿名 production network trace 与 build manifest 证明抽屉、媒体库、iframe 等重型 chunk 未下载；单看 `dynamic()`、DOM 或 tab stop 不足以通过。
- desktop/tablet/mobile 与键盘可访问性。
- 关键页面截图、长标题/长参数、空状态、错误状态和无横向溢出。
- 在最窄目标宽度（至少 320px）注入无分隔型号、SKU、认证号和规格代码；Grid/Flex 子项设置允许收缩的 `min-width: 0`，可展示文本按语义换行，图片和表单不得把 viewport 撑宽。
- 折叠导航、`details`、抽屉和隐藏表单控件不仅检查 `aria`/tab order，也检查关闭状态的 bounding box 为零；作者 CSS 的 `display: grid/flex` 不能覆盖浏览器原生 `[hidden]` 或关闭 `details` 的隐藏语义。
- landmark 的可访问名称与表单字段名称保持可区分；例如 footer navigation 不使用 `Company` 这种会与公司字段冲突的泛化名称，避免严格 locator 和真实辅助技术导航歧义。
- metadata、canonical、OG、JSON-LD、sitemap。
- 匿名发布视图与缓存。
- 多语言站点：逐 locale 验证 published/draft/strict fallback、Preview、内部链接、语言切换、canonical、hreflang、sitemap、详情/列表/Global 缓存失效与 RFQ 的市场规则。
- 多语言真源：代码 message catalog 做 locale/key parity；Payload 查询显式 locale；公开/SEO/QA 关闭 fallback 检查真实缺口；URL、cookie、CMS 和 route registry 不维护相互冲突的 locale 列表。测试当前 Payload 版本 `buildConfig()` 后的规范化 localization 对象，逐项比较 code、Admin label 与 RTL direction，不能只比较原始字符串或只看后台出现选项。
- 新增 locale：验证唯一 registry、代码词典、Payload config、生成类型/migration、Admin 选择、内容草稿、SEO、构建与部署形成完整变更，不能只测试后台出现语言选项。
- 翻译控制面：接口需登录与角色授权；代表用户的 Local API 使用 `user`、`overrideAccess: false` 与明确 draft 写入；仅 source locale hash 变化才入队；机器译文保持草稿；人工译文不被静默覆盖；失败可追踪且 worker 回写不循环触发 hook。
- Block/Token：长德语与 CJK、无分隔工业型号/料号、窄屏、键盘和需要时 RTL；不允许动态 Tailwind class 或未注册 block renderer。Grid/Flex 子项验证 intrinsic min-content 与 `min-w-0`；视觉隐藏控件也要扫描 bounding box，honeypot 不得因通用 Field 的 `w-full` 覆盖 `sr-only` 而撑宽页面或进入 tab order。

### Build / production smoke

- production build，并用生产启动命令运行真实构建产物；不能只在 dev server 验证。Next.js 项目通常至少执行项目定义的 `build` 后以 `next start`/等价生产入口做 smoke。
- 未接入 Payload 时，Next.js fixture build 与 start 不加载伪造的 CMS；开始 Payload 集成后，开发、测试和 production build/start 共享网站最终 Supabase/R2 配置 owner，并对缺失配置失败关闭。任何新增 Payload CLI 命令都消费同一配置真源，不复制环境变量，也不依赖运行环境全局 CLI PATH。
- 项目提供明确的 Next.js fixture 数据入口与沙盒集成入口；两者使用项目声明的 canonical origin，不得混用 `localhost` 与 `127.0.0.1` 导致 Next dev resource/HMR 跨域、旧进程或旧构建被误当成当前源码。透明代理的浏览器 origin 与 Next target origin 分开记录，并按当前版本显式配置允许的开发来源和 Server Action 来源。禁止为沙盒集成入口注入 SQLite/local media；隔离单元测试若使用临时替身，脚本名称、作用域和完成声明必须明确，不能被 WebView、E2E、Preview 或 Payload build 复用。
- 启动预览后先验证 Next.js 运行进程、透明代理目标、当前源码标识和关键资源状态，再向用户展示；若端口已有旧 `next start`/dev 进程，必须先识别并终止本任务拥有的旧进程，不能把陈旧页面当作最新实现。
- 新站 migration 在最终 Supabase 成功并回读；已有真实数据的改造在数据库 branch、副本或临时资源演练。
- 正式存储 URL 和上传读取。
- 反向代理 origin/host、Preview redirect 与 iframe。
- 真实页面内容，不只 HTTP 状态。
- RFQ 成功/失败、邮件或 jobs、安全限制和隐私同意；附件只在完整升级启用时进入矩阵。
- Form Builder：主 RFQ 和其他线索表单使用同一 submission owner、受限前台 renderer、服务端业务字段、归因、写后回读和 jobs 失败重试；验证不存在第二个询盘写入真源。
- 询盘收件箱：Payload 官方 List/Custom View 的权限、默认列、筛选、分页、归因只读、缺失原因、CSV 安全和 inquiry detail 分组真实可用；不要只验证 Collection 中存在字段。
- SEO plugin：metadata 编辑与 search preview 之外，仍对 canonical、OG、JSON-LD、noIndex、sitemap、locale/market 和 revalidation 做真实页面断言。
- Redirects plugin：对旧 URL 发起真实请求，断言 status code、单跳目的地、query/locale 行为、loop/chain 拒绝和旧 URL 不在 sitemap/canonical 中。
- S3 Storage/R2：默认只验证公开 Media Collection 的一个最终 `public-media` bucket，以及上传/读取/删除、MIME/size、访问控制、公开 URL、替换、孤儿清理和失败处理；不得自动增加第二桶或媒体备份系统。标准 profile 还要断言附件 Collection、生成类型、API、Admin、storage adapter、私密 bucket 和环境变量均不存在；只有完整附件升级启用时才验证独立私密链路。首次上线验证同一最终 bucket 的云端沙盒→Vercel 链路，上线后写入型变更使用临时资源。
- 前端 Media：伪造扩展名/MIME、超限、缺 alt、relationship 失败、孤儿清理失败与已有对象不被误删均有测试。
- Turnstile/RFQ：官方 dummy sitekey/secret 覆盖 pass、fail、interactive 与 duplicate；缺 token、过期、action/hostname 不匹配、Siteverify 超时/5xx、客户端 reset 和 CSP 均有断言；任何失败都不创建 submission、不发邮件/CRM job；Preview/Production widget、hostname、sitekey/secret 隔离，生产不含 dummy key；rate limit、honeypot 和幂等仍独立有效。
- GTM/CMP：无 ID/禁用/无效 ID 不加载；有效且已发布的 ID 只初始化一次；EEA/UK/CH 按当前 `en`/`zh-CN` route 显示同语言 c15t Banner，非受管辖地区不显示，国家未知时安全显示；接受、拒绝、分类选择、撤回、刷新持久化与重新打开偏好均正确；basic mode 在决定前无 GTM 请求，advanced mode 的 denied default 先于 GTM；Vercel Preview 使用受控测试覆盖地区分支；CMS 更新定向失效缓存；Preview 不污染 Production；`dataLayer` 无 PII；c15t、`GoogleTagManager`、GA4/Ads/Meta 无重复 loader/snippet。
- 对 Consent、主题、locale、购物车等“服务端快照与浏览器持久化状态可能不同”的集成，关键 E2E 必须同时收集 `console.error` 与 `pageerror` 并断言为空；点击、持久化和网络断言全过仍不能证明没有 hydration mismatch。修复应让服务端首帧与客户端 hydration 首帧确定一致，再在 hydration 后显示依赖浏览器状态的局部控件；不得用 `suppressHydrationWarning`、整页 client-only 或隐藏控制台错误冒充修复。

Playwright 验证还必须遵守以下边界：公开 `test:e2e` 入口自行建立确定性、可识别、可清理的最小 fixture，不依赖操作者先手工 seed；默认不复用无法证明环境、数据库和变量一致的旧 Server。`webServer.url` 使用稳定且无需业务跳转的 2xx 健康端点；启动命令固定项目声明的包管理器版本。涉及 Payload 的 E2E 使用最终 Supabase/R2，并以唯一前缀隔离数据；Payload Local API 的创建/销毁与 Playwright worker 和框架缓存边界一致，单条测试只清理自己创建的数据，不得提前销毁后续用例仍会复用的缓存实例。`webServer.command` 中的变量不会自动进入 Playwright worker，worker 内直接调用 Local API/Jobs 时应显式获得同一集成配置。

前端 fixture 与 Payload 集成不得通过含糊的环境变量回退互相切换。纯 UI 的 Vitest/组件测试可使用明确测试替身；只要测试或 build 加载 Payload，就必须显式消费最终 Supabase/R2 配置，并对缺失变量失败关闭。URL 断言从同一配置真源派生，不硬编码第二份 origin；不得提供会悄悄建立 SQLite/local-media CMS 的 `build:local`。

由模板或脚手架生成的测试只能作为起点。路由、标题、fixture 或用户故事改变后，必须把模板断言替换为当前可验收需求对应的真实断言；旧模板测试文件存在不等于当前功能有 E2E 覆盖。历史过程文档写“通过”也只证明当时 commit/环境；当前未重跑时明确写“历史通过，本次未验证”。

干净沙盒验证必须在命令开始后输出并断言真实 `pwd`，确认它是刚创建的临时目录且不等于源 workspace，再执行锁文件安装与聚合验证。复制到临时目录但忘记 `cd`、继续在原 workspace 跑测试，属于假验证；即使结果绿色也必须丢弃并重跑。临时副本排除 `.env*`、依赖、构建缓存、数据库、媒体和测试报告，证据记录临时绝对路径、安装方式、实际执行入口和最终结果，不记录密钥值。

### Vercel Preview 前最低检查点（沙盒集成候选）

Vercel Preview 前只要求一个安全、可启动、核心链路真实可用的候选。不允许把明显破损或危险的切片交给用户排错，也不要求在用户看到真实站之前完成全部长尾矩阵：

- [ ] types、typecheck、lint、production build/start 与 health endpoint 通过；
- [ ] 受控 migration 和关键 Payload 写后回读通过；
- [ ] 初始管理员只创建一次；官方 login/current-user/access 与 Admin 可见性通过，重复启动未新增账号或轮换密码，关键角色无明显越权，至少一个代表性公开页面可打开；
- [ ] 默认双语路由、RFQ 主成功路径/基本拒绝路径、Media 上传/读取和 CMS 写后公开读取通过；
- [ ] WebView 直接显示当前 Next.js renderer；若经透明代理，已验证深层路由、资源、导航、热更新和壳内无业务 UI；
- [ ] 没有阻断级 runtime/console/security/data 问题；
- [ ] 没有核心 blocker；未验证项已明确列入 Preview 后的集中强化清单。

安全/隐私、数据完整性、migration、build/runtime、权限或核心页面/RFQ/Media/CMS 链路失败时回到沙盒集成候选修复；只重验失败项及其直接消费者，不从头循环全量矩阵，也不得部署 Vercel 让用户替 Agent 排错。完整失败矩阵、扩展模板、内容工具生成与联合 Golden Path、人工无障碍与 Lighthouse/PageSpeed 在用户看到并确认 Preview 方向后集中执行。普通改进项不阻塞首个 Preview，也不得触发无限构建—测分循环。

### 生产发布门

这是 Production 发布阶段，仅当用户明确确认准备 Production 发布时执行。Agent 必须逐项报告“通过 / 未通过 / 未验证”，并保存真实证据；不得把 Vercel Preview 成功写成生产就绪：

- [ ] 首次上线最终 Supabase Postgres 与 R2 bucket 已从云端沙盒到 Vercel Preview 真实验证；Vercel Production scope 指向同一最终资源，不存在未同步的第二套数据库或媒体副本。
- [ ] Payload migration 已在同一最终数据库的上线前阶段执行并回读；生产 schema、生成类型与应用版本一致，数据库恢复点已确认。
- [ ] 公共媒体：Production R2 public-media bucket 已连接 media.<主域名> 且状态 Active；Production 不再使用 r2.dev。
- [ ] Payload Media 只保存 object key/元数据，公开 URL 由 Production R2_PUBLIC_MEDIA_URL 运行时生成；扫描确认没有写死的 Preview r2.dev URL。
- [ ] Production 环境的 CMS 上传、Payload 回读、匿名图片/PDF 访问、content-type、cache header 与视频 range（如启用）真实通过。
- [ ] 标准 profile 中 RFQ 附件 Collection、字段、生成类型、API、Admin、storage adapter、私密 bucket 和环境变量均不存在。若已获准完整附件升级：独立 bucket 无公开 URL，匿名/错误角色拒绝、正确角色下载、扫描和附件限制真实通过。
- [ ] 真实页面、移动端、RFQ、draft/preview、canonical、OG、JSON-LD、robots、sitemap、locale/market 与 redirects 已按启用能力验证。
- [ ] 正式域名的代表性 URL 已完成相称的 PageSpeed Insights/API mobile + desktop 自审：分类分数只用于诊断；保存 fetch time、Lighthouse 版本、最终 URL、分数和失败 audit。未达到理想区间时记录根因、用户影响、优先级和是否延期，不要求 100 分。
- [ ] 实验性 Agent 浏览或 `/llms.txt` 仅在项目明确要求时单独验证，不作为标准 Production Gate。
- [ ] CrUX URL/origin 字段数据按 mobile/desktop 和 p75 检查 LCP ≤ 2.5s、INP ≤ 200ms、CLS ≤ 0.1；暂无足够数据时明确写“暂不可用”并建立 28 天复查，不标记通过。
- [ ] 人工无障碍清单已完成；自动分数未被当成人工检查替代，SEO 分数未被表述为收录、排名或询盘保证。
- [ ] 完成生产 URL 验证后，同一 public-media bucket 的 r2.dev 公共访问已关闭；没有多余 Preview bucket。
- [ ] 所有测试记录、versions、询盘、用户和 R2 测试对象已按前缀审计并清理；残留为 0。
- [ ] 已记录数据库恢复路径、R2 媒体持久化/关系/删除/孤儿清理边界、变量 owner/环境（不记录值）、部署版本与未验证项；没有虚报第二套媒体备份。

核心链路、安全/隐私、数据完整性或不可访问的核心交互未通过时，Agent 必须停止 Production 发布并说明阻塞项。严重审计与 poor 指标先判断真实用户影响：能证明核心体验不可用时阻塞，否则如实记录为后续优化，不机械阻止发布。可以继续 Preview 开发和修复。

上述单套资源策略只适用于首次上线前且无真实客户数据的新站。上线后涉及 schema、权限、migration、RFQ 或媒体写入的变更，必须在数据库 branch、副本或临时资源中验证；不能让云端沙盒或 Vercel Preview 直接对生产数据运行破坏性测试。

完整的 URL matrix、重复运行、波动解释、Next.js 自审和字段数据规则见 [Google PageSpeed 与 Next.js 生产质量门](google-pagespeed-nextjs-production-quality-gate.md)。

## 2. 测试数据纪律

- 不修改真实已发布内容做写测试。
- 每个测试创建独立记录并带可识别前缀。
- 在 `afterEach`、`afterAll` 或 `finally` 清理文档、versions 与 media。
- 清理失败要让测试失败并输出残留 ID。
- 发布测试结束后恢复或删除，不留下空草稿、假案例和孤儿媒体。

## 3. 高频事故与诊断

### 页面架构过度设计

症状：为了“以后灵活”引入全站 Blocks、拖拽和大量外观字段，开发与迁移成本激增。
处理：回到固定模板；仅对同时满足三条件的特殊落地页评估 Blocks。

### 远端指南与项目版本错配

症状：实现使用当前包不存在的 field type、plugin option 或 CLI 参数，类型检查失败。
原因：照搬了 `main`/canary、博客或不同版本示例。
处理：读取 `payload/package.json`、lockfile 和安装包 `.d.ts`，使用对应版本官方文档；全部 `@payloadcms/*` 对齐版本。

### 无关指导同时进入上下文

症状：同一任务得到互相冲突的建议、上下文过长、忽略项目边界，或把数据库/视频/部署规则带入普通页面修改。
原因：没有按当前任务渐进读取，只因资料可用就全部装入上下文。
处理：只读取当前 owner 和风险直接需要的参考资料，以项目代码、类型和用户范围为优先真源。

### 外部指导在执行时漂移

症状：相同任务隔天行为变化，或执行时从远程 `main` 拉取新规则。
原因：来源未固定、远程规则没有 hash、供应链审计只做过一次目录安装。
处理：固定 commit/tag/hash，把更新作为独立审计；生产 Agent 禁止静默下载未审核规则。

### Next.js 指南与当前版本错配

症状：实现要求当前版本不存在的 managed block、CLI 参数、缓存 API 或开发工作流。
原因：把 Next canary 或更高版本工作流用于当前较旧项目。
处理：读取 `next/package.json`、包内文档和类型；升级需独立范围、迁移和回归。

### Schema 改了，线上缺列

症状：本地正常，生产查询 500 或新字段消失。
原因：开发 push 改了本地库，但生产没有 migration。
处理：生成并演练 migration；required 字段分阶段迁移。Next layout、metadata 和静态页面可能在 `next build` 预渲染阶段读取 CMS，因此 deployment order 必须是数据库可达性 → apply/review migration → schema/必要 Global 回读 → build → start/smoke。空库 build 的缺表/缺列必须失败关闭，不能用静态 fallback 伪装成功；本地 seed 只用于测试，不替代生产 migration。

### 新 owner 保存到错误 Collection/Global

症状：前端编辑报冲突、改了另一类文档或返回成功但页面不变。
原因：保存/发布用了旧分支或“其他一律当 X”的默认分支。
处理：slug 判别联合 + 穷尽映射；新增 owner 强制补保存、发布、Admin URL、revalidation 和测试。

### Payload 返回成功但字段没写

症状：REST/CLI 200，回读没有字段。
原因：未知字段被过滤、字段 path 错、权限或 hook 改写。
处理：按当前安装版本归一化直接文档与 `{ doc }` 等真实响应形状；缺 ID 失败。再按相同 ID、locale、draft/published 视图写后回读并比较具体字段；不要只看状态码。

### Redirects 后台有规则但公开 URL 不跳转

症状：Admin 中有 301/302，旧 URL 仍 404。
原因：`@payloadcms/plugin-redirects` 管理规则数据，不替 Next.js 执行 HTTP redirect。
处理：由 `proxy.ts` 或明确 edge/runtime 层消费规则；真实请求断言精确状态码、单跳目标、loop/chain/query/locale/未发布目标和缓存，不把插件安装或最终页面可达当作通过。

### 深层 Payload 字段生成 Postgres 超长标识符

症状：SQLite/typecheck 通过，Postgres migration 因 enum/index/constraint 名被截断或冲突。
原因：group/block/array 的完整字段路径超过 PostgreSQL 63 bytes。
处理：读取当前 Payload `Field` 官方类型，只在支持的叶子字段上设置短、稳定、唯一的 `dbName`；审阅生成 migration，并在目标 Postgres 重跑。禁止给不支持的容器字段强行断言或使用 `as any`。

### Playwright 测试进程与 WebServer 配置错位

症状：Next server 有测试变量，但 worker 内的 Payload Local API/Jobs 仍走 fail-closed 分支。
原因：`webServer.command` 的环境只进入服务子进程，不自动进入 Playwright worker。
处理：把 seam 注入实际执行代码的进程，并在 `finally` 恢复；保留生产 fail-closed。测试文件复用 `getPayload` 时，以 `beforeAll/afterAll` 管理实例，单条用例不得提前 `destroy()` 缓存实例。

### Payload Group 与 Admin 只读字段被误测

症状：空 group 被当作有值，或 E2E 因找不到“隐藏的只读字段”失败。
原因：可选 group 可能返回 null-filled object；`admin.readOnly` 通常渲染 disabled input，折叠 group 还需展开。
处理：数据断言检查业务叶子值；Admin E2E 先按 label/heading 展开，再断言可见且 disabled，同时用 Local/REST API 独立验证服务端 access。

### Draft Preview 退出后仍显示草稿

症状：Draft Mode cookie 已删除，但返回同一路径后仍看到草稿；或 Admin Preview/SEO/RichText 组件缺失。
原因：Next 客户端路由复用了退出前的 RSC 缓存，或 Collection/plugin 改动后 Payload Admin import map 未重新生成。
处理：Preview 入口只接受 route resolver 生成的站内路径，并校验 secret、登录身份和内容角色；退出使用普通 `<a>` 完整导航，公开页重新匿名读 published；schema/plugin 变化后生成 import map。测试 anonymous/销售拒绝、编辑者 Preview、`noindex`、退出后 404 和 Admin Preview 链接。Draft Preview 通过不等于 Live Preview/Tier 1/2/3 通过。

### Payload Live Preview 只显示已保存内容

症状：Admin iframe 能打开草稿页，但用户在字段中输入未保存内容时页面不更新。
原因：只接入 Draft Preview URL，没有在预览页使用与当前 Payload 版本匹配的官方 Live Preview client；或 Live Preview 又维护了一套平行页面组件。
处理：锁定与 `payload` 完全同版的官方 Live Preview React 包；Admin `livePreview.url` 与 Draft Preview 复用同一 route resolver、locale 和权限边界；client 只接收实时文档数据，再把它传给公开页使用的同一纯渲染组件。E2E 必须在 Admin 中修改一个未保存字段，并从 iframe 断言立即更新；保存后刷新草稿、公开 published 隔离和跨域 CSP/hostname 另测。

### 透明代理打开了错误或残缺的 Next.js 页面

症状：WebView 能打开首页，但深层路由、`/_next` 资源、热更新、Admin 登录或表单请求失败；代码修改后仍显示旧页面。

原因：代理只覆盖 `/`、没有转发 WebSocket/Cookie/查询/状态，target 指向旧进程，或 Origin/Host 与 Next/Payload 的允许来源和 CSRF 判断不一致。

处理：先回读 Next.js 进程、端口和当前源码标识，再验证代理配置只负责传输且覆盖全部路径与 WebSocket。分别请求首页、深层 route、`/_next` 资源和查询参数，修改一个可识别标记验证热更新；停止 target 后确认代理明确失败。Payload 已接入时再逐项验证 `/admin`、API、登录 Cookie、Origin/Host、CORS/CSRF 与写后回读。不要用第二套 Vite 页面、关闭全部安全校验或重启未知进程掩盖代理错误。

### 未分层的基础 CSS 压过 Tailwind Token

症状：元素带有 `text-primary-foreground`、响应式字号等 utility，构建产物也存在对应 selector，但浏览器计算样式仍使用全局 `a`、`h1` 或 `p` 规则，出现低对比度或视觉偏差。
原因：普通未分层 CSS 在 cascade order 中高于 Tailwind 的 layered utilities。
处理：把 reset 与元素默认样式放进 `@layer base`，页面/组件外观继续由语义 Token 与 utilities 拥有；不要用更高 specificity 或 `!important` 补丁掩盖。使用浏览器 computed style、Lighthouse contrast 和关键模板视觉回归共同验证。

### Payload 全局 Critical-CH 让公开页重试首个导航

症状：直接 HTTP 请求是 200，Lighthouse 却报告同一 URL 的 redirect，并增加约一个网络往返。
原因：当前 Payload `withPayload` 可能把 `Accept-CH` / `Critical-CH: Sec-CH-Prefers-Color-Scheme` 加到所有路径；浏览器为关键 Client Hint 重新请求同一文档。
处理：先读锁定版本 `@payloadcms/next` 的实际 `withPayload` 实现。若公开营销页不消费该 hint，则在生成后的 Next config 中把主题 hint 精确收窄到 `/admin/:path*`，保留其他 headers；同时断言公开页无该 header、Admin 仍有，并比较至少三次 Lighthouse。Payload 升级后必须重审，不能假设内部 header 形态不变。

### 运行环境 pnpm PATH 与 lockfile 工具链漂移

症状：依赖没有变化，`pnpm run typecheck` 却因运行环境全局 pnpm 过旧或过新而在进入项目脚本前失败。
原因：项目只声明宽泛 engine，命令依赖当前 shell PATH；不同沙盒轮次解析到不同全局 pnpm。
处理：在 `package.json` 固定 `packageManager: pnpm@<exact>`，WebServer、聚合 npm scripts 与人工入口使用 Corepack/同一精确版本；特别检查 `test`、`verify` 等聚合脚本内部是否又调用裸 `pnpm`，因为外层 Corepack 不保证内层 PATH 仍解析到同一版本。先报告版本错位，再恢复项目工具链，不全局安装或顺手升级依赖。验证 lockfile 未被其他 pnpm major 无意重写。

### Consent 持久化状态导致 hydration mismatch

症状：Consent Banner 的接受/拒绝、刷新持久化和 GTM 网络断言全部通过，但开发服务器或浏览器控制台仍报告 hydration mismatch；React 丢弃服务端子树并在客户端重建。

原因：SSR 不知道浏览器里已有的 Consent 状态，而客户端 hydration 首帧立即从 localStorage/cookie/外部 store 读到另一状态，导致服务端渲染 Banner、客户端首帧渲染“隐私设置”按钮或反之。

处理：为仅依赖浏览器状态的局部控件建立明确的 client-ready 外部快照，例如以 `useSyncExternalStore` 提供服务端恒定 `false`、客户端 hydration 后 `true`；主页面仍保持 SSR。GTM 也只在 client-ready 且同意状态满足时加载。E2E 同时断言功能、网络、`console.error` 与 `pageerror`。不要用 `useEffect` 无条件 `setState` 制造额外渲染，也不要用 `suppressHydrationWarning` 隐藏真实不一致。

### 架构决定更新后旧辅助脚本仍可执行

症状：主 Skill 和默认参考已改为新架构，但应用 `scripts/` 或可选部署参考仍保留旧的 Preview bucket、旧凭据存储、第二套数据库或旧变量交接命令；Agent 搜到后可能执行已废弃路线。

原因：只搜索和修改主文档，没有从决策关键词反向扫描 package scripts、shell/TS/Python helpers、CI、Docker/平台配置、示例 `.env` 和条件性 references。

处理：每次架构决定变更后，用旧概念关键词扫描所有活跃可执行面与按条件可加载的 references；未被任何入口引用且只服务旧路线的 helper 直接删除，仍支持的可选平台文档同步当前资源与凭据边界。历史过程文档和不可变操作记录可以保留，但必须不再是活跃入口，也不能被新状态引用。验证 package/CI/Skill 链接无悬空引用，并用新旧关键词扫描证明迁移收敛。

### 内容角色收紧后 CLI API Key 403

症状：Sales 已被正确禁止改内容，但网站专属内容 CLI 也无法写 Products/Media。
原因：access 只识别 `users.roles`，忽略独立 `content-agents` API Key 身份。
处理：人工内容角色与机器内容身份使用两个显式 allowlist，只对指定 owner/action 取并集；同时测试 Sales 拒绝、Editor 允许、Content Agent contract/hash/写后回读和匿名 postcondition。禁止用 `Boolean(req.user)` 代替权限模型。

### 数组被清空

症状：用 `items.0.title` 更新后整个数组异常。
原因：对象路径被当成数组整体输入。
处理：前端用稳定 row ID + 服务端 patch builder；CLI 先读完整数组再整体提交。

### Local API 越权

症状：editor 能执行管理员动作。
原因：传了 user 却没设 `overrideAccess: false`。
处理：所有代表用户的 Local API 明确关闭 override，并测角色矩阵。

### 并发覆盖

症状：后保存的人静默覆盖先保存内容。
处理：引用携带 `updatedAt`，保存前比对，冲突返回 409 让用户刷新。

### 页面缓存不更新

症状：CMS 已发布、撤回或改 slug，页面与 sitemap 仍旧。
处理：区分 draft save、Payload doc、Next route/tag cache、metadata route、`unstable_cache` 与 CDN；为每个 owner 建显式 dependency mapping，发布状态或 slug 变化时失效所有 locale 的新旧路径与 sitemap，draft→draft 不触发公开失效。先测纯路径映射，再在 production build + `next start` 中 prime cache，并用匿名请求验证；`next dev` 变化不能作为生产缓存证据。

### 动态页面即时变化被误写成缓存失效通过

症状：CMS 发布后匿名页面立即变化，于是报告声称 `revalidatePath` 已验证；但 `next build` 把页面列为 `ƒ Dynamic`，响应也是 `private, no-cache, no-store`。
原因：页面或上层 layout 调用了 `headers()`、`cookies()`、`draftMode()` 等动态 API；每次请求直接读 CMS，本来就没有可 prime 的 Full Route Cache。
处理：证据必须同时保存 build route classification、真实 `Cache-Control`、prime 前后请求和受影响 cache owner。动态页面只能证明“写后匿名可见性”；缓存失效只对实际可缓存的 sitemap、data/tag 或 CDN 层分别验收。若产品页需要缓存，先重构动态请求依赖或拆分 Preview/地区判定，再重新建立 revalidation 证据。

### Preview/SEO 路径漂移

症状：Admin Preview、canonical 或 sitemap 打到错误 URL。
处理：统一 route resolver/content contract；新增 owner 时做路由审计。

### RichText 生产 500

症状：Admin 或转换 endpoint 本地可用、生产失败。
处理：检查多份 Lexical、Payload 包版本、import map 与构建产物；使用官方 converter，不手拼节点。

### 媒体部署后消失

原因：写到容器临时文件系统。
处理：对象存储 adapter；独立验证 URL、CORS、range、delete、Payload 关系和已知源文件重新上传路径，不把单桶耐久性称为独立备份。

### 主题替换导致白字白底

原因：按颜色字面机械替换 token，没有区分语义。
处理：按 surface/text/border/accent/error 等语义建 token；逐页视觉回归。

### 旧模板覆盖层被误写成视觉重构

症状：页面表面换了配色和字体，但 route 仍 import 旧模板，DOM/class 仍属于旧设计；全局 CSS 末尾出现数百行重复 selector，移动端、中文、导航或图片裁切不断回归。
原因：没有先识别组件与样式 owner，把“新方向”实现成对旧结构的 cascade 覆盖；自动测试只检查文案、HTTP 200 或少数 CTA，没有检查所有权和 actual 页面。
处理：记录并失效旧视觉证据；画出 route→template→shared component→style owner，建立新 namespace/组件入口并把目标 route 切过去。旧样式只保留给尚未迁移的 route，不得控制新页面。随后验证旧引用为零、唯一主 landmark、首发语言与长字符串行盒、desktop/mobile、真实滚动图片和关键导航，再请求用户确认。

### 用文本搜索数量冒充可编辑覆盖率

症状：统计 `EditableField` 次数后声称所有 CMS 字段可编辑。
处理：从运行 DOM、字段契约和服务端白名单交叉审计；一个组件可重复渲染，一个字段也可能多处消费。

### fallback 掩盖 CMS 缺失

症状：页面看起来正常，但后台修改无效或 owner 为空。
处理：关键内容在非生产初始化阶段显式提示；必要文档缺失要失败或 404。

### 假数据破坏信任

症状：模板案例、客户 Logo、认证、产能、交期、出口国家或效果数字被当成真实发布。
处理：占位显式标记并 noIndex；上线前真实性审计；资料已提供、来源核验和实际业务效果测试分开表述。

### 询盘接口被滥用或泄露 PII

症状：垃圾询盘激增、匿名能读取联系人、日志/MCP 返回完整个人信息，或未来附件升级出现文件风险。
处理：匿名只调用受控 Form Builder submission endpoint；服务端 validation、分布式限流、honeypot 和 Turnstile 均为标准层；read/update/delete 仅授权角色；日志脱敏，普通内容工具默认不暴露 submissions。只有附件升级启用时才增加 MIME/size、扫描和私密下载检查。

### Direct 覆盖了真正的营销来源

症状：访客第一次从 Google Ads 进入，几天后直接回访并提交，后台只显示 direct，看不到广告来源。
原因：只保存一个可覆盖的 source，或把当前页面 `Referer` 当成历史首次来源。
处理：使用版本化 `firstTouch`、`lastTouch` 和 `lastNonDirectTouch`；新 direct session 只更新 last，不覆盖 first 与 last-non-direct。Consent 不允许持久化时明确显示 limited/unavailable，不能补造来源。

### CLI/内容 Skill 仍使用旧字段

症状：网站后台已出现新字段，CLI 返回成功但写不进去，Agent 仍给旧命令。
处理：重新生成 contract/hash、CLI registry 和内容 Skill；CI 对 owner/field/route/editor/CLI/hash 漂移失败；写后回读具体字段。

### 页面看起来完整但不产生询盘

症状：装饰区块很多，买家找不到规格、证据和明确下一步。
处理：按“匹配判断—风险证据—询盘动作”重新审计；删除没有用户任务的区块，首屏只保留一个主 CTA，并真实测试 RFQ 流程。

## 4. 调试顺序

1. 明确问题发生在 published、draft、Admin、前端编辑器还是 CLI。
2. 读取真实 owner 文档，确认字段和 `_status`。
3. 检查生成类型与生产数据库 schema。
4. 检查页面查询和消费者。
5. 检查编辑白名单、保存 owner、hooks/access。
6. 检查 revalidation 和缓存。
7. 在匿名浏览器验证最终表现。
8. 使用网站专属 CLI/内容 Skill 或 MCP 回读契约并验证一个临时草稿；确认清理。

不要一看到页面旧就重复写 CMS；那可能把正确数据覆盖坏。

## 5. 验收报告写法

分别记录：

- 已有能力。
- 本次完成。
- 实际运行并通过的命令/场景。
- 未运行的测试与原因。
- 尚未实施。
- 仍存风险和恢复方式。

禁止把“设计了测试”“存在测试文件”“接口返回 200”写成“全面测试通过”。
