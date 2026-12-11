# 亚马逊选品分析技能（amazon-sorftime-research-MCP-skill）

> 亚马逊选品 skill：Listing 分析、品类、关键词、差评、1688 找货源。

- 来源：[github.com/liangdabiao/amazon-sorftime-research-MCP-skill](https://github.com/liangdabiao/amazon-sorftime-research-MCP-skill)（开源社区，作者 liangdabiao）
- 收录版本：[`9c1ab9b`](https://github.com/liangdabiao/amazon-sorftime-research-MCP-skill/tree/9c1ab9b6260174e86dbfd608261ba2bac4d68d2c)，2026-12-11
- 许可证：MIT（依据：README）
- 外贸环节：① 市场与选品调研
- 群鱼学院介绍页：https://qunyuai.com/skills/amazon-sorftime-research-mcp-skill

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install amazon-sorftime-research-mcp-skill@b2b-trade-skills
```

## 包含的 Skill（8 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `1688-xuanpin-sourcing` | 亚马逊×1688 跨境选品寻源编排技能。用卖家精灵 MCP（v2）做市场调研（核心词趋势/ASIN 商品池/头部评论）， 四维度看词（流量等级/蓝海度/ABA前三垄断度/相关性），本地算账（毛利率/保本ACoS/CPC上限）， 再编排本机已装的 1688 技能族：product-find 找货（文字… | `SKILLS/skills/1688-xuanpin-sourcing` |
| `amazon-analyse` | 对亚马逊竞品Listing进行全维度穿透分析，包括文案逻辑、评论分析、关键词分析、市场动态等。分析完成后自动保存为Markdown报告文档到reports/目录。Invoke when user uses /amazon-analyse command with a product ASIN. | `SKILLS/skills/amazon-analyse` |
| `category-selection` | 亚马逊品类自动化选品分析技能。通过五维评分模型对亚马逊品类进行深度市场调研，生成Markdown分析报告。当用户使用 /category-selection 命令或提出'分析XX品类'、'XX品类市场调研'、'XX品类选品'等需求时触发此技能。支持配置分析数量，默认Top20。 | `SKILLS/skills/category-selection` |
| `keyword-research` | 亚马逊关键词深度调研与智能分类分析。基于 Sorftime MCP 数据采集 2000+ 关键词，通过 LLM Agent 按 8 维度智能分类（否定词、品牌词、材质词、场景词、属性词、功能词、核心词、其他），生成 Markdown 报告、CSV 词库和 HTML 仪表板。触发方式：/keyword… | `SKILLS/skills/keyword-research` |
| `product-research` | 基于Sorftime MCP的深度选品调研。通过LLM Agent执行多维度分析：数据采集→属性标注→交叉分析→竞品VOC→壁垒评估→选品决策评估。交互式执行，输出Markdown报告和Dashboard看板。 | `SKILLS/skills/product-research` |
| `review-analysis` | 对亚马逊商品评论进行深度分析，自动识别产品痛点、分析退货原因，生成改进建议和客服回复模板。Invoke when user uses /review-analysis command with a product ASIN. | `SKILLS/skills/review-analysis` |
| `sif-amazon-research` | Use this skill for Amazon e-commerce research, market validation, competitor analysis, traffic diagnosis, keyword strategy, advertising review, launch… | `SKILLS/skills/sif-amazon-research` |
| `xiyou-insight` | 基于西柚洞察MCP的亚马逊竞品分析与广告策略工具。提供7大核心工作场景：实时监控广告投放效果、快速找到高性价比流量缺口、快速拆解对标竞对打法、提升新品推广效率、精准拆解竞品流量以及广告策略、透视竞品广告策略和预算、高效搭建关键词库。适用于亚马逊卖家进行竞品分析、广告优化和关键词研究。 | `SKILLS/skills/xiyou-insight` |
