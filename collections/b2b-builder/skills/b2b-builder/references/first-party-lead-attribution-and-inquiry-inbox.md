# First-party 询盘归因与 Payload 询盘收件箱

用于标准外贸 B2B 网站的 first-touch、last-touch、last-non-direct 归因、RFQ 提交快照、Payload 询盘业务视图和 CRM 交接。设计借鉴 Attributer 一类工具“访问时识别来源、表单提交时带入归因”的核心机制，但归因真源由项目自己的类型化 Next.js/Payload 代码拥有，不依赖 GTM、第三方浏览器脚本或可编辑的 CMS 规则。

## 1. 产品默认值

每个标准新站都要构建以下能力：

1. 访客进入网站时识别当前 session entry 的 landing page、外部 referrer、UTM 与允许的广告 click ID；
2. 在隐私策略允许时保存 first touch、last touch 和 last non-direct touch；
3. RFQ、联系或下载线索提交成功前，由服务端生成不可变的 attribution snapshot；
4. Payload Form Builder submission collection 提供唯一询盘真源和面向销售的“询盘收件箱”视图；
5. 后续通过幂等 job 把同一 snapshot 同步到 CRM，而不是让 GTM 成为业务数据管道。

归因回答的是“这条询盘可能从哪里来”，不是因果增量证明。Cookie 被拒绝、清除、跨设备、跨浏览器、隐私保护、广告拦截和 referrer policy 都会造成缺口；后台必须明确显示 `known`、`limited` 或 `unavailable`，不能伪造完整旅程。

## 2. 先区分四个概念

| 概念 | 准确定义 | 常见误区 |
| --- | --- | --- |
| landing page | 一次 session 最先进入本站的页面 | direct 不等于一定进入首页；书签可直接打开任意详情页 |
| referrer | 浏览器允许提供的上一外部页面/域名 | 可能为空、被降级为 origin 或被策略移除，不能保证完整 URL |
| first touch | 当前可识别访客在保留期内最早被记录的 touch | 首次值一旦建立不能被后续 direct 覆盖 |
| last touch | 本次询盘前最近一个新 session 的 touch，可以是 direct | 不能用它替代最后一个有效营销来源 |
| last non-direct | 最近一个具有 UTM、click ID 或外部 referrer 的 touch | direct 回访时仍保留它，便于营销分析 |

GTM Container 不会自动给 landing URL 增加参数。`utm_*` 来自营销链接，`gclid`、`gbraid`、`wbraid`、`msclkid` 等通常来自广告平台标记；GTM 只负责把代码事件映射到 GA4、Ads、Meta 等供应商。

## 3. 唯一数据链

```text
新 session 入口
  → attribution bootstrap 读取当前 URL + document.referrer
  → consent / regional policy 判定
  → 服务端 sanitize + classify
  → 受控 first-party attribution cookie
       ├─ firstTouch：只写一次
       ├─ lastTouch：每个新 session 更新，包括 direct
       └─ lastNonDirect：只有非 direct touch 才更新

RFQ submit
  → Turnstile + validation + rate limit + honeypot
  → 服务端读取 attribution cookie + 当前请求上下文
  → 创建 immutable attributionSnapshot
  → 与 inquiry 同一写入边界保存
  → outbox/job 通知销售并可选同步 CRM
  → Payload 询盘收件箱展示与筛选
```

浏览器不提交可任意修改的 `channel`、`owner`、`salesStatus` 或完整归因对象。Next.js endpoint 只接受允许的当前入口候选值，由服务端重新规范化、分类并签名。RFQ endpoint 优先读取服务端可验证的 cookie snapshot；若表单使用 hidden field，也只能传递短期 opaque attribution ID，不能把 hidden field 当可信事实。

### 3.1 Next.js 实施选择

Next.js 没有官方的 B2B lead-attribution 插件，但 App Router 已提供实现这条链所需的成熟原语：原生 `URL` / `URLSearchParams`、`NextRequest.nextUrl`、Route Handler、异步 `cookies()`、`NextResponse.cookies` 和 server-only 模块。归因 cookie 的写入、更新与删除放在 Route Handler 或 Server Action，不在 Server Component render 中修改，也不为了读归因让整个营销站意外变成动态渲染。

可参考但不直接设为默认依赖的实现：

