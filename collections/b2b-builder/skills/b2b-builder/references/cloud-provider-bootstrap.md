# 云服务默认配置与自动化

用于把标准 B2B 网站接入 Vercel、Supabase Postgres、Cloudflare R2、Cloudflare Turnstile 和 Resend。用户不选择供应商或手工拼装环境变量；Agent 使用当前运行环境已经授权的能力完成自动化，并只在无法代替的授权、域名所有权或付费决定上请求一个明确动作。

## 固定默认方案

| 能力 | 标准 Provider | 职责 |
| --- | --- | --- |
| Web 与 Payload runtime | Vercel | Preview、Production、环境变量、域名和部署日志 |
| CMS 数据库 | Supabase Postgres | Payload 数据、migration、备份与恢复 |
| 公共媒体 | Cloudflare R2 | Payload Media 的 S3-compatible 对象存储 |
| 询盘防垃圾 | Cloudflare Turnstile | 浏览器 Widget 与服务端 Siteverify |
| 询盘邮件 | Resend | 通过 Payload 邮件适配器通知一个客户邮箱 |

新站不向用户提供 Railway、第二数据库、其他对象存储、SMTP 或邮件供应商菜单。只有用户明确要求、现有系统必须兼容，或标准 Provider 在目标地区/账户客观不可用时，才说明一个推荐替代及迁移影响。

## 通用执行顺序

```text
只读确认身份与 scope
→ 解析唯一 account/project/resource
→ 检查费用、Production 和破坏性影响
→ 必要时请求一次授权
→ 使用现有 CLI/API 执行
→ Provider 回读
→ 应用层真实回读
→ 记录非秘密资源标识和验证结果
```

命令和参数以当前 CLI `--help`、项目锁定版本及 Provider 官方文档为准。不要在 Skill 固定易漂移的命令语法。缺少权限时暂停当前 Provider 写操作，并按下面的“自动化优先、链接交接”顺序恢复；不得只说“去后台配置一下”而让非技术用户自行寻找入口。

## 授权与设置页：自动化优先、链接交接

1. 先用已授权 API/CLI 完成，用户不参与。
2. 身份未授权时，使用当前运行环境提供的连接授权入口；OAuth URL 含一次性 state/PKCE，由授权系统运行时生成，不在 Skill 写死、复制或复用。
3. API/CLI 客观无法完成、必须由用户进入 Provider 设置页时，在对话消息中发送一个可点击的官方深链，随后给出页面内 2–5 个准确点击步骤、固定推荐值和完成标志。链接由用户在自己的浏览器打开；不要用 Agent 浏览器自动化、沙盒浏览器或本机 `open` 替用户操作其私人 Provider 页面。
4. 一条消息只交接当前阻塞的一个 Provider 页面，不同时发送其他 Provider、Production 或无关设置入口。
5. 用户完成后立即用 API/CLI 回验 account、scope、resource 和后置条件，从被阻断步骤继续；不要重播整套建站流程，也不要让用户截图证明 Agent 可以回读的结果。

具体连接授权界面由当前运行环境负责，Skill 只保存领域所需的 Provider、最小权限、官方设置入口和回验标准。无论哪种授权方式，都不能把“登录成功”当成具体资源权限或业务能力已经完成。

给用户的阻塞提示固定包含四件事，保持在一小段内：

```text
当前：正在配置哪项网站能力
为什么停下：缺少哪一个可观察权限或设置
你现在只需：点击消息中的哪个官方链接，并在页面完成哪一个动作
完成后：Agent 会回验什么并继续到哪里
```

## Vercel

- 只读确认 team 与 project，新站创建唯一、可识别项目。
- Preview 和 Production 环境变量按 scope 管理；写入后只回读变量名与 scope，不显示值。
- 先部署 Preview 并从公网验证；只有明确授权后才部署 Production 或绑定正式域名。
- Preview 与 Production 使用同一代码候选，不为演示创建第二份静态站。
- 部署成功以真实 URL、健康页和关键路径为证据，不以 CLI 退出码代替。

## Supabase Postgres

