# 大模型排行榜 · LLM Leaderboard · 模型能力与成本对比

> 📊 **每日自动更新**的大模型排行榜（LLM Leaderboard）：聚合 arena.ai 智能体任务成功率、LMArena 文本盲测偏好与 OpenRouter 公开定价，帮助按真实能力与预算选型。
>
> 数据源：[17nas.com](https://17nas.com/llm-leaderboard.php) ｜ 本仓库抓取于 **2026-12-29**
>
> Hugging Face 镜像：[datasets/AmigaMeow/llm-leaderboard](https://huggingface.co/datasets/AmigaMeow/llm-leaderboard) —— 不用克隆，可直接 `load_dataset()` 读取
>
> ℹ️ 上游基准日期：**智能体榜（arena.ai Agents）** 快照日期 **2026-12-28**；**LMArena 文本榜** 快照日期 **2026-12-28**；OpenRouter 定价、上下文长度与收录名单为每日同步。

[![Daily Update](https://github.com/AmigaMeow/llm-leaderboard-data/actions/workflows/update.yml/badge.svg)](https://github.com/AmigaMeow/llm-leaderboard-data/actions/workflows/update.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Hugging Face Dataset](https://img.shields.io/badge/%F0%9F%A4%97-Dataset-yellow)](https://huggingface.co/datasets/AmigaMeow/llm-leaderboard)


涵盖 **闭源商用模型**（GPT / Claude / Gemini / Grok / Qwen / GLM / Kimi …）与 **开源权重模型**
（Llama / DeepSeek / Qwen / GLM / Mistral / MiniMax …），可按能力、价格、预算档位与上下文长度对比。

---

## 快照概览

| 指标 | 值 |
|---|---:|
| 收录模型 | **114** |
| 有智能体（Agents）评分 | 66 |
| 有 Arena 文本评分 | 92 |
| 有定价数据 | 98 |
| 开源权重 | 43 |
| 覆盖厂商 | 24 |
| 数据源 | lmarena ok · openrouter ok · arena_agents ok |
| 最近抓取 | 2026-12-29 |
| 智能体榜发布日 | 2026-12-28 |
| Arena 文本榜发布日 | 2026-12-28 |

厂商分布：Anthropic (15)、OpenAI (14)、Alibaba (13)、Google (12)、Z.AI (8)、Meta (8)

---

## 榜单索引（6 个维度的模型对比）

| 榜单 | 说明 | 完整榜 |
|---|---|---|
| **Agents** | arena.ai task success rate (%) | [查看](leaderboard/agents.md) |
| **Overall** | Arena human preference | [查看](leaderboard/all.md) |
| **Pick by budget** | Strongest model in each price band | [查看](leaderboard/budget.md) |
| **Lowest price** | Blended price ascending | [查看](leaderboard/price.md) |
| **Long context** | Maximum context window | [查看](leaderboard/ctx.md) |
| **Open weights** | Open-weight models only | [查看](leaderboard/open.md) |

---

## 📈 榜单可视化

![Arena Top 10](docs/charts/arena-top10.svg)

![Arena Top 10 by price band](docs/charts/budget-bands.svg)

> 图表随主题自动切换明暗；由 `scripts/render_charts.py` 每日生成。

---

## 🤖 智能体榜 Top 10：arena.ai Agents 任务成功率（与官网默认主榜同步）

| # | Model | Org | Variant | Success Rate | 95% CI | Sessions |
|---:|:---|:---|:---|---:|:---:|---:|
| 🥇 | Claude Fable 5.2 | Anthropic | max | **34.16%** | 31.6–36.7% | 15,083 |
| 🥈 | GPT-6.3 Astra | OpenAI | max | **29.54%** | 27.0–32.1% | 9,057 |
| 🥉 | Claude Opus 5.5 | Anthropic | max | **28.41%** | 25.5–31.3% | 9,853 |
| 4 | Claude Opus 5.6 | Anthropic | high | **28.05%** | 26.3–29.8% | 17,495 |
| 5 | Claude Sonnet 5.6 | Anthropic | max | **25.01%** | 22.7–27.3% | 11,357 |
| 6 | Gemini 4 Neon | Google | xhigh | **23.70%** | 22.0–25.4% | 15,684 |
| 7 | Gemini 4 Carbon | Google | high | **21.39%** | 20.6–22.2% | 61,272 |
| 8 | Claude Sonnet 5.5 | Anthropic | max | **20.86%** | 16.6–25.2% | 6,008 |
| 9 | Gemini Helium | Google | xhigh | **18.44%** | 16.2–20.7% | 8,000 |
| 10 | Gemini 4 Hydrogen | Google | xhigh | **16.60%** | 15.1–18.1% | 17,644 |

[→ 完整智能体榜](leaderboard/agents.md)

## 🏆 文本综合榜 Top 10：LMArena 人类偏好评分的模型排名

| # | Model | Org | Arena | Votes |
|---:|:---|:---|---:|---:|
| 🥇 | GPT-6.3 Astra | OpenAI | 1,550.8 | 5,463 |
| 🥈 | Gemini 4 Carbon | Google | 1,530.8 | 15,338 |
| 🥉 | Gemini 4 Argon | google | 1,523.3 | 44,206 |
| 4 | Gemini 4 Neon | Google | 1,518.5 | 17,384 |
| 5 | Muse Wonder | Meta | 1,513.5 | 28,292 |
| 6 | Claude Fable 5.2 | Anthropic | 1,503.8 | 11,701 |
| 7 | Claude Fable 5 | Anthropic | 1,503.8 | 44,883 |
| 8 | Claude Opus 5.5 | Anthropic | 1,503.1 | 25,712 |
| 9 | Claude Opus 4.6 | Anthropic | 1,502.9 | 83,575 |
| 10 | Claude Opus 4.7 | Anthropic | 1,501.3 | 63,665 |

[→ 完整综合榜](leaderboard/all.md)

## 💰 按预算选：每档价格里最强的模型

> 回答的是「我预算 $X/百万 token，该用哪个」。**Gap to #1** 是相对榜首丢掉的 Arena 分数。

| Budget | Strongest model | Org | Weights | Arena | Gap to #1 | Price |
|:---|:---|:---|:---|---:|---:|---:|
| $0.00–0.10 | Inkling 2 Mini | Thinking Machines | open | 1,364.2 | 186.6 | $0.043 |
| $0.10–0.25 | GLM-5.3 Flash | Z.AI | open | 1,474.9 | 75.9 | $0.119 |
| $0.25–0.50 | GPT-5.6 Luna | OpenAI | closed | 1,453.4 | 97.4 | $0.450 |
| $0.50–1.00 | GLM-5.3 | Z.AI | open | 1,481.8 | 69.0 | $0.838 |
| $1.00–3.00 | Gemini 3.8 Flash | Google | closed | 1,498.1 | 52.7 | $1.65 |
| $3.00–10.00 | Gemini 4 Carbon | Google | closed | 1,530.8 | 20.0 | $8.00 |
| $10+ | GPT-6.3 Astra | OpenAI | closed | 1,550.8 | — | $16.00 |

[→ 完整预算榜](leaderboard/budget.md)

## 📄 长上下文榜 Top 10：最大上下文窗口的模型

| # | Model | Org | Context | Arena | Blended |
|---:|:---|:---|---:|---:|---:|
| 🥇 | SubQ Savant 1.5 | Subquadratic | 4.2M | - | $0.100 |
| 🥈 | Grok 4.20 | xAI | 2.0M | - | $1.56 |
| 🥉 | GPT-6.3 Astra | OpenAI | 1.1M | 1,550.8 | $16.00 |
| 4 | GPT-6 Astra | OpenAI | 1.1M | 1,477.6 | $20.00 |
| 5 | GPT-6.1 Terra | OpenAI | 1.1M | 1,474.2 | $2.00 |
| 6 | GPT-6.2 Sol | OpenAI | 1.1M | 1,464.9 | $4.00 |
| 7 | GPT-5.6 Sol | OpenAI | 1.1M | 1,485.2 | $12.38 |
| 8 | GPT-6 Luna | OpenAI | 1.1M | 1,440.7 | $0.200 |
| 9 | GPT-5.6 Terra | OpenAI | 1.1M | 1,468.2 | $4.50 |
| 10 | GPT-5.5 | OpenAI | 1.1M | 1,481.2 | $11.25 |

[→ 完整长上下文榜](leaderboard/ctx.md)

---

## 数据说明

- **智能体成功率（Agents）**：来自 `arena.ai` Agents 基准（CC BY 4.0），衡量复杂多步工具调用与任务完成成功率（%），附 95% 置信区间与测试会话数。
- **Arena 文本分数**：LMArena 人类盲测的 Bradley-Terry 评分，附 95% 置信区间。两个模型的区间重叠时，名次差异不必过度解读。
- **票数**：参与投票的样本量。票数越高，分数越稳定。
- **价格**：OpenRouter 公开定价，单位美元 / 百万 token；混合价格按输入:输出 = 3:1 加权。
- **涨跌**：与上一份快照的名次对比。NEW = 新进榜。

## 常见问题

**这是什么榜单？** 一个每日自动更新的大模型排行榜，用 Arena 人类盲测偏好衡量模型能力，用 OpenRouter 公开定价衡量成本。

**排名依据什么？** 综合榜按 LMArena 的 Bradley-Terry 评分（人类盲测胜率推导）排序，并给出 95% 置信区间。

**为什么不做「性价比分数」？** 试过，但 Arena 分数跨距只有约 6%，而价格跨距高达数百倍，
两者相除会退化成价格榜（实测 86% 同序）。所以改为**按价格分档取最强者** —— 这更贴近真实决策。

**为什么两个模型分数接近时不宜直接比名次？** 因为评分带有置信区间。区间重叠时，名次差异可能只是采样波动。

**数据多久更新一次？** 每日一次，由 GitHub Actions 自动拉取并提交；历史快照保留在 [`data/history/`](data/history/)。

**可以商用或二次分发吗？** 生成代码为 MIT；Arena 数据为 CC-BY-4.0（需署名）；请勿再分发 Artificial Analysis 数据。

## 更新机制

本仓库由 GitHub Actions **每日自动更新**：拉取聚合数据 → 生成榜单 → 提交。
历史快照保存在 [`data/history/`](data/history/)，可用于回溯任意一天的榜单。

## 相关项目

| 项目 | 说明 |
|---|---|
| [llm-benchmark-leaderboard](https://github.com/AmigaMeow/llm-benchmark-leaderboard) | 自托管的排行榜程序（PHP + 无数据库依赖），可基于本仓库的数据自行部署 |
| [cpu-benchmark-leaderboard](https://github.com/AmigaMeow/cpu-benchmark-leaderboard) | 自托管的 CPU 性能天梯榜 |
| [17nas.com/llm-leaderboard.php](https://17nas.com/llm-leaderboard.php) | 在线版榜单（含更多维度与历史趋势） |
| [17nas-ipv6-dataset](https://github.com/AmigaMeow/17nas-ipv6-dataset) | 17NAS 全球及中国大陆 IPv6 可达性每日同步开放数据集（CC BY 4.0） |

## 许可与数据条款

- 本仓库的**榜单生成代码**以 [MIT](LICENSE) 许可开放。
- **Arena 评分**来自 LMArena（CC-BY-4.0 数据集），**价格数据**来自 OpenRouter 公开 API。
- 本仓库**不包含** Artificial Analysis 的数据：其 Terms of Use 明确禁止再分发，故未纳入。
- 完整的条款核查记录（含条款原文引用）见 [docs/UPSTREAM-TOS.md](docs/UPSTREAM-TOS.md)。
- 原始榜单与更多维度：[17nas.com/llm-leaderboard.php](https://17nas.com/llm-leaderboard.php)

---

*本页由 `scripts/render_readme.py` 自动生成，请勿手工编辑。*
