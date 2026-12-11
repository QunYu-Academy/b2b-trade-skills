# Vercel + Supabase Postgres + Cloudflare R2 生产配置

这是标准生产方案：Vercel 运行 Next.js 与 Payload，Supabase Postgres 保存 Payload 数据，Cloudflare R2 保存媒体。用户不选择数据库或对象存储；Agent 负责 adapter、连接、migration、bucket、环境变量和验证。

## 职责

| 层 | 负责 | 不负责 |
| --- | --- | --- |
| Vercel | Preview、Production、Next/Payload runtime、环境变量、域名和部署日志 | 持久文件系统、数据库真源、常驻 worker |
| Supabase Postgres | Payload 内容、用户、Form submissions、Media 元数据、migration 和数据库备份 | 文件二进制、第二套 CMS API 或权限真源 |
| Cloudflare R2 | 原图、派生尺寸和公开媒体 | 内容 schema、询盘业务状态、页面 URL 规则或默认 RFQ 附件 |
| Payload | 内容、版本、access、表单、媒体元数据、SEO 和全部业务写入 | 绕过 Provider 权限或直接暴露数据库 |

## 创建顺序

```text
完成 fixture 四页与整站前端校准（无 Payload）
→ 根据真实页面反推 Payload schema 与 Media owner
→ 确认目标 Provider account/project
→ 创建或连接最终 Supabase
→ 创建或连接最终 R2 Media bucket
→ 配置 Payload Postgres/S3 adapters 与四个官方插件
→ 首次加载 Payload，运行 migration、CRUD 与 Media 上传回读
→ 导入校准图片和双语内容，完成 RFQ/SEO/安全
→ 写入 Vercel Preview 环境
→ 部署 Preview 并完成集成验证
→ 用户授权 Production
→ 正式域名、媒体域名、数据库恢复点、部署与公网 smoke
```

首次新站使用一套最终 Supabase 与公共 R2 bucket，减少用户配置；Payload 从第一次启动就连接这两项最终资源，不建立 SQLite/local-media 过渡 profile。Preview 测试记录带明确环境和批次标识，并在 Production 前清理。网站上线后，数据库写入型变更使用 branch、副本或临时资源验证，禁止在真实数据上 reset/fresh。

## Supabase 连接

- Payload 使用官方 Postgres adapter；Supabase 只是托管 Postgres，不作为浏览器直连内容 API。
- Vercel runtime 默认使用适合短生命周期请求的 Transaction Pooler；在当前 Supabase 中通常是 shared Supavisor 的 `6543` 端口。Transaction Pooler 不支持 session state 或 named prepared statements，因此写入环境前先读取项目锁定的 Payload adapter、`node-postgres`/Drizzle 类型和 Supabase 当前文档，并用真实 runtime 执行 query 与 transaction。若当前 adapter 确实需要 session feature，改用 Session Pooler，而不是让用户选择。
- migration、`pg_dump`、备份、恢复和受控管理操作优先使用 Direct connection。沙盒或 CI 只有 IPv4、Direct 不可达时，使用 Shared Pooler Session mode（通常为 `5432`）；不要用 Transaction Pooler 执行依赖 session state 的管理流程。
- 分别保存 runtime URL 与 migration/management URL 的环境 owner 和 scope；不得把两者写进公开变量、CMS 内容、日志或回复。连接串中的密码含保留字符时必须 URL encode，并在写入后通过 Provider scope 回读变量名而非值。
- Supabase CLI 或平台授权可能为当前操作签发 `cli_login_*` 临时角色，并在连接后自动切换角色。该能力用于 CLI/bootstrap 验证，不是网站 credential：不得把临时用户名或密码放入 Payload `DATABASE_URL`、Vercel Preview/Production 或长期项目配置。CLI migration 成功也不能证明 Payload runtime 具有表权限。
- 网站 runtime 使用最小权限长期身份，migration/DDL 使用独立 schema owner 通道。找不到可用 runtime credential 时先检查当前项目、已有 migrations、角色与授权，不以重置 `postgres` 主密码作为默认修复，也不把 schema owner 交给长期应用连接。
- 对 Node `pg`/Payload，`DATABASE_URL` 不携带会覆盖代码 TLS 配置的 `sslmode`、`sslrootcert` 或同类参数；服务端显式加载当前项目 Server root certificate，并设置 `rejectUnauthorized: true`。证书材料可以受控进入服务端构建，连接密码不能进入文件；路径、hostname、锁定版本驱动的 query/transaction 和 Vercel runtime 都要实际验证。
- 遇到 `self-signed certificate in certificate chain` 时，先核对证书、连接 hostname、`pg`/`pg-connection-string` 锁定版本和 URL 参数覆盖。隔离 smoke 的兼容模式必须标记为降级证据，不能固化为 Preview/Production 默认。
- 连接值只进入服务端环境；日志和错误不回显密码或完整 URL。
- migration 与应用候选对应，Production 前创建恢复点；不可逆变更使用 expand/migrate/contract 等分阶段策略。
- 验证 Payload access、Draft/Preview、Form submission、Jobs、generated types 和 Content Contract，不以数据库连通代替 CMS 链路通过。

### 连接选择与完成证据

| 场景 | 默认连接 | 必须证明 | 不能当作完成 |
| --- | --- | --- | --- |
| E2B/CI migration | Direct；IPv4 不可达时 Session Pooler | migration ledger、目标 schema、最小只读回读 | CLI 退出码或临时角色能登录 |
| Vercel Preview/Production runtime | Transaction Pooler；adapter 需要 session feature 时由 Agent 改用 Session Pooler | Payload runtime query/transaction、CRUD、Draft/Preview、Jobs | TCP 连通或数据库控制台能查询 |
| 备份与恢复 | Direct；必要时 Session Pooler | 备份可读、隔离恢复、migration 兼容 | 只生成文件但未恢复 |
| Agent 临时诊断 | CLI temporary access 可以使用 | 当前命令的实际后置条件 | 把 `cli_login_*` 复制给应用 |

