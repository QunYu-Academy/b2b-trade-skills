# 设计系统与组件工程规范

用于把已选视觉方向实现成 Next.js、Tailwind CSS v4 和 shadcn/ui 的唯一运行时设计系统。具体安装命令和 API 以项目 lockfile、组件源码和官方文档为准；本文不要求安装其他 Skill，也不保存某个工具版本的命令目录。

## 固定前端基线

- Next.js App Router 与严格 TypeScript。
- Tailwind CSS v4，Token 通过 CSS theme variables 和语义变量管理。
- shadcn/ui 作为公开站点可访问基础控件的源码基线，按需加入项目并由项目维护。
- Payload Admin 优先使用 Payload 官方组件；不能把公开站点的 shadcn 基线强行覆盖后台。

用户不需要在组件库、CSS 框架或设计系统方案中选择。只有既有项目明确使用另一套成熟系统时，才先审计迁移成本再决定兼容方式。

## 接入前审计与确定性安装

修改样式系统前先读取实际 `package.json`、lockfile、Next/React/Tailwind 版本、PostCSS 配置、全局 CSS、`components.json`、路径 alias、现有 shadcn 源组件和调用方；monorepo 还要确认真正拥有 Web app、CSS 和组件目录的 workspace。不要从空白模板假设项目结构。

- Tailwind v4 的标准 Next 接线使用与锁定版本匹配的 PostCSS 插件和 CSS-first 入口（通常为 `@tailwindcss/postcss` 与 `@import "tailwindcss"`）；项目已采用其他官方 v4 接线时按实际类型与构建结果保留。不要混入 v3 的 content/config 模式后用偶然可编译冒充正确。
- shadcn 通过项目锁定的包管理器和本地 CLI 加入，`components.json` 的 alias、CSS 入口、RSC、CSS variables 和图标设置必须指向真实 owner；不依赖全局 CLI 或无审计的 `latest` 漂移。
- 复用优先级固定为：现有项目组件 → 已安装 shadcn primitive → 当前官方 registry 中适配的 primitive → 经审计的底层库 → 确有领域需要的自定义实现。通用 Button、Dialog、Select、Tabs、Accordion 和表单行为不重复造轮子。
- 添加或更新组件前检查目标文件、依赖和消费者。可能覆盖已有组件时先保存 diff 并逐项迁移本项目 variants；不要批量 `--overwrite` 后丢失品牌、无障碍或业务状态。
- `cn`、CVA/有限 variant map 与静态 class 是共享组合边界；不得用运行时字符串拼接任意 Tailwind class，也不得为了“统一”创建第二套 class helper 或 variant 体系。

## 真源分工

```text
DESIGN.md              视觉意图、语义、理由、禁用项
CSS/Tailwind Token     实际运行值和主题映射
React + TypeScript     组件 API、variants、状态和语义
Payload schema         运营内容、媒体、受限 enum
```

`DESIGN.md` 不复制完整 className、props 或颜色数值表；运行时 Token 不反过来取代设计理由。修改全局视觉原则时同步文档、Token、共享组件和消费者；单一内容实例变化不污染设计合同。

## Token 分层

只维护三层：

1. **Primitive**：基础色阶、字体、空间、圆角、阴影、动效时长。
2. **Semantic**：surface、foreground、muted、border、brand、accent、danger、focus 等角色。
3. **Component recipe**：Button、Card、Header、Specification Table 等有限变体。

组件消费 semantic token，不直接散落品牌 hex。CMS 不能写 Tailwind class、CSS、JSX 或任意 style；它只能选择代码定义的少量语义 variant。

Tailwind class 必须能被构建器静态发现。有限状态和网格使用类型化 class map，不拼接无法扫描的动态类名。全局 CSS 只放 reset、Token、排版基础和确有必要的跨组件规则，不在末尾无限叠加高优先级补丁。

## 组件层级

```text
shadcn primitives
→ shared site primitives
→ B2B domain components
→ page sections
→ fixed page templates
```

- shadcn 负责 Button、Input、Dialog、Accordion、Tabs 等通用可访问行为。
- shared site primitives 负责 Container、Section、Heading、Media、Link 与状态。
- domain components 负责 Product Card、Specification Table、Evidence Strip、Download List、RFQ、Application Map 等买家任务。
- Page section 组合领域组件；模板规定结构和数据责任。
- 不为已有成熟 primitive 重造键盘、焦点、Dialog、Select 或表单状态。
- 不为了“全部使用组件库”把品牌叙事和工业信息结构压缩成通用 SaaS 卡片。

## Server/Client 边界

Server Component 负责数据查询、权限、metadata、route 和 typed page model 组装。只有真实浏览器交互、状态或事件需要时才使用 Client Component，并缩小 client boundary。

组件接收类型化 props，不直接知道 Payload adapter、Preview cookie 或第二套 fixture schema。四个真实校准页从第一版就在最终 Next.js 应用中运行；fixture 与 Payload 只替换数据适配层。WebView/预览直接展示该 Next.js renderer，必要时经网站仓库之外的透明代理转发，不长期维护第二套 Vite 页面、复制 JSX 或预览专用 view model。

## 页面和状态覆盖

四个校准页必须共同证明：

- Header、Mega Menu、mobile navigation、Footer 与 CTA；
- 产品卡、筛选、规格、图库、下载、证据和 RFQ；
- default、loading、empty、error、disabled、success 和 validation 状态；
- desktop/mobile、首发语言、长字符串、键盘、焦点、对比度和 reduced motion；
- AI 栅格图片的比例、裁切、focal point、加载和替换能力。

## 修改定位

先画：`route → page template → section → shared/domain component → Token/style owner`。

- 多页一致问题修改 Token 或共享组件。
- 单页组合问题修改 section/template。
- 内容或图片实例修改 fixture/Payload owner。
- 不用全局 selector 或 `!important` 掩盖 owner 判断错误。
- 修改共享 owner 后检查全部消费者和关键 viewport。

## 验收

- 项目只有一套 Next.js renderer、Token、组件和 typed page model 真源；预览代理不拥有 UI。
- Tailwind v4 build、typecheck、lint 和 production rendering 通过，零 `as any`。
- shadcn 源组件经过品牌化和领域组合，不是默认主题直接交付。
- Payload Admin 未被第二套 Tailwind preflight 或组件状态污染。
- 四页校准与扩展模板在视觉、响应式、可访问性和关键状态上通过。
- 废弃 selector、复制组件和旧 Token owner 已无消费者后再移除。

官方核对入口：[Tailwind CSS](https://tailwindcss.com/docs)、[shadcn/ui](https://ui.shadcn.com/docs)、[Next.js](https://nextjs.org/docs)。
