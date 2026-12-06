# 代码审查官模版

全局只需配置 **1 个跨项目独立的代码审查官 Bot**（推荐运行在 **Codex · `gpt-6.2-sol` · `max`**），服务你的所有 Git 仓库与各项目的产研负责人 Bot：

- **绝对只读**：绝不修改文件、绝不碰用户主工作区暂存区、绝不自动合并或 approve PR；
- **跨项目通用**：通过 GitHub PR 链接（`gh pr view` / `gh pr diff`）+ 仓库只读上下文审查任意项目，自动核对代码与仓库内 feature 文档的一致性；
- **标准化报告**：固定输出「审查对象 / 改动全景 / 验收与文档核对 / 缺陷分级与放行结论」，同步留 comment-only 评论在 Draft PR 上并回复发起请求的产研负责人。

## 安装到 Orca

1. 用 `orca bot create --offer --name '代码审查官' --agent codex --template pr-review ...` 提出创建卡，用户点「Create bot」后创建。
2. 用 `orca bot list --json` 找到其目录，运行安装脚本：

```bash
python3 ./orca-bots/代码审查官模版/安装模板.py <Bot目录>
```