- **Attributer**：参考“访问时分类并保存、表单提交时带入归因”的产品链路；它是外部产品，不复制其私有脚本。
- **Sourcebuster.js**：MIT 开源，提供 current/first source、entry page、referrer 和 UTM 分类，可作为分类规则测试样本；但其发布和客户端 cookie 模型较旧、没有当前 Next/Payload/Consent/类型安全边界，因此不直接作为标准运行依赖。
- **PostHog**：其 `$initial_*`、current URL/referrer/UTM 属性证明 first-touch + current-touch 模式成熟；但 PostHog 是完整分析产品。除非项目明确选用它，不为这一个功能引入第二套 analytics SDK、身份 cookie 和数据目的地。
- **RudderStack/Segment 类 CDP**：适合确认需要多目的地事件管道的项目，不是询盘归因最小前置依赖。

标准方案因此是：借鉴上述字段与分类思路，在项目内实现小型、类型化、可测试的 `lead-attribution` 模块；不复制第三方源码，不绑定某个 analytics vendor。若实际项目已经正式选用 PostHog/RudderStack，也仍把 Payload inquiry snapshot 作为业务审计记录，通过 adapter 映射而不是双写真源。

## 4. 浏览器保存与 Consent

### 4.1 默认存储

- 使用项目自有域名的 `Secure`、`HttpOnly`、`SameSite=Lax` first-party cookie；值必须签名或采用服务端可验证的 opaque ID，客户端脚本不能直接改写归因结论。
- 默认归因保留期为 90 天，session 默认在 30 分钟无活动后重新建立；项目可在 调研与范围阶段 根据销售周期、隐私政策与业务 owner 调整，并记录版本。
- cookie 保持紧凑，不保存姓名、邮箱、电话、询盘正文、附件、精确 IP、设备指纹或未经允许的任意 query。
- 用户撤回相应 Consent 时删除归因 cookie；已随历史询盘保存的 snapshot 按隐私政策、合法基础和保留期处理，不能假装自动从已投递 CRM 中消失。

### 4.2 未同意时不能伪装完整 first touch

跨 session 的营销归因属于分析/营销用途，不能无条件写入 cookie 或 `localStorage`。对 EEA/UK/CH 与地区未知访客，默认服从项目的 c15t Consent 策略：

- 同意前不创建持久归因 cookie；
- 若用户在当前初始页面同意，可从仍在内存中的当前入口建立 first touch；
- 用户拒绝后提交 RFQ，只保存本次提交所必需且已在隐私说明中披露的 `submissionContext`，并把 `captureMode` 标为 `submit_context_only`；
- 不把“缺少 first touch”自动归类为 direct，也不通过指纹、IP 拼接或其他旁路重建被拒绝的旅程。

已知非受管辖地区是否默认保存 first-party attribution，服从项目唯一的地区化 measurement policy 和公开隐私说明；不得在 Attribution、CMP 与 GTM 中维护三份冲突策略。这是技术默认，不替代法律审查。

## 5. 归因数据契约

`inquiry.attributionSnapshot` 使用固定 schema version，并在创建后保持不可变。最低结构：

| 字段 | 说明 |
| --- | --- |
| `schemaVersion` | 归因规则版本，便于以后解释历史数据 |
| `captureMode` | `consented_persistent`、`policy_allowed_persistent`、`submit_context_only` 或 `unavailable` |
| `consent` | 提交时状态、policy version、记录时间；不复制完整 CMP 数据库 |
| `firstTouch` | 最早 touch；允许为空 |
| `lastTouch` | 最近 session touch；允许为 direct |
| `lastNonDirectTouch` | 最近非 direct touch；允许为空 |
| `submission` | 提交页面、route key、产品/服务关系、locale、market、提交时间 |

每个 `touch` 最低包含：

- `capturedAt`、规范化 `landingPath`、可选安全 `landingUrl`；
- `referrerDomain`、可选安全 `referrerUrl`；
- `channel`、`source`、`medium`、`campaign`；
- allowlist 中的 `utm_source`、`utm_medium`、`utm_campaign`、`utm_term`、`utm_content`；
- 项目明确允许的广告标识，例如 `gclid`、`gbraid`、`wbraid`、`msclkid`、`fbclid`；
- `isDirect` 和归因数据完整度。

Payload 中不要把 UTM 只藏在 `landingUrl` 或一个 JSON blob。`firstTouch`、`lastTouch` 与 `lastNonDirectTouch` 都使用相同的结构化 group：

