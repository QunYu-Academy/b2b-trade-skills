# Cloudflare Turnstile RFQ 反垃圾基线

用于所有公开匿名询盘、联系和下载线索表单。目标是减少自动化垃圾提交，同时不把复杂配置转嫁给非技术用户。Cloudflare Turnstile 是标准安全层，不是 Payload 插件，也不是替代字段校验、限流、蜜罐、幂等和销售侧垃圾判定的万能过滤器。

## 1. 产品默认值

- 默认使用 Cloudflare Turnstile **managed** widget：由 Cloudflare 按风险决定是否出现类似“请验证您是真人”的交互；不要强制所有访客解谜，也不默认使用 invisible mode。
- Next.js 客户端优先使用 Cloudflare 官方社区资源页推荐并验证过的 `@marsidev/react-turnstile`，锁定兼容稳定版本；不兼容时才使用 Cloudflare Spin 的官方 Next.js typed adapter。
- 服务端不依赖客户端“已成功”状态，必须对每次匿名提交调用 canonical Siteverify endpoint。
- Siteverify 成功且 `hostname`、`action` 符合当前环境和表单后，才进行 Payload Local API create、Form Builder submission 或邮件/CRM job；只有完整附件升级启用后才允许附件关联。
- Turnstile 是安全/必要能力，不等待 analytics/marketing Consent；隐私声明需要说明安全处理，但不得把 Turnstile token、访客 IP 或验证结果发送到 GTM。
- Turnstile 可以保护部署在 Vercel、其他 CDN 或非 Cloudflare DNS 下的网站；不要求主域名切换到 Cloudflare。

它能显著降低自动机器人和批量脚本提交，但不能识别所有人工垃圾询盘、供应商推销、低质量需求或高级自动化。因此标准链始终是：

```text
字段/schema 校验
→ honeypot
→ 分布式 rate limit
→ Turnstile Siteverify
→ 业务资格与重复检查
→ 幂等写入 inquiry/submission
→ 异步通知/CRM
```

## 2. Agent 与用户的交互

用户不创建 Widget、不复制 sitekey/secret、不运行 CLI，也不在 Payload 填写验证码配置。用户只需确认正式网站 hostname；如 Cloudflare OAuth 缺少 `Turnstile Sites Write`，产品提示一次补充授权。

Agent 的阶段责任：

| 阶段 | Agent 自动完成 | 用户只确认 |
| --- | --- | --- |
| 视觉方向与校准阶段 WebView | 用固定 fixture 展示 managed widget 的容器、成功/错误/加载状态；不调用真实 Cloudflare | 视觉位置和是否影响提交体验 |
| 沙盒集成候选 | 安装客户端包，使用 Cloudflare 官方 dummy keys，完成前端 token 生命周期、服务端 Siteverify、失败不写入和 layered anti-spam 测试 | 无 |
| Preview 验收阶段 Preview | 得到真实 Preview hostname 后，经已授权 Wrangler 创建/更新独立 Preview Widget，把 keys 写入 Vercel Preview 并做真实提交 smoke | 只有缺 OAuth scope 时补充授权 |
| Production 发布阶段 Production | 用户授权上线后创建/更新独立 Production Widget，只允许正式 hostname，写 Production variables，部署并 smoke | 正式 hostname 与上线授权 |

若 Wrangler/API 不能使用且达到 验证流程 停止条件，才给用户 Dashboard fallback；手动步骤不是默认路径。

## 3. Wrangler 与云配置

Cloudflare 当前支持：

```text
wrangler turnstile widget create
wrangler turnstile widget list
wrangler turnstile widget get
wrangler turnstile widget update
wrangler turnstile widget delete
```

自动化必须：

1. 使用产品信任的绝对 Wrangler 可执行文件，固定精确版本；不得让项目内恶意同名 binary 劫持。
2. 设置 `WRANGLER_WRITE_LOGS=false`、`WRANGLER_LOG=log`、`WRANGLER_LOG_SANITIZE=true`。
3. 创建前确认 Cloudflare account、环境、widget name 和 hostname；资源名包含项目与环境，例如 `<project>-rfq-preview`。
4. `--json` 输出中的 secret 通过非回显的内存/管道直接写入 Vercel 环境变量；工具输出、聊天、Spec、Receipt 和普通日志只显示变量名与成功状态。
5. Preview 与 Production 使用不同 widget/key pair。Preview 只加入实际 hostname 或受控稳定 alias；不得为了省事允许整个 `vercel.app` 等共享父域。清理过期 Preview hostname，避免超过 provider 限制或扩大可用范围。
6. secret 轮换时先完成双钥匙/可回滚部署策略，再使旧 key 失效；不能先旋转再让在线表单全部失败。

推荐环境变量：

```text
NEXT_PUBLIC_TURNSTILE_SITE_KEY   # public identifier，可进入浏览器 bundle
TURNSTILE_SECRET                # server-only，禁止 NEXT_PUBLIC_ 前缀
TURNSTILE_EXPECTED_HOSTNAME     # 当前环境允许的精确 hostname
TURNSTILE_EXPECTED_ACTION       # 例如 rfq_submit
```

这些变量归部署配置，不归 Payload CMS。sitekey 虽然可公开，也应和 secret、hostname 作为同一环境配置一起切换，避免 key pair/环境错配。

## 4. Next.js 前端契约

