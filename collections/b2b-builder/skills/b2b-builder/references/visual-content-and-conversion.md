# 视觉、内容与转化质量

用于竞品内容研究、原创视觉设计、页面减法、文案、响应式和发布前真实性审计。行业竞品只提供信息架构、页面内容、买家任务与转化路径；样式和组件必须原创。详细顺序见 [竞品内容参考、原创视觉与 WebView 协议](high-fidelity-replication-and-preview.md)。涉及转化口径、页面级获客任务、CTA/RFQ、测量或 Production 后 CRO 时，完整读取[外贸 B2B 网站转化与页面最佳实践](b2b-conversion-optimization-and-page-best-practices.md)。

## 0. 视觉质量执行顺序

1. 完成 B2B brief、模板矩阵、买家任务、真实证据盘点、最小 fixture 和受保护品牌资产。
2. 生成 A/B/C 三套原创四页视觉方向图，用户愿意继续后收敛为 `DESIGN.md`、Token、版式和组件规则。
3. 使用 Tailwind v4、shadcn primitives 和领域组件实现四个真实校准页面，再沿同一系统扩展整站。
4. 按本文件清单审查，并运行真实浏览器、响应式、可访问性、交互和性能验证。结果必须指向具体页面、viewport 和可复现问题。

任何生成或审查建议都必须重新通过“是否帮助匹配判断、风险消除或询盘动作”的门槛，不能因视觉表现而降低内容真实性和页面减法要求。

## 1. 区分内容对标与原创视觉

竞品研究先过滤主体差异：

只选择与目标站在产品复杂度、买家角色、获客路径、公司阶段和市场相近的 2–4 个网站。综合平台、消费品牌和巨型跨国企业只能提供局部灵感，不能直接作为页面密度或信息架构基准。

使用真实浏览器分别检查桌面与移动端的内容与功能：

- 首屏信息顺序、H1 行数、CTA 数量和首个信任证据出现位置。
- 规格、下载、图片和证据的内容密度，以及移动端必须承载的阅读压力。
- Header、产品筛选、详情参数、下载、RFQ 和移动导航交互。
- 实拍/渲染图、证书和技术资料分别承担什么内容责任。
- 页面长度、重复信息、空洞区块和移动端横向溢出。

竞品对标产出“内容/IA 观察 / 不适用原因 / 本站需求”，不产出视觉复制清单。视觉方向来自品牌资产、抽象调性、原创 design brief 和用户选择。只有获授权第一方设计迁移才允许高保真视觉对拍。

## 2. 页面信息顺序

外贸 B2B 页面优先按买家风险顺序组织：

```text
明确产品与适用对象
→ 关键差异与能力边界
→ 产品/应用证据
→ 参数、流程、质量与交付
→ 案例、认证、FAQ
→ 清晰询盘动作
```

产品详情页可使用固定章节：概述、适用工况、关键参数、材料/选项、质量验证、交付与包装、案例/FAQ、RFQ。字段可为空，但模板顺序不由运营任意拖动。

## 3. 页面减法

区块保留前检查：

- 是否引入了新信息，而不是重复标题或 CTA？
- 是否有真实证据或具体决策信息？
- 是否服务本页买家任务，而不是展示设计技巧？
- 删除后会不会影响理解、信任或转化？

常见应删除内容：

- 没有上下文的图标带和“我们的优势”套话。
- 没有证据来源的数字墙、客户 Logo 和评价。
- 多组表达同一产品类别的卡片。
- 与真实询盘流程无关的命令框、装饰状态或纯展示性交互。
- 移动端只会增加滚动、没有新增价值的重复区块。

先判断问题属于内容、层级、间距还是组件；不要用增加装饰掩盖空洞内容。

## 4. 设计系统

在编码前定义语义 tokens，不按颜色字面全局替换：

