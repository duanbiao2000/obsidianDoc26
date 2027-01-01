---
title:
date: 2026-02-04
tags:
aliases:
cssclasses:
status: in-progress
rating:
completed: false
due:
type: note
created: 2026-02-04
updated: 2027-01-01
source: ""
---
# 全栈开发feature四个阶段

┌─────────────────────────────────────────────────────────────────┐
│ Phase 1: 架构设计（串行）                                         │
│   1. database-architect (数据库设计)                              │
│   2. backend-architect (后端架构)                                 │
│   3. frontend-developer (前端架构)                                │
├─────────────────────────────────────────────────────────────────┤
│ Phase 2: 并行实现                                                │
│   4. python-pro (后端实现)     ──┐                               │
│   5. frontend-developer (前端)  ──┼── 可同时执行                  │
│   6. sql-pro (数据库优化)      ──┘                               │
├─────────────────────────────────────────────────────────────────┤
│ Phase 3: 集成测试                                                │
│   7. test-automator (API契约测试)                                │
│   8. test-automator (E2E测试)                                    │
│   9. security-auditor (安全审计)                                  │
├─────────────────────────────────────────────────────────────────┤
│ Phase 4: 部署运维                                                │
│  10. deployment-engineer (基础设施)                               │
│  11. deployment-engineer (监控)                                   │
│  12. performance-engineer (性能优化)                               │
└─────────────────────────────────────────────────────────────────┘

#### 编排器核心价值

| 优势       | 说明                |
| -------- | ----------------- |
| **专业分工** | 每个阶段由专门的Agent负责   |
| **并行执行** | Phase 2可同时进行前后端开发 |
| **阶段依赖** | 每个阶段基于前阶段输出       |
| **质量保证** | 多层测试和安全审计         |
