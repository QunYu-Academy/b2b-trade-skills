# CLI 与网站专属内容 Skill 交接契约

本建站 Skill 负责让网站具备稳定、可描述的内容接口。当前视觉足以继续后，沙盒集成候选阶段只产生来自最终 Supabase/R2 上真实 Payload schema 的 `verified` content contract；Preview 最小公网 smoke 通过且用户愿意继续后，才生成并验证网站专属内容 CLI 与内容 Skill 候选；Production 稳定后，根据 Production contract/schema hash 定版或重新生成。不要把 Builder、CLI 与网站专属内容 Skill 的职责混在一个 Skill 中。

视觉 WebView、方向图和 fixture view model 都不能作为 CLI 生成依据。视觉未确认时不定义最终字段或内容工具；沙盒集成候选阶段的 contract 只消费真实 Payload schema、同旁 metadata 和发现端点，不能依据 fixture 猜命令。

涉及 Payload REST/Local API、access、RichText、upload 或 drafts 时，读取项目安装版本的官方类型和文档。CLI/内容 Skill 不复制 Payload 开发知识，只消费本站契约和稳定命令接口。

## 1. 职责边界

### 建站 Skill

- 页面架构与固定模板。
- Payload Collections/Globals/Media/Users。
- 字段 validation、access、drafts、versions、hooks。
- Next.js 查询、SEO、缓存和页面绑定。
- 前端编辑器。
- content contract、route/resource map 和测试基线。
- contract/schema 漂移检测与 CLI/内容 Skill 再生成入口。

### 内容 CLI Creator

- 读取 content contract。
- 为每个 resource 生成 list/get/create/update/delete/publish 等能力。
- API Key / token 配置、请求、错误、写后回读和退出码。
- RichText/Markdown、relationship、array 和 media upload 适配。

### 网站专属内容 Skill Creator

- 创建或更新时遵循目标平台的正式 Skill 规范、渐进披露和验证规则，不得手写一个无法验证的散装提示词代替 Skill。
- 告诉 Agent 什么时候调用 CLI，什么时候因结构性请求或 contract mismatch 回到 `$b2b-builder`。
- 页面与 resource 对照。
- 站点业务真实性、创建模板、字段枚举和发布规则。
- 常见命令、排错与禁止事项。

CLI 是独立、稳定、可机器读取的执行接口；内容 Skill 是它的薄编排层。Skill 可把 CLI 名称、能力发现方式和少量高价值工作流放在 `SKILL.md`，把详细资源契约按需放在 references，但字段表、模板和命令示例必须由 contract/CLI help 生成，不能成为第二份手抄真源。内容 Skill 不重新解释网站架构，也不直接改 schema；建站 Skill 不携带某个生产网站的 API Key 或替用户发布内容。

### 内容工具安装与路由

- 产品配置只做薄路由：普通内容运营读取网站专属内容 Skill；schema、模板、route、权限或 contract/hash 变化回到 `$b2b-builder`。
- 记录 Skill 的稳定名称、版本和实际安装位置；不要在同一运行环境维护多份可漂移副本，也不要把内容工具复制到客户网站的任意隐藏目录。
- 不得把 CLI 命令、resource/field 列表、内容模板、凭据说明或故障手册复制进产品级常驻指令。CLI 的真实能力由 `<cli> version|contract|resources --json` 与网站专属 Skill references 提供。

## 2. 建站交接必须提供

- `content-contract.json` 或等价机器可读文件。
- `contractVersion`、`schemaHash`、`payloadVersion`、生成时间和兼容范围。
- resource slug、kind、route prefix、ID/slug 查找方式。
- 字段类型、必填、默认、枚举、关系目标、数组结构和长度限制。
- drafts/publish/unpublish 权限与状态。
- RichText 字段、官方转换器能力和不能无损表达的节点。
- Media 支持的 MIME、大小、alt、对象存储与 upload endpoint。
- revalidation 预期。
- 创建内容的最小合法模板。
- API auth 方式、base URL 配置和 secrets 管理。
- 写后回读的字段比较规则。
- 真实测试资源和清理方式。
- 一条不会泄露 PII 的契约发现端点或随 CLI 发布的契约快照，以及不兼容时的停止策略。

上述条目必须是可读取、可校验的真实制品。只有 Markdown 设计、TypeScript 类型或“以后会生成”的说明时，状态必须写为 `planned`，不得开始生成生产 CLI。Content Contract generator、发现端点、schema hash 与 consumer drift check 任一缺失，CLI Creator 只能做 Spike，不能交付可写 Production 工具。

## 3. 一个真源，三种消费者

```text
Payload schema + schema 旁业务 metadata
  → generate content contract
    → Next route/SEO/editor whitelist
    → 内容 CLI resource registry / validation / templates
    → 网站专属内容 Skill 文档与示例
    → 可选 Payload MCP resource / safe tools
```

