# 邮件送达与通知运维

用于把已保存的询盘稳定通知到一个客户邮箱。标准站使用 Payload 邮件适配器与 Resend，用户不参与邮件技术选型；Agent 完成可自动化配置，只在必须验证域名所有权或确认测试收信时给用户一个明确动作。

## 唯一链路

```text
前台提交
→ Form Builder submission 写入成功
→ 创建幂等 outbox/job
→ Payload email adapter 调用 Resend
→ 保存 provider 回执
→ 客户邮箱收到测试或正式通知
```

询盘保存成功、Provider 接收邮件和最终收件箱收到邮件是三个不同事实。前台提交不得等待邮件服务完成；邮件失败不能回滚或丢失已经保存的询盘。

## 标准配置

- `From`：已验证的网站发信子域名，例如 `inquiries@mail.example.com`。
- `To`：Payload 受保护设置中的一个客户收件邮箱。
- `Reply-To`：经过格式和换行注入校验的询盘人邮箱。
- 邮件主题：站点名、询盘编号、产品/型号和市场的安全摘要，不放完整留言或敏感信息。
- 正文：询盘详情、来源页面、归因摘要、Consent、后台记录链接和明确的“不直接信任附件/外部链接”提示。
- API key、webhook secret、发件域名配置和 Job 密钥只进入部署环境，不进入 Payload 内容、Git、日志、示例或 Content Contract。

标准站只维护一个业务收件人，不实现销售人员、市场、语言或产品分配。更换地址必须先测试新地址，确认收到后再启用；旧地址在验证前保持有效。

## 域名与送达

Production 前完成发信域名验证，并检查 SPF、DKIM 和 DMARC 的实际 DNS 结果。优先使用独立发信子域名，避免与员工邮箱设置互相干扰。域名未验证时不得用公共邮箱或伪造 From 冒充正式交付。

- SPF/DKIM 记录严格使用 Provider 给出的值，不自行拼接。
- DMARC 从与客户现有邮件策略兼容的策略开始；修改现有根域 DNS 前读取当前记录，不能覆盖已有 SPF 或 DMARC。
- `Reply-To` 与 `From` 分离，避免代表陌生询盘地址发信。
- Preview 的测试邮件明确标记环境，不把测试数据误当正式询盘。

若 DNS 需要用户完成，只说明一项具体动作、记录名和值以及完成后的验证方式；可在已授权范围自动配置时直接完成并回读。不要把完整邮件术语课程或多个 Provider 方案交给非技术用户。

## Outbox、Jobs 与幂等

每个 notification 保存：submission relation、收件邮箱快照、template/version、idempotency key、状态、attemptCount、nextAttemptAt、providerMessageId、sentAt 和脱敏 lastError。

状态至少包括 `pending`、`processing`、`sent`、`retryable_failed`、`permanent_failed`。Worker 通过原子 claim 防止并发重复发送；重试使用退避和最大次数，Provider 接受后以稳定 idempotency key 防止重复通知。

Serverless 环境使用真实可触发的 Payload Jobs runner，并保护 run endpoint；不能把只在本地常驻进程运行的队列当作 Vercel 已可用。失败记录在 Payload Admin 可见，并提供管理员重试单条通知的受控操作。

## 用户配置时点

固定在 Preview 已可用、Production 授权之前：

1. Agent 完成 Resend、发信域名、环境变量、模板、Jobs 和 CMS 设置页。
2. Agent 打开或提供“网站设置 → 询盘通知”的直接入口。
3. 用户只填写一个日常收件邮箱并点击“发送测试邮件”。
4. 用户确认邮箱中真实收到；Agent 回读 submission、outbox、Provider 回执和状态。
5. 验证通过后才把“邮件通知可用”列入 Production 候选。

未收到时，Agent依次检查：测试 submission、Job 是否执行、outbox 状态、Provider 回执、域名验证、收件地址、垃圾箱与抑制状态，然后只给用户当前无法代替的一项操作。

## Webhook 与失败运营

如启用 Provider webhook，验证签名并幂等处理 delivered、bounced、complained 等状态。永久退信不能无限重试；投诉或抑制不能通过换 API 调用绕过。后台应能看到通知失败而不暴露密钥和原始 Provider payload。

监控至少包括 pending 超时、失败率、连续 Job 未运行和测试邮件最后成功时间。更换 API key、域名或 Provider 后重跑测试收信，不仅检查环境变量存在。

## 验收

- Preview 创建一条隔离测试 submission，后台可见且只产生一条 outbox。
- Resend 返回 message ID，Job 状态最终为 sent，用户真实确认收到。
- From、To、Reply-To 正确，回复能到询盘人，未暴露密钥或内部错误。
- 失败可重试但不会重复创建询盘或重复群发。
- 更换收件邮箱、API key 或域名有清晰验证和回退路径。
