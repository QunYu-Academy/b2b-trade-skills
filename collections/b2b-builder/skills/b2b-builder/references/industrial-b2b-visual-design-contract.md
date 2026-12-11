# 工业 B2B 原创视觉与 DESIGN.md 合同

用于制造业、工业设备、零部件、OEM/ODM 和工程服务网站的原创视觉设计。它不提供一套可照搬的皮肤，而是把权威质量标准、工业场景模式、品牌表达和可执行 Token 收敛成每个项目自己的视觉合同。

设计上下文、可执行 Design Kit、First Meaningful Preview、内部提示契约和结构化批注的完整分层遵循 [视觉设计与 WebView](visual-design-and-webview.md)。本文只维护工业 B2B 的视觉职责与 `DESIGN.md` 合同，不复制各 AI 建站产品的产品规则。

## 1. 结论：采用分层组合，不寻找万能模板

目前没有一个权威 Skill 或设计系统能单独定义“满分外贸 B2B 网站”。正确组合是：

```text
竞品、搜索结果与买家研究
  └─ 只产出内容/IA：页面、taxonomy、买家任务、证据、CTA

WCAG 2.2 + Web Interface Guidelines
  └─ 通用质量底线：语义、键盘、焦点、表单、响应式、交互

NN/g B2B + Siemens iX + 选择性 Baymard 研究
  └─ 工业/B2B 模式：可信度、技术密度、发现、筛选、比较、长决策链

品牌资料 + 原创方向生成 + 用户选择
  └─ 原创表达：设计主张、字体、色彩、构图、图片语言、形状与动效

项目根目录 DESIGN.md
  └─ 本站视觉意图、语义 Token、设计理由和高层组件原则

Tailwind v4 Token + shadcn primitive + domain components + fixtures
  └─ 可执行 Design Kit 与唯一运行实现

完整 Home + 产品类目/列表 + 具体 SKU 详情 + 行业解决方案
  └─ 用户愿意继续当前方向 → Agent 扩展整站并持续接受修改
```

这些来源的职责不能互换：可访问性检查器不能决定品牌风格，工业设计系统不能替客户定义品牌，视觉生成能力不能决定信息架构，竞品也不能成为视觉真源。

## 2. 各规范的正确角色

| 来源 | 本项目采用什么 | 不采用什么 |
| --- | --- | --- |
| Google Labs `DESIGN.md` | 机器可读 Token + 人可读设计理由、lint/diff/export 的合同形式 | 把 alpha 草案当稳定标准；从竞品自动提取后直接采用 |
| WCAG 2.2 | 对比度、键盘、焦点、目标尺寸、认证与帮助一致性等可访问性底线 | 用“符合 WCAG”替代真实浏览器与人工检查 |
| Vercel Web Interface Guidelines | 表单、焦点、交互、响应式、文案和 Web UI 的审计清单 | 把 Vercel 自身审美偏好当客户品牌 |
| 原创视觉生成能力 | 形成有明确主张、避免通用 AI 套路的 A/B/C 三个四页方向 | 绕过用户选择，或脱离 B2B brief 自由发挥 |
| Siemens Industrial Experience | 工业任务、高密度信息、状态、技术内容、UX writing 的领域参考 | 默认安装 Siemens React 组件或复制 Siemens 品牌 |
| IBM Carbon | 企业界面的清晰层级、内容规范、全球化和可访问写作参考 | 默认安装 Carbon，或把 IBM 的品牌语言移植给客户 |
| NN/g B2B | 可信度、产品信息、比较、支持资料和长采购链的可用性原则 | 把旧案例的具体样式当视觉规范 |
| Baymard Product Lists | 产品类目页的筛选、排序、卡片信息和比较任务研究 | 生搬电商购物车、价格或结账模式到询盘型网站 |
| shadcn/ui + Tailwind v4 | 可访问 primitive、项目源码所有权、语义 Token 和可控组合 | 把默认 shadcn 样式当成最终品牌，或并装多套设计系统 |

默认不安装 Siemens iX、Carbon 或其他整套组件库。当前技术栈以 shadcn/ui 为 primitive，以本站 Token 和 domain components 表达品牌和工业任务；外部设计系统只提供经过筛选的原则与模式。只有项目确实需要其独有组件、许可兼容且 bundle/样式成本经过审计时，才单独立项评估。

## 3. 每个新站都维护一个项目级 DESIGN.md

