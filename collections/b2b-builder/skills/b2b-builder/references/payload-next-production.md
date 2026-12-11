# Payload + Next 生产规则

用于实现和审查 access、drafts、queries、hooks、缓存、SEO、数据库、媒体与部署。

具体 Payload 配置与函数以项目 `node_modules` 类型、lockfile 和对应版本官方文档为准。本文件只保留会影响外贸 B2B 网站跨模块设计的生产规则。Form Builder、SEO、Redirects 与 R2 的标准边界见 [Payload B2B 核心插件基线](payload-b2b-plugin-baseline.md)，Next.js 验证见 [测试、预览与发布](testing-preview-and-release.md)。

## 0. 版本与依赖

- 记录 Payload、Next.js、React、数据库 adapter、Lexical、storage 与官方 plugins 的实际版本。
- 每个 Next.js 任务先读取当前 `next` 版本、包内文档和官方类型；不因远端示例或工具链自动升级。
- `payload` 和 `@payloadcms/*` 优先锁定相同精确版本，并检查 peerDependencies。
- 不把 Payload `main`、canary、RFC 或新版文档示例直接用于较旧稳定项目。
- 升级先读 release/migration guide，在独立分支和数据库副本验证 Admin、API、migrations、Lexical、Preview、storage 和前端编辑器。

## 1. Payload 内容与权限

- 内容实体默认评估 `versions: { drafts: true }`，使用 Payload 注入的 `_status`，不要另造重复 publish status。
- slug 使用安装版本官方支持的 helper/field 并明确 source field；例如部分 3.x 使用 `slugField({ useAsSlug: 'title' })`，更新版本可能提供原生 slug field，先查类型。
- Users 设计 `admin` / `editor` 等角色；把角色保存进 JWT 以避免无谓查询时，仍需服务端验证真实 user。
- read/create/update/delete/publish 权限分别设计，不把“能编辑草稿”等同于“能发布”。
- Field access 只能返回 boolean；行级过滤使用 Collection/Global access。
- 标准站所有 RFQ、联系和下载线索写入 Form Builder submission 唯一真源，并通过 override/hooks 增加业务、归因、Consent 和 delivery 字段；不再创建第二个 `inquiries` Collection。PII 不进入公开 read、搜索、sitemap、前端缓存或内容工具默认响应。
- 无论选择何种模型，匿名 create 都必须经过服务端 validation、限流和反滥用保护；邮件和 CRM 同步走有幂等和失败可见性的 jobs queue。只有完整启用未来附件升级时，文件扫描和附件投递才进入同一受控队列。
- 首次连接最终 Supabase 并完成 auth schema 后，幂等创建一个初始 `admin`；后续启动和部署只检查，不重复创建或重置。初始账号不要求用户先提供真实邮箱，具体登录标识以当前 auth Collection 的官方配置为准。先验证官方 login、current user/access 和 Admin 页面，再向网站所有者交付凭据。

## 2. Local API 红线

Payload Local API 默认绕过 access。代表用户执行任何操作时必须：

```ts
await payload.update({
  collection: 'posts',
  id,
  data,
  user,
  overrideAccess: false,
})
```

读取用户可访问媒体、保存前端草稿、发布、CLI 代理接口都适用。系统 cron/迁移可显式使用系统权限，但不能伪装成用户操作。

嵌套 hook 操作传递 `req` 保持事务；用 `req.context` 防止 hook 循环和重复 revalidation。

## 3. 查询和渲染

- Server Components 使用 Payload Local API，设置明确 `depth`、`select`、`where`、`limit` 与 `sort`。
- 关系只需要 ID 时使用 `depth: 0`，避免过取。
- public 页面显式限制 published；Preview 使用 draft。
- 只在交互边界使用 Client Component；CMS 取数、metadata 和结构化数据留在服务端。
- fallback 不能掩盖必填内容缺失；必需文档不存在时明确 404、初始化或报错。

## 4. Draft、Preview 与 Live Preview

- Preview URL 使用统一 route resolver，不在 schema、SEO 插件、按钮和 sitemap 中各自拼路由。
- Preview secret 只在服务端，校验后启用 Next Draft Mode。
- Draft Mode 页面不能写入公共 cache。
- Live Preview 与普通 publish revalidation 是两条链；分别测试。
- 退出 Preview 后重新读取 published，而不是保留客户端草稿状态。
- 官方 Admin Preview、官方 Live Preview 与自建前端编辑器分别验收；它们共享内容真源但消息、保存和刷新链不同。

## 5. 缓存与 revalidation

字段更新可能影响：

- 当前详情页。
- 目录、频道、首页聚合和相关内容。
- Header/Footer 的全站布局。
- metadata、canonical、OG、JSON-LD 和 sitemap。
- 旧 slug 重定向。

在 Payload afterChange/afterDelete 中集中 revalidate path/tag。保存草稿时通常禁止公共 revalidation；发布时刷新完整依赖图。

