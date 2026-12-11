# Google PageSpeed 与 Next.js 渐进式生产质量

用于诊断性能、无障碍、SEO 和浏览器最佳实践。Lighthouse/PageSpeed 是观测工具，不是单一发布裁判；真实功能、安全、数据、询盘和恢复失败时，分数再高也不能发布。

## 分阶段使用

- **视觉校准**：关注布局稳定、图片职责、字体、交互和明显性能问题，不追逐满分。
- **本地完整候选**：运行 production build/start，检查 bundle、请求瀑布、图片、字体、缓存和 hydration。
- **Preview**：对 Home、产品列表、具体 SKU、行业方案和 RFQ 的 desktop/mobile 做代表性 Lighthouse/PageSpeed；结合真实网络、浏览器和 Server-Timing。
- **Production**：发布后从正式域名 smoke；有足够真实流量后再看 CrUX/Core Web Vitals，暂无数据就标记未知。

## 标准目标

先满足功能和无障碍，再在代表页面争取稳定的绿色 Core Web Vitals。团队可设置内部性能预算，但不把实验性审计项、单次实验室分数或固定“必须 100”变成全部网站的永久门槛。

核心检查：

- LCP 主体真实、优先级和尺寸正确；Hero 不用巨大未压缩背景图。
- CLS 通过图片尺寸、字体策略、Banner/Widget 占位和稳定布局控制。
- INP/主线程通过缩小 client boundary、延迟非必要脚本和减少昂贵 hydration 改善。
- 图片使用合适格式、响应式尺寸、R2/CDN 缓存和 focal point；不重复转换同一资产。
- 字体子集、preload 和 fallback 合理，不阻塞首屏或造成不可接受跳动。
- 第三方 analytics/CMP/chat 受 Consent 和加载策略控制。
- 页面语义、键盘、焦点、对比度、label、alt 和 reduced motion 通过人工与自动检查。
- canonical、metadata、robots、sitemap、Redirects 和结构化数据与真实路由一致。

## 诊断顺序

1. 在 production build 而非 dev server 复现。
2. 确认测试 URL、viewport、locale、登录/Consent 和数据状态。
3. 用 trace、network、bundle 和 React/Next 证据定位 owner。
4. 优先修重复请求、错误缓存、过大 client bundle、图片/字体和布局问题。
5. 重跑受影响页面与共享消费者，记录前后证据和副作用。

不为提高分数删除买家需要的规格、证据、表单或无障碍信息；应优化实现、层级和加载策略。

## 不作为默认发布门的项目

- `/llms.txt`、WebMCP 或其他实验性 Agent 浏览能力；
- 对每个 URL 重复跑全量审计；
- 单次实验室 100 分；
- 没有 CrUX 数据时伪造真实用户通过；
- 为分数移除 Consent、Turnstile、错误反馈或关键 B2B 内容。

若项目明确要实验某项新能力，单独记录版本、适用性和验证结果，不把它回灌为所有站点默认要求。

## Next.js 生产核对

- server/client boundary、缓存、revalidation、metadata、error/not-found、headers 和 redirects；
- 环境变量只在正确 runtime 暴露；secret 不进入客户端；
- Dynamic API 与静态渲染选择符合真实内容和 Preview 需求；
- R2 图片域名、Content Security Policy 和 Image 配置一致；
- Bundle analyzer、日志或性能采样按症状启用，不长期污染用户体验。

## 验收记录

每次记录候选 commit、URL、页面模板、设备、工具版本、时间、关键指标、失败项、根因、修复和未解决风险。PageSpeed API/报告失败时说明“未取得证据”，不能把网络失败当网站通过或不通过。

官方核对入口：[PageSpeed Insights](https://pagespeed.web.dev/)、[Lighthouse](https://developer.chrome.com/docs/lighthouse/overview)、[Core Web Vitals](https://web.dev/articles/vitals)、[Next.js Production Checklist](https://nextjs.org/docs/app/guides/production-checklist)。
