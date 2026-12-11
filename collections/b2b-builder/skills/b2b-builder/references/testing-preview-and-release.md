# 测试、预览与发布

用于局部变更验证、完整候选、Vercel Preview、Supabase/R2、Production 和事故处理。验证强度与风险相称；失败后只重跑受影响链路。

## 验证层次

1. **静态**：生成类型、typecheck、lint、contract/schema drift、单元与定向测试。
2. **运行**：production build/start、route registry、公开页与 Admin 健康端点。
3. **集成**：migration、Payload CRUD、Draft/Preview、Media 上传回读、RFQ 成功/拒绝、缓存失效。
4. **浏览器**：desktop/mobile、首发 locale、导航、关键交互、表单、截图、可访问性。
5. **Preview**：公网 URL、真实环境变量、Admin、核心模板、RFQ、Media、SEO/Redirects smoke。
6. **Production**：明确授权、数据库恢复点、媒体持久化边界、正式域名、migration、部署和匿名 smoke。

每一层只声明实际完成的证据。透明代理/WebView 中的 Next.js 视觉 fixture、隔离单元测试替身或本地 Admin 可见不能外推为 Supabase、R2、Vercel Preview 或 Production 已通过。标准站一旦启动 Payload，沙盒集成候选就直接使用网站最终 Supabase/R2，不维护 SQLite/local-media 过渡环境。

## 变更影响

修改前沿真实调用关系确定验证范围：

- schema → generated types → queries → renderer/editor/CLI → cache → migration；
- route/navigation → sitemap/metadata/redirects/canonical/locale；
- Token/component → all consuming templates and viewports；
- RFQ → browser/server/Turnstile/Payload/outbox/Admin/measurement。

输入未变可复用仍有效的测试结果；owner、schema、route、locale、权限、版本或环境改变后重新运行受影响测试。

## Next.js 视觉候选与沙盒集成候选

A/B/C 方向图是静态材料；四页交互校准从第一版就在最终 Next.js 应用中实现。运行环境直接显示 Next.js，或以网站仓库之外的可丢弃透明代理转发到当前 Next.js 进程；代理不拥有 UI、数据或路由。首次视觉候选可以使用 Next.js 内最小 fixture，只验证真实组件、Token、响应式、图片和买家路径，不要求 Payload 已接通。

标准新站先用 fixture 完成 `SITE.md` 范围内全部唯一核心模板、一级导航、共享区域、desktop/mobile 关键状态和主要转化路径。完成整站回顾与页面—CMS 矩阵后，才创建或绑定最终 Supabase/R2，并加入 Payload、双语内容、Media、RFQ 和官方插件，形成沙盒集成候选。公开页面继续使用同一个 Next.js renderer，数据从 fixture 切换到 Payload adapter，而不是重写页面。已有 CMS 的改造项目按实际 schema 影响处理，不为遵守新站顺序拆除已运行的后台。

两阶段都先锁定项目包管理器和实际依赖版本，读取官方类型，运行仓库声明的 typecheck、lint、测试和 production build/start；不要全局安装或顺手升级依赖来绕过版本问题。涉及 Payload 的 build/start 对缺少最终 Supabase/R2 配置失败关闭，不用 SQLite 或 local media 兜底。

测试数据最小、可识别、可清理。公开 E2E 入口自己建立确定性 fixture，不依赖操作者手工 seed；并发测试只清理自己创建的数据。已有生产数据不得 reset/fresh。

## Vercel、Supabase 与 R2

默认部署使用 Vercel、业务数据库 Supabase Postgres、Media Cloudflare R2。首次上线可让 Preview 与 Production 使用同一套最终数据库/bucket，但测试记录必须隔离并在生产前清理；已有真实数据的改造使用 branch、副本或临时资源。

R2 通过 S3 adapter 接入 Payload，公开 URL 不写死在业务内容中。先使用受控公开 URL，Production 前确认媒体域名、CORS、缓存和图片/PDF 回读。标准新站在核心模板与页面—CMS 矩阵完成后才创建云资源；接入 Payload 后完成真实云写入和沙盒集成候选。缺少权限时只申请当前 Provider 的最小 scope。

## 本地与产品前端预览

预览启动顺序固定为：启动并识别当前 Next.js 进程 → 建立或刷新透明代理 → 验证源码标识和深层路由 → 再把预览交给用户。运行环境能直接展示 Next.js 时跳过代理。代理必须保留路径、查询、状态、必要响应头、Cookie 和 WebSocket；至少检查首屏、客户端导航、`/_next` 资源、热更新，以及目标进程停止时明确失败而非显示旧页面。

Payload 接入后，再从同一入口检查 `/admin`、相关 API、初始管理员的官方 login/current-user/access、登录 Cookie、Origin/Host、CORS/CSRF、iframe/CSP 与一次写后回读。重复启动或部署还要断言用户数量没有因 bootstrap 增加、密码没有被静默轮换。只为当前预览来源配置最小允许项，不通过全局关闭安全校验解决代理问题。此层仍是本地或沙盒证据，不替代下面的 Vercel Preview。

数据库与媒体验收分成两个独立证据面：migration/管理连接证明 schema 能演进，Payload runtime 连接证明网站进程能查询、事务和写入。Supabase CLI 临时角色、migration 成功或 R2 CLI 对象上传都不能替代 Payload runtime；正式 runtime 环境不得出现 `cli_login_*`。