注意 `unstable_cache` 可能跨构建存活；页面看似没更新时检查应用缓存、Next cache 和 CDN，不要反复覆盖 CMS 数据。

## 6. SEO

`@payloadcms/plugin-seo` 是标准外贸 B2B 新站的强制基线，统一 Admin metadata 编辑与预览，并将包版本与 `payload` 精确对齐；它不能替代 route registry、canonical/hreflang/sitemap/robots、JSON-LD、published 筛选或 revalidation。

每个可索引详情实体至少定义：

- meta title/description。
- canonical。
- OG image。
- noIndex。
- sitemap inclusion。
- 合适的 JSON-LD 类型。

route prefix 必须共享真源。新增 Collection 时同步 preview、metadata、canonical、sitemap、structured data、redirect 和 revalidation。

`@payloadcms/plugin-redirects` 管理 redirect 记录，不执行 HTTP redirect。Next.js/明确的边缘层必须通过 route registry 解析内部目标并在请求层返回正确状态；发布前拒绝 loop、chain、开放跳转、未发布内部目标与错误 locale/market 目标。

不要给不存在或草稿页面生成 sitemap URL；不要让 fallback metadata 掩盖 owner 映射错误。

绝对 URL 从单一正式站点 origin 生成；生产 robots、sitemap、canonical、OG 和 JSON-LD 禁止回退到 localhost。产品/组织声明只输出真实字段，不生成虚假评分、库存、价格或认证。

## 7. 数据库迁移

- 本地 schema push 成功不代表生产旧库有新列。
- 生产使用正式 migrations；不要依赖自动 push。
- 新 required 字段需要默认值、backfill 或分阶段 nullable → backfill → required。
- 在生产数据库副本演练，验证 apply、真实查询、回滚/恢复计划和部署顺序。
- 不提交数据库、备份或含敏感数据的 dump。

A/B/C 静态方向图不需要 Payload；四页交互校准和其余核心模板从第一版就在最终 Next.js 应用中实现，并由最小类型化 fixture 驱动，因此视觉与页面扩展不被 CMS 配置阻塞。标准新站完成全部唯一核心模板、一级导航、共享区域、desktop/mobile 关键状态、主要转化路径和页面—CMS 矩阵后，才正式接入 Payload。自首次接入起，开发、沙盒集成候选、Vercel Preview 和首次 Production 都使用同一网站最终 Supabase Postgres + `@payloadcms/db-postgres`。runtime pooled connection 与 migration/backup direct connection 仍按 [Vercel + Supabase + R2 生产配置](supabase-vercel-r2-production-profile.md) 分开管理。不得建立 SQLite 项目 profile 后再迁移到 Postgres，也不得把内容直接暴露给 Supabase Data API。SQLite 或内存数据库只允许用于与客户运行配置隔离的窄单元测试，且其通过不能证明 Postgres migration、并发、约束或查询已经通过。

## 8. Media 与对象存储

- 生产媒体不能只存在容器临时磁盘。
- 使用与 R2 S3-compatible API 兼容的官方 storage adapter，凭据只在环境变量。
- R2 配置区分 S3 API endpoint 与 public delivery URL；具体 `region`、path-style 和签名参数按当前 adapter 类型与 Provider 文档配置，不从其他版本复制。
- 验证 public URL、CORS、content-type、缓存头、图片尺寸、视频 range 请求和删除行为。
- Production 前确认数据库恢复点；标准站的单一 R2 bucket 只要求媒体持久化、关系回读、替换、删除和孤儿清理证据，不默认建设第二套媒体备份系统。
- Payload 接入前，Next.js fixture 可使用仓库静态校准图片；完成全部唯一核心模板和页面—CMS 矩阵后，仍被采用的图片通过 Payload Media 写入最终 R2 并绑定内容 owner。不得在四页校准或整站模板扩展期间提前建立 Media schema，也不得建立 local-media Payload profile 或让本地文件路径进入正式 Media 文档。
- 上传后不要只看控制台对象数量；通过 Payload 回读、公开 URL 状态/content-type/长度以及必要时字节摘要验证实际文件。
- 对 Vercel + Payload 的默认生产配置，使用 R2 的 S3-compatible adapter，不把文件二进制写入 Supabase Postgres；标准 schema 只有公开 `Media` Collection 和一个 `public-media` bucket。默认不存在 `RFQAttachments` Collection、字段、生成类型、adapter 或环境变量，API 应为不存在而不是隐藏/403。未来附件需求必须一次性完成 schema、migration、私有 bucket、扫描、授权下载、保留/删除、类型和测试；若将 URL 直指 public R2 域名，才可为公开媒体启用 `disablePayloadAccessControl`。
- 一个图片只选择一个变换 owner：默认在 Payload 上传阶段生成有限 image sizes，并由 R2/CDN 分发；不要无门槛叠加 Payload、Supabase 与运行平台的同图动态变换。使用不可变 object key；覆盖或删除文件后按 CDN 策略检查旧缓存与 purge。