用户愿意继续某个原创方向后，在网站 workspace 根目录生成可修订的 `DESIGN.md`。它是普通项目产物，不是产品系统提示词、Agent Skill、完整组件 API 手册或 CMS 内容。四个校准页及其后续修改持续同步到同一文件；版本号只用于记录演进，不能成为拒绝用户继续修改的冻结标记。

`DESIGN.md` 使用项目自有、稳定的人类可读 Markdown 结构，保存设计意图、语义 Token、理由和禁用项。可以参考 Google Labs DESIGN.md 的合同思想或使用固定版本适配器，但 Alpha schema、CLI 或远端 `latest` 不是项目运行前提。实际 Tailwind/CSS Token 的映射位置和最近一次对账结果必须明确。

### 3.1 最小结构

可选 frontmatter 只写项目实际消费的稳定字段：

```yaml
---
version: 1
name: <项目设计系统名称>
description: <一句话品牌设计主张>
colors: {}
typography: {}
rounded: {}
spacing: {}
components: {}
---
```

正文按官方顺序维护：

1. `Overview`：品牌人格、目标买家、希望产生的感受、内容密度；
2. `Colors`：语义角色和使用理由，而不只是色板；
3. `Typography`：叙事、正文、技术参数、标签的角色；
4. `Layout`：container、grid、节奏、长页与技术信息密度；
5. `Elevation & Depth`：边框、层次、阴影或无阴影策略；
6. `Shapes`：圆角、线条、图标和工业几何语言；
7. `Components`：共享 Shell、按钮、筛选、产品卡、规格、证据、RFQ 的用途、视觉角色、状态原则与禁用项；具体 import、props、variants、类名和实现归真实组件源码与类型；
8. `Do's and Don'ts`：必须保持的特征和明确禁用项。

允许在官方章节之后保留工具会原样保存的项目扩展，例如 `## Imagery & Art Direction`、`## Motion`、`## Responsive Behavior`、`## Industrial Data Presentation` 和 `## Calibration Pages`。未知内容必须被保留，不能因工具不认识就删除。

### 3.2 真源与导出

`DESIGN.md` 是视觉意图和规范 Token 的合同；实际网站消费的 CSS variables/Tailwind theme 是运行时真源。两者不能各自手改后都声称正确：

```text
用户选择方向
  → 生成可继续修订的 DESIGN.md
  → lint
  → 导出或显式映射到 Tailwind v4/CSS variables
  → 组件和四页校准实现
  → 根据用户反馈持续修订 DESIGN.md 与真实实现
  → 对账 DESIGN.md hash ↔ runtime token mapping
```

若项目选择自动导出，固定 `@google/design.md` 精确版本并使用 `css-tailwind`；若现有主题有更复杂语义层，保留人工映射文件并测试关键 Token 等价。禁止在组件里散落原始色值和魔法数来绕过合同。

建议验证命令仅在已固定依赖或临时工具来源经过批准后运行：

```bash
npx @google/design.md lint DESIGN.md
npx @google/design.md diff DESIGN.previous.md DESIGN.md
npx @google/design.md export --format css-tailwind DESIGN.md
```

未使用可选 DESIGN.md 适配器时，继续做 frontmatter、链接、Token 映射、对比度和页面级检查；不得伪造外部 lint 已通过，也不得因此阻塞第一版可交互预览。

## 4. 工业 B2B 的页面级设计责任

### Home

- 在首屏回答“卖什么、服务谁、为什么可信、下一步做什么”；
- 产品发现、应用场景、企业能力、证据、资源和 RFQ 形成连续叙事；
- 视觉可以强烈，但产品与真实证据必须比装饰更有重量；
- 不使用泛化渐变、无意义大标题、漂浮卡片拼贴或无法验证的数字营造“高级感”。

### 产品类目/列表

- taxonomy 使用买家能理解的产品家族、用途和关键参数；
- 卡片首先支持扫描和比较，再考虑装饰；长型号、缺图、参数差异和多语言必须稳定；
- 只有真实帮助缩小选择时才提供筛选/排序；高技术复杂度可用结构化参数、表格或对比工具；
- 每个发现路径都能进入详情、下载资料或带产品上下文的 RFQ。

### 具体 SKU 产品详情

