# Release Checklist

Use this before publishing the skill to GitHub, AgentSkillsHub, or a social launch.

## GitHub

- Repository name: `orangeo-ai-visibility-skill`
- About description:
  `Open-source GEO / AEO skill for AI visibility readiness: check robots.txt, llms.txt, schema, citation signals, competitor gaps, and buyer prompts.`
- Topics:
  `geo`, `generative-engine-optimization`, `aeo`, `answer-engine-optimization`, `ai-visibility`, `ai-search`, `llm-seo`, `llms-txt`, `robots-txt`, `brand-monitoring`, `claude-skill`, `codex-skill`, `claude-code`, `openai-codex`, `chatgpt`, `perplexity`, `gemini`, `grok`, `seo`

## Local Validation

```bash
python -m py_compile scripts/check_ai_readiness.py
python scripts/check_ai_readiness.py --help
python scripts/check_ai_readiness.py --url https://agentskillshub.top --brand AgentSkillsHub --category "AI agent skills directory" --competitors "Skills.sh,Find Skills,SkillsMP" --timeout 15
python scripts/check_ai_readiness.py --url https://agentskillshub.top --no-cta --no-include-llms-template --timeout 15
```

## AgentSkillsHub Listing

Short copy:

```text
Open-source GEO skill for Claude Code and Codex. Checks AI visibility readiness, llms.txt, robots.txt AI crawler access, schema, citation signals, competitor gaps, and buyer prompts.
```

Long copy:

```text
OranGEO AI Visibility Skill is a free first-mile GEO / AEO audit for brands. It checks whether a website is prepared for AI answer engines by inspecting robots.txt, llms.txt, sitemap.xml, metadata, schema, FAQ, proof, pricing, documentation, third-party source signals, and comparison signals. It also generates a 15-prompt buyer set for ChatGPT, Gemini, DeepSeek, Grok, Perplexity, Claude, and AI search workflows. Use OranGEO for the full measured scan: real answer presence, citations, competitor share of voice, snapshots, and monitoring.
```

## Launch Post

```text
We open-sourced our first-mile GEO skill.

Give it a brand website and competitors. It checks:
- AI crawler access
- llms.txt
- sitemap.xml
- schema and metadata
- citation-ready pages
- competitor / alternatives gaps
- 15 buyer prompts for AI visibility testing

Free readiness scan first. OranGEO handles the full multi-engine measurement.
```
