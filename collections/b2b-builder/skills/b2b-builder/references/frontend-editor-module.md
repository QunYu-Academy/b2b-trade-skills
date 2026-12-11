# 前端编辑器模块

用于实现“用户登录 Payload 后，在真实网站顶部进入编辑模式，通过右侧抽屉更新 CMS”。前端编辑器是 Payload 的轻量前台入口，不是第二套 CMS，也不是页面画布。

实现前读取项目安装版本的 Payload 类型、官方文档和 Website Template 中的 [`@payloadcms/admin-bar`](https://github.com/payloadcms/payload/tree/main/templates/website/src/components/AdminBar)、Draft Preview 与 Live Preview 实现。自建部分只覆盖“真实页面上选字段并打开右侧抽屉”，不复制 Payload Admin 的复杂编辑子系统。

官方能力必须按项目当前版本和许可重新核验。Payload Live Preview、Vercel Content Link、企业 Visual Editor 与本模块的公开网站抽屉职责可能不同；不能根据相似名称、远端最新页面或历史状态宣称某项能力已包含、免费或可直接替换。

## 1. 标准用户流程

1. 用户在同源 `/admin` 登录 Payload。
2. 刷新网站，Admin Bar 通过 Payload 会话识别 `admin` / `editor`。
3. 点击“编辑页面”，服务端重新认证并启用 Next.js Draft Mode，再返回原 path/query。
4. 页面显示草稿工具栏并标记可编辑字段。
5. 用户双击字段；触屏单击；键盘 Enter/Space；或从“字段 N”导航选择。
6. 选定字段后，右侧编辑抽屉打开。
7. 用户保存草稿，客户端 `router.refresh()`，Server Components 重新读取 Payload 草稿。
8. `admin` 可保存并发布整份文档；`editor` 只能保存草稿。
9. 发布后 revalidation，匿名访客才看到新内容。
10. 完成编辑/退出 Preview 后回到 published 视图。

“编辑页面”只进入编辑模式，不应无目标地立即打开抽屉。只有选定字段或完整文档后才有明确编辑目标。

## 2. 模块架构

```text
Payload auth cookie
  → 官方 Payload Admin Bar / 同等 session 检测
  → enable route：auth + Draft Mode + safe redirect
  → Server Components 读取 draft
  → EditorDocumentBinding + EditableField / EditableArray
  → client scanner + toolbar + field navigator
  → right drawer / media picker / Payload Admin iframe
  → protected field / array / media / publish routes
  → Payload Local API(user + overrideAccess:false)
  → router.refresh + revalidation
```

三层必须分开：

| 层 | 职责 |
| --- | --- |
| 页面绑定 | 声明当前文档、真实字段路径、显示值、编辑类型和 `updatedAt` |
| 客户端 UI | 会话显示、编辑模式、字段扫描、抽屉、表单、媒体选择和反馈 |
| 服务端写入 | 认证、同源检查、白名单、值校验、并发检查、Payload 写入、发布和缓存刷新 |

## 3. 根布局

根布局可以包含经测量的轻量 Provider 与 Admin Bar；Preview listener 和重型 EditorSurface 必须只在已认证/Draft Mode 路径条件加载。`dynamic import` 或条件 JSX 只能证明代码意图，不能证明匿名访客未下载：Preview 部署条件 必须检查 build manifest 和匿名浏览器 network/chunk trace，记录编辑相关 chunk 名称与 transferred bytes。

```tsx
const { isEnabled } = await draftMode()

return (
  <FrontendEditorProvider preview={isEnabled}>
    <AdminBar adminBarProps={{ preview: isEnabled }} />
    {isEnabled ? <LivePreviewListener /> : null}
    <Header />
    <main>{children}</main>
    <Footer />
  </FrontendEditorProvider>
)
```

优先同源部署 Admin 与网站。跨域时必须重新设计 cookie domain、SameSite、HTTPS、CORS、CSRF、CSP 与 iframe；不能假设后台登录状态会自动共享。

官方 Payload Live Preview 是“在 Admin iframe 中边输入边看页面”；本模块是“在公开网站上选中字段后编辑”。两者可以共存但不能混为同一功能：Admin Bar 负责身份/入口，Draft Mode 负责草稿读取，自建抽屉负责有限字段写入，复杂字段仍回到 Admin。

## 4. 文档和字段绑定

每个页面声明一个主 Collection 文档或 Global。它用于 Admin Bar 标签、完整文档入口和页面级发布。

共享 Header/Footer 字段携带自己的 Global 引用，不能因为页面主文档不同而误写进页面 owner。

字段引用包含：

- `source`、`slug`、Collection 的 `documentID`。
- 真实 `path`、控件 `type`、运营可读 `label`。
- 抽屉初值 `value`。
- 乐观并发基线 `updatedAt`。

只有同时存在页面消费者、DOM 标记、slug 类型、服务端白名单、正确 owner 写入分支和 Payload access 的字段才能前台编辑。仅存在于 schema 表示它可在 Admin 编辑，不等于前台可编辑。

所有允许的 owner 使用一个类型化 registry，同时给出 `readDraft`、`save`、`publish`、`adminURL` 与 `revalidate`。registry 必须通过 `satisfies Record<AllowedOwner, ...>` 或等价穷尽检查；运行时代码对未知 owner 失败关闭。禁止 catch-all fallback 到旧 Collection/Global，因为它会把合法请求写到错误文档。

数组用 Payload row ID；浏览器只提交有限动作，服务端创建安全新行模板。

## 5. 三档编辑器

| 档位 | UI | 适用内容 |
| --- | --- | --- |
| Tier 1 | 自建右侧表单 | text、textarea、number、checkbox、date、email、URL、select、multiselect、有界小数组 |
| Tier 2 | 自建薄 UI + 官方数据子系统 | 媒体查询、选择、上传，只写 Media relationship ID |
| Tier 3 | 同源 Payload Admin iframe / 新窗口 | Lexical、relationship、SEO、版本历史、复杂嵌套结构 |

如果必须重建 Payload 子系统或从 DOM 反推数据，使用 Tier 3。如果 UI 可简化但数据归官方子系统，使用 Tier 2。自足标量使用 Tier 1。

## 6. Route Handler

| endpoint | 职责 |
| --- | --- |
| session GET | 最小化用户信息与角色 |
| enable GET | 认证、启用 Draft Mode、安全回跳 |
| exit-preview | 关闭 Draft Mode |
| field PATCH | 保存白名单标量草稿 |
| array PATCH | 执行白名单数组有限动作 |
| media GET/POST | 查询、校验上传、创建 Media、写引用、失败清孤儿 |
| publish POST | 仅管理员发布整份文档 |

路径可变，安全职责不能少。

## 7. 服务端安全

每个写请求：

1. 重新调用 Payload auth，不信客户端用户信息。
2. 验证 `Origin` / `Sec-Fetch-Site` 或等价 CSRF 防护，正确处理可信反向代理头。
3. JSON 先作为 `unknown`，用类型守卫解析。
4. 校验 source、slug、ID、path、type、options 和 value。
5. 服务端静态白名单决定字段是否允许。
6. 校验长度、枚举、数字范围、URL、邮箱、日期、数组行数、MIME、大小和 alt。
7. 拉取当前草稿，比对 `updatedAt`；冲突返回 409。
8. Payload Local API 传当前 `user` 和 `overrideAccess: false`。
9. 保留 schema validation、hooks、access、versions 与 drafts。
10. 发布后刷新正确详情、列表、共享布局与 SEO 缓存。

浏览器 cookie mutation 还必须采用明确 CSRF 策略：可信 origin allowlist、`Sec-Fetch-Site`、SameSite/HTTPS 与反向代理 trusted-host 共同校验，或使用 CSRF token。缺少 `Origin` 只可为明确的非浏览器、非 cookie 认证通道按策略放行，不能成为浏览器写接口的通用旁路。

禁止裸 DB 写、客户端秘密、信任 DOM path/type、DOM→Lexical 和 `as any`。

## 8. 草稿与发布

- “保存草稿”只写 draft/autosave。
- “保存并发布”先保存当前抽屉输入，再发布整份文档。
- “发布页面”发布当前主文档已有草稿。
- Payload 没有“只发布一个字段”；按钮和提示必须诚实表达文档级发布。
- 公共查询只返回 published，Draft Mode 查询草稿且不进入公共缓存。
- save、save-and-publish 与 publish 都比较当前 `updatedAt` 或等价 revision；发布不能绕过冲突保护。

### RichText

- 只用当前字段真实 Lexical editor config 和官方 converter，不手拼节点。
- GET 显式读取正确 locale 的最新 draft；POST 显式写 draft/autosave，并带 `updatedAt`、当前 user 与 `overrideAccess:false`。
- 写前检查当前 Lexical 是否含没有 Markdown transformer 的 custom node/Block；不可逆时拒绝覆盖并打开 Payload Admin。
- 写后重新读取 draft，转换为规范化 Markdown 或比较规范化 Lexical；转换、回读或一致性失败都返回失败。

### Media

- 客户端 accept/type 只是 UX，不是安全边界；Payload upload collection/server 必须限制真实 MIME、size、dimensions/scan（如适用）与 access。
- 新上传先创建 Media，再保存 relationship；relationship 失败时只清理本次创建且未被引用的对象，并记录清理失败。
- 保存 relationship 不等于发布页面；发布仍遵循文档级权限、冲突与 revalidation。

## 9. 新 owner 接入清单

1. schema 配置 access/drafts/versions。
2. 生成类型。
3. 页面正确读取 draft/published。
4. 声明主文档。
5. 添加字段/数组标记。
6. 添加 slug 判别联合与 Admin Bar label。
7. 添加 `slug + path + type` 白名单。
8. 显式接入保存、发布和 Admin URL；禁止错误默认分支。
9. 接入 revalidation。
10. 测匿名、editor、admin、并发、越权、缓存与移动端。
11. 数据驱动遍历允许 owner，逐一验证 read/save/publish/adminURL/revalidation；新增一个 owner 而 registry/test 未更新时 CI 必须失败。

## 10. 测试矩阵

- 匿名看不到 Admin Bar，写接口 401，且不加载重型编辑代码。
- 登录刷新后出现入口；原 path/query 保留；开放重定向被拒绝。
- 跨站写请求被拒绝。
- 双击、触屏、Enter、Space、字段导航均能打开正确字段。
- 伪造 path/type、超长、非法枚举/URL/日期/数字被拒绝。
- editor 能存草稿不能发布；admin 可发布；匿名只在发布后看到变化。
- 旧 `updatedAt` 返回 409，不静默覆盖。
- 数组稳定 ID、上下限和测试数据清理正确。
- 媒体 MIME/大小/alt/access 与孤儿清理正确。
- 官方 iframe 指向正确文档，CSP 允许同源加载；保存后能刷新草稿。
- 发布后详情、列表、Header/Footer、metadata 和 sitemap 一致。
- RichText 覆盖 draft、locale、409、unsupported custom node、round-trip 与回读失败。
- owner registry 与 Payload schema/content contract 对账；每个允许 Collection/Global 都有 save/publish 正向测试，未知 owner 无 fallback。
- 匿名 bundle 结论来自 production build manifest + network trace，不来自源码搜索；Provider/AdminBar 的公共成本单独记录。
- 主题使用 surface/text/border/accent 等语义 Token 并测浅/深色对比度、实际键盘焦点和 iframe loading surface；历史项目锁定浅色 Admin 不是通用默认。
