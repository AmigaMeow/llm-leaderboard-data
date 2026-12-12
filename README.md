# 大模型排行榜 · LLM Leaderboard · 模型能力与成本对比

> 📊 **每日自动更新**的大模型排行榜（LLM Leaderboard）：聚合 arena.ai 智能体任务成功率、LMArena 文本盲测偏好与 OpenRouter 公开定价，帮助按真实能力与预算选型。
>
> 数据源：[17nas.com](https://17nas.com/llm-leaderboard.php) ｜ 本仓库抓取于 **2026-12-12**
>
> Hugging Face 镜像：[datasets/AmigaMeow/llm-leaderboard](https://huggingface.co/datasets/AmigaMeow/llm-leaderboard) —— 不用克隆，可直接 `load_dataset()` 读取
>
> ℹ️ 上游基准日期：**智能体榜（arena.ai Agents）** 快照日期 **2026-12-10**；**LMArena 文本榜** 快照日期 **2026-11-22**；OpenRouter 定价、上下文长度与收录名单为每日同步。

[![Daily Update](https://github.com/AmigaMeow/llm-leaderboard-data/actions/workflows/update.yml/badge.svg)](https://github.com/AmigaMeow/llm-leaderboard-data/actions/workflows/update.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Hugging Face Dataset](https://img.shields.io/badge/%F0%9F%A4%97-Dataset-yellow)](https://huggingface.co/datasets/AmigaMeow/llm-leaderboard)


涵盖 **闭源商用模型**（GPT / Claude / Gemini / Grok / Qwen / GLM / Kimi …）与 **开源权重模型**
（Llama / DeepSeek / Qwen / GLM / Mistral / MiniMax …），可按能力、价格、预算档位与上下文长度对比。

---

## 快照概览

| 指标 | 值 |
|---|---:|
| 收录模型 | **108** |
| 有智能体（Agents）评分 | 64 |
| 有 Arena 文本评分 | 87 |
| 有定价数据 | 95 |
| 开源权重 | 41 |
| 覆盖厂商 | 23 |
| 数据源 | lmarena ok · openrouter ok · arena_agents ok |
| 最近抓取 | 2026-12-12 |
| 智能体榜发布日 | 2026-12-10 |
| Arena 文本榜发布日 | 2026-11-22 |

厂商分布：OpenAI (16)、Anthropic (13)、Google (12)、Alibaba (12)、Meta (8)、Z.AI (8)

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
| 🥇 | Claude Fable 5.2 | Anthropic | max | **33.11%** | 29.9–36.3% | 12,785 |
| 🥈 | Claude Opus 5.5 | Anthropic | max | **25.99%** | 23.3–28.7% | 10,621 |
| 🥉 | Gemini 4 Carbon | Google | high | **21.00%** | 20.1–21.9% | 60,837 |
| 4 | Gemini 4 Neon | Google | xhigh | **20.89%** | 19.1–22.7% | 12,812 |
| 5 | Claude Sonnet 5.5 | Anthropic | max | **18.42%** | 14.5–22.4% | 6,490 |
| 6 | Claude Fable 5.1 | Anthropic | max | **17.11%** | 14.2–20.0% | 11,875 |
| 7 | GPT-6 Astra | OpenAI | max | **16.88%** | 14.2–19.6% | 12,207 |
| 8 | Gemini 4 Hydrogen | Google | xhigh | **16.80%** | 15.2–18.4% | 15,948 |
| 9 | GPT-6.1 Sol | OpenAI | max | **13.54%** | 12.0–15.1% | 26,117 |
| 10 | GPT-6.1 Terra | OpenAI | max | **13.45%** | 12.2–14.7% | 31,244 |

[→ 完整智能体榜](leaderboard/agents.md)

## 🏆 文本综合榜 Top 10：LMArena 人类偏好评分的模型排名

| # | Model | Org | Arena | Votes |
|---:|:---|:---|---:|---:|
| 🥇 | Gemini 4 Carbon | Google | 1,526.5 | 4,255 |
| 🥈 | Gemini 4 Argon | Google | 1,519.8 | 28,856 |
| 🥉 | Gemini 4 Neon | Google | 1,512.2 | 5,611 |
| 4 | Muse Wonder | Meta | 1,511.9 | 17,102 |
| 5 | Claude Opus 5.5 | Anthropic | 1,507.0 | 18,959 |
| 6 | Claude Fable 5 | Anthropic | 1,504.1 | 45,277 |
| 7 | Claude Opus 4.6 | Anthropic | 1,502.9 | 84,109 |
| 8 | Claude Fable 5.2 | Anthropic | 1,502.2 | 5,842 |
| 9 | Claude Fable 5.1 | Anthropic | 1,502.1 | 22,920 |
| 10 | Claude Opus 4.7 | Anthropic | 1,501.2 | 64,030 |

[→ 完整综合榜](leaderboard/all.md)

## 💰 按预算选：每档价格里最强的模型

> 回答的是「我预算 $X/百万 token，该用哪个」。**Gap to #1** 是相对榜首丢掉的 Arena 分数。

| Budget | Strongest model | Org | Weights | Arena | Gap to #1 | Price |
|:---|:---|:---|:---|---:|---:|---:|
| $0.00–0.10 | DeepSeek V4.1 Flash | DeepSeek | open | 1,474.4 | 52.1 | $0.087 |
| $0.10–0.25 | GLM-5.3 Flash | Z.AI | open | 1,475.8 | 50.7 | $0.164 |
| $0.25–0.50 | GLM-5.3 | Z.AI | open | 1,481.1 | 45.4 | $0.402 |
| $0.50–1.00 | MiMo V2.6 Pro | Xiaomi | open | 1,481.3 | 45.2 | $0.544 |
| $1.00–3.00 | Gemini 3.8 Flash | Google | closed | 1,498.0 | 28.5 | $1.65 |
| $3.00–10.00 | Gemini 4 Carbon | Google | closed | 1,526.5 | — | $8.00 |
| $10+ | Claude Fable 5 | Anthropic | closed | 1,504.1 | 22.4 | $20.00 |

[→ 完整预算榜](leaderboard/budget.md)

## 📄 长上下文榜 Top 10：最大上下文窗口的模型

| # | Model | Org | Context | Arena | Blended |
|---:|:---|:---|---:|---:|---:|
| 🥇 | Grok 4.20 | xAI | 2.0M | - | $1.56 |
| 🥈 | GPT-6 Astra | OpenAI | 1.1M | 1,475.4 | $20.00 |
| 🥉 | GPT-6.1 Sol | OpenAI | 1.1M | 1,481.9 | $4.00 |
| 4 | GPT-6.1 Terra | OpenAI | 1.1M | 1,473.9 | $2.00 |
| 5 | GPT-6.2 Astra | OpenAI | 1.1M | 1,466.7 | $16.00 |
| 6 | GPT-6 Sol | OpenAI | 1.1M | 1,457.9 | $4.00 |
| 7 | GPT-6.2 Sol | OpenAI | 1.1M | 1,463.7 | $4.00 |
| 8 | GPT-5.6 Sol | OpenAI | 1.1M | 1,485.2 | $12.38 |
| 9 | GPT-6 Luna | OpenAI | 1.1M | 1,443.0 | $0.200 |
| 10 | GPT-5.6 Terra | OpenAI | 1.1M | 1,468.1 | $4.50 |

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
