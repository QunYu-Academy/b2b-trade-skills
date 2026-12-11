# 亚马逊卖家技能（amazon-skills）

> 7 个亚马逊卖家 skill：选品、需求验证、Listing 健康检查、搜索词报告。

- 来源：[github.com/zach22-1999/amazon-skills](https://github.com/zach22-1999/amazon-skills)（开源社区，作者 zach22-1999）
- 收录版本：[`db1f7d1`](https://github.com/zach22-1999/amazon-skills/tree/db1f7d108eb8c43b6de36c6a3e230ebff107e227)，2026-12-11
- 许可证：MIT
- 外贸环节：① 市场与选品调研
- 群鱼学院介绍页：https://qunyuai.com/skills/amazon-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install amazon-skills@b2b-trade-skills
```

## 包含的 Skill（7 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `zach-feature-demand-validator` | 功能需求真伪验证器。用三维数据（Review/关键词/社区）验证微创新是否真实需求。 | `skills/zach-feature-demand-validator` |
| `zach-listing-health-checker` | 以真实消费者视角检查亚马逊Listing健康状态。通过网页抓取模拟消费者浏览体验， 检查页面可见性、价格、卖家信息、购物车、配送、类目节点、排名、差评等关键指标， 并验证关键词搜索可见性。使用时机：新品上架后验收、日常巡检、排查Listing异常。 | `skills/zach-listing-health-checker` |
| `zach-product-research` | 基于Sorftime MCP的选品分析，发现高潜力市场机会、多维度属性标注与交叉分析、验证竞争格局、测算投入产出、输出Go/No-Go决策与选品报告。 | `skills/zach-product-research` |
| `zach-search-term-analyzer` | 分析 Amazon Brand Analytics 热门搜索词报告（Top Search Terms）。场景化框架：自家 ASIN 在/不在该词点击 TOP3 走完全不同的业务判断（存量经营 vs 市场进入），确定性脚本输出场景状态、市场结构象限与成交系数，直接对接广告分池和 Listing 关键词… | `skills/zach-search-term-analyzer` |
| `zach-search-term-report-analyzer` | 分析 Amazon Ads SP / SB / SD 搜索词报告。确定性脚本负责清洗、时间窗聚合、词根聚类和决策计算，AI 助手或人工负责词根级语义分类；通过词根继承减少长尾词的待判定比例，输出 Markdown、CSV、HTML 和 JSON 六类结果。 | `skills/zach-search-term-report-analyzer` |
| `zach-seller-skill-creator` | 亚马逊卖家专用的 skill 创建器（中文）。当用户想把一个亚马逊运营/自媒体/日常工作流程变成可复用的 skill 时使用。触发场景包括但不限于：用户说"我想做一个 skill""把这个流程变成 skill""帮我写个自动化""优化我已有的 skill""给这个工作流做个自动化"，即使用户没用"s… | `skills/zach-seller-skill-creator` |
| `zach-sif-cvr-threshold-analyzer` | 基于领星 ASIN 360 或同类日业务报表，以及用户自己 SIF MCP 导出的日级关键词自然排名 JSON，回测 CVR 与核心词/稳定词自然排名波动的关系，并输出观察线、危险线、广告 CVR 确认线。 | `skills/zach-sif-cvr-threshold-analyzer` |
