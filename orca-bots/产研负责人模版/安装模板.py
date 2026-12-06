#!/usr/bin/env python3
"""将「产研负责人模版」安装到指定的 Orca Bot 目录。"""

import argparse
import json
import re
from datetime import datetime
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="给 Orca Bot 安装产研负责人模版。")
    parser.add_argument("bot_dir", type=Path, help="含 bot.json 的 Orca Bot 目录")
    parser.add_argument("--project", required=True, help="项目名")
    parser.add_argument("--repo", required=True, help="本机默认主仓库路径")
    parser.add_argument("--repo-selector", required=True, help="Orca 仓库选择器，如 id:<uuid>")
    parser.add_argument("--github", required=True, help="GitHub 仓库，如 owner/repo")
    parser.add_argument("--reviewer", default="代码审查官", help="跨项目独立审查 Bot 名称")
    parser.add_argument("--force", action="store_true", help="覆盖已有配置（会自动备份旧文件）")
    args = parser.parse_args()

    bot_dir = args.bot_dir.expanduser().resolve()
    repo = Path(args.repo).expanduser().resolve()
    if not repo.is_dir():
        parser.error(f"仓库目录不存在：{repo}")

    try:
        bot = json.loads((bot_dir / "bot.json").read_text(encoding="utf-8"))
        name = bot["name"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(f"无法读取 Bot 配置：{error}")
    if not isinstance(name, str) or not name.strip():
        parser.error("bot.json 里没有有效的 Bot 名称。")

    soul_path = bot_dir / "SOUL.md"
    roles_path = bot_dir / "crew.roles.json"
    if roles_path.exists() and not args.force:
        parser.error("此 Bot 已有 crew.roles.json，若确认覆盖请加 --force。")

    template_dir = Path(__file__).resolve().parent
    soul = (template_dir / "SOUL.md").read_text(encoding="utf-8")
    roles = (template_dir / "crew.roles.json").read_text(encoding="utf-8")
    json.loads(roles)

    fields = {
        "产研负责人名称": name,
        "项目名称": args.project,
        "仓库路径": str(repo),
        "仓库选择器": args.repo_selector,
        "GitHub 仓库": args.github,
        "审查 Bot 名称": args.reviewer,
    }
    soul = re.sub(r"\[([^\[\]]+)\]", lambda m: fields.get(m[1], m[0]), soul)

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    if soul_path.exists():
        backup = bot_dir / f"SOUL.backup-{stamp}.md"
        backup.write_bytes(soul_path.read_bytes())
        print(f"已备份原 SOUL.md -> {backup}")
    if roles_path.exists():
        backup_roles = bot_dir / f"crew.roles.backup-{stamp}.json"
        backup_roles.write_bytes(roles_path.read_bytes())
        print(f"已备份原 crew.roles.json -> {backup_roles}")

    roles_path.write_text(roles, encoding="utf-8")
    soul_path.write_text(soul, encoding="utf-8")
    print(f"已为 {name} 安装产研负责人模版（SOUL.md + crew.roles.json）。")


if __name__ == "__main__":
    main()
