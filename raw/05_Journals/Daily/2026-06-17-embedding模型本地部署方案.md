---
type: journal
status: active
created: 2026-06-17
updated: 2027-01-01
tags:
  - embedding
  - local-llm
  - rag
  - hardware
aliases:
  - 本地轻量 Embedding 模型选型
source: "社区基准整理（mixpeek / Nomic / Sentence-Transformers 文档）"
domain: AI 工程 / 本地部署
core_concepts:
  - 向量嵌入 (Embedding)
  - 本地 RAG
---

# 本地轻量 Embedding 模型选型速查（笔记本低占用场景）

> **重构说明**：删去 AI 对话首尾、多余空行并修复双括号坏链；压缩为一张决策矩阵 + 一行待填结论，避免只看不选。

## 选型矩阵

| 模型 | 维度 | 参数 / 体积 | 语言强项 | 适用硬件 | 定位 |
| :--- | ---: | :--- | :--- | :--- | :--- |
| **all-MiniLM-L6-v2** | 384 | ~22M / FP16 44MB (FP32 88MB) | 英文通用 | 8GB RAM / 纯 CPU 可跑 | 最低占用 Baseline，生态最成熟 |
| **bge-small-en / zh-v1.5** | 384 | < 0.13GB | 中英分版（选 zh 做中文） | 8–16GB RAM / 纯 CPU 可跑 | MTEB 表现更稳，适合中文/混合检索 |
| **nomic-embed-text v1.5** | — | ~137M | 英文长文本强 | 16GB+ RAM（GPU/M 系列更佳） | 追求质量折中与更大索引规模 |

- **关键参考**：
  - [all-MiniLM-L6-v2 资源基准](https://q4km.ai/models/sentence-transformers-all-MiniLM-L6-v2.html) · [bge-small Cloudflare 文档](https://developers.cloudflare.com/workers-ai/models/bge-small-en-v1.5/) · [Nomic Embed 本地推理](https://home.nomic.ai/blog/posts/local-nomic-embed) · [自托管模型清单](https://mixpeek.com/curated-lists/best-self-hosted-embedding-models)

## 决策规则（10 秒选定）

- **8GB 内存 / 纯 CPU 建索引** → `all-MiniLM-L6-v2`（英文）或 `bge-small-zh-v1.5`（中文）。
- **16GB+ 内存 / 长期个人 RAG** → `nomic-embed-text v1.5`（质量更好，体积仅多几十 MB）。

## Final Decision（本机落地记录）

- **本机配置：**（待填：CPU / GPU / RAM）
- **最终选用模型与运行时：**（待填：如 Ollama / LM Studio / ONNX）
- **实测结果 / 备注：**（待填：速度、检索满意度）