Payload 通过官方 Postgres adapter 使用 Supabase；Supabase Data API 不是业务内容第二写入入口。

- A/B/C 静态方向图、四个真实交互校准页和其余核心模板扩展都不需要 Supabase。完成范围内全部唯一核心模板、一级导航、共享区域、desktop/mobile 关键状态、主要转化路径和页面—CMS 矩阵后，Agent 才检查 Supabase 连接授权，并直接创建或绑定网站最终项目；不在页面阶段预建数据库，也不先建立 SQLite/local Postgres 过渡 CMS。
- Agent 自动解析组织、region、项目名、连接信息和 Vercel scope；用户不选择数据库方案、不复制连接串，也不执行 migration 命令。创建项目涉及费用或当前授权不支持时，只交接当前一个必要动作并在完成后回验。
- 从 Supabase 当前项目的 `Connect` 信息取得并区分两类服务端连接，不把同一个 URL 模糊地复用于所有任务：Vercel serverless runtime 优先使用 Transaction Pooler；migration、`pg_dump`、备份、恢复和需要 session state 的管理任务优先使用 Direct connection，沙盒只有 IPv4 时使用 Session Pooler。Transaction Pooler 不支持 named prepared statements；写入 Vercel 前必须用项目锁定的 Payload/Postgres adapter 做真实 query/transaction 回验，不能只凭端口或 CLI 成功判断兼容。
- 正式 runtime 使用网站专用、最小权限的长期 server-side identity；migration/DDL 使用独立 schema owner 通道。缺少或误配 runtime credential 时先回读现有项目、角色、migration 和权限，不重置 Supabase 项目主密码，也不把 schema owner 交给长期网站 runtime。Supabase CLI 或平台授权签发的 `cli_login_*` 短时角色只用于当前 CLI/bootstrap 任务；它依赖 CLI 自己的角色切换，不能复制为 Payload `DATABASE_URL`、Vercel 环境变量或网站长期凭据。
- Node `pg`/Payload runtime 的标准 TLS 配置是：`DATABASE_URL` 不携带会覆盖代码配置的 `sslmode`、`sslrootcert` 或同类 SSL 参数；服务端显式加载当前 Supabase 项目的 Server root certificate，并设置 `rejectUnauthorized: true`。写入 Preview/Production 前用实际锁定版本驱动完成 query 与 transaction；证书文件存在、TCP 可达或 URL 带 `verify-full` 文案都不是等价证据。若诊断为证书链问题，先核对证书、hostname、驱动版本和连接串解析；隔离 smoke 的兼容模式必须单独标记，不能固化为 Preview/Production 默认。
- 首次 Payload integration 就在最终项目执行 migration、类型生成和最小 CRUD；首次上线前的沙盒集成候选、Vercel Preview 与 Production 使用同一最终项目，并以可识别前缀隔离、清理测试数据。已有真实数据的改造使用 branch、副本或临时资源验证写入型变更。
- 依次验证 migration、Payload runtime query/transaction、CRUD、access、Draft/Preview、Form submission、Jobs 和备份恢复。`supabase migration list`、CLI 临时登录或数据库 TCP 连通都不能替代 Payload runtime 证据。
- 禁止直接 SQL 写产品、文章、询盘等业务记录，禁止在真实数据上 reset/fresh。

连接、SSL、临时角色和故障分流的详细规则见 [Vercel + Supabase + R2 生产配置](supabase-vercel-r2-production-profile.md)。

## Cloudflare R2

标准站只使用一个最终公共 Media bucket。默认 RFQ schema 不包含附件字段、Collection、生成类型、storage adapter 或私密 bucket；未来确有图纸上传需求时，另行实施完整的私密附件升级，而不是预留隐藏资源或开关。

### Bucket 由 Agent 自动创建

在 CMS 的 Media Collection、字段职责和公开读取模型已经确定，准备接入真实媒体存储时执行。Cloudflare 连接器提供授权身份，受信的当前版本 Wrangler 或 Cloudflare API 执行资源操作；两者不能混称为“用户使用 CLI”。

