# B2B Export Trade Skills

QunYu Academy · 90 repositories · 1,557 skills · snapshot of 2026-12-11 · [中文](README.md)

90 entries from the [QunYu Academy Skills page](https://qunyuai.com/skills) in one repository: 7 skills by QunYu Academy and 83 community and vendor skills picked for B2B export businesses. Each repository is mapped to the stage of the export workflow it serves: market research, brand assets, website, SEO, content, GEO / AI search, search data, ads, social, prospecting and background checks, cold email, inquiry to deal, and documents and compliance. The Chinese README has the full workflow diagram and the per-stage tables. [CATALOG.md](CATALOG.md) lists every skill, and [catalog.json](catalog.json) has the same data for machines.

## Install

**Claude Code**

```text
/plugin marketplace add QunYu-Academy/b2b-trade-skills
/plugin install humanizer-multilingual@b2b-trade-skills
/plugin install agricidaniel-seo@b2b-trade-skills
```

Each plugin name is the folder name under `collections/` (the README tables list it as 安装名).

**Other agents:** install from the upstream repository to get the latest version, for example `npx skills add AgriciDaniel/claude-seo`, or copy a folder from `collections/<repo>/skills/<skill>/` into your agent's skills directory.

**Everything:** `git clone --recurse-submodules https://github.com/QunYu-Academy/b2b-trade-skills.git`

## Licensing

- `collections/` (77 repositories): copied from upstream repositories under MIT, Apache-2.0, ISC, GPL, or AGPL, or with MIT or Apache-2.0 declared in their README or package.json. Only folders that contain a SKILL.md were copied, unchanged. Each folder keeps the upstream license and records the upstream commit.
- `linked/` (13 repositories): upstream has no license, or a non-commercial one (CC BY-NC, PolyForm Noncommercial). These are git submodules that point to the upstream repository; no files are copied.
- The 6 QunYu Academy originals other than Humanizer Multilingual are © QunYu Academy, free to install and use; ask before redistributing. Humanizer Multilingual is MIT and builds on [blader/humanizer](https://github.com/blader/humanizer) and [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh).
- Files written for this repository (READMEs, catalog, scripts) are MIT.

If you maintain one of these skills and want it handled differently, open an issue.
