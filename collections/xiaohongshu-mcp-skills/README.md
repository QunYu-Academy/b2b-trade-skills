# 小红书运营技能（xiaohongshu-mcp-skills）

> 配合上面 MCP 的 9 个 skill：内容规划、搜索、互动、发布。

- 来源：[github.com/autoclaw-cc/xiaohongshu-mcp-skills](https://github.com/autoclaw-cc/xiaohongshu-mcp-skills)（开源社区，作者 autoclaw-cc）
- 收录版本：[`c79206c`](https://github.com/autoclaw-cc/xiaohongshu-mcp-skills/tree/c79206ce4191fdb5f4c72d62155ed8ac49e7d0ae)，2026-12-11
- 许可证：MIT
- 外贸环节：⑨ 社媒与视频
- 群鱼学院介绍页：https://qunyuai.com/skills/xiaohongshu-mcp-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install xiaohongshu-mcp-skills@b2b-trade-skills
```

## 包含的 Skill（9 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `post-to-xhs` | 发布内容到小红书，支持图文笔记和视频笔记。自动判断发布类型，校验标题和素材，用户确认后发布。 | `skills/post-to-xhs` |
| `setup-xhs-mcp` | 安装部署 xiaohongshu-mcp 服务并配置 MCP 连接，引导用户完成从零到可用的全流程。 | `skills/setup-xhs-mcp` |
| `xhs-content-plan` | 小红书内容策划助手：搜索分析热门内容和竞品，帮助规划内容方向、选题、标签策略。 | `skills/xhs-content-plan` |
| `xhs-explore` | 浏览小红书推荐流、查看笔记详情和评论。 当用户想看推荐内容、刷首页、查看某条笔记的详情/评论、或已有 feed_id 想获取完整内容时使用。 | `skills/xhs-explore` |
| `xhs-interact` | 对小红书笔记进行互动：点赞/取消点赞、收藏/取消收藏、发表评论、回复评论。 | `skills/xhs-interact` |
| `xhs-login` | 管理小红书登录状态：检查是否已登录、二维码扫码登录、重置登录切换账号。 | `skills/xhs-login` |
| `xhs-profile` | 查看小红书用户主页：基本信息、粉丝/关注/获赞数据、发布的笔记列表。 | `skills/xhs-profile` |
| `xhs-search` | 搜索小红书笔记，支持关键词搜索和多维度筛选（排序、内容类型、时间范围、位置等）。 | `skills/xhs-search` |
| `xiaohongshu` | 小红书（RED/XHS）自动化助手。提供完整的小红书操作能力：登录、发布图文/视频、搜索笔记、浏览详情、点赞收藏评论、查看博主主页、内容策划。 | `/` |
