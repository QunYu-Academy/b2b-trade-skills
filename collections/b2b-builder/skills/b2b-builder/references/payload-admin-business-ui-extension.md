# Payload Admin 业务页面扩展规范

用于询盘收件箱、销售看板、批量审核、业务状态、来源筛选和其他 Payload CMS 后台定制需求。目标是在 Payload 官方 Admin、权限、表单、查询和设计语言之上做业务组合，而不是另建一套后台或随意把前端组件库塞进 CMS。

## 1. 强制决策顺序

用户即使只说“帮我在 CMS 加一个页面/按钮/表格”，Agent 也必须按以下顺序判断：

1. 读取项目安装的 `payload`、全部 `@payloadcms/*` 精确版本、lockfile、生成类型与相关 `.d.ts`；
2. 读取当前任务直接相关的 B2B reference；
3. 查询当前版本的 Payload 官方文档、官方插件、类型和 example；
4. 先使用内建 Collection/Global/Field、access、hooks、Jobs、Local API、List/Edit View、filter、query preset、Dashboard Widget 和配置 slot；
5. 需要定制显示时，优先使用官方 Custom Component/View 扩展点和 `@payloadcms/ui`；
6. 只有记录了官方能力缺口后，才编写项目自己的薄业务组件；
7. 只有 `@payloadcms/ui` 和 Payload 扩展点确实没有合适 primitive 时，才评估 shadcn/ui；不得把 shadcn 当成 Payload Admin 的默认基础组件库。

不得先画一套独立后台 UI，再反推如何绕过 Payload。不得因为用户说“插件”就假设存在某个官方插件；先从官方插件目录和安装版本核实名称、职责与版本。

## 2. 官方能力优先级

| 需求 | 首选官方能力 | 何时才定制 |
| --- | --- | --- |
| 存储、校验、筛选 | Collection/Global/Fields、validation、access、hooks、indexes | 官方字段不能表达领域契约时才加薄 adapter |
| 表单与询盘提交 | `@payloadcms/plugin-form-builder` + 官方 submissions | 使用 collection/field override、hooks 和受控 endpoint 加入 B2B 语义；标准站不另建询盘 Collection |
| 询盘列表 | Collection List View、default columns、filters、saved/query presets、pagination | 需要来源摘要、状态徽章或复合动作时加 Custom Cell / list slot |
| 询盘详情 | 默认 Edit View、tabs、groups、collapsible、read-only fields、UI Field | 只有工作流无法在官方 Edit slots 表达时增加 Document/Collection Custom View |
| 汇总概览 | 官方 Modular Dashboard Widget | 需要复杂跨集合报表且有真实需求时才加专门 Root View |
| 按钮、抽屉、字段、表格骨架 | `@payloadcms/ui` 与官方 hooks/components | 官方没有业务可视化 primitive 时才使用项目组件或 shadcn |
| 异步通知/CRM | Payload Jobs/Tasks、hooks、Local API、custom endpoint | 不在 Client Component 直接调用供应商 secret API |

Form Builder 提供表单与 submission 基础设施；项目在同一 submission owner 上补充 B2B 业务状态、归因、Consent、安全和通知。插件本身不是完整销售系统，但标准站通过薄扩展完成询盘收件箱，不为此复制第二套登录、权限、Collection 或数据库。

## 3. 询盘收件箱标准实现

标准新站必须在 Payload Admin 中提供“询盘收件箱”，但实现顺序是渐进增强：

1. 通过 Form Builder submission collection override 建立角色 access、业务字段、default columns、searchable fields、filters 和分页；
2. 使用官方 field groups/tabs/collapsible 组织询盘、归因、Consent、安全、通知/CRM 和销售跟进；
3. 使用 Custom Cell 显示状态、渠道、负责人等紧凑信息；
4. 使用 `beforeList` / `beforeListTable` 等官方 slot 添加筛选摘要或有限操作；
5. 只有默认 List View 无法满足明确的销售任务时，才用 `admin.components.views.list` 替换，并优先组合官方 `DefaultListView`；
6. 需要总览时增加官方 Dashboard Widget，而不是复制一套查询和表格。

询盘后台至少支持：新询盘、状态、日期、产品、国家、market、first/last/last-non-direct channel/source/campaign 和拆分 UTM 的筛选。归因、安全、Consent 与系统投递字段只读；销售只能修改被授权的 qualification、follow-up 和备注。标准站只有一个收件邮箱，不提供人员分配。

