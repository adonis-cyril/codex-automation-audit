#!/usr/bin/env python3
"""Check or install the audit skill from the worktree or a Git revision."""

from __future__ import annotations

import argparse
import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FILES = ("SKILL.md", "agents/openai.yaml")


def source_bytes(relative: str, revision: str | None) -> bytes:
    if revision is None:
        return (ROOT / relative).read_bytes()
    return subprocess.check_output(["git", "show", f"{revision}:{relative}"], cwd=ROOT)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="write the selected version")
    parser.add_argument("--revision", help="Git tag, branch, or commit to install")
    args = parser.parse_args()

    codex_root = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).expanduser()
    target_root = codex_root / "skills" / "codex-automation-audit"
    changed: list[str] = []

    for relative in FILES:
        wanted = source_bytes(relative, args.revision)
        target = target_root / relative
        current = target.read_bytes() if target.is_file() else None
        if current == wanted:
            print(f"MATCH {target}")
            continue
        changed.append(relative)
        if args.apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(wanted)
            print(f"WROTE {target}")
        else:
            print(f"DIFF {target}")

    if changed and not args.apply:
        print("Run again with --apply to sync these files.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
