# Payload B2B 核心插件基线

用于安装、配置和验收 B2B 询盘/RFQ、SEO、URL Redirects 与 R2 媒体能力。它规定领域边界与验收；具体 API、类型、插件选项和版本必须以当前项目安装的 Payload、`@payloadcms/*` 类型及对应版本官方文档为准。

对本 Skill 创建的标准外贸 B2B 网站，这是一份强制 npm 运行基线：完成全部唯一核心模板和页面—CMS 矩阵、准备首次接入 Payload 与编写 schema 时，实际 Web workspace 必须安装 `@payloadcms/plugin-form-builder`、`@payloadcms/plugin-seo`、`@payloadcms/plugin-redirects` 和 `@payloadcms/storage-s3`，并将它们锁定为与 `payload` 相同的精确版本。已存在且版本一致时跳过；缺失或不一致时由 Agent 自动补齐。研究、A/B/C 静态方向图、四页校准和整站模板扩展不安装或运行正式 Payload；一旦进入 CMS 阶段，就直接使用最终 Supabase/R2。

## 1. 选择顺序与共同门槛

先安装强制基线，再根据 B2B 业务工作流配置每个插件。四个包都要在 content contract 中登记：包名与精确版本、Collection/Global owner、读写 access、前台/服务端消费者、路由或异步任务影响、迁移、回滚与测试 owner。

1. 读取当前项目 `payload` 和插件的类型、peerDependencies、release notes 与对应版本官方文档；禁止把稳定项目升级到 canary，也禁止单独升级一个 `@payloadcms/*` 包。
2. 明确该能力是 CMS 中可配置的内容/运营数据，还是固定的 B2B 业务流程。不要让插件 Collection、专用 Collection 和第三方 CRM 同时成为同一事实的可写真源。
3. 插件进入 `payload.config` 后生成 Payload 类型，并检查 hooks、access、Admin import map、前台查询、缓存/revalidation、CLI/MCP allowlist 和测试的波及链。
4. 插件的后台 UI 不是公开功能的实现。所有匿名写入、HTTP redirect、metadata、邮件、CRM、队列、上传、缓存与审计仍由应用的显式实现和测试负责。

## 2. B2B 强制插件基线

| 能力 | 官方包 | 标准站策略 | 插件负责 | 不负责 / 必须由项目承担 |
| --- | --- | --- | --- | --- |
| CMS 可配置表单 | `@payloadcms/plugin-form-builder` | 必装；主 RFQ 与其他线索表单共用一套表单和 submission 基础设施 | 表单 schema、提交记录、Admin 管理、可选确认/跳转配置 | 品牌前端 UI、反滥用、可靠通知、权限、归因和 PII 治理 |
| SEO 编辑元数据 | `@payloadcms/plugin-seo` | 必装；所有可索引实体统一接入 CMS metadata 编辑体验 | 指定 Collection/Global 的可编辑 metadata 字段与 Admin 搜索预览 | route registry、canonical/hreflang/sitemap/robots、JSON-LD、published 筛选、缓存与 revalidation |
| Redirects | `@payloadcms/plugin-redirects` | 必装；从首版就提供 URL 变更与历史链接保护能力 | Admin 中的 `redirects` Collection、`from`/`to` 及可选 redirect type/内部文档引用 | Next.js/边缘层的真实 HTTP redirect、目标 URL 解析、循环/链路治理、locale 与发布状态、缓存和回归测试 |
| R2 媒体存储 | `@payloadcms/storage-s3` | 必装；默认把 Payload Media 接入一个 Cloudflare R2 `public-media` bucket | S3-compatible storage adapter、Collection 级存储配置与受控 client upload 能力 | bucket 创建、凭据签发、公开域名、对象访问策略、CDN 缓存治理或默认 RFQ 附件 |

## 3. RFQ 与 Form Builder：标准站只有一个询盘真源

标准站以 Form Builder 的 submission collection 作为主 RFQ、联系、下载和其他线索表单的唯一写入真源，不要求用户选择“动态表单还是专用 Collection”，也不默认创建第二个 `inquiries` Collection。

