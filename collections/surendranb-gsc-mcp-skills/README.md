# Search Console MCP（含分析技能）

> Google Search Console MCP，附 5 个分析 skill（品牌可见度、意图分段、引用机会）。

- 来源：[github.com/surendranb/google-search-console-mcp](https://github.com/surendranb/google-search-console-mcp)（开源社区，作者 surendranb）
- 收录版本：[`59d3b70`](https://github.com/surendranb/google-search-console-mcp/tree/59d3b700a882fe602a03be54616e94ab874d0f14)，2026-12-11
- 许可证：MIT
- 外贸环节：⑦ 搜索数据与排名监测
- 群鱼学院介绍页：https://qunyuai.com/skills/surendranb-gsc-mcp-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install surendranb-gsc-mcp-skills@b2b-trade-skills
```

## 包含的 Skill（5 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `brand-visibility` | Analyzes Branded vs Non-Branded performance from the native Search Console classification to see if you are a Reference or a Destination. | `skills/brand-visibility` |
| `citation-opportunities` | Identifies 'Information Gaps' where your site ranks #1 but has low CTR. | `skills/citation-opportunities` |
| `intent-efficiency` | Aggregates metrics by 'User Intent' (Informational vs. | `skills/intent-efficiency` |
| `intent-segmentation` | Segments traffic into 'Searchers' (Keyword-based) vs. | `skills/intent-segmentation` |
| `search-appearance-audit` | Contrast standard vs. featured results bypassing GSC API limitations. | `skills/search-appearance-audit` |
