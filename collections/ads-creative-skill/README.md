# 广告创意生成技能（ads-creative-skill）

> 自动生成广告创意：品牌 DNA、模板生成。

- 来源：[github.com/aidityasadhakim/ads-creative-skill](https://github.com/aidityasadhakim/ads-creative-skill)（开源社区，作者 aidityasadhakim）
- 收录版本：[`a53659b`](https://github.com/aidityasadhakim/ads-creative-skill/tree/a53659b819b9af05fd3568fe55a6d615967f1d4c)，2026-12-11
- 许可证：MIT（依据：README）
- 外贸环节：⑧ 广告投放
- 群鱼学院介绍页：https://qunyuai.com/skills/ads-creative-skill

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install ads-creative-skill@b2b-trade-skills
```

## 包含的 Skill（3 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `brand-dna` | Research a brand and create a comprehensive Brand DNA document. | `skills/brand-dna` |
| `template-builder` | Fill ad creative prompt templates with brand DNA context for a specific product. | `skills/template-builder` |
| `template-generate` | Generate an image from a filled prompt template using viostudio.id API (nano-banana-2). | `skills/template-generate` |