- 通过插件提供的 collection/field override 与 hooks，增加服务端拥有的 `formKind`、产品/型号 snapshot、locale/market、first/last/last-non-direct attribution、Consent、qualification、delivery 和审计字段；具体 API 以安装版本类型为准。
- 主 RFQ 使用一份标准 Form 定义。稳定业务字段拥有不可变 field key 和类型，管理员可以更新安全文案、标签、帮助文本、成功提示和允许的选项，但不能删除安全/归因必需字段或把任意字段变成服务端控制字段。
- 前台使用受限、穷尽的 schema-to-shadcn renderer。未知 field type 安全失败并进入实现告警，不能动态执行任意 HTML、CSS 或脚本。
- 所有匿名 submission endpoint 共用 Turnstile、服务端 validation、限速、honeypot、幂等、Consent 和写后回读中间层，不让联系或下载表单成为安全旁路。标准站没有附件字段或附件 endpoint。
- CRM 和邮件从唯一 submission 通过幂等 job 单向投递；外部系统不是第二个可写真源。只有完整附件升级启用后，病毒扫描才进入该 submission 的受控异步链。

只有改造既有项目且已经存在无法立即迁移的强类型 `inquiries` Collection 时，才允许兼容适配；这属于内部迁移决定，需记录单向真源和淘汰计划，不作为新站选项展示给用户。

### RFQ 最低字段与安全契约

- 归因：`sourceRouteKey`、页面/产品关系、locale、market、first/last/last-non-direct touch、UTM/referrer 和提交时间由服务端规范化并生成不可变 snapshot；不能信任客户端自由传入的 channel/owner/status/收件人。数据契约、Consent 和询盘业务视图见 [First-party 询盘归因与 Payload 询盘收件箱](first-party-lead-attribution-and-inquiry-inbox.md)。
- 业务：姓名、公司、业务邮箱、国家/市场、产品或需求、数量/规格、使用场景、目标时间与补充说明按实际业务定义；不得为“获客”索取无关 PII。
- 同意与隐私：保存隐私同意、版本和时间；营销同意独立于询盘处理同意。PII 不进入 public API、搜索、sitemap、前端缓存、普通内容 CLI 或 MCP 默认工具。
- 防滥用：所有匿名询盘、联系和下载线索表单默认使用服务端 validation、分布式 rate limit、honeypot 与 Cloudflare Turnstile managed widget；详细真源见 [Cloudflare Turnstile RFQ 反垃圾基线](cloudflare-turnstile-rfq-anti-spam.md)。Turnstile Siteverify 失败、超时、缺 token、action/hostname 不匹配时不得写入；它不能替代其余反滥用层。安全事件只记录脱敏结果，失败不泄露内部规则。
- 未来附件升级：标准站不注册附件 Collection、字段、生成类型、storage adapter、环境变量或私有 bucket。确有图纸/规格书需求时，作为一次完整升级同时实施 schema/migration、MIME/大小/数量、私有 R2、访问控制、异步病毒扫描、短时下载、保留/删除和 E2E；扫描失败/未完成不得流入销售或下载区。
- 投递：邮件、CRM 和通知进入 jobs queue；用幂等键、重试、失败状态、人工重放和写后回读验证，不让提交请求等待慢外部服务。病毒扫描只属于已启用的完整附件升级。

Form Builder submission collection 必须在 Payload Admin 中提供面向销售的“询盘收件箱”：默认列展示状态、联系人/公司、产品、国家、first/last/last-non-direct channel/source/campaign、提交页面和下次跟进；详情页展示清洗后的归因 snapshot、Consent、安全与投递状态。优先增强 Payload 官方 List View、Custom Cell 和 filter；只有官方列表无法表达业务交互时才替换完整 Custom List View。归因字段只读，销售人员只修改 qualification 和 follow-up；标准站不增加人员分配。实现前完整读取 [Payload Admin 业务页面扩展规范](payload-admin-business-ui-extension.md)，不得默认用 shadcn 重建官方 Admin primitives。

## 4. SEO Plugin：编辑元数据，不替代 SEO 架构

对已选可索引内容类型，`@payloadcms/plugin-seo` 可作为统一 metadata 编辑体验。先为每种实体定义 metadata owner 与默认值来源，再在前台通过同一个类型化 route registry 解析 URL。metadata 可由内容编辑，但 URL 规则不应散落在 SEO 字段、Preview 按钮和 Next 页面中。

每个可索引已发布页面仍必须由 Next 应用明确生成并验证：

- canonical、语言切换、hreflang、robots、sitemap 和 OG 的绝对 URL；origin 只能来自正式站点配置。
- 基于真实业务字段的 JSON-LD；不得生成虚假评分、库存、价格、认证或客户证据。
- published/draft、locale、market、noIndex 与 sitemap inclusion 的一致策略；fallback 文案不是目标语言的已发布 SEO 页面。
- metadata、列表、详情、Global、redirect 变化后的 tag/path revalidation。