不得让页面、CLI 和内容 Skill 各自维护一份字段列表。schema 的新增、删除、重命名、类型、required、枚举、relationship、发布或路由变化必须在同一变更中完成：

1. 修改 Payload schema 和正式 migration。
2. 生成 Payload types。
3. 更新页面消费者、前端编辑白名单、route resolver 与 revalidation。
4. 生成新 content contract 和 hash。
5. 重新生成/更新 CLI registry、创建模板、机器可读 help 和内容 Skill。
6. 运行 drift test、CLI 写后回读、前端编辑和匿名发布 E2E。

CI 至少比较：Payload owner 列表、公开可写字段、route prefix、editor whitelist、CLI resources、内容 Skill contract hash。任何一项旧于契约即失败。

## 3.1 沙盒集成候选 → Preview 验收 → 运营交接的生成与定版协议

1. **沙盒集成候选契约。** 由最终 Supabase/R2 上的真实 Payload schema、生成类型、route resolver 和同旁 metadata 生成并验证 content contract/schema hash；本阶段不生成完整 CLI/Skill，以免延迟首个 Preview。
2. **Preview 候选。** 最小公网 smoke 通过并让用户愿意继续后，生成 CLI 候选；随后按目标平台规范初始化或更新网站专属内容 Skill，使它只消费 CLI 的机器可读接口和同一 contract hash。连接 Vercel Preview 的真实发现端点，验证 server/CLI/Skill 三方 hash，创建唯一临时草稿和 Media，覆盖 locale、数组、RichText、Preview、publish、匿名回读、unpublish/delete 与清理。失败回到实际故障层，不能让用户在 Admin 手工补洞。
3. **运营交接阶段 Production 定版。** Production 稳定且用户确认后只先执行只读发现与 hash 对账；完全一致才把候选标记为 released。不一致必须从 Production contract 重新生成并回到沙盒集成候选/Preview 验收复测，禁止在 Production 上边猜字段边写。
4. **安装与路由。** 定版后通过目标平台正式支持的安装方式部署，并验证实际加载来源、版本和 hash；不能猜测平台隐藏路径，也不得嵌入命令副本。
5. **持续演化。** 以后 schema、owner、locale、route、permission、Media、RichText 或发布规则变化时，Builder `change` lane 同步重新生成 contract、CLI 和网站专属内容 Skill，再完成 Preview drift/Golden Path；旧 CLI 在 hash 不匹配时必须拒绝写入。

## 4. CLI 设计原则

- 资源新增后必须同时接入 parser choices、resource map、命令帮助、创建模板和 smoke tests。
- 不把 `--set` 用于数组。标量支持点号路径；数组和复杂 group 使用完整 JSON 文件。
- 创建比更新要求更多：明确 required、slug、关系 ID、媒体 ID、默认 draft。
- publish 是独立、明确动作；create/update 成功不表示公开可见。
- 对未知字段静默丢弃进行防护：写后 GET 并比较预期字段，差异返回非零退出码。
- 大 JSON 使用 `@file`，避免 shell quoting 与日志泄密。
- secrets 只来自环境或安全凭据存储，不写进 Skill、命令示例和仓库。
- 破坏性 delete、批量 publish、生产写入需要用户明确授权和精确目标。
- 询盘资源默认只读或完全不向内容 CLI 暴露；不得把联系人 PII 混入普通内容导出、Agent 上下文和日志。
- 回读请求失败、返回了另一 locale/draft 或无法比较预期字段时必须返回非零退出码；禁止 `catch` 后继续把动作描述成成功。
- create、update、publish/unpublish、Media、RichText 和 delete 各自声明 postcondition，不能只给通用“请求成功”。

CLI 建议提供可机器读取的能力：

```text
<cli> version --json
<cli> contract --json
<cli> resources --json
<cli> <resource> schema --json
<cli> <resource> create --template
```

输出包含 CLI 版本、contract version/hash、服务器 base URL 和资源能力，但不回显 token。内容 Skill 应从这些输出和契约生成示例，而不是解析人类帮助文本。

### Mutation 后置条件矩阵

| 动作 | 至少证明 |
| --- | --- |
| create | 返回 ID；按 ID 回读；required/default/locale/初始 `_status` 符合契约 |
| scalar/group update | 按 schema 类型深比较目标 leaf；不能只用字符串宽松相等掩盖类型变化 |
| array update | 先读完整数组，按稳定 row ID 变换，整体提交后比较长度、顺序、row ID 与目标字段 |
| RichText | 先检查 field editor config 与可逆节点集合；写入显式 draft/locale；再转回 Markdown 或比较规范化 Lexical |
| Media upload | 服务端实际 MIME/size/alt/access 通过；Media 可回读；relationship 写入成功；失败时清理本次新对象 |
| publish/unpublish | 目标文档状态正确；授权角色正确；匿名 URL 或公开查询反映预期版本；revalidation 生效 |
| delete | 仅精确、已授权目标；删除后回读为 404/不存在；关系/对象清理符合契约 |

