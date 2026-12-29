---
title: "Prompt-Quality-Assessment-Standard"
type: prompt
created: 2026-06-29
updated: 2026-12-29
status: active
sources:
  - "[[raw/20_Prompts/Copilot/提示词质量评估标准]]"
tags: [prompt, quality-assessment, prompt-engineering]
confidence: high
related:
  - "[[KM-Universal-Note-Restructuring-Engine]]"
  - "[[Prompt-Engineering-Best-Practices]]"
---

# Prompt-Quality-Assessment-Standard

**Type**: Evaluation Framework  
**Category**: Prompt Engineering & Maintenance

## Overview

A systematic scoring framework for evaluating and improving prompts across four dimensions.

---

## Scoring Dimensions

### 1. Functionality (30 points)

- Clear goal definition
- Comprehensive scenario coverage
- Error and boundary handling

### 2. Effectiveness (40 points)

- Output quality and accuracy
- Consistency across uses
- Efficiency (minimal iteration needed)

### 3. Maintainability (20 points)

- Clear internal structure and documentation
- Rich usage examples
- Parameter explanations

### 4. Reusability (10 points)

- Modular design
- General applicability across contexts

---

## Quality Levels

| Level | Score   | Description                          |
|-------|---------|--------------------------------------|
| **S** | 90-100  | Excellent, effective, and well-validated |
| **A** | 80-89   | Good, reliable, well-documented      |
| **B** | 70-79   | Acceptable, needs minor improvement  |
| **C** | 60-69   | Incomplete, unstable                 |
| **D** | 0-59    | Unusable, requires major rework      |

---

## Evaluation Workflow

### Review Workflow

- Review a prompt when it is added, materially changed, or explicitly selected for cleanup.
- Compare its task and output with nearby prompts before adding another variant.
- Test it on a representative input and record the observed result or user feedback.

---

## Cleanup Triggers

Prompts are considered for archiving when:

- They no longer serve a distinct task or a better alternative clearly supersedes them
- Quality score < 60 with no improvement
- High functional overlap with better alternatives
- High maintenance cost

---

## Related Pages

- [[KM-Universal-Note-Restructuring-Engine]]
- [[Prompt-Engineering-Best-Practices]]
