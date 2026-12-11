# SEO、URL 与旧站迁移

用于建立可索引页面、稳定 URL、Redirects、结构化数据和旧站迁移保护。标准站安装 Payload SEO 与 Redirects 官方插件；用户只确认品牌、市场、公开内容和最终域名，不需要选择 SEO 工具或 URL 技术方案。

## Route Registry

代码维护唯一 route registry，至少描述模板、locale、slug owner、canonical 规则、索引条件、sitemap 来源、Preview resolver 和 revalidation owner。Payload SEO 插件提供可编辑 metadata；它不替代 Next.js 中的 URL、canonical、hreflang、robots、sitemap、JSON-LD 和缓存规则。

标准约束：

- 每个公开文档只有一个规范 URL；大小写、尾斜杠、查询参数和 locale 规则一致。
- Draft、provisional、搜索结果、内部筛选组合和无证据页面默认不索引。
- sitemap 只包含已发布、可访问且 canonical 的页面。
- robots 不用于保护秘密；敏感数据必须依靠鉴权和访问控制。
- hreflang 只声明真实存在且已审核的语言版本，并包含 self-reference 与合适的 fallback。
- 结构化数据来自页面可见且可验证的内容，不伪造评价、价格、库存、认证或 FAQ。

## 页面 SEO 责任

- Home：品牌/企业实体、核心类别和市场定位，不堆叠全部关键词。
- Category/Family：匹配分类搜索意图，提供独特说明、筛选入口和真实产品集合。
- Product Model：具体型号、规格、图片、资料、应用和 RFQ；不要复制厂家模板后只替换型号。
- Solution：围绕行业问题、工况、选择标准、能力证据和相关产品。
- Resource：回答采购、选型、维护和合规问题，并关联产品/方案。

标题、描述和正文优先服务买家判断；关键字研究决定主题覆盖，不制造同义词页面或薄内容规模。

## Redirects

所有 URL 变更先建立映射再发布。Redirects 插件是运营真源，运行时必须真实执行 HTTP redirect，并验证：

- 旧 URL 到最相关的新 URL，不全部重定向首页；
- 默认永久迁移使用 301/308，临时活动明确使用临时状态；
- 不产生循环、长链、locale 丢失或跳到 Draft；
- redirect 更新触发缓存失效；
- 删除内容前先确认替代页面和历史外链价值。

## 旧站迁移流程

1. **只读盘点**：抓取旧站 URL、状态码、canonical、title、模板、语言、图片、下载、内部链接和结构化数据。
2. **保留基线**：在可获得时记录搜索流量、重要着陆页、反向链接和转化入口；没有数据就明确未知。
3. **模板归类**：按 Home、分类、产品、方案、资源、信任和联系/RFQ 归类，不按 URL 数量逐页重做设计。
4. **内容与权利**：确认客户拥有文本、图片、下载和设计迁移权；未知或第三方内容不直接复制。
5. **URL 映射**：为每个有价值旧 URL 指定 keep、redirect、merge、retire 或 blocked，并标记 owner。
6. **分批导入**：使用 Payload 或网站专属内容工具，先 dry-run，再按稳定外部 ID 幂等写入并回读。
7. **Preview 验证**：保持 Preview noindex；检查模板、内部链接、metadata、图片、下载、语言和 redirects。
8. **切换与监控**：授权后绑定域名，提交 sitemap，验证 robots/canonical/redirect，并监控 404、抓取和核心着陆页。

旧站迁移不是视觉复制授权。竞争网站只用于内容与 IA 研究；只有客户拥有或明确授权的第一方设计才能高保真迁移。

## 搜索引擎交接

Production 后向用户交接：最终域名、sitemap URL、robots、Search Console 所有权、Redirects 后台入口、内容发布索引规则和 404 查看位置。能自动完成的验证由 Agent 完成；需要域名所有权确认时只给用户当前一个动作。

## 验收

- canonical、sitemap、robots、hreflang 和 metadata 与真实 route registry 一致。
- 所有 must 旧 URL 都有可验证结果，Redirect 无循环和长链。
- Draft、provisional 和测试页面未进入索引。
- 结构化数据与页面可见事实一致。
- Production 后检查 404、核心旧 URL、站点地图和关键页面可抓取性。