- 使用一个可识别的真实或明确标记 provisional 的具体型号，不能用类目页、通用产品落地页或只有 Hero 的空壳代替；
- 图库、关键规格/变体、适用工况、能力与认证证据、下载资料、关联应用和 RFQ 形成单品采购决策路径；
- 同一型号在列表和详情复用产品身份源图；细节、结构或应用画面只有在裁切无法承担其职责时才新增生成；
- 规格密度、单位、长型号、缺失值、资料状态、移动端表格/图库和带产品上下文的提交必须可判断；
- 未核验参数、证书、文件和客户应用不得通过精致视觉伪装成真实产品事实。

### 行业解决方案

- 以应用条件/买家问题开始，不把产品列表换个标题冒充方案；
- 映射挑战→解决方式→适用产品→证据→实施/服务→RFQ；
- 长页通过节奏、锚点和清晰 heading 支持多人、多轮采购决策；
- 未核验案例、认证和结果只能使用明显占位，不得用视觉包装成事实。

这四页共同覆盖品牌、工业产品发现、高密度信息、长页说服和询盘转化，构成可反复修改的视觉校准集合。它们不能替代 `SITE.md` 范围中的其他模板和整站导航覆盖，也不存在“只确认一次”后冻结的规则。

## 5. 原创方向的生成与选择

Agent 在视觉方向阶段基于品牌、产品物理特征、市场、买家、真实素材质量和内容负担，一次提出 A/B/C 三个方向。每个方向必须使用不同的设计主张，而不是只换主色：

- 说明品牌人格、视觉隐喻和适用原因；
- 给出字体、空间、色彩角色、图片裁切、数据呈现、形状和动效策略；
- 说明 Home、产品类目/列表、具体 SKU 产品详情、行业解决方案四页如何表现；
- 列出会牺牲什么和明确禁用项。

首次使用 AI 生图一次产出 A/B/C 三套可比较方向，每套覆盖相同四页；这些图只帮助用户选择，不是代码或生产页面。用户愿意继续某套方向后生成可修订的 `DESIGN.md`、runtime Token 和组件合同；未选定前不要同时开发三套网站。第一处可识别方向的连贯切片可作为 WIP 展示，但四页完整后才形成可判断的视觉校准结果。

## 6. 审计与失效

视觉门不设“审美 100 分”。正式请求用户确认前，Agent 检查：

- 四个校准页 Header-to-Footer 完整，并共用同一 `DESIGN.md`、Token、CSS 和组件；
- desktop/mobile、首发语言、长标题、长字符串、缺图、筛选/菜单/表单等适用状态可用；
- WCAG 与 Web Interface Guidelines 的 must 问题已修复或明确说明；
- 产品列表的发现/比较任务、B2B 信任与方案页说服链没有被视觉装饰破坏；
- 没有竞品视觉、Siemens/IBM 品牌或默认 shadcn 皮肤被当成本站身份；
- `DESIGN.md` 与 runtime Token 映射无已知漂移。

用户愿意继续后，Agent 用同一 Design Kit 扩展整站。品牌方向、核心 Token、布局模型或图片语言变化时，先更新 `DESIGN.md` 和 runtime 实现，再定向重验受影响页面和下游；小范围组件修复只重验相关消费者。用户在任何后续阶段都可要求改变方向。

## 7. 官方与研究入口

- [Google Labs DESIGN.md 公告](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/)
- [Google Labs DESIGN.md 规范与 CLI](https://github.com/google-labs-code/design.md)
- [Google Stitch Agent Skills](https://github.com/google-labs-code/stitch-skills)
- [Atlassian：DESIGN.md 的生产取舍](https://www.atlassian.com/blog/ai-at-work/atlassians-design-md-is-here-what-we-learned-testing-portable-design-context-in-practice)
- [W3C WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/)
- [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines)
- [Anthropic frontend-design Skill](https://github.com/anthropics/claude-code/tree/main/plugins/frontend-design/skills/frontend-design)
- [Siemens Industrial Experience](https://ix.siemens.io/docs/home/overview)
- [IBM Carbon Design System](https://carbondesignsystem.com/)
- [NN/g B2B Websites](https://www.nngroup.com/reports/b2b-websites-usability/)
- [Baymard Product Lists & Filtering](https://baymard.com/research/ecommerce-product-lists)
- [Design Tokens Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/)

`DESIGN.md` 当前是 Google Labs 的 alpha 草案；Design Tokens Format Module 是 W3C Community Group Report，不是 W3C Recommendation。引用它们时保留这一成熟度说明。