## 5. 凭据与身份生命周期

Payload API Key 是某个 auth collection 文档的长期凭据，认证后以该用户身份执行，并继承同一 Access Control；它不是独立的“万能 CLI 权限”。官方行为见 [API Key Strategy](https://payloadcms.com/docs/authentication/api-keys)。

- 安装 CLI、复制网站专属 Skill 或运行 `setup-agent` 只代表工具可见，绝不代表 API Key 已自动取得。
- 默认创建独立 integration auth collection 或专用机器用户；只授予 contract 中需要的 collection/global、draft、publish 和 Media 权限。普通内容身份不得读取 Inquiry PII、Users 列表、其他用户 API Key 或系统配置。
- 如果沿用人类 Users collection，必须对 `apiKey`、`enableAPIKey` 等 auth 字段加 field-level read/update 约束，并做“一个 integration identity 无法读取另一身份凭据”的真实 API 测试。
- API Key 只进入产品提供的安全凭据存储或受控环境变量。记录 key ID/owner/scope/createdAt/lastUsed/rotationDue/revokedAt 等非秘密元数据；不把值写进 `.env.example`、Skill、命令参数、聊天、日志或测试快照。
- 自动授权、浏览器 OAuth、Vault 写入、轮换或撤销只有存在可运行实现和回读证据时才能写“已实现”；否则明确要求 Admin 生成后经产品安全入口注入。

## 6. RichText 与 Media

- RichText 用 Payload 官方 Lexical ↔ Markdown 转换器，仅承诺受支持节点。
- 读取真实 field editor config，计算已注册 Markdown transformer；包含不能往返的自定义 Blocks/节点时拒绝覆盖，或要求用户转到 Payload Admin。
- RichText 写入必须携带显式 locale、draft 与并发基线并写后回读；不能把“converter 调用成功”当作内容无损。
- Media upload 使用 multipart，校验真实 MIME/size/alt；返回 Media ID 再写 relationship。
- CLI 要区分“上传新文件”和“引用已有 media ID”。

## 7. 官方 MCP 与专属 CLI

官方 `@payloadcms/plugin-mcp` 可以通过当前 Payload schema 暴露内容工具，适合作为 Agent 的动态内容通道；它不是专属 CLI 的自动替代品。

| 需求 | 优先方案 |
| --- | --- |
| shell 脚本、CI、批量文件、稳定退出码 | 专属 CLI |
| Agent 动态发现 schema、少量交互读写 | 官方 MCP |
| 页面路由、编辑档位、SEO 与业务语义 | content contract |
| 普通运营人员在页面上修改 | 前端编辑器 |
| Lexical、关系、版本历史复杂操作 | Payload Admin |

MCP 与 CLI 同时存在时都消费同一契约、同一最小权限用户和同一发布规则。MCP 默认只启用必要 collection/global，关闭 delete 和高风险批量动作；自定义 tool 内仍传 `req`、执行 Payload access/hooks/validation，并做写后回读。内容规范可作为 MCP resource，但不得包含 secret 或询盘 PII。

## 8. 安装与版本漂移

CLI 源码、全局可执行文件和不同运行环境中的 Skill 可能形成多份副本。建立唯一真源和发布/安装流程，并验证：

1. `which <cli>` 指向预期版本。
2. `<cli> --help` 包含最新 resources。
3. 目标 Agent 加载的 Skill 内容与源码一致。
4. CLI resource map 与当前 Payload config/content contract 一致。
5. CI 对 schema 与 CLI 漂移失败。
6. CLI 报告的 contract hash 与服务器一致。

仅修改仓库源码不等于本机全局 CLI 与 Agent Skill 已更新。

## 9. 隔离 Golden Path 与安全测试

- 只读命令先测；写测试只连接明确标记的隔离站点/数据库，base URL 或环境身份不匹配时失败关闭。
- 每次写测试创建唯一临时草稿和专用 Media，保存 before snapshot，并用 `finally`/trap 恢复或清理；不得发布、挂关系或“写回同值”到现有命名内容。
- 测 401、403、404、validation、未知字段、数组、relationship、RichText、media、publish 和 revalidation。
- 测 API Key scope、另一 identity 的凭据不可见、撤销立即生效、轮换后旧 key 失效，并确认日志没有 key。
- 测 contract hash mismatch、服务端回读失败、错误 locale/draft、未知字段被过滤、partial failure 和清理失败；任一情况退出非零。
- 不对真实生产内容运行破坏性 smoke。
- 报告区分“来源可核验”“自动化来源校验”“人工业务效果测试”，不得夸大。
- 内容 Skill 至少跑一次真实 Agent 场景：创建产品草稿、更新标量、整体更新参数数组、上传媒体、预览、发布、匿名验证并清理。
- 测试脚本不得写死开发者绝对路径；累计失败必须成为进程非零退出码，不能只打印失败计数。
