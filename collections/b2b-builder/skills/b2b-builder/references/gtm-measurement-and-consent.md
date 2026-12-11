# GTM、转化测量与 Consent 基线

用于标准外贸 B2B 新站的 Google Tag Manager、Payload 后台配置、`dataLayer` 事件、地区化隐私同意和发布验收。目标是让不懂代码的用户只填写一个 GTM Container ID；c15t 组件、`en`/`zh-CN` 提示文案、地区判断、代码模板、加载时机、缓存、环境隔离和测试由 Agent 完成。

## 1. 产品默认值

每个标准新站都必须构建 GTM 集成模块和 Payload 配置字段，但只有以下条件同时成立时才真正加载容器：

1. Payload 已发布的集成设置中 `enabled = true`；
2. `containerId` 通过 `GTM-` 格式校验；
3. 当前环境策略允许加载；
4. 当前访客的 Consent 状态允许按所选 basic/advanced 模式运行。

GTM Container ID（例如 `GTM-NN8N3NT`）不是秘密，会出现在页面和网络请求中，可以保存在 Payload。CMS 只保存结构化 ID，不保存 `<script>`、Custom HTML、任意 JavaScript、GA/Ads/Meta access token 或服务端转化密钥。

标准新站的 CMP 默认采用开源 `@c15t/nextjs`，不用简单 Cookie Bar 冒充完整 Consent Manager，也不从零重写状态机。默认只在 EEA、英国和瑞士展示与当前公开 route 一致的英语或中文 Banner；非受管辖地区不展示。地区范围、双语 message catalog、Consent 分类和故障默认值均由类型化代码配置拥有，不进入 Payload。

## 2. 小白用户流程

```text
Agent 构建固定 GTM 模块与 Payload Global
→ 用户在 Google Tag Manager 创建 Web Container
→ 用户只复制 GTM-... Container ID
→ Payload Admin：网站设置 → 数据分析与广告 → Google Tag Manager
→ 填写 ID、启用并发布
→ Payload 触发缓存失效
→ Agent/用户用 Tag Assistant 验证
```