```text
landingUrl
landingPath
referrerUrl
referrerDomain
channel
source
medium
campaign
utm.source
utm.medium
utm.campaign
utm.term
utm.content
clickIds.gclid / gbraid / wbraid / msclkid / fbclid
capturedAt
isDirect
```

`landingUrl` 保存清洗后的完整归因 URL，即 origin + path + 允许的 UTM/click-ID query；同时把每个 UTM 拆成独立字段。这样详情页可以核对原始入口，List View、Payload API、CSV 和 CRM 可以直接筛选/映射，不需要销售人员手工拆 URL。`channel`、`source`、`medium`、`campaign`、`landingPath` 与 `capturedAt` 按当前 Payload/Postgres adapter 支持的方式建立索引并通过 migration 验证；不要盲目给长 URL 和所有低频字段加索引。

不得原样永久保存任意完整 URL。规范化器至少要：

1. 只接受 `http` / `https` 和允许的本站 hostname；
2. 删除 username、password、fragment；
3. query 只保留归因 allowlist，删除邮箱、电话、token、session、搜索词和未知参数；
4. 对字段设置长度上限并安全解码；
5. referrer 默认保存 domain；只有明确需要且通过相同清洗时才保存 path/URL；
6. Admin 渲染时转义，导出 CSV 时防公式注入。

## 6. 渠道分类与 direct 规则

渠道分类归类型化代码和版本化测试，不归 GTM、Payload 可编辑字段或 AI 临时判断。最低分类：

```text
paid_search | paid_social | organic_search | organic_social
email | display | affiliate | referral | direct | other_campaign | unknown
```

默认优先级：

1. 允许的 click ID；
2. 规范化 UTM；
3. 外部 referrer domain；
4. 都不存在时才是 direct。

同站内部跳转不是新 touch。新 session 的入口没有 UTM、click ID 和外部 referrer 时，`lastTouch = direct`，但不得覆盖 `firstTouch` 或 `lastNonDirectTouch`。无法读取 referrer 与已确认 direct 要区分；无法判定时使用 `unknown` 或较低完整度。

## 7. Form Builder submission 与业务页面

### 7.1 Collection owner

标准站的主 RFQ、联系和下载表单统一写入 Form Builder submission collection。通过当前安装版本支持的 collection/field override 与 hooks 扩充 B2B 字段，不再创建第二个 `inquiries` Collection，也不让用户选择两套表单架构。

submission 扩展字段分为四组：

- `contact` / `requirement`：访客提交的业务字段；
- `attributionSnapshot` / `consent` / `submissionSecurity`：服务端生成，只读；
- `qualification` / `followUp`：销售人员可修改；
- `delivery` / `crmSync` / `audit`：系统与 job 状态。

匿名用户只能调用受控 submission endpoint，不能直接 create/read submission collection。归因 snapshot、内部状态、spam/valid/qualified 状态和收件邮箱全部禁止客户端自由写入。

### 7.2 询盘收件箱

使用 Payload 官方 Collection List、Custom Cell、filter 和 Custom View 能力构建“询盘收件箱”，不重建第二套 Admin 登录、权限或数据库。优先增强官方 List View；只有业务交互确实无法表达时才替换整个 List View。所有通用选择顺序、`@payloadcms/ui` 与 shadcn 边界见 [Payload Admin 业务页面扩展规范](payload-admin-business-ui-extension.md)。

默认列表列：

```text
收到时间 | 状态 | 联系人/公司 | 产品/需求 | 国家
First channel/source/campaign
Last channel/source/campaign
Last non-direct channel/source/campaign
提交页面 | 下次跟进
```

详情页按区块展示：询盘内容、归因摘要、first/last/last-non-direct、提交上下文、Consent、Turnstile/反滥用结果、通知状态和内部跟进。默认过滤器至少支持新询盘、状态、日期、channel、source、campaign、产品、市场和国家。标准站不加入人员分配。

后台要直接提供结构化 UTM 筛选：`utm_source`、`utm_medium`、`utm_campaign` 为一级常用筛选，`utm_term`、`utm_content` 和广告 click ID 放在高级筛选/详情；first、last 和 last-non-direct 的字段作用域必须写清，不能出现一个含义不明的全局 `utm_source`。默认报表优先同时展示 first-touch 与 last-non-direct 口径，last-touch 用于看提交前最近入口。

列表不要把三个长 URL 生硬塞成主列。主列展示 channel/source/campaign 和安全 path；完整的清洗后详情放在展开区或详情页。归因字段只读并显示捕获模式和缺失原因，避免销售人员把“不知道”误解为 direct。

