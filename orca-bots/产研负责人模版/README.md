# 产研负责人模版

每个项目只需配置 **1 个产研负责人 Bot**，作为既懂产品又懂代码的“项目老司机”：

- **日常对话**：聊产品需求、定验收条件、随时只读查代码与排 Bug（绝不碰用户主工作区和暂存区）；Bot 本体推荐运行在 **Antigravity · `gemini-4-neon`**（次选 Claude Code · `deepseek-flash[1m]`），避免与代码审查官争抢 Codex 额度；
- **并行交付**：每张正式需求只建 1 个 Item、复用空闲 worktree 槽位（`slot-*`）、按需直派 3 个零重叠执行角色（`explorer / architect / executor`）、统一落成 **GitHub Draft PR**；
- **独立审查**：不设内部 `reviewer`，Draft PR 冻结后统一交由跨项目全局 **`代码审查官`** Bot（Codex · `gpt-6.2-sol`）独立审查。

## 默认角色模型配置

| 角色 | Agent 与模型 | 推理档位 | 职责与权限边界 |
|---|---|---|---|
| `explorer` | Claude Code · `deepseek-flash[1m]` | `max` | 代码探索与排障（只读） |
| `architect` | Antigravity · `gemini-4-neon` | `xhigh` | 架构与交互设计（只读） |
| `executor` | Claude Code · `deepseek-flash[1m]` | `max` | feature 文档、代码实现、补测试与完整验证（任务 worktree 内写入） |

## 安装到新项目 Bot

1. 用 `orca bot create --offer` 提出新 Bot（例如 `<项目名>-产研负责人`），用户点「Create bot」创建。
2. 用 `orca bot list --json` 和 `orca repo list --json` 核对目标 Bot 目录、Orca 仓库选择器与 GitHub 仓库名。
3. 在仓库根目录运行安装脚本（`<Bot目录>` 可通过 `orca bot list --json` 获取）：

```bash
python3 ./orca-bots/产研负责人模版/安装模板.py <Bot目录> \
  --project '<项目名>' \
  --repo '<本机仓库路径>' \
  --repo-selector 'id:<Orca仓库ID>' \
  --github '<owner/repo>' \
  --reviewer '代码审查官'
```