1. 先只读回验 Cloudflare account、R2 可用状态、jurisdiction、现有 bucket 和 bucket write scope。未授权或 scope 不足时，只引导用户在产品前端连接或重新授权 Cloudflare；若首次启用 R2 必须由账号所有者接受条款或费用，只交接这一项，完成后继续。
2. Agent 根据已确认的网站标识生成唯一、可识别的最终 `public-media` bucket 名。首次建站不另建 Preview bucket；不得把 Builder Lab 的示例桶名写死给客户，也不得复用归属不明或装有其他客户对象的 bucket。
3. bucket 不存在时由 Agent 使用当前 CLI/API 支持的创建能力自动创建；已存在时必须证明它属于当前网站并核对 jurisdiction、公开状态和配置。名称冲突、账号错误或缺少写权限时停止相关云端动作，不得降级为让小白用户去 Dashboard 手工创建或猜名称。
4. Agent 自动配置建站期公开读取、CORS、缓存和需要的媒体域名状态，并用带可识别测试前缀的对象完成写入、读取、header/hash 和删除回读。创建命令退出成功或 bucket 出现在列表中，都不能单独作为完成证据。
5. 只有 bucket 的准确名称和归属已经回验，且现有授权客观无法自动签发 Payload S3 adapter 所需凭据时，才进入下一节的限桶凭据人工兜底。操作卡必须带入刚创建的准确 bucket 名；用户不填写 bucket、endpoint、环境变量或其他 Cloudflare 密钥。

**不可改变的顺序**：`连接器授权 → Agent 创建并回读 bucket → 必要时用户签发该 bucket 的限权 S3 凭据 → Agent 配置 Payload/Vercel 并做真实上传闭环`。Bucket 创建没有用户手动 fallback。

- 通过 Payload S3 Storage adapter 写入，凭据只进入服务端环境。
- 验证上传、读取、content-type、cache、CORS、删除、图片尺寸和必要的视频 range。
- Payload 保存 Media 文档和 object key；公开 URL 由单一运行配置生成，不写入业务 RichText。
- Production 使用自定义媒体域名；临时公开 URL 不能成为长期内容链接。
- 标准交付不创建第二个 R2 备份桶、备份 Worker、对象锁、版本保留或每日漏备巡检。验证范围是 Payload Media 上传/读取/删除、不可变 object key、关系回读、替换与孤儿清理；R2 平台耐久性不能被表述为独立业务备份。

### R2 S3 凭据的人工兜底入口

Wrangler OAuth 能管理 bucket 或对象，不代表它一定能创建 Payload S3 adapter 所需的 Access Key ID / Secret Access Key。先读取 `wrangler login --scopes-list`、当前 `whoami` 和 Cloudflare 最新 R2 文档；只有确认现有身份无法通过 API 创建限桶凭据后，才进入下面的设置页兜底。

