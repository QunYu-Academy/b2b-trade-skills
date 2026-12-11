# CMS 绑定契约

用于设计 Payload schema、把 Next.js 页面绑定到 CMS、审计“后台能改但页面不生效”以及为未来 CLI 生成稳定契约。

## 1. 字段生命链

```text
业务语义
→ Payload Collection / Global field
→ 数据库 migration
→ payload-types.ts
→ 查询 select/depth/where
→ Server Component 消费者
→ 前端编辑引用
→ 服务端编辑白名单
→ Draft / Publish
→ revalidatePath / revalidateTag
→ CLI 字段映射与写后回读
→ Integration / E2E / production smoke
```

漏任何一层都会产生“后台有但前台没有”“能显示但不能改”“API 200 但没写入”“本地好、生产 500”一类问题。

## 2. 字段登记表

每个业务字段至少登记：

| 键 | 含义 |
| --- | --- |
| `owner` | Collection / Global slug |
| `path` | 字段路径，如 `hero.lead` |
| `payloadType` | text、array、relationship、richText、upload 等 |
| `required/default` | schema 约束 |
| `renderedAt` | 路由和组件消费者 |
| `editTier` | inline、media、admin、none |
| `editorType` | text、textarea、select、complex 等 |
| `validation` | 长度、枚举、URL、范围、MIME、行数 |
| `publication` | draft/publish/角色 |
| `revalidation` | 详情、列表、频道、全站、SEO |
| `cliMode` | scalar、json、relationship、richtext、upload、forbidden |
| `fallback` | 隐藏、默认、计算或 404 |
| `sensitivity` | public、editor-only、secret、PII；决定 API/CLI/MCP 是否可返回 |
| `evidence` | 是否属于认证、产能、交期、客户或案例等需核验声明 |

多语言或多市场站点还必须记录：

| 键 | 含义 |
| --- | --- |
| `localeScope` | `localized-content`、`shared-structure`、`shared-business` 或 `application-ui`；不要以“能否编辑”代替分类。 |
| `marketScope` | 是否是市场承诺；价格、MOQ、Incoterm、交期、认证、法规、下载和 RFQ 规则必须有显式市场 owner。 |
| `translationPolicy` | `manual`、`machine-draft`、`human-only` 或 `never-translate`；URL、SKU、枚举、关系和品牌词不能盲译。 |
| `localePublication` | 该语言是否独立草稿/发布、公开 fallback 行为与发布权。 |
| `routeKey` | owner、slug/reference、locale 和 anchor 如何交给 route registry 解析。 |
| `storageOwner` | `code-catalog`、`payload-localized-field`、`payload-workflow`、`shared-field` 或 `market-owner`；明确数据实际落点和唯一写入 API。 |

内部链接保存受约束的 owner/reference/anchor，不保存可本地化的裸路径；外链才保存通过校验的 URL。页面、Preview、canonical、hreflang、sitemap、revalidation 与语言切换器都消费同一 `routeKey`。完整闭环见 [多语言营销 CMS 架构](marketing-multilingual-architecture.md)。

站点级第三方集成使用唯一 `site-integrations`/现有站点设置 Global。GTM 只登记 `enabled` 和经过格式校验的 Container ID，不允许保存任意 `<script>`；字段 owner、权限、发布和 cache invalidation 见 [GTM、转化测量与 Consent 基线](gtm-measurement-and-consent.md)。

## 3. 页面绑定

Collection 页面声明文档 ID，Global 页面声明 Global slug：

```tsx
<EditorDocumentBinding
  document={{ documentID: service.id, slug: 'services', source: 'collection' }}
/>
```

前台字段引用必须来自真实生成类型：

```tsx
<EditableField
  as="h1"
  field={{
    documentID: service.id,
    label: '服务标题',
    path: 'title',
    slug: 'services',
    source: 'collection',
    type: 'text',
    updatedAt: service.updatedAt,
    value: service.title,
  }}
>
  {service.title}
</EditableField>
```

DOM 引用只帮助定位。服务端必须重新验证 slug/path/type/value 和 access。

## 4. Collection / Global 接入不能只改 schema

新增 owner 时至少搜索并更新：

1. `payload.config.ts` 注册。
2. schema 文件及 access/hooks/admin/livePreview。
3. 生成的 Payload 类型。
4. DB migration 与生产旧库兼容。
5. 查询层、route prefix、metadata、sitemap。
6. 页面主文档绑定与字段消费者。
7. 前端编辑 slug 判别联合与 Admin Bar label。
8. 字段/数组服务端白名单。
9. 保存、发布、Admin URL 与 revalidation 映射。
10. CLI resource map、创建模板、富文本字段和测试。

未知 Global 不得默认写入某个已有 Global。使用穷尽 `switch`、判别联合或类型安全映射，让新增 slug 的漏接线变成编译错误。