标准 Media 闭环优先执行本 Skill 的 [Payload + Supabase + R2 smoke](../scripts/payload-supabase-r2-smoke.mjs)，避免临时拼装脚本。它只接受已注入进程环境，不读取或创建凭据，按唯一测试文件执行：

```text
Content Contract 回读
→ Payload Media 上传
→ Payload/Supabase 元数据回读
→ 公共 R2 URL、content-type 与 SHA-256
→ Payload 精确删除
→ 元数据 404
→ 带 cache-bust 的对象 URL 非 2xx
→ 清理回验
```

运行前先用 `--dry-run` 检查 profile；真实运行必须是 `preview` 或 `production`、Postgres、R2、非 `cli_login_*` 数据库用户，并使用网站专属 Content Agent API key。脚本输出只保存 schemaHash、bucket、状态码和布尔证据，不输出 credential 或完整数据库 URL。失败时先清理自己创建的 ID；清理失败是 blocker，不得隐藏。

使用运行环境已经授权的 Provider 身份和现有 CLI 自动化配置。操作前以只读命令确认目标 account/team/project 和 scope；不足时暂停该 Provider 写操作，只请求用户完成当前环境提供的一个授权动作，回验后从同一步继续。不得默认发起交互式终端登录或要求非技术用户手工传递 API token。

身份授权只解决 account 与 scope，不自动授权 Production、付费套餐或破坏性操作；这些决定仍在执行前说明具体影响并取得相应授权。命令参数以当前 CLI `--help` 和 Provider 回读为准，不在 Skill 固定易漂移的语法。

## Preview 优先

沙盒集成候选的核心链路已经在最终 Supabase/R2 上通过后部署 Vercel Preview，执行最小公网 smoke：URL、核心模板、同一初始管理员登录/Admin 权限、Draft/Preview、RFQ、Media、`en`/`zh-CN`、SEO/Redirects。没有明显 blocker 就立即把 URL 给用户，不先追逐 Lighthouse 满分、完整失败矩阵或内容 CLI。

用户确认 Preview 方向后执行一次有边界的强化：关键 E2E、失败恢复、代表页面 mobile/desktop Lighthouse、第三方脚本、Consent、人工无障碍和 Next.js Production Checklist。分数用于诊断，核心链路、安全、数据和透明风险决定是否可发布。

## Production

Production 是必须获得用户明确授权的外部动作。授权前只做只读检查和发布计划。发布前确认：

- 同一候选已通过 Preview；
- migration、数据库恢复点、R2 媒体持久化/清理边界和回滚路径；
- 正式域名、媒体域名和环境 scope；
- 测试记录/对象清理；
- RFQ 通知、Consent、SEO/Redirects 和匿名访问；
- 客户已在 CMS 中配置唯一询盘收件邮箱，测试邮件真实到达，delivery/outbox 和 Production Job runner 可观察且可重试；
- 未解决风险已明确告知用户。

发布后从外部重新 smoke，不复用内部响应；发布记录保留 Provider deployment ID/URL，但不得包含密钥或完整敏感响应。CrUX 无数据时标记暂不可用，不能伪装通过。

## 事故

先止损和复现，再定位 owner，最小修复并回归。诊断请求不自动授权修改或部署。只有已复现、根因明确、修复验证且可跨项目复用的故障，才回灌 Builder Lab Playbook。

常见检查方向：Payload migration 漂移、写入 owner 错误、访问控制绕过、数组覆盖、Preview 草稿泄露、缓存未失效、RichText serializer、包管理器错位、CSS owner 叠加、Consent hydration 和 R2 URL/CORS。

Supabase 的连接模式、SSL、CLI 临时角色或表权限错误，按 [Vercel + Supabase + R2 生产配置](supabase-vercel-r2-production-profile.md) 的错误分流处理；不得用关闭 SSL、扩大临时角色权限或重置未知数据库作为首个尝试。

## 运营交接

交付实际 URL、Provider/权限 owner、migration 和恢复说明、监控、转化口径、风险、Content Contract 与网站专属内容工具。对需要客户长期操作的设置提供面向非技术用户的直接入口和短步骤；询盘通知至少说明当前唯一收件邮箱、如何发送测试邮件、以后如何更换，以及在 CMS 哪里查看失败记录。区分“已验证结果”和“需要真实流量后观察的业务效果”。

## 专项技术手册

- 前端连接器、非交互 CLI、Provider 资源、Resend、唯一收件邮箱和域名：读 [云服务连接器与自动配置](cloud-provider-bootstrap.md)。
- Vercel、Supabase Postgres、单一 R2 bucket、数据库连接、媒体域名与恢复：读 [Vercel + Supabase + R2 生产配置](supabase-vercel-r2-production-profile.md)。
- Lighthouse、PageSpeed、Core Web Vitals、Next.js Production Checklist 与证据：读 [Google PageSpeed 与 Next.js 渐进式生产质量](google-pagespeed-nextjs-production-quality-gate.md)。
- 分层测试、E2E、Production smoke 和高频故障诊断：读 [测试与事故手册](testing-and-failure-playbook.md)。
- 运行监控、Jobs、数据库隔离恢复、媒体持久化边界和上线交接：读 [运维、可观测性与最小恢复](operations-observability-backup-and-recovery.md)。
- PII、权限、响应头、日志、保留和安全事件：读 [安全、隐私与数据生命周期](security-privacy-and-data-lifecycle.md)。
- canonical、sitemap、Redirects 和旧站 URL 验证：读 [SEO、URL 与旧站迁移](seo-url-and-existing-site-migration.md)。
