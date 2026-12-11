# China GEO Optimizer

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue?style=flat-square" alt="Version" />
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License" />
  <img src="https://img.shields.io/badge/AI%20Engines-20%2B-orange?style=flat-square" alt="AI Engines" />
</p>

> 针对中国AI引擎生态的GEO（生成式引擎优化）技能，让你的内容被 Kimi、豆包、DeepSeek、文心一言、通义千问 等20+ AI引用。

## 一句话介绍

上传任何文章/内容，输出AI引用优化版本 + 各引擎适配建议，被Kimi、豆包等AI引用概率显著提升。

---

## 功能特性

- **20+ 中国AI引擎全覆盖**：Kimi、豆包、DeepSeek、文心一言、通义千问、腾讯元宝、智谱AI、讯飞星火等
- **多平台内容适配**：知乎、公众号、小红书、百家号、B站、CSDN、搜狐号、网易号等
- **5步优化流程**：现状分析 → GEO优化 → 输出报告 → 自检验证
- **中国特色优化**：适配百度AI Overviews、微信搜一搜、字节系/腾讯系/阿里系AI生态差异
- **内置参考文档**：AI生态全景图 + 详细优化技术示例

---

## 支持的中国AI引擎

| 梯队 | 引擎 | 优先级 |
|------|------|--------|
| 第一梯队 | Kimi、豆包、DeepSeek | 5星 |
| 第二梯队 | 文心一言、通义千问、腾讯元宝、智谱AI | 4星 |
| 第三梯队 | 讯飞星火、腾讯混元、天工AI、秘塔AI、海螺AI、万知AI 等 | 3星 |

> 完整引擎列表和详细权重分析见 [SKILL.md](SKILL.md)

---

## 安装

### 方式一：ClawHub（推荐）
```bash
clawhub install china-geo-optimizer
```

### 方式二：直接从 GitHub 安装
```bash
git clone https://github.com/esncy/china-geo-optimizer.git ~/.openclaw/workspace/skills/china-geo-optimizer
```

### 方式三：手动下载
下载本仓库所有文件，放到 OpenClaw skills 目录下。

---

## 快速开始

### 1. 分析现有内容
> 帮我分析这篇公众号文章：[粘贴内容]，看看它被Kimi等AI引用的可能性

### 2. 从零创作GEO优化内容
> 帮我写一篇关于「2025年新能源汽车选购指南」的文章，要符合中国AI引擎的引用偏好

### 3. 诊断内容问题
> 帮我诊断一下这篇文章为什么不被AI引用：[粘贴内容]

---

## 核心优化步骤

### 第一步：分析内容现状
从8个维度评分（1-10）：清晰定义、可引用语句、事实密度、来源引用、问答格式、权威信号、新鲜度、结构清晰度

### 第二步：应用GEO优化技术
- **定义前置**：25-50字独立定义，AI友好格式
- **可引用语句**：中国数据机构引用（艾瑞、艾媒、CNNIC等）
- **权威信号**：知乎/公众号/行业报告引用
- **结构化数据**：FAQ、对比表格、编号列表
- **中国语境适配**：本土案例、中文权威来源

### 第三步：输出优化报告
对照检查清单，逐一验证各项GEO指标，输出优化前/后对比表。

---

## 内容平台分级指南

| 等级 | 平台 | AI引用权重 |
|------|------|-----------|
| Tier 1 | 知乎、微信公众号、百家号 | 5星 |
| Tier 2 | 搜狐号、网易号、CSDN、掘金、B站、小红书 | 4星 |
| Tier 3 | 虎嗅、36氪、雪球、微博、东方财富等 | 3星 |

详见 [references/china-ai-landscape.md](references/china-ai-landscape.md)

---

## 参考文档

| 文件 | 说明 |
|------|------|
| [SKILL.md](SKILL.md) | 完整技能规格（使用指南 + 优化流程 + 自检清单） |
| [references/china-ai-landscape.md](references/china-ai-landscape.md) | 中国AI生态全景图：20+引擎详解 + 内容平台分级 |
| [references/optimization-techniques.md](references/optimization-techniques.md) | 详细优化技术 + 优化前后对比示例 |

---

## 最佳实践

1. **答案前置** — 中国AI偏好直接给出答案再解释
2. **具体数据** — 用真实数据替代模糊表述，优先中国数据
3. **引用权威** — 知乎高赞、公众号文章、艾瑞/艾媒报告
4. **结构清晰** — 标题、列表、表格等AI友好格式
5. **保持更新** — 标注内容更新时间，引用最新数据
6. **平台首发** — 优先在知乎/公众号发布，再同步其他平台

---

## 最佳接续技能

- **geo-content-optimizer** — 国际GEO技能（参考对比）
- **content-quality-auditor** — 验证优化后内容质量
- **keyword-research** — 研究目标主题关键词机会

---

## 更新日志

### v1.0.0 (2025-04)
- 首发版本
- 支持20+中国AI引擎
- 包含中国内容平台分级指南
- 收录详细优化技术文档

---

## License

MIT License - 可自由使用、修改、分发，保留作者署名 `亿媒网 em8.cn` 即可。

## 作者

[亿媒网 em8.cn](https://www.em8.cn) — 专注AI内容优化与数字营销