## 5. 数组与关系

- 嵌套数组字段用稳定 row ID：`steps.<row-id>.title`，不用 `steps.0.title`。
- 前端结构操作只接受 add/delete/moveUp/moveDown 等有限动作。
- 新行模板、最小/最大行数和允许字段由服务端 policy 决定。
- relationship 前端若需要搜索、权限过滤和多态选择，转 Payload Admin；不要复制半套关系选择器。
- CLI 修改数组时先 GET、保留完整数据、整体 PUT/PATCH，再回读；禁止用点号把数组写成对象。

## 6. RichText 与媒体

- RichText 真源是 Payload Lexical JSON。
- 渲染使用 Payload 官方 JSX converter。
- 不做 DOM → HTML → Lexical，不用 `dangerouslySetInnerHTML`。
- Markdown 导入导出用官方转换器；自定义 Blocks 未必能无损往返，必须提示风险。
- 前端媒体 UI 只创建/选择官方 Media 文档并写 relationship ID。
- 校验 MIME、文件大小、alt 和 access；关联失败时删除刚创建的孤儿媒体。

## 7. 机器可读 content contract

进入沙盒集成候选阶段后，必须从最终 Supabase/R2 上的真实 Payload schema 与 schema 同旁业务 metadata 生成，而非手写重复声明。视觉 fixture、生成类型本身或一份 Markdown 字段表都不能冒充可执行 contract：

```json
{
  "contractVersion": "1.2.0",
  "schemaHash": "sha256:...",
  "payloadVersion": "3.x",
  "resources": {
    "products": {
      "kind": "collection",
      "owner": "products",
      "routePrefix": "/products",
      "drafts": true,
      "operations": ["list", "get", "create", "update", "publish"],
      "consumers": ["route", "seo", "frontend-editor", "content-cli", "content-skill"],
      "fields": {
        "title": {
          "payloadType": "text",
          "editTier": "inline",
          "editorType": "text",
          "cliMode": "scalar",
          "required": true,
          "revalidate": ["detail", "list"]
        },
        "technicalDetails": {
          "payloadType": "richText",
          "editTier": "admin",
          "cliMode": "richtext"
        }
      }
    }
  }
}
```

生成器优先从 Payload sanitized config、生成类型和 schema 旁 metadata 提取，并对函数型 access/hook 输出稳定的能力标签而非序列化函数源码。这个契约至少供 Next 路由/SEO、前端编辑 owner/字段白名单、CLI、CLI Skill 和可选 MCP resource 共用。

生成器必须同时产出或可供测试导出以下集合：Payload owners、公开/草稿可读字段、允许 mutation、route resolver、editor registry、revalidation targets、CLI resources 与内容 Skill hash。CI 做双向集合比较：contract 中每个声明的 consumer 真实存在，代码中的每个 owner/resource 也能回到 contract；不接受“contract 是这些集合的子集”这种单向检查。

契约版本规则：

- 非破坏性新增可选字段提升 minor；删除/重命名、类型变化、必填变化和发布语义变化提升 major。
- `schemaHash` 来自标准化后的公开写入 schema 与 metadata，不包含 secret、函数源码或管理员专属字段值。
- CLI 在写入前比较服务端 contract version/hash；不兼容时停止，不带着旧字段继续发送。
- 内容 Skill 从 contract 和 CLI 机器可读 help 生成，不手抄字段表；生成物标注 hash。
- 前端编辑白名单、route resolver 和 CLI resource map 的 CI 必须与同一契约对账。
- 生成器、发现端点或 drift check 未实现时必须标记 `planned`/`blocked`；不得据此生成可写 Production CLI 或宣称 schema 已同步。

## 8. Schema 变更的安全流程

1. 搜索字段与 owner 的所有消费者。
2. 修改 schema。
3. 生成类型并修复类型错误，禁止 `as any`。
4. 生成/审查 migration，确认生产现有行的默认值与 nullable 策略。
5. 更新页面、编辑器、hooks、缓存、SEO、CLI 和测试。
6. 重新生成 content contract，更新 CLI/内容 Skill 生成物并运行 schema drift 测试。
7. 在生产数据库副本演练 migration。
8. 部署后检查 schema、真实文档、页面渲染、前端编辑和 CLI/MCP 回读。

Payload 对未知输入字段可能丢弃后仍返回成功，因此写 API 和 CLI 必须写后回读并比较预期字段。

多语言 owner 还要做双向覆盖审计：代码 message catalog 每个 locale 的 key 必须一致；Payload localized leaf 必须在生成类型、查询、编辑、Preview、发布、SEO、缓存和 CLI 中带显式 locale。Supabase Postgres 中的 `*_locales` 与版本 locale 表属于 Payload adapter 内部结构，content contract 只描述稳定业务字段，不能诱导 CLI 直接写这些表。
