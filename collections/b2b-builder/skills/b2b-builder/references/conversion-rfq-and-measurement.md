# 询盘转化与测量

用于页面转化合同、匿名 RFQ、Cloudflare Turnstile、first-party 归因、Consent、GTM 和 Payload 询盘收件箱。目标不是表单“能提交”，而是形成可恢复、可审计、可衡量的有效询盘链路。

## 转化合同

在 `SITE.md` 明确：

- 主转化和辅助转化；
- 什么是有效、合格、销售接受的询盘；
- 必填业务信息、排除项和响应承诺；
- 页面 CTA、RFQ 入口、成功状态与测量事件；
- 浏览器、服务端、Payload、通知和 CRM 各自拥有的状态。

行业转化率只能用于提出调查问题或目标区间，不能成为发布硬门。真实优化在 Production 后基于合格询盘和销售结果，而不是只看表单提交量。

## RFQ 服务端基线

匿名提交至少具备：

- 明确的 server-side schema、字段白名单和长度/格式限制；标准站没有文件字段；
- 幂等键与重复提交处理；
- IP/会话/业务键限速；
- honeypot 与时间行为信号；
- Turnstile Siteverify 服务端验证；
- Consent 文本版本、locale 和时间；
- Payload Form Builder submission 唯一 owner；
- notification/outbox、重试、失败状态和人工恢复；
- 写后按 ID 回读，并验证 Admin/收件箱可见。

默认 RFQ 附件必须从 schema、生成类型、API、Admin、storage adapter 和环境变量中全部不存在。未来确需图纸上传时，作为完整的私有存储、安全扫描、授权下载、保留/删除和测试升级实施，不保留隐藏字段或半成品开关。

浏览器成功提示必须来自服务端最终结果。不要把 Turnstile token、HTTP 200、邮件 API 接收或 Payload create 返回值单独当成完整成功。

## Turnstile

到实际需要时才检查 Cloudflare 授权和 hostname。Site key 可公开，secret 只在服务端环境变量中。服务端把 token 发送到官方 Siteverify，并验证 `success`、hostname/action 和错误码；token 单次、短时有效，失败时给用户可恢复状态。

Preview 与 Production 使用明确环境配置。缺少 Cloudflare 授权或 scope 时停在当前步骤，使用运行环境提供的授权方式只请求完成当前所需授权；用户完成后先只读回验，再创建或核对 Turnstile。不得把交互式终端登录、API token 传递或完整 Dashboard 教程作为默认路径，也不在文档、日志或回复中保存 secret。

## 单收件人邮件通知

默认采用“一条询盘通知一个客户收件邮箱”，不实现按市场、locale、产品、销售人员分配，也不使用 To/CC/BCC 扩散给多人。询盘必须先写入 Form Builder submission 唯一 owner，再创建独立 delivery/outbox 并异步发信；邮件失败不得回滚或丢失询盘。

- 在受保护的 Payload Global 中只提供非技术用户需要的设置：启用状态、一个收件邮箱、验证/测试状态和最近测试时间。只有管理员可修改，公开 API 不得读取。
- Provider API key、SMTP 密码、发件地址和域名验证归部署环境与代码配置，不进入 CMS。标准站使用与项目版本匹配的 Payload Resend email adapter，通过 Payload 邮件能力发送；Vercel 上的异步任务必须有真实可运行的 Job runner。能自动配置的部分由 Agent 完成，不把注册、API key 或环境变量细节转嫁给用户。
- `From` 使用已验证的网站域名，`To` 使用 CMS 中已验证的客户邮箱，`Reply-To` 使用询盘人邮箱；不要冒用询盘人的地址作为 `From`。
- delivery 至少关联 inquiry，并保存本次使用的收件邮箱快照、状态、尝试次数、Provider message ID、成功时间和脱敏错误。重试保持幂等，不能重复通知。

需要用户参与的配置固定放在 **Preview 可用后、Production 授权前**。先由 Agent 完成邮件 Provider、发件域名、环境变量、CMS 字段和 Job runner；再向用户提供直接的 CMS 入口与逐步说明，只要求其：

1. 打开“网站设置 → 询盘通知”；
2. 填写一个日常接收询盘的邮箱并保存；
3. 点击“发送测试邮件”；
4. 到该邮箱确认收到，并把结果告诉 Agent。

Agent 能在已授权范围内代填或验证时就直接完成，不把 API key、DNS、环境变量或技术选型转嫁给用户。若测试未收到，先检查 delivery 状态、Job runner、Provider 回执、垃圾箱和域名认证，再给用户一个具体动作；不得只让用户自行排查。新地址通过测试前不切走原有已验证地址。

交接时再次给出 CMS 入口、当前收件邮箱、修改步骤和失败时查看位置。发布后修改邮箱仍走“填写新地址 → 测试收信 → 确认启用”的同一短流程，不因网站已上线而跳过验证。

## First-party 归因

区分：入口来源、会话来源、广告 click ID、最终渠道分类。保留原始字段和规范化字段，不因分类覆盖原始证据。建议记录：landing URL、referrer、UTM、gclid/gbraid/wbraid/fbclid、首次/最近触点时间、consent state 和提交页面。

未获 Consent 时遵循地区和产品策略，不能伪装拥有完整 first touch。服务端拥有最终 inquiry 与 channel classification；浏览器存储只是输入证据。

## GTM 与 Consent

GTM 使用 Next.js 官方集成，Payload 只管理 Container ID 等运营配置。Consent 状态机、地区逻辑、默认拒绝和脚本装载顺序归代码。

使用类型化 dataLayer 事件，至少区分 `rfq_start`、validation error、verified submission 和 qualified/accepted 等不同业务状态。Preview 不向 Production 分析容器发送真实事件；测试模式必须可识别。

## Payload 询盘收件箱

在 Form Builder submission collection 上优先使用原生列表、filter、access 和 override 字段。典型状态：new、reviewing、qualified、disqualified、accepted、closed；状态改变需要操作者和时间。销售判断不能由浏览器或营销脚本拥有，也不为了定制收件箱复制第二份询盘数据。

验证匿名提交、重复/限速、机器人拒绝、单收件邮箱配置与真实测试收信、通知失败、权限、筛选、状态流转、归因保留、Consent 和隐私删除路径。使用隔离测试记录并只清理自己创建的数据。

## 专项技术手册

- Widget、Siteverify、hostname/action、dummy keys、失败路径与环境隔离：读 [Cloudflare Turnstile RFQ 反垃圾基线](cloudflare-turnstile-rfq-anti-spam.md)。
- 浏览器触点存储、服务端归因合同、渠道分类和 Payload 询盘收件箱：读 [First-party 询盘归因与 Payload 询盘收件箱](first-party-lead-attribution-and-inquiry-inbox.md)。
- Resend、发信域名、单收件人、outbox、Jobs、退信和测试收信：读 [邮件送达与通知运维](email-deliverability-and-notification-operations.md)。
- PII、Consent、保留、删除、日志和事件响应：读 [安全、隐私与数据生命周期](security-privacy-and-data-lifecycle.md)。
- GTM、GA4/Ads/Meta、Consent Mode、地区逻辑、类型化事件和 CSP：读 [GTM、转化测量与 Consent 基线](gtm-measurement-and-consent.md)。
