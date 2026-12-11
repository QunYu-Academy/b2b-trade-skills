# WordPress 官方技能（agent-skills）

> WordPress 官方 skill：区块、主题、插件开发。

- 来源：[github.com/WordPress/agent-skills](https://github.com/WordPress/agent-skills)（官方出品，作者 WordPress）
- 收录版本：[`2410a9f`](https://github.com/WordPress/agent-skills/tree/2410a9f553542c213f1605db8e02e70acae8e43a)，2026-12-11
- 许可证：GPL-2.0-or-later
- 外贸环节：③ 独立站建站
- 群鱼学院介绍页：https://qunyuai.com/skills/wordpress-agent-skills

本文件夹只复制了上游仓库里的 Skill 文件夹（含 SKILL.md 的目录），内容未改动；超过 2 MB 的素材文件没有复制。部分 Skill 依赖上游仓库里的脚本、MCP 服务或命令，需要完整功能时请从上游安装。

Claude Code 安装：

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install wordpress-agent-skills@b2b-trade-skills
```

## 包含的 Skill（20 个）

| Skill | 作用 | 上游路径 |
|---|---|---|
| `blueprint` | Use when the deliverable is WordPress Playground Blueprint JSON or a Blueprint bundle, including creating, editing, reviewing, validating schema keys,… | `skills/blueprint` |
| `wordpress-router` | Use when the user asks about WordPress codebases (plugins, themes, block themes, Gutenberg blocks, WP core checkouts) and you need to quickly classify… | `skills/wordpress-router` |
| `wp-abilities-api` | Use when working with the WordPress Abilities API (wp_register_ability, wp_register_ability_category, /wp-json/wp-abilities/v1/*, @wordpress/abilities… | `skills/wp-abilities-api` |
| `wp-abilities-audit` | Audit a WordPress plugin's REST surface and produce a standardized audit document proposing Abilities API registrations. | `skills/wp-abilities-audit` |
| `wp-abilities-verify` | Verify a WordPress plugin's Abilities API registrations: enumerate abilities, check that callback behavior matches each annotation's claim (the advers… | `skills/wp-abilities-verify` |
| `wp-ability-development` | Use when designing, updating, or reviewing the schemas or behavior of a WordPress ability. | `skills/wp-ability-development` |
| `wp-block-development` | Use when developing WordPress (Gutenberg) blocks: block.json metadata, register_block_type(_from_metadata), attributes/serialization, supports, dynami… | `skills/wp-block-development` |
| `wp-block-themes` | Use when developing WordPress block themes: theme.json (global settings/styles), templates and template parts, patterns, style variations, and Site Ed… | `skills/wp-block-themes` |
| `wp-env` | Use when setting up, configuring, or troubleshooting local WordPress development environments with @wordpress/env (wp-env). | `skills/wp-env` |
| `wp-interactivity-api` | Use when building or debugging WordPress Interactivity API features (data-wp-* directives, @wordpress/interactivity store/state/actions, block viewScr… | `skills/wp-interactivity-api` |
| `wp-patterns` | Pattern: create or update WordPress block patterns (starter pages, templates, template parts, Query Loop layouts), review pattern registration, block… | `skills/wp-patterns` |
| `wp-performance` | Use when investigating or improving WordPress performance (backend-only agent): profiling and measurement (WP-CLI profile/doctor, Server-Timing, Query… | `skills/wp-performance` |
| `wp-phpstan` | Use when configuring, running, or fixing PHPStan static analysis in WordPress projects (plugins/themes/sites): phpstan.neon setup, baselines, WordPres… | `skills/wp-phpstan` |
| `wp-playground` | Use as the WordPress Playground routing wrapper for ambiguous Playground work, local CLI runs with @wp-playground/cli, playground.wordpress.net share… | `skills/wp-playground` |
| `wp-plugin-development` | Use when developing WordPress plugins: architecture and hooks, activation/deactivation/uninstall, admin UI and Settings API, data storage, cron/tasks,… | `skills/wp-plugin-development` |
| `wp-plugin-directory-guidelines` | Use when reviewing WordPress plugins for GPL compliance, checking license headers or compatibility, evaluating upsell/freemium/trialware patterns, val… | `skills/wp-plugin-directory-guidelines` |
| `wp-project-triage` | Use when you need a deterministic inspection of a WordPress repository (plugin/theme/block theme/WP core/Gutenberg/full site) including tooling/tests/… | `skills/wp-project-triage` |
| `wp-rest-api` | Use when building, extending, or debugging WordPress REST API endpoints/routes: register_rest_route, WP_REST_Controller/controller classes, schema/arg… | `skills/wp-rest-api` |
| `wp-wpcli-and-ops` | Use when working with WP-CLI (wp) for WordPress operations: safe search-replace, db export/import, plugin/theme/user/content management, cron, cache f… | `skills/wp-wpcli-and-ops` |
| `wpds` | Use when building UIs leveraging the WordPress Design System (WPDS) and its components, tokens, patterns, etc. | `skills/wpds` |
