# 中文文本去 AI 味（Humanizer-zh）

> 删掉中文文章里的空话、套话和模板腔，让文字读起来像人写的，同时不改事实、数字和作者的态度。

- 来源：[github.com/op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)（开源社区，作者 歸藏（op7418））
- 收录版本：[`f4518a8`](https://github.com/op7418/Humanizer-zh/tree/f4518a8eab97b8bfebc66a89d34320a89bef6930)，2026-12-11
- 许可证：MIT
- 外贸环节：⑤ 内容与多语种文案
- 群鱼学院介绍页：https://qunyuai.com/skills/humanizer-zh

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install humanizer-zh@b2b-trade-skills
```

## 包含的 Skill（1 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `humanizer-zh` | 编辑中文文章、评论和文档中的空话、重复及模板化表达，让文字更自然，同时保留事实、确定程度和作者声音。适用于润色已有文本，不用于判断作者身份或保证通过 AI 检测器。 | `/` |
