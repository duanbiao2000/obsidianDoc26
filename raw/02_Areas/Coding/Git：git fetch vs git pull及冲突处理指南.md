---
type: note
status: active
created: 2026-12-29
updated: 2027-01-01
tags: []
source: ""
---


---

# Git：`git fetch` vs `git pull` 及冲突处理指南

## **核心观点**
- **`git fetch`** 是安全的，只下载远端最新提交到本地的远程跟踪分支（如 `origin/main`），**不会影响工作区**。
- **`git pull`** = `git fetch` + `git merge`，会自动合并到当前分支，容易因本地老旧代码与远端改动冲突而导致问题。

**结论**：**`git fetch` 可以随便用，`git pull` 要谨慎。**

---

## **场景分析：本地老旧 + 远端路径大改**
在这种情况下，关键判断是：**本地老旧文件是否有需要保留的改动？**

### **情况一：本地没有需要保留的改动（最常见）**
直接重置到远端，避免冲突，一步到位：
```bash
git fetch origin
git reset --hard origin/main
git clean -fd          # 删除未被跟踪的残留文件（旧路径遗留文件）
```
- **`reset --hard`**：让本地完全对齐远端，路径改动、文件重命名由 Git 自动处理。
- **`clean -fd`**：清理未被跟踪的文件，避免重复文件。

---

### **情况二：本地有未提交的改动想保留**
先暂存改动，再重置，最后按需恢复：
```bash
git stash push -m "backup before reset"
git fetch origin
git reset --hard origin/main
git stash pop          # 谨慎操作，可能仍有冲突
```
- **`stash`**：将本地改动保存到临时存储区，避免丢失。

---

### **情况三：本地有已提交的改动，想保留历史**
通过合并操作保留本地历史，但可能需要处理冲突：
```bash
git fetch origin
git merge origin/main
# 如果大部分改动想用远端版本：
git checkout --theirs .
git add .
git commit -m "merge remote"
```
- **`checkout --theirs`**：批量选择远端版本解决冲突。

---

## **关于"不同路径下重复文件"的担心**
- **Git 的重命名检测**会自动处理路径迁移，`reset --hard` 或 `merge` 后，旧路径文件会被删除，不会留下重复副本。
- 唯一可能产生重复文件的情况是：**旧文件在本地是未被 Git 跟踪的状态**（如从未 commit 过）。此时可用以下命令清理：
```bash
git clean -fd
```

---

## **建议的操作顺序**
1. **安全下载远端改动**：
   ```bash
   git fetch origin
   ```
2. **查看远端改动情况**：
   ```bash
   git log HEAD..origin/main --oneline   # 查看远端新增提交
   git diff --stat HEAD origin/main      # 查看文件变更规模
   ```
3. **根据实际情况选择对应方案**：
   - 情况一：`reset --hard`
   - 情况二：`stash` + `reset --hard` + `stash pop`
   - 情况三：`merge` + 冲突处理

---

## **总结**
- **`git fetch` 是零风险的操作**，可以随时使用。
- **`git pull` 要谨慎**，尤其是本地代码老旧或远端改动较大时。
- **提前查看远端改动**，避免盲目操作导致冲突。

---

将以上内容保存到 Obsidian 中，方便后续查阅！ 😊