#!/usr/bin/env python3
"""将「代码审查官模版」安装到指定的 Orca Bot 目录。"""

import argparse
import json
import re
from datetime import datetime
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="给 Orca Bot 安装跨项目代码审查官模版。")
    parser.add_argument("bot_dir", type=Path, help="含 bot.json 的 Orca Bot 目录")
    args = parser.parse_args()

    bot_dir = args.bot_dir.expanduser().resolve()
    try:
        bot = json.loads((bot_dir / "bot.json").read_text(encoding="utf-8"))
        name = bot["name"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(f"无法读取 Bot 配置：{error}")
    if not isinstance(name, str) or not name.strip():
        parser.error("bot.json 里没有有效的 Bot 名称。")

    template_dir = Path(__file__).resolve().parent
    soul = (template_dir / "SOUL.md").read_text(encoding="utf-8")
    soul = re.sub(r"\[审查 Bot 名称\]", name, soul)

    soul_path = bot_dir / "SOUL.md"
    if soul_path.exists():
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup = bot_dir / f"SOUL.backup-{stamp}.md"
        backup.write_bytes(soul_path.read_bytes())
        print(f"已备份原 SOUL.md -> {backup}")

    soul_path.write_text(soul, encoding="utf-8")
    print(f"已为 {name} 安装跨项目代码审查官模版（SOUL.md）。")


if __name__ == "__main__":
    main()