标准新站不得默认禁用 SEO plugin。只有用户明确批准的特殊架构例外才可不接入，并且仍必须有明确的 metadata content contract；不要为了插件而改变固定模板或把 route 字符串塞进 CMS。

## 5. Redirects Plugin：运营管理，路由层执行

`@payloadcms/plugin-redirects` 在 Payload Admin 新增 `redirects` Collection，提供 `from` 和 `to`，并可将 `to` 关联到选定的 Collection；可选 redirect types 与字段 overrides 需按当前版本类型核验。插件本身不执行 HTTP 跳转，Next.js（或明确选定的边缘/代理层）必须读取并执行它。

### B2B URL 迁移契约

1. current URL 始终由 route registry 解析；redirect 只描述旧路径到当前 canonical path 或审核过的外部目标，不能成为第二份路由规则。
2. `from` 采用规范化路径策略（host、trailing slash、URL decoding、query 保留/丢弃策略均明确）；不同 locale/市场前缀必须有明确 owner，不靠猜测 fallback。
3. 默认永久迁移使用 301；临时活动、语言协商或尚会恢复的路径才经审核使用 302/307/308 等类型。实际状态码策略必须由 SEO/运维 owner 确认。
4. 写入/发布 redirect 前验证：来源非当前有效 canonical URL、目标可解析且已发布（内部目标）、无 self-loop、无循环、无长链、无开放跳转和无跨市场错误承诺。
5. slug、route、locale policy、发布或删除变化时，维护 redirect 与 revalidation；保留可导入的旧 URL 清单、原因、owner、创建/复核日期和回滚路径。
6. 端到端请求验证真实 status code、单跳目的地、query 策略、locale、缓存更新与 sitemap/canonical 中不再包含旧 URL；不要只在 Admin 看见一条记录就宣布迁移完成。

## 6. 不纳入默认核心的其他官方插件

Search、Nested Docs、MCP、multi-tenant、import/export 等有明确价值，但不是每个 B2B 站的强制前置条件，仅在已确认的买家任务、内容模型、权限或运维需求触发时评估。这里的“其他插件按需”不包括默认 R2 所必需的 `@payloadcms/storage-s3`。不能用插件替代 content contract，也不能将社区插件写成未经审计的默认依赖。

## 7. 实施与发布门槛

四个强制基线包全部安装后，至少完成：

1. 锁定与当前 `payload` 对齐的精确版本，确认官方来源、类型与 peerDependencies。
2. 生成 Payload 类型，并通过 typecheck、lint、相关集成/E2E 和 build；禁止 `as any` 绕过插件类型。
3. 对 Form/RFQ：匿名成功、字段校验失败、rate limit、honeypot、Turnstile dummy pass/fail/duplicate/timeout、action/hostname、first/last/last-non-direct 归因、Consent 拒绝的 limited snapshot、询盘收件箱筛选与只读边界、PII 隔离、邮件/jobs/CRM 成功与失败重试、写后回读；标准 profile 还要断言附件 Collection、类型、API、Admin、adapter 和环境变量均不存在。只有完整附件升级启用时才增加附件安全矩阵。
4. 对 SEO：published/draft、metadata、canonical、OG、JSON-LD、noIndex、sitemap、每 locale/market 以及 revalidation。
5. 对 Redirects：真实 HTTP status、单跳、loop/chain 拒绝、内部目标发布校验、query/locale 行为、旧 URL 从 sitemap 移除与缓存更新。
6. 对 Storage/R2：默认只验证一个公开 Media Collection 与一个最终 `public-media` bucket 的对象 key、MIME/size、client upload、访问控制、公开 URL、失败重试、替换、删除和孤儿清理；不得自动创建第二桶或媒体备份系统。只有完整附件升级启用时才验证独立私密 Collection/bucket 和授权下载。
7. 为每个插件记录未实施能力、风险和回滚；“插件已安装”不是功能通过的证据。

## 8. 官方资料

- [Payload Plugins overview](https://payloadcms.com/docs/plugins/overview)
- [Form Builder Plugin](https://payloadcms.com/docs/plugins/form-builder)
- [SEO Plugin](https://payloadcms.com/docs/plugins/seo)
- [Redirects Plugin](https://payloadcms.com/docs/plugins/redirects)
- [Storage Adapters / Cloudflare R2](https://payloadcms.com/docs/upload/storage-adapters)
