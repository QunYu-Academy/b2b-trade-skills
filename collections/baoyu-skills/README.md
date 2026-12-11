# 宝玉内容创作技能（baoyu-skills）

> 宝玉的 23 个内容 skill：文章配图、封面、漫画、图表、X 推文转 Markdown、发布到公众号/X。

- 来源：[github.com/JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)（开源社区，作者 JimLiu）
- 收录版本：[`bf1ff07`](https://github.com/JimLiu/baoyu-skills/tree/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c)，2026-12-11
- 许可证：MIT
- 外贸环节：② 品牌与产品素材
- 群鱼学院介绍页：https://qunyuai.com/skills/baoyu-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install baoyu-skills@b2b-trade-skills
```

## 包含的 Skill（23 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `baoyu-article-illustrator` | Analyzes article structure, identifies positions requiring visual aids, generates illustrations with Type × Style × Palette three-dimension approach. | `skills/baoyu-article-illustrator` |
| `baoyu-comic` | Knowledge comic creator supporting multiple art styles and tones. | `skills/baoyu-comic` |
| `baoyu-compress-image` | Compresses images to WebP (default) or PNG with automatic tool selection. | `skills/baoyu-compress-image` |
| `baoyu-cover-image` | Generates article cover images with 5 dimensions (type, palette, rendering, text, mood) combining 11 color palettes and 7 rendering styles. | `skills/baoyu-cover-image` |
| `baoyu-danger-gemini-web` | Generates images and text via reverse-engineered Gemini Web API. | `skills/baoyu-danger-gemini-web` |
| `baoyu-danger-x-to-markdown` | Converts X (Twitter) tweets and articles to markdown with YAML front matter. | `skills/baoyu-danger-x-to-markdown` |
| `baoyu-diagram` | Create professional diagrams with configurable dark/light theme via CSS custom properties. | `skills/baoyu-diagram` |
| `baoyu-electron-extract` | Extracts resources and JavaScript from any installed Electron app (`.asar` bundle), restoring original sources from `.js.map` files when available or… | `skills/baoyu-electron-extract` |
| `baoyu-format-markdown` | Formats plain text or markdown files with frontmatter, titles, summaries, headings, bold, lists, and code blocks. | `skills/baoyu-format-markdown` |
| `baoyu-image-gen` | AI image generation with OpenAI GPT Image 2.5, Azure OpenAI, Google, OpenRouter, DashScope, Z.AI GLM-Image, MiniMax, Jimeng, Seedream, Replicate and A… | `skills/baoyu-image-gen` |
| `baoyu-infographic` | Generate professional infographics with 21 layout types and 22 visual styles. | `skills/baoyu-infographic` |
| `baoyu-markdown-to-html` | Converts Markdown to styled HTML with WeChat-compatible themes. | `skills/baoyu-markdown-to-html` |
| `baoyu-podcast-summary` | Summarizes podcasts, interviews, panels, and other conversation transcripts into an objective, reader-first summary written in the user's preferred la… | `skills/baoyu-podcast-summary` |
| `baoyu-post-to-wechat` | Posts content to WeChat Official Account (微信公众号) via API or Chrome CDP. | `skills/baoyu-post-to-wechat` |
| `baoyu-post-to-weibo` | Posts content to Weibo (微博). Supports regular posts with text, images, and videos, and headline articles (头条文章) with Markdown input via Chrome CDP. | `skills/baoyu-post-to-weibo` |
| `baoyu-post-to-x` | Posts content and articles to X (Twitter). | `skills/baoyu-post-to-x` |
| `baoyu-slide-deck` | Generates professional slide deck images from content. | `skills/baoyu-slide-deck` |
| `baoyu-translate` | This skill should be used when the user asks to "translate", "翻译", "精翻", "translate article", "translate to Chinese", "translate to English", "改成中文",… | `skills/baoyu-translate` |
| `baoyu-url-to-markdown` | Fetch any URL and convert to markdown using baoyu-fetch CLI (Chrome CDP with site-specific adapters). | `skills/baoyu-url-to-markdown` |
| `baoyu-wechat-summary` | Summarizes WeChat group chat highlights into a structured digest using the local wx-cli binary (https://github.com/jackwener/wx-cli). | `skills/baoyu-wechat-summary` |
| `baoyu-xhs-images` | Generates infographic image card series with 12 visual styles, 8 layouts, and 3 color palettes. | `skills/baoyu-xhs-images` |
| `baoyu-youtube-transcript` | Downloads YouTube video transcripts/subtitles and cover images by URL or video ID. | `skills/baoyu-youtube-transcript` |
| `release-skills` | Universal release workflow. Auto-detects version files and changelogs. | `.claude/skills/release-skills` |
