# Orca Bot 极简团队模板

面向多项目并行协作的轻量 Orca Bot 团队模板，采用 **「每项目 1 个产研负责人 + 全局 1 个跨项目代码审查官 + GitHub Draft PR」** 架构：日常问答与排障直接在对话完成；正式交付在独立任务 worktree 中闭环推进并冻结为 Draft PR，由跨项目独立的审查 Bot 核验后交给主人拍板合并。

## 目录结构

- [`产研负责人模版/`](产研负责人模版/README.md)：项目级主控 Bot 模板，包含 `SOUL.md`、`crew.roles.json` 与 `安装模板.py`。
- [`代码审查官模版/`](代码审查官模版/README.md)：全局只读 PR 审查 Bot 模板，包含 `SOUL.md` 与 `安装模板.py`。

## 推荐模型与角色分工

### 顶层 Bot

| Bot | 部署粒度 | 推荐 Agent 与模型 | 职责定位 |
|---|---|---|---|
| `<项目名>-产研负责人` | 每项目 1 个 | Antigravity · `gemini-4-neon`（次选 Claude Code · `deepseek-flash[1m]`） | 产品方案共创、只读查代码与排障、一需求一 Item、worktree 槽位复用、直派子角色并交付 Draft PR |
| `代码审查官` | 全局 1 个 | Codex · `gpt-6.2-sol`（推理 `max`） | 跨项目独立 PR 审查，只读核对 `gh pr diff`、feature 文档与测试证据，输出 4 段式报告并留 comment-only 评论 |

### 产研负责人直派子角色（`crew.roles.json`）

| 角色 | Agent 与模型 | 推理档位 | 权限边界 | 职责 |
|---|---|---|---|---|
| `explorer` | Claude Code · `deepseek-flash[1m]` | `max` | 只读 | 代码探索、feature 文档查找与排障定位 |
| `architect` | Antigravity · `gemini-4-neon` | `xhigh` | 只读 | 架构边界、接口契约与交互方案设计 |
| `executor` | Claude Code · `deepseek-flash[1m]` | `max` | 任务 worktree 写入 | 编写/更新 feature 文档、代码实现、补测试与完整验证 |

## 协作红线

- **绝不碰主工作区与暂存区**：主仓库仅用于只读查询，所有编辑、测试和 Git 提交必须在独立的任务 worktree（如 `slot-*`）内完成。
- **绝不自动合入或越权批准**：不自动执行 `gh pr merge`、`gh pr close`、强推或直推 `main`；审查官仅使用 `gh pr review --comment` 留言，最终合并权永远属于用户。
- **只审查冻结版本**：不设内部 `reviewer` 自审，变更必须推送为 Draft PR 并附带精确 `HEAD SHA` 后交由 `代码审查官` 独立核验。

## 快速安装

先通过 `orca bot list --json` 与 `orca repo list --json` 确认目标 Bot 目录、Orca 仓库选择器与 GitHub 仓库名，然后在仓库根目录执行：

```bash
# 1. 安装全局跨项目代码审查官（只需安装一次）
python3 ./orca-bots/代码审查官模版/安装模板.py <审查官Bot目录>

# 2. 为指定项目安装产研负责人
python3 ./orca-bots/产研负责人模版/安装模板.py <产研负责人Bot目录> \
  --project '<项目名>' \
  --repo '<本机仓库路径>' \
  --repo-selector 'id:<Orca仓库ID>' \
  --github '<owner/repo>' \
  --reviewer '代码审查官'
```

更多说明与参数细节见 [`产研负责人模版/README.md`](产研负责人模版/README.md) 与 [`代码审查官模版/README.md`](代码审查官模版/README.md)。