- surface：page、raised、inverse、brand。
- text：primary、secondary、muted、inverse、link。
- border：subtle、strong、focus、error。
- action：primary、hover、disabled。
- typography：display、H1–H4、body、small、label、data。
- spacing：使用稳定节奏，不让每个 section 自创间距。
- layout：container、content measure、grid、breakpoints。
- radius/shadow/motion：少量有理由的等级。

工业与制造网站优先真实产品、工厂、工艺、检测和应用图；装饰性 3D、玻璃效果和无意义渐变不能替代证据。已确认的 Logo、品牌色和核心资产需列为受保护项，未经用户要求不随改版替换。

## 5. 文案规则

首屏在短时间内回答：

1. 卖什么？
2. 卖给谁或适用于什么工况？
3. 为什么值得继续看？
4. 下一步如何询盘？

弱：`Reliable solutions for global customers.`

强：`Custom stainless-steel heat exchangers for food and chemical processing, with material certificates and pressure testing for every batch.`

避免没有证据的 `leading`、`best`、`world-class`。参数、MOQ、交期、认证和性能必须有 owner、来源和更新时间。CTA 使用具体动作，例如 `Request a Quote`、`Send Your Drawing`、`Get the Datasheet`，不要让一个页面出现多个同等权重的主 CTA。

## 6. 内容可信度

对每项强声明记录：

| 字段 | 含义 |
| --- | --- |
| claim | 页面展示的声明 |
| evidenceOwner | 负责确认的人 |
| source | 证书、检测报告、合同授权、案例记录或公开 URL |
| verifiedAt | 最近核验时间 |
| scope | 适用产品、工厂、地区或时间范围 |
| publishState | placeholder / verified / expired |

区分：资料来源已收到、自动校验通过、内部人员确认、实际业务效果验证。不能把其中一种描述成另一种。未核验的模板内容显式标记并 `noIndex`；上线门禁拒绝 placeholder、空 alt、假客户、假认证和无来源指标。

## 7. 响应式与可访问性

至少检查 360/390px 手机、平板、常见笔记本和大屏：

- 无横向溢出；表格有重排、滚动或摘要策略。
- H1 不因字号造成单字孤行；CTA 触控面积足够。
- 图片有尺寸、裁切、焦点和 alt；首屏只给必要图片 priority。
- Header、筛选、抽屉、表单和媒体选择器可用键盘操作。
- `focus-visible` 清晰，颜色对比满足 WCAG AA 的实际文本场景。
- 语义 H1/H2 顺序、landmark、label、错误提示和 404 正确。
- 减少动态偏好被尊重；动画不阻塞阅读和询盘。

## 8. 视觉回归方法

1. 先按页面责任、内容结构和买家任务聚类 URL；只为 PRD 纳入的模板、viewport、locale 和必需状态记录 actual 截图与 hash。不要把 CMS 内容实例数量当成模板覆盖率。
2. 用 design brief 与 Token 检查 container、字体、行高、gap、border 和区块高度；不从竞品读取这些值。
3. 先修全局 tokens，再修页面级异常，避免每页堆魔法数字。
4. 对比 desktop/mobile、登录/匿名、draft/published、空数据/长内容。
5. 检查 loading、error、404、表单成功/失败和前端编辑器打开状态。
6. 每个模板保存 actual/design-brief-check/result，并单独报告用于内容/IA 研究的代表 URL；不能把只跑 build、只看首页或抓取很多 URL 写成视觉测试通过。

## 9. 转化验收

- H1 明确产品/服务，不是纯品牌口号。
- 首屏只有一个主 CTA，并在长页面合理重复。
- 产品/服务详情提供采购需要的参数、证据、限制和下一步。
- RFQ 收集足够信息但不过度索取；文件上传说明类型与大小。
- 电话、邮件、WhatsApp、时区和响应承诺只有真实存在时展示。
- 表单成功后说明下一步；失败保留输入并给出可恢复路径。
- 事件跟踪区分 CTA 点击、表单开始、提交成功和合格询盘，且遵守隐私同意。