## 4. `@payloadcms/ui` 与自定义组件边界

- Payload Admin 内的组件与 hooks 按官方规则从 `@payloadcms/ui` 导入，避免包版本不匹配；不要把前端 bundle 的 deep-import 规则错误套到 Admin。
- Custom Components 默认优先 Server Component；只有浏览器交互、表单状态或 Payload client hook 确实需要时才加入 `'use client'`，并只把必要 props 发送到客户端。
- 复用 Payload 的 Button、Drawer、Popup、field component、form state、List、DefaultTemplate/DefaultListView、icons 和 hooks；不要用 shadcn 重建 Payload 已拥有的表单状态、保存、权限、Dialog、Drawer、Upload、Table 或 Toast。
- 组件路径通过 Payload Config 注册并生成 import map；不直接手改生成的 import map。
- Custom View/endpoint 查询当前用户数据时必须复用 Payload access。代表登录用户调用 Local API 时传当前 `user` 并显式 `overrideAccess: false`；不能因为代码运行在服务端就默认管理员权限。
- 样式优先使用 Payload 现有 CSS variables、SCSS/CSS Module 和官方组件 props。不要为一个后台组件引入第二套 Tailwind preflight 或污染 Admin 全局样式。

### shadcn 只作为最后一级 UI 补充

仅当官方 Payload UI 没有对应的数据可视化或特殊业务 primitive 时才使用 shadcn，例如确有需求的图表容器或特殊复合控件。使用前必须记录：

- 已检查的 Payload 官方能力和为什么不满足；
- 引入的 shadcn 源组件、依赖、许可证和 bundle/CSS 影响；
- 如何映射 Payload 主题、焦点、键盘、暗色和权限状态；
- 如何避免与 Payload Button/Dialog/Form/Table 等重复 owner；
- typecheck、import map、access、a11y 和视觉回归证据。

“shadcn 看起来更漂亮”不是绕过官方组件的理由。

## 5. 需求处理模板

用户提出 CMS 定制需求后，Agent 先把自然语言转换为：

```text
user job
→ data owner / collection
→ actor and access
→ official plugin or built-in feature
→ official Admin extension point
→ official @payloadcms/ui primitive
→ remaining gap
→ smallest custom component
→ migration / generated types / tests
```

只询问会改变业务语义或权限的用户问题，例如“谁能修改销售状态”“是否需要 CRM 成为后续真源”。组件、hook、import、view slot 和类型由 Agent 根据当前 Payload 版本决定，不转嫁给不懂技术的用户。

每项后台定制在项目的可验收需求或技术说明中记录：官方来源、安装版本、选用的扩展点、access、数据 owner、为何需要自定义、受影响的 import map/types/migration、测试与回滚。没有确认官方缺口，不进入“自造组件”步骤。

## 6. 验证门

- 所有 `payload` 与 `@payloadcms/*` 版本精确对齐；先检查安装类型，再使用示例。
- Payload config、import map、generated types、typecheck、lint 和 build 通过，零 `as any`。
- Admin 路由、导航、List/Edit/View、filter、pagination、query preset、空/错/加载状态和移动端可用。
- anonymous、sales、marketing、editor、admin 的可见/可写矩阵真实验证；Custom View 不能绕过 Collection access。
- 询盘归因与安全字段只读；批量操作、CSV、搜索和错误信息不泄露 PII。
- Server/Client Component 边界、bundle、重复请求、缓存、键盘、焦点和屏幕阅读器通过。
- 使用 shadcn 时额外证明没有第二套表单状态、Dialog/Drawer owner、Tailwind preflight 冲突或 Payload 主题漂移。
- “页面能打开”不等于完成；必须以真实用户角色执行筛选、查看、更新允许字段并写后回读。

## 7. 官方资料

- [Payload：Admin Custom Components](https://payloadcms.com/docs/custom-components/overview)
- [Payload：Custom Views](https://payloadcms.com/docs/custom-components/custom-views)
- [Payload：List View](https://payloadcms.com/docs/custom-components/list-view)
- [Payload：Dashboard Widgets](https://payloadcms.com/docs/custom-components/dashboard)
- [Payload：UI Field](https://payloadcms.com/docs/fields/ui)
- [Payload：Form Builder Plugin](https://payloadcms.com/docs/plugins/form-builder)
- [Payload：Official Plugins](https://payloadcms.com/docs/plugins/overview)
