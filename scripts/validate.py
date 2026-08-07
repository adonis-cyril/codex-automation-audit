#!/usr/bin/env python3
"""Validate the public audit skill with no third-party packages."""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    raise AssertionError(message)


def require(text: str, phrases: list[str], label: str) -> None:
    lowered = text.lower()
    for phrase in phrases:
        if phrase.lower() not in lowered:
            fail(f"{label} is missing: {phrase}")


def read(path: Path) -> str:
    if not path.is_file():
        fail(f"Missing file: {path}")
    return path.read_text(encoding="utf-8")


def validate_skill(path: Path) -> None:
    text = read(path)
    if not text.startswith("---\n"):
        fail(f"{path} has no frontmatter")
    require(
        text,
        [
            "name: codex-automation-audit",
            "previous seven complete days",
            "read-only",
            "approve all",
            "patch only",
            "do not read private lead rows",
            "never send an external message",
            "existing rule checked",
            "change type: delete",
            "safety test",
            "rollback",
        ],
        str(path),
    )
    match = re.search(
        r"## Recommendation bar\n(?P<body>.*?)(?=\n## )", text, re.DOTALL | re.IGNORECASE
    )
    if not match:
        fail(f"{path} has no Recommendation bar section")
    body = match.group("body").lower()
    order = [body.find("1. delete"), body.find("2. simplify"), body.find("3. replace"), body.find("4. add")]
    if -1 in order or order != sorted(order):
        fail(f"{path} does not use Delete, Simplify, Replace, Add in order")


def validate_automation(path: Path) -> None:
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    prompt = data.get("prompt", "")
    require(
        prompt,
        [
            "codex-automation-audit",
            "previous seven complete days",
            "read-only and recommendation-only",
            "approve all",
            "patch only approved",
        ],
        str(path),
    )
    for duplicated_rule in ("Change type: Delete", "portrait-quality", "Safety test"):
        if duplicated_rule.lower() in prompt.lower():
            fail(f"{path} duplicates skill-owned rule: {duplicated_rule}")


def validate_repo() -> None:
    required = [
        "README.md",
        "SKILL.md",
        "agents/openai.yaml",
        "automation/PROMPT.md",
        "automation/automation.example.toml",
        "examples/sample-report.md",
        "tests/reduction-cases.md",
        "scripts/sync_local.py",
    ]
    for relative in required:
        read(ROOT / relative)

    sample = read(ROOT / "examples/sample-report.md")
    require(
        sample,
        ["Existing rule checked:", "Change type: Delete", "Safety test:", "Roll back"],
        "sample report",
    )

    cases = read(ROOT / "tests/reduction-cases.md")
    require(cases, ["Case 1", "Case 2", "Case 3", "Case 4"], "reduction cases")

    readme = read(ROOT / "README.md")
    for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", readme):
        if "://" not in target and not (ROOT / target).is_file():
            fail(f"README link is broken: {target}")

    text_suffixes = {".md", ".py", ".toml", ".txt", ".yaml", ".yml"}
    files = [
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and "__pycache__" not in path.parts
        and (path.suffix in text_suffixes or path.name in {"LICENSE", ".gitignore"})
    ]
    public_text = "\n".join(read(path) for path in files)
    private_patterns = [
        "/" + "Users/",
        "abdullah" + "sarkar",
        "adonisautomates" + ".com",
        "Vibecoding" + " Work",
        r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
        r"local-[a-f0-9]{12,}",
        r"019[a-f0-9-]{20,}",
    ]
    secret_patterns = [
        r"\bsk-[A-Za-z0-9_-]{20,}\b",
        r"\bgh[opusr]_[A-Za-z0-9]{20,}\b",
        r"\bgithub_pat_[A-Za-z0-9_]{20,}\b",
        r"\bAKIA[0-9A-Z]{16}\b",
        r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY",
        r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b",
    ]
    for pattern in private_patterns + secret_patterns:
        if re.search(pattern, public_text, re.IGNORECASE):
            fail(f"Public package matched blocked pattern: {pattern}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill", action="append", type=Path, default=[])
    parser.add_argument("--automation", action="append", type=Path, default=[])
    args = parser.parse_args()

    validate_repo()
    validate_skill(ROOT / "SKILL.md")
    validate_automation(ROOT / "automation/automation.example.toml")
    for path in args.skill:
        validate_skill(path.expanduser().resolve())
    for path in args.automation:
        validate_automation(path.expanduser().resolve())

    print("Audit contract: PASS")
    print("Reduction order: PASS")
    print("Rollback contract: PASS")
    print("Public privacy scan: CLEAR")
    print("Public secret scan: CLEAR")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, OSError, tomllib.TOMLDecodeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