完整 provider 选择、用户确认项、凭据边界、恢复与验收见 [Vercel + Supabase + R2 生产配置](supabase-vercel-r2-production-profile.md)。

## 9. RichText

- 使用 Payload 官方 Lexical editor 与生成类型。
- 前台渲染使用官方 React/JSX converter。
- 避免安装多份不兼容 Lexical/Payload richtext 包；生产 endpoint 500 时检查依赖树与版本对齐。
- Markdown 进出只覆盖受支持节点；自定义 Blocks 必须保留 JSON 或走官方 Admin。

## 10. 多语言与市场版本

- 先确认是同一产品的多语言翻译，还是不同市场有不同型号、认证、MOQ、交期和 CTA；后者不能只靠字符串翻译。
- 使用安装版本的官方类型和文档配置 `localization` 与 `localized: true`，并明确 `locale`、`fallbackLocale`、slug、canonical、hreflang 和 sitemap 规则。
- 需要逐语言发布时，先核对当前 Payload 版本对 localized status 的官方支持、迁移路径与 Beta 状态；不要把单一文档 `_status` 假设成语言发布真相。
- 若当前版本要求全局 `experimental.localizeStatus` 与各 Collection/Global 的 `versions.drafts.localizeStatus` 同时开启，则缺少任一项都不能宣称逐语言发布；启用后必须生成 migration 并测试每个 locale 的 draft/publish/unpublish。
- 公开 fallback 是产品策略，不是技术默认值：翻译/审核读取要关闭 fallback 以识别真实缺口；公开 fallback 不得生成目标语言的 hreflang 或 sitemap，更不能伪装为已翻译内容。
- 翻译 provider 只能异步生成可审查的机器草稿。source locale 的稳定 hash 变化才入队；采用去重、静默窗口、人工编辑保护和 hook-context 防回环。发布、翻译状态和队列执行记录分别建模。
- 后台翻译动作必须服务端重新鉴权。代表编辑者的 Local API 调用传入当前 `user`、`overrideAccess: false` 并明确 `draft: true`；禁止公开翻译 endpoint、依赖 Local API 默认越权、同步批量翻译或直接覆盖 published 内容。
- Payload Admin `i18n`、Next.js message catalog 与 Payload content localization 是三个不同系统；增加 locale 需要同步唯一 registry、代码词典、Payload config、类型/migration、内容、SEO、测试与部署，不能只在 Admin 选择器中添加。
- 参数、单位、法规、证书和下载资料按市场核验；fallback 不得把错误地区承诺展示给买家。标准站仍只有一个已验证询盘收件邮箱，locale/market 作为 submission 上下文保存，不驱动多人或分市场投递。
- content contract 标注 localized 字段；CLI/内容 Skill 的写命令显式要求 locale，禁止默认语言批量覆盖其他语言。
- 匿名分别验证每个 locale 的 published 状态、404、metadata 和 RFQ；不要仅测试后台语言切换。

多语言 CMS、route registry、Token/Block 与翻译控制面的完整规则见 [多语言营销 CMS 架构](marketing-multilingual-architecture.md)。

## 11. 托管与运行进程

- 构建阶段能否连接生产数据库必须明确；不要让 build 临时创建一套空数据库来掩盖 production schema 缺失。
- 容器持久卷只解决重启持久化，不等于备份、跨区恢复或对象存储。
- 专用服务器可把 Payload jobs worker 作为独立进程；serverless 通过受保护 cron endpoint 触发，并区分“安排任务”和“执行任务”。
- 配置 health check、优雅重启、日志脱敏、数据库连接数和迁移互斥；避免多个实例同时运行 migration。
- 正式域名、`serverURL`、proxy host/proto、cookie、CORS、CSRF、Preview 和 public media URL 必须作为一组验证。
- 账号文档随最终 Supabase 持久存在，因此同库的沙盒、Vercel Preview 和 Production 不需要各建一个管理员；部署也不会使密码失效。浏览器认证 Cookie 按 origin 隔离，同一账号在不同预览/正式域名可能需要重新登录。若某环境连接不同数据库，则必须把它视为独立认证数据集并单独初始化与验收。

## 12. 上线顺序

1. 确认数据库恢复点；回读媒体持久化、关系、替换、删除和孤儿清理边界，不虚报第二套媒体备份。
2. 在副本演练 migration。
3. 检查 secrets、domain、proxy headers、CORS/CSRF、storage 和 email。
4. 部署代码与 migration，遵循适配器要求的顺序。
5. 运行初始管理员 login/current-user/access、authenticated admin、anonymous published、draft preview、media 和关键页面 smoke；确认没有因部署重复创建用户或静默轮换密码。
6. 验证 SEO 与缓存，不只看 200。
7. 记录版本、迁移、验证结果、遗留风险和回滚点。

Secret 曾出现在日志、命令历史、截图或输出时立即轮换；CLI/MCP token 使用最小权限并通过环境或安全凭据存储注入。反向代理后的 host/proto 必须可信且一致，否则 Preview、cookie、canonical 和 CSRF 判断会漂移。