- Turnstile 是 Client Component；RFQ 表单仍使用同一套 shadcn/Tailwind Token，但 Cloudflare iframe 内部不可任意重绘。通过 `theme="auto"`、`size="flexible"`、容器间距和错误文案与站点视觉协调，不伪装或覆盖 Cloudflare 品牌/安全 UI。
- `action` 使用稳定、无 PII 的值，如 `rfq_submit`、`contact_submit`、`download_lead`；不同表单不得全部混成一个 action。
- token 只保存在当前表单客户端状态并随一次提交发送，不写 localStorage、cookie、URL、analytics、Payload 内容字段或错误日志。
- 未取得 token 时禁用提交或显示明确提示；error/expired/timeout 时重置 widget。服务端字段校验失败、网络失败或 Siteverify `timeout-or-duplicate` 后必须生成新 token，不能重放旧 token。
- 组件卸载时清理 widget，避免 React StrictMode、路由切换或重复提交产生多个实例。
- CSP 至少在 `script-src` 与 `frame-src` 中允许 `https://challenges.cloudflare.com`，不能用 `*` 解决 CSP；只有启用 pre-clearance 时，才按官方要求补充对应的 `connect-src`。
- 用户可通过键盘完成流程；移动端不溢出；加载失败时显示“Verification is temporarily unavailable. Please retry.”，并提供已确认的替代联系入口，但不在验证失败后静默写入。

## 5. 服务端 Siteverify 契约

服务端调用：

```text
POST https://challenges.cloudflare.com/turnstile/v0/siteverify
```

请求至少包含 `secret` 与客户端 token；可以提供一次请求的 UUID `idempotency_key`。只有可信代理链已经验证时才发送 `remoteip`，否则省略可选 IP，而不是信任客户端自报 header。

验证顺序：

1. 限制 token 类型与最大长度，不接受数组、对象或超长字符串。
2. 使用 server-only secret，设置明确网络 timeout。
3. 解析类型化 Siteverify response；不使用 `as any`。
4. 要求 `success === true`。
5. 要求 `hostname === TURNSTILE_EXPECTED_HOSTNAME`；Preview 与 Production 不交叉接受。
6. 要求 `action === TURNSTILE_EXPECTED_ACTION`。
7. 通过后继续业务 validation、幂等与唯一 owner 写入；失败时返回稳定、通俗、不可枚举内部策略的错误。

Turnstile token 五分钟过期且只能使用一次。`timeout-or-duplicate` 必须触发客户端 reset。Siteverify 网络超时或 5xx 默认 fail closed：不创建 inquiry、不发通知 job；用户可以重新验证并提交。最多按同一个请求的 `idempotency_key` 做有限重试，不能无限重试或缓存一个成功 token 给其他提交复用。

安全日志只记录时间、环境、表单 action、脱敏错误类别和 correlation ID；不记录 secret、token、询盘正文、邮箱/电话或完整 IP。

## 6. Payload 与数据边界

- 标准站的主 RFQ、联系和下载表单都通过同一受控 Form Builder submission endpoint：先 Siteverify，再执行服务端 schema、幂等、限速和写入。匿名不能直接调用公开 Collection create 绕过验证，也不能让某类表单成为安全旁路。
- Payload inquiry 可以保存通用的 `antiAbuseStatus`、规则版本和验证时间，但不保存 Turnstile token/secret；只在确有运营用途时保存 provider-neutral 结果。
- Turnstile 失败不是销售线索，不进入 CRM、邮件、统计漏斗或 `rfq_submit_success`。可以记录无 PII 的安全计数，但不得把 Cloudflare 验证当作合格询盘。

## 7. Gate 与测试

### 沙盒集成候选阶段

- 使用 Cloudflare 官方 dummy sitekey/secret 测试 always pass、always fail、forced interactive 和 token already spent。
- E2E 覆盖：缺 token、格式错误、过期/重复、action/hostname 不匹配、Siteverify timeout/5xx、字段校验失败后的 reset、双击/重复提交和客户端路由卸载。
- 每个失败分支断言：无 submission、无 CRM/email job、无成功事件；若附件升级启用，还必须断言无附件关联。
- 验证 rate limit、honeypot、业务 validation 和幂等在 Turnstile 存在时仍独立工作。
- 检查 CSP、键盘、移动端、加载/错误提示和 production bundle 不包含 secret。

### Preview 验收阶段

- Wrangler 回读 Preview Widget 的 account、mode、允许 hostname；不输出 secret。
- Vercel Preview variables 存在于正确 scope；真实 Preview 页面完成一次成功和一次拒绝 smoke，并从 Payload 回读唯一成功记录。
- 不允许生产 hostname/secret、Production CRM 或 Production analytics 混入 Preview。

### Production 发布阶段

- Production Widget 使用 managed mode 和精确正式 hostname；Production 不包含 Cloudflare dummy keys。
- 从正式域名完成成功、拒绝、过期重试和重复提交 smoke；确认只有一次 inquiry 与一次 outbox/job。
- 回读 Cloudflare analytics 和应用脱敏安全日志只能证明挑战/验证链运行，不证明垃圾询盘已经被完全消除。

## 8. 官方资料

- [Cloudflare Turnstile Overview](https://developers.cloudflare.com/turnstile/)
- [Turnstile Spin / Wrangler](https://developers.cloudflare.com/turnstile/spin/)
- [Create and manage widgets via API](https://developers.cloudflare.com/turnstile/get-started/widget-management/api/)
- [Client-side rendering](https://developers.cloudflare.com/turnstile/get-started/client-side-rendering/)
- [Server-side validation](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/)
- [Official testing keys](https://developers.cloudflare.com/turnstile/troubleshooting/testing/)
- [Cloudflare community resources](https://developers.cloudflare.com/turnstile/community-resources/)
