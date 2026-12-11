# Payload 官方能力与版本核验

用于在实现 Payload schema、Admin、Local API、Jobs、插件、Preview 或 migration 时确定真实 API。本文只保存稳定核验协议，不保存“某日最新版”、开发分支能力、外部 Skill 安装命令或完整官方文档副本。

## 技术真源顺序

遇到具体 API、类型或配置项时按以下顺序：

1. 项目 `package.json` 与 lockfile 中的精确 `payload` / `@payloadcms/*` 版本；
2. 当前 `node_modules` 中导出的 `.d.ts`、package exports 和 peerDependencies；
3. 对应该版本的 Payload 官方文档、官方插件文档和官方 example；
4. 项目现有 config、生成类型、migration 和测试；
5. 最小可运行 spike。

不同来源冲突时，以项目安装版本的官方类型和真实编译结果为准。不要把 `main`、canary、RFC、博客或其他项目片段直接应用到稳定项目，也不自动升级版本来匹配示例。

## 版本纪律

- `payload` 与全部 `@payloadcms/*` 包保持兼容并按项目策略精确锁定；不能只升级一个插件。
- 升级前阅读官方 migration/release notes，生成并审查 migration、类型和 import map，再跑完整 Preview。
- major/canary 升级需要明确范围和回滚，不作为修复类型错误的捷径。
- reference 中出现的函数名只能表达领域意图；实现前仍要确认当前类型签名。

## 标准站必须核验的官方能力

- Collections、Globals、Fields、Access Control、Hooks 和 Versions/Drafts；
- Local API 与 `overrideAccess` 行为；
- Postgres adapter、migration、生成类型和 Jobs Queue；
- Form Builder、SEO、Redirects、S3 Storage 插件；
- Admin Custom Components、List/Edit Views、UI components 和 import map；
- Preview/Live Preview、RichText/Lexical、Media/upload 和 localization；
- email adapter、custom endpoint 和 server-side request context。

“插件已安装”或“Admin 中能看到 Collection”不是功能完成证据。必须验证公开页面、权限、写入、回读、缓存、失败路径和 migration。

## Access 与写入规则

- 浏览器不能直接决定内部 owner、销售状态、归因、收件人、权限或发布状态。
- 代表登录用户调用 Local API 时传入真实 user，并显式关闭 access override；后台任务使用单独最小权限身份。
- 匿名表单只经过受控 endpoint；服务端重新校验字段、Turnstile、幂等、限速和 Consent。
- 写后按 ID 和实际 locale 回读，并验证最终页面或 Admin 视图；HTTP 200 不是完整成功。
- 业务内容只能经 Payload 写入，不直接操作 adapter 内部表。

## 首用户初始化与认证核验

- `admin.user` 指向的 auth Collection 是 Admin 登录真源。先读取实际配置、生成类型和当前版本实现，不把 Collection slug 永久假设为 `users`。
- 只在该 auth Collection 尚未初始化时使用当前版本官方 create-first-user / first-register 流程。具体初始化状态接口、REST path、请求字段和响应形状必须从 lockfile、当前 `node_modules` 的官方类型/实现与匹配版本文档确认；不要把某次项目中的 `/api/users/init` 或 `/api/users/first-register` 当成跨版本常量。
- 不使用 SQL 插入 auth 表，也不把普通 `payload.create` 的系统权限路径冒充 first-user 的公开安全边界。创建、登录、`me`/access 与 Admin 可见性必须组成同一条验证链。
- Payload 认证提供登录、当前用户、忘记密码和重置密码等能力，但存储的是认证散列，不提供读取旧明文密码的能力。无法从受控凭据存储取得旧值时，走受控重置，不从数据库、日志或部署环境猜测。
- 新部署只运行幂等检查，不自动建第二个首用户。账号是否跨环境存在由数据库归属决定；Cookie/session 是否可沿用由 origin、cookie 配置和认证 secret 决定，这两件事分开验证。

## Jobs 与 Serverless

异步通知、CRM、翻译、媒体扫描和批量任务使用 Payload Jobs/Tasks 或项目确定的可靠队列。Vercel 等 Serverless 环境必须提供受保护、可观测、可重复触发的 runner；不能依赖开发机常驻进程或仅配置任务定义。

每项任务具备幂等键、原子 claim、最大重试、退避、失败状态、人工重放和脱敏日志。任务成功后回读外部系统或保存 Provider receipt，不以“已入队”冒充完成。

## 官方资料入口

- [Payload Documentation](https://payloadcms.com/docs)
- [Payload GitHub](https://github.com/payloadcms/payload)
- [Payload Plugins](https://payloadcms.com/docs/plugins/overview)
- [Payload Local API](https://payloadcms.com/docs/local-api/overview)
- [Payload Access Control](https://payloadcms.com/docs/access-control/overview)
- [Payload Jobs Queue](https://payloadcms.com/docs/jobs-queue/overview)
- [Payload Admin Custom Components](https://payloadcms.com/docs/custom-components/overview)

链接用于执行时定位对应版本资料；本文不声称链接页面当前展示的版本与项目相同。