### 已知错误的分流

| 现象 | 先检查 | 正确处理 | 禁止 |
| --- | --- | --- | --- |
| `self-signed certificate in certificate chain` | root certificate、hostname、驱动版本、URL 是否覆盖显式 TLS | 移除覆盖参数，显式 CA + `rejectUnauthorized: true`，用实际 runtime query/transaction 回验 | 直接关闭全部 SSL、重置数据库或换 Provider |
| `permission denied for table ...` 且用户名为 `cli_login_*` | 是否误把 CLI 临时角色交给 Payload | 停止该 runtime，改用正式 server-side credential；CLI 自己完成当前管理任务 | 给匿名/临时角色扩大长期表权限 |
| `password authentication failed` | Direct/Session/Transaction 模式、端口、`role.project_ref` 用户名、URL encoding、runtime identity 与 credential scope | 从当前项目、已有角色与 `Connect` 信息恢复准确 runtime 连接；必要时创建最小权限 runtime identity，并保持 migration owner 分离 | 重置项目主密码、猜相似项目或把 schema owner 用作长期 runtime |
| CLI/migration 通过但 Payload 失败 | 两套连接 owner、adapter session/prepared-statement 需求、runtime SSL | 用实际 Payload runtime 重跑 query/transaction 与应用写后回读 | 把 CLI 结果外推为 CMS、Preview 或 Production 通过 |

## R2 公共媒体

标准站创建一个公共 Media bucket，通过 `@payloadcms/storage-s3` 接入。Payload Media 文档保存 object key、尺寸、MIME、alt、focal point 和关系；公开 URL 由运行配置生成，不把临时完整 URL 写进 RichText 或业务内容。

- 上传 endpoint 与访问域名分开；Production 使用 `media.<主域名>` 等自定义媒体域名。
- 建站和 Vercel Preview 可以使用受控临时公开 URL，但它不能写进业务内容或成为正式交付。Production 前按顺序：绑定 `media.<主域名>` → 等待 Cloudflare 状态 Active → 更新 Production public media URL → 部署并回读页面/对象/header → 再关闭同一 bucket 的 `r2.dev` 公共访问。DNS 不在当前授权账户时，只给用户官方深链和一项准确记录操作。
- 对象 key 不可变；替换媒体创建新对象并更新关系，避免 CDN 缓存和共享引用错乱。
- 明确 CORS、content-type、cache-control、图片尺寸、删除、孤儿清理和恢复。
- 同一产品在列表和详情指向同一 Media 源资产，响应式尺寸由派生和裁切承担。

## 未来私密附件升级

标准站完全不注册 RFQ 附件 Collection、字段、生成类型、storage adapter、私密 bucket 或环境变量。用户明确提出图纸/规格文件上传需求时，才作为一次完整受控升级同时增加 schema 与 migration、私密 bucket、MIME/size/count、病毒扫描、角色 access、短时下载、保留/删除、生成类型、Admin、API 和 E2E；不能通过隐藏 Admin、返回 403 或未挂载 adapter 的半成品 schema 冒充“默认关闭”。

升级后的私密 bucket 不绑定公开域名，不与公共 Media 共用 read policy；扫描未完成或失败的附件不能暴露给销售下载。

## Vercel 环境

- Preview 与 Production 变量按 scope 管理，回读只显示变量名和 scope。
- Preview 使用真实 Supabase/R2/Turnstile/Resend 链路，但邮件和测试记录明确标记环境。
- Jobs/Cron endpoint 受保护并可观测；不能依赖常驻本地 worker。
- Production 与 Preview 使用同一代码候选；Production 授权前不切正式域名。
- 部署后从公网重新验证页面、Admin、Media、Form、Jobs、邮件和 SEO，不复用内部响应。

## 恢复与媒体持久化边界

- Production 前确认 Supabase 数据库恢复点，并在隔离环境验证恢复、migration 兼容、Payload 权限、Form submissions、Jobs 和 Media 元数据关系。
- 标准站只有一个最终 R2 `public-media` bucket，不内建第二桶、备份 Worker、对象锁、旧版本保留或每日漏备巡检。验证不可变 object key、上传/读取/删除、替换、Payload 关系和孤儿清理；已知源文件需要恢复时，通过 Payload 重新上传并回读。
- 不把 R2 平台耐久性或一次同桶对象恢复演练表述成独立业务备份。只有客户明确提出归档、法规或灾难恢复目标时，才单独设计媒体备份、保留、RPO/RTO 和恢复演练。

## 验收

- Vercel Preview 使用真实 Supabase、R2、Turnstile 和 Resend 配置。
- Runtime 与 migration 使用各自正确且分离的 Supabase 身份/连接模式；正式 Payload 环境不存在 `cli_login_*` 或主账号 runtime，显式 CA + `rejectUnauthorized: true` 已用实际 Node runtime 证明。
- Payload CRUD、Draft/Preview、Form submission、Media 上传/读取/删除和 Jobs 通过。
- Production 媒体使用自定义域名，不残留临时 URL。
- 测试记录和对象可识别、可清理，不伤害未知数据。
- 数据库具有可执行的恢复点与隔离恢复证据；R2 具有持久化、关系回读、删除与孤儿清理证据，且未虚报独立媒体备份。