- 在用户消息中直接发送 [创建 Cloudflare R2 API Token](https://dash.cloudflare.com/?to=/:account/r2/api-tokens) 作为当前唯一入口，不先发送 Overview 链接，也不让用户寻找页面右下角的 `Account Details / Manage API Tokens` 按钮；不要调用浏览器自动化替用户打开或操作。
- 不要把用户引导到头像菜单中的 `My Profile → API Tokens`；那是 Cloudflare 通用 API Token 入口，不是本步骤需要的 R2 S3 Access Key/Secret 创建页。
- 页面内固定引导：`Create Account API token → Token name 使用 Agent 给出的当前网站名称 → Object Read & Write → Apply to specific buckets only → 只选择 Agent 已创建并回验的当前网站 public-media bucket → Create API Token`。不得把 Builder Lab、其他客户或旧 Preview bucket 名写死到说明中。
- 默认使用 Account API token；若页面因当前用户角色不提供该按钮，改用 User API token，但仍保持 `Object Read & Write + specific bucket only`，不让用户比较方案。
- 标准站只授权当前公共 Media bucket。未来附件升级必须独立审查 schema、私密 bucket、凭据范围、扫描、下载和保留策略，不把它悄悄加入本次 token。
- 用户创建后，从当前任务输入框一次性交接 Access Key ID 和 Secret Access Key；Secret 只显示一次，因此提示用户在创建结果页立即复制这两个字段。Agent 收到后立即写入受控运行环境，不在回复中复述，也不写入代码、Git、项目文档、测试产物或普通日志。Endpoint 由 Agent 根据已回验 account ID 和 jurisdiction 生成；不要求用户填写 Account ID、bucket、endpoint 或环境变量。
- 创建后必须通过 Payload Media 做上传、数据库元数据回读、公开 URL/header/hash 和删除闭环；只看到 token 创建成功不能通过 R2 验收。

若直达页面因账号状态未落到 Token 列表，才给备用路径：先选准确 Account，再进入 `Storage & databases → R2 Object Storage → Overview`，在右下角 `Account Details` 的 `API Tokens` 一行点击 `Manage API Tokens`。R2 未开通时只引导完成当前账户的 R2 subscription/checkout；bucket 仍由 Agent 在授权后创建，不改成让用户手工创建。官方核对入口：[Cloudflare R2 S3 凭据](https://developers.cloudflare.com/r2/get-started/s3/)、[Cloudflare R2 Authentication](https://developers.cloudflare.com/r2/api/tokens/)。

## Cloudflare Turnstile

在 RFQ 集成阶段配置：

1. 确认 Cloudflare account 与权限；
2. 创建或选择 Preview hostname 配置；
3. site key 进入公开环境，secret 只进入服务端；
4. 从真实 Preview 测试 pass、fail、expired、duplicate、action 和 hostname；
5. Production 获授权后加入正式 hostname 并重新验证。

Turnstile 只是一层反滥用，不能替代服务端 schema、幂等、限速和 honeypot。

当前 CLI/API 具备 `Turnstile Sites Write` 时由 Agent 创建和回读 Widget，不让用户手工创建。只有权限或产品限制客观要求页面操作时，在用户消息中发送 [打开 Cloudflare Turnstile 设置](https://dash.cloudflare.com/?to=/:account/turnstile)；页面内只引导 `Add widget → 填写 Agent 给出的 Widget name 与 Preview hostname → Managed → Create`。创建后 key 进入受控环境，Agent 继续完成服务端 Siteverify 和真实 Preview pass/fail 验证。

官方核对入口：[Turnstile Dashboard Widget Management](https://developers.cloudflare.com/turnstile/get-started/widget-management/dashboard/)。

## Resend

- 将 Resend 资源连接到目标 Vercel project，并配置匹配当前 Payload 版本的邮件适配器。
- API key 只进入 Vercel 环境；CMS 只保存一个业务收件邮箱和测试状态。
- 使用独立发信子域名，完成 SPF、DKIM、DMARC 的实际 DNS 回读。
- Form submission 成功后创建 outbox/job，异步发送；保存 Provider message ID、尝试和脱敏错误。
- Preview 可用后让用户填写一个收件邮箱并确认真实收到测试邮件；未确认前不声明通知可用。

详细链路见 [邮件送达与通知运维](email-deliverability-and-notification-operations.md)。

## 用户参与原则

Agent 自动完成能够完成的技术工作。只有下列事情由用户完成：

- 当前运行环境无法代替的 Provider 授权；
- DNS 所有权确认且现有授权无法修改 DNS；
- 会产生费用或创建正式资源的明确同意；
- 填写一个询盘收件邮箱并确认测试邮件；
- Production 发布决定。

每次只请求当前阻塞的一项操作。完成后先回验再继续，不让用户从建站起点一次配置所有 Provider。

## 验收

- Provider account/project/resource 全部指向正确客户和环境。
- Vercel Preview、Supabase runtime query/transaction 与 Payload CRUD、R2 Media、Turnstile 和 Resend 测试邮件真实通过；数据库恢复点与 R2 媒体清理边界有证据。
- 环境变量、secret、API key、数据库密码没有进入 Git、CMS、日志或回复。
- Production、费用和破坏性操作均有对应授权；失败有回滚或恢复路径。