用户不复制两段脚本、不修改 Layout、不配置 `dataLayer`、不判断 npm 包，也不负责排查重复事件。字段帮助文字必须直接链接到 Google 的 [创建账号与 Container](https://support.google.com/tagmanager/answer/14842164) 和 [安装 Web Container](https://support.google.com/tagmanager/answer/14847097) 官方页面。

## 3. Payload Global 契约

在现有站点设置 Global 中增加 `integrations.googleTagManager`，或创建唯一的 `site-integrations` Global。不能在多个 Globals、环境变量和页面字段中维护多份 Container ID。

最小字段：

| 字段 | 类型 | 默认 | 规则 |
| --- | --- | --- | --- |
| `enabled` | checkbox | `false` | 未启用时不得加载 GTM |
| `containerId` | text | 空 | trim、转大写，空值或 `^GTM-[A-Z0-9]+$`；启用时必填 |

管理要求：

- Admin label 使用“Google Tag Manager Container ID”，placeholder 使用 `GTM-XXXXXXXX`，说明“只粘贴 ID，不粘贴脚本”。
- 只有管理员或明确的 marketing-integrations 角色可更新；普通内容编辑不能更换 Container。
- 值本身可公开读取，但前端只通过受控 server adapter 获得，不开放通用“自定义脚本”API。
- 使用 Payload versions/drafts 时，前台只读取已发布值；保存草稿不应立即切换生产追踪。
- `afterChange`/发布 hook 只失效拥有该 Global 的 cache tag 和 Root Layout 依赖。下一次有效请求读取新 ID，不要求重新构建或部署。
- Container ID 是 shared-business 配置，不 localized，不按页面或 locale 复制。

## 4. Next.js 官方实现

实际网站使用与 `next` 精确同版的 `@next/third-parties`，优先采用官方组件：

```tsx
import { GoogleTagManager } from '@next/third-parties/google'

{shouldLoadGTM ? <GoogleTagManager gtmId={containerId} /> : null}
```

`shouldLoadGTM` 必须来自服务端已校验设置、环境策略和 Consent 状态，不能直接信任 query、cookie 中的任意 Container ID 或浏览器输入。Root Layout 读取 Payload adapter；UI 组件不直接查询 CMS。

事件通过一个类型化 client adapter 调用官方 `sendGTMEvent` 或等价的受控 `dataLayer.push`。禁止组件各自拼接事件、直接访问 CMS 设置或通过 DOM 抓取表单值。

如果项目版本不支持官方组件，才使用下方传统模板；不得同时加载官方组件和传统 snippet。传统模板来自 Google 官方安装页，`GTM-XXXXXXXX` 必须由已验证的 CMS 值替换：

```html
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-XXXXXXXX');</script>
<!-- End Google Tag Manager -->
```

```html
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-XXXXXXXX"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
```

传统 `noscript` 不能绕过站点已选的 Consent 策略。basic mode 在同意前完全阻止 GTM 时，不渲染会提前请求 GTM 的 iframe；advanced mode 只有在默认 consent 已正确先行设置并通过合规审查后才加载。

## 5. c15t 地区化 Consent 基线

### 5.1 组件与真源

标准新站安装并锁定 `@c15t/nextjs`，优先使用其预构建 Provider、Consent Banner、偏好 Dialog 和分类状态；只有结构确实无法满足产品要求时才依次升级到 compound components、`noStyle` 或 headless。不得用只有“接受”按钮的简单 Cookie Bar 代替分类同意、拒绝、撤回和重新打开偏好。

默认 owner：

| 内容 | 真源 | Payload 是否管理 |
| --- | --- | --- |
| Banner/偏好弹窗结构、ARIA、焦点与 Consent 状态 | c15t 组件与 API | 否 |
| 英语/中文标题、说明、按钮、分类和法律链接文字 | 类型化代码 message catalog | 否 |
| EEA/UK/CH 范围、unknown fallback、basic/advanced 策略 | 类型化代码配置 | 否 |
| 颜色、字体、圆角、间距、阴影 | 项目 Design Token；通过 c15t tokens/slots 映射 | 否 |
| GTM 启用与 Container ID | Payload 唯一 `site-integrations` Global | 是 |
| 用户的 Consent 选择 | c15t 本地存储；需要服务端审计时改用经确认的 hosted/self-hosted mode | 否 |

默认使用 c15t offline/local storage，避免为普通 B2B 站额外引入 Consent 后端。若法律或客户要求服务端 consent receipt、审计日志或跨设备同步，必须在 调研与范围阶段 明确为范围变化，再评估 c15t hosted/self-hosted mode、数据区域、保留期和供应商合同；不能把 local-only 写成已经满足这些要求。

英语和中文文案都至少提供等价的：接受全部、拒绝全部、管理偏好、保存偏好、必要、分析、营销，以及重新打开偏好的可访问名称。接受与拒绝操作应同层可见、易于理解；必要分类不可关闭。文案 key 必须保持 parity，当前 route 显示对应语言；不得让中文页面回退为英语 Banner 后仍宣称双语完成。

### 5.2 Vercel 地区门控

Production 在服务端使用 Vercel 请求地理信息决定是否渲染/激活 CMP。优先使用当前版本支持的 `@vercel/functions` `geolocation(request)`；也可读取 Vercel 注入的 `x-vercel-ip-country` ISO 3166-1 国家代码。不要调用浏览器第三方 IP API，也不要把精确 IP、城市或坐标写入 Payload、analytics 或日志。

地区策略只有一个代码 owner，例如 `consent-regions.ts`：

```text
EEA / United Kingdom / Switzerland → show banner, non-essential default denied
known country outside configured scope → no banner, follow recorded non-regulated policy
missing / malformed / untrusted country → show banner, non-essential default denied
```

- EEA/UK/CH 清单来自可追溯权威来源并有单元测试；不要在 middleware、组件、GTM 和测试中复制多份数组。
- 本地开发通常没有 Vercel geo header。使用仅限非 Production 的显式测试 override 覆盖 `regulated`、`unregulated`、`unknown`，不得把缺失 header 默认为 `US` 后宣称测试通过。
- 地区判断放在最小 request-aware boundary 或 routing middleware 中，验证所用 Next 版本的缓存行为；不能为了一个 Banner 无意中让所有 Payload 页面失去静态/缓存能力。
- 经过自定义代理/CDN 时验证 Vercel header 信任链。客户端 query、普通 cookie 或用户自带 `x-vercel-ip-country` 不能成为可信地区真源。
- IP geolocation 可能受 VPN、代理和数据库误差影响。设置页/隐私页保留重新打开 Consent 偏好的入口；技术门控不能被表述成法律合规保证。

官方依据：[Vercel Request Headers](https://examples.vercel.com/docs/headers/request-headers)、[Vercel `geolocation()`](https://vercel.com/docs/functions/functions-api-reference)、[Vercel 按地区加载分析脚本示例](https://examples.vercel.com/kb/guide/geolocation-script)。

### 5.3 GTM 与 Consent Mode v2 顺序

GTM 安装不等于可以无条件追踪。标准站在受管辖或地区未知时固定采用更保守的 Basic Consent Mode，不把 basic/advanced 技术选择交给用户。只有客户的法律/测量责任人明确要求 Advanced Mode 并确认其数据处理策略时才调整，并记录为范围变化；技术配置不构成法律意见。

- **Basic mode（默认）**：受管辖或 unknown 访客做出选择前不加载 GTM/Google tags；同意相应分类后，才通过唯一 loader 加载并发送允许的事件。
- **Advanced mode（例外）**：只有经责任人明确要求时使用；在 GTM 加载前先把 `analytics_storage`、`ad_storage`、`ad_user_data`、`ad_personalization` 设置为 `denied` 或经确认的地区默认值，再由 c15t 选择更新；默认命令必须先于任何 `config`、`event` 或 GTM 网络请求。
- c15t 的 `measurement`/analytics 分类映射 `analytics_storage`；marketing 分类映射 `ad_storage`、`ad_user_data`、`ad_personalization`。映射是代码契约，不让 GTM 或 CMS 各自维护第二份分类表。
- 同意状态必须可撤回、持久化，并在发生交互的页面、跳转前更新；撤回后停止后续标签并清理已登记的非必要 Cookie，不能承诺撤回第三方已经收到的历史数据。
- 默认由 c15t 管理 Consent UI/状态，由 `@next/third-parties` `GoogleTagManager` 作为唯一 GTM loader。若项目明确改用 c15t scripts loader，必须移除 Next loader；两者不得并存。
- 非受管辖地区不渲染 Banner，但仍由统一 measurement policy 决定 GTM 是否启用；“不显示 Banner”不等于绕过 Payload enabled、环境隔离、CSP 或事件隐私规则。
- 法规范围、CMP 选择和数据处理合同由业务/法律 owner 确认；Agent 不把技术配置表述成法律合规结论。

官方依据：[Google Consent Mode](https://developers.google.com/tag-platform/security/guides/consent)、[c15t Next.js Quickstart](https://c15t.com/docs/frameworks/next/quickstart)、[c15t Consent Models](https://c15t.com/docs/shared/concepts/consent-models)。

### 5.4 shadcn 与视觉体系

shadcn 官方 registry 当前没有完整 CMP 组件。默认保留 c15t 的可访问结构和状态，只把视觉映射到项目的 shadcn/Tailwind v4 Token：背景、前景、muted、border、primary、radius、shadow、spacing、focus ring 和 motion。优先级是 c15t component props → tokens → Tailwind slots → compound components；仅为了改颜色、圆角或按钮样式，不进入 headless。

- Banner 与偏好 Dialog 必须和项目 Button/Dialog 的视觉语言一致，但不能复制 shadcn Checkbox/Switch 后形成第二份 Consent 状态。
- Tailwind v4 项目按 c15t 官方顺序导入样式，并验证 cascade；使用 slots 时保留明确类型，不使用 `as any`。
- desktop/mobile、键盘、焦点圈、屏幕阅读器名称、长英文、缩放、深浅色和 reduced motion 都进入视觉/E2E 验收。
- WebView 可预览 Banner 的三种地区状态，但它只是视觉 fixture；真实地区 header、Consent 持久化和 GTM 网络顺序必须在 Next production build 与 Vercel Preview 验证。

官方依据：[c15t Styling Overview](https://c15t.com/docs/frameworks/next/styling/overview)、[c15t Tailwind CSS](https://c15t.com/docs/frameworks/react/styling/tailwind)。

## 6. GTM、GA4、Google Ads 与 Meta 的职责

网站只安装一条 GTM 入口。已有 GTM 时，GA4 和 Google Ads 优先在 GTM Container 内配置，不再在 Next.js 中重复加载 `gtag.js`。Meta Pixel 等浏览器标签也由 GTM 管理，但必须服从同一 Consent 分类、Container 发布审核和 CSP/网络域名清单。

询盘来源不以 GTM 为业务真源。标准站自己的 first-party attribution 模块负责 session entry、UTM/referrer、first/last/last-non-direct touch 和 RFQ attribution snapshot；详细契约见 [First-party 询盘归因与 Payload 询盘收件箱](first-party-lead-attribution-and-inquiry-inbox.md)。GTM Container 不会自动给 URL 添加参数，UTM 来自营销链接，广告 click ID 来自相应平台标记。GTM 被禁用、Consent 拒绝或标签加载失败时，允许保存的询盘提交上下文仍必须按归因/隐私策略独立工作。

浏览器可见的 Measurement ID、Ads ID、Pixel ID 不当作秘密；OAuth token、API secret、Conversions API token、服务账号和服务端增强转化凭据只能进入受控环境变量或供应商 Secret Manager，不能进入 Payload 公共字段或 `dataLayer`。

## 7. 类型化事件契约

事件 owner 是代码中的 measurement contract，GTM 只把稳定事件映射到不同供应商。最低事件沿用本 Skill 的漏斗：

```text
product_view
product_compare_or_filter
datasheet_download
rfq_start
rfq_validation_error
rfq_submit_success
rfq_submit_failure
contact_channel_click
```

每个事件登记 `event`、允许参数、触发条件、去重键、Consent 分类和供应商映射。允许 route family、稳定 product/reference ID、locale、market、规范化 channel 和不含敏感信息的状态；禁止姓名、邮箱、电话、公司联系人、询盘正文、附件 URL、图纸、完整 landing/referrer URL、广告 click ID、attribution cookie、自由文本及其他 PII。

`valid_inquiry`、`qualified_inquiry`、`sales_accepted`、`opportunity`、`won` 仍由 Payload/CRM 服务端状态拥有，不能让 GTM 点击事件伪造。Google 官方 data layer 规则见 [The data layer](https://developers.google.com/tag-platform/tag-manager/datalayer)。

## 8. 环境、缓存与 CSP

- Production 默认可启用已发布 Container；Preview 默认关闭，避免污染真实 GA4/Ads 数据。
- Vercel Preview 需要验证时，由 Agent 使用隔离测试 Container 或受控 Preview 开关临时启用，验收后恢复；不让用户改代码。
- Preview/Production 不共用测试事件 owner、Consent 记录或广告转化结果。
- CSP 至少按实际 tags 审核 `script-src`、`connect-src`、`img-src`、`frame-src`；不能为了 GTM 使用不受限 `*`，也不能假设只允许 Google 域名就能运行 Meta 等标签。
- Payload Global 查询使用明确 cache tag；发布变更后定向失效。回读 HTML/网络请求中的新 Container ID，不能只看 Admin 保存成功。

## 9. Gate 与验收

### 沙盒集成候选阶段

- `@next/third-parties` 与 `next` 精确同版并进入 lockfile；已有正确版本时跳过。
- `@c15t/nextjs` 使用兼容稳定版并精确进入 lockfile；预构建组件优先，`en`/`zh-CN` 文案与地区清单各只有一个代码 owner。
- Payload Global、access、validation、published read、cache invalidation 和类型生成通过。
- 受管辖、非受管辖、unknown、无 ID、禁用、有效/无效 ID、接受全部、拒绝全部、分类选择、撤回、刷新持久化、重新打开偏好和重复初始化均有测试。
- basic mode 在选择前没有 GTM 请求；advanced mode 的 Consent defaults 先于 GTM；c15t 与 Next/其他 snippet 不产生第二个 loader。
- Vercel geo 缺失、异常、代理头和本地 override 行为有测试；地区边界没有让页面缓存策略意外退化。
- GTM 只初始化一次；事件契约类型化、去重且不包含 PII。
- GA4/Ads/Meta 不通过独立重复 snippet 再加载。

### Preview 验收阶段

- Agent 使用 Google Tag Assistant/浏览器网络检查 Container ID、环境、Consent 顺序和事件。
- 在 Vercel Preview 分别以 `en`/`zh-CN` 模拟/验证受管辖、非受管辖和 unknown：Banner 可见性、对应语言文案、分类选择、刷新持久化与网络请求符合策略。
- 修改并发布 CMS ID 后可回读生效，不需要重新部署；草稿或无权限修改不影响公开站。
- Preview 测试不进入 Production analytics/ads。

### Production 发布阶段

- 用户授权后启用 Production Container；核对 GTM Container 已发布，而不只是 workspace 中存在未发布改动。
- Production 验证页面浏览、RFQ 漏斗、Consent 接受/拒绝/撤回、重复事件、CSP 和无 PII。
- 用实际 Vercel country header 抽查至少一个受管辖和一个非受管辖分支；无法真实定位时保留受控测试证据并明确未做真实跨地区验证。
- 记录 Container ID、验证时间和结果，不记录供应商 secrets，也不把“Tag Assistant 已连接”写成真实转化效果。

## 10. 官方资料

- [Google：Install a web container](https://support.google.com/tagmanager/answer/14847097)
- [Google：The data layer](https://developers.google.com/tag-platform/tag-manager/datalayer)
- [Google：Consent Mode](https://developers.google.com/tag-platform/security/guides/consent)
- [Next.js：Google Tag Manager](https://nextjs.org/docs/app/guides/third-party-libraries#google-tag-manager)
- [c15t：GitHub](https://github.com/c15t/c15t)
- [c15t：Next.js Quickstart](https://c15t.com/docs/frameworks/next/quickstart)
- [c15t：Styling Overview](https://c15t.com/docs/frameworks/next/styling/overview)
- [Vercel：Request Headers](https://examples.vercel.com/docs/headers/request-headers)
- [Vercel：Functions API / geolocation](https://vercel.com/docs/functions/functions-api-reference)
- [Payload Globals](https://payloadcms.com/docs/configuration/globals)
- [Payload Fields / Validation](https://payloadcms.com/docs/fields/overview#validation)