Payload Admin 的具体扩展 API 以项目安装版本的类型和对应官方文档为准，不照抄远端最新 API 到较旧项目。

## 8. GTM、广告平台与 CRM 边界

- First-party attribution 模块是询盘来源真源；GTM 是标签和事件路由器，两者不能互相依赖才能保存询盘。
- `rfq_submit_success` 可向 `dataLayer` 发送不含 PII 的 inquiry opaque ID、route family、locale、market、product ID 与规范化 channel；不能发送姓名、邮箱、正文、完整 referrer URL、广告 click ID 或 attribution cookie。
- 广告平台转化和 CRM pipeline 同步使用服务端 job、幂等键、失败重试与写后回读；GTM 浏览器事件不拥有 `valid_inquiry`、`qualified_inquiry`、`opportunity` 或 `won`。
- Payload 保存 intake 和归因 snapshot。若 CRM 被选为后续销售状态真源，必须在契约中明确 Payload/CRM 各自拥有的字段、外部 ID、同步方向和冲突规则。

## 9. Gate 与测试

### 视觉方向与校准阶段

- WebView 只确认 RFQ、成功/失败状态和询盘收件箱视觉 fixture；不使用真实 cookie、PII 或数据库。
- 提供 first paid search、last direct、last non-direct 保留和 no-consent limited 四种可见状态。

### 沙盒集成候选阶段

- 单元测试渠道优先级、大小写/编码、同站 referrer、空 referrer、direct、unknown、URL 清洗、长度、恶意 query 和 schema version。
- 浏览器测试：首次广告进入 → 未提交 → 新 session direct 回访 → RFQ，断言 first=广告、last=direct、lastNonDirect=广告。
- 覆盖 organic、referral、email、paid social、未知来源、Cookie 清除、过期、撤回 Consent、拒绝 Consent 后提交、跨 locale、跨页面和重复提交。
- 断言未同意时不创建持久归因 cookie；limited snapshot 不伪造 first touch。
- 篡改 cookie、hidden field、channel、owner 或 sales status 均被拒绝或由服务端重算。
- Turnstile/validation/rate limit 任一失败时不写 submission、归因 snapshot、通知或 CRM job。
- submission List/Edit access、归因只读、筛选、分页、CSV 安全、PII 隔离、job 幂等和通知失败重试通过。
- GTM 禁用、拒绝 Consent 或网络失败时，允许的 first-party 询盘归因链仍按策略独立工作。

### Preview 验收阶段 与 Production 发布阶段

- 首次上线前在 Vercel Preview 使用测试广告 URL、外部 referrer 页面和 direct 新 session 验证真实 cookie、Payload 写入和 Admin 视图；测试 inquiry 标记环境并在 Production 授权条件 前清理。
- Preview/Production 的 cookie domain、secure、retention、Consent policy 和 CRM destination 必须隔离；首次上线共用最终数据库时依靠明确环境字段与清理门避免测试线索进入正式销售流。
- Production 发布前核对隐私/Cookie 说明、保留期、访问角色、删除流程和真实广告 UTM/auto-tagging 配置；技术通过不等于法律或归因效果已验证。

## 10. 资料

- [Attributer：How Attributer Works](https://help.attributer.io/how-attributer-works/)
- [Attributer：How leads are categorised](https://help.attributer.io/articles/how-attributer-categorises-leads/)
- [Attributer：What data Attributer captures](https://help.attributer.io/articles/what-data-attributer-captures/)
- [Sourcebuster.js：MIT 开源来源归因实现](https://github.com/alex35mil/sourcebuster-js)
- [PostHog：Initial/current attribution properties](https://github.com/PostHog/posthog.com/blob/master/contents/docs/product-analytics/person-properties.mdx)
- [Next.js：`cookies()`](https://nextjs.org/docs/app/api-reference/functions/cookies)
- [Next.js：`NextRequest`](https://nextjs.org/docs/app/api-reference/functions/next-request)
- [Next.js：Route Handlers](https://nextjs.org/docs/app/getting-started/route-handlers)
- [Payload：Custom Views](https://payloadcms.com/docs/custom-components/custom-views)
- [Payload：List View](https://payloadcms.com/docs/custom-components/list-view)
- [ICO：Cookies and similar technologies guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/guidance-on-the-use-of-cookies-and-similar-technologies/)
