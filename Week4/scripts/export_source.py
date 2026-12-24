#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import hashlib
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "Week4_SOURCE_CODE.md"

INCLUDE_DIRS = ["scripts", "data", "results"]
INCLUDE_ROOT_FILES = ["CMakeLists.txt", "package.xml", "README.md"]

EXTENSIONS = {
    ".py", ".json", ".csv", ".yaml", ".yml",
    ".xml", ".txt", ".sh"
}

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def read_text(path):
    return path.read_text(encoding="utf-8")

def main():
    files = []

    for folder in INCLUDE_DIRS:
        directory = ROOT / folder
        if directory.exists():
            for path in directory.rglob("*"):
                if path.is_file() and path.suffix.lower() in EXTENSIONS:
                    files.append(path)

    for name in INCLUDE_ROOT_FILES:
        path = ROOT / name
        if path.is_file():
            files.append(path)

    files = sorted(set(files), key=lambda p: str(p.relative_to(ROOT)))

    lines = [
        "# Week 4 — Source Code and Data Archive",
        "",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "本文件由 scripts/export_source.py 自动生成。",
        "用于集中审查 Week 4 实验源码、输入数据和计算结果。",
        "",
        "## 1. Directory Structure",
        "",
        "```text",
        "Week4/",
    ]

    for path in files:
        lines.append("  " + str(path.relative_to(ROOT)))

    image_dir = ROOT / "images"
    if image_dir.exists():
        for path in sorted(image_dir.rglob("*")):
            if path.is_file():
                lines.append("  " + str(path.relative_to(ROOT)))

    lines += [
        "```",
        "",
        "## 2. File Inventory and SHA-256",
        "",
        "| File | Size (bytes) | SHA-256 |",
        "|---|---:|---|",
    ]

    for path in files:
        lines.append(
            f"| `{path.relative_to(ROOT)}` "
            f"| {path.stat().st_size} "
            f"| `{sha256(path)}` |"
        )

    lines += ["", "## 3. Source Code and Data", ""]

    for path in files:
        relative = path.relative_to(ROOT)
        content = read_text(path)

        if path.suffix == ".py":
            language = "python"
        elif path.suffix == ".json":
            language = "json"
        elif path.suffix == ".csv":
            language = "csv"
        elif path.suffix in (".yaml", ".yml"):
            language = "yaml"
        elif path.suffix == ".xml":
            language = "xml"
        elif path.suffix == ".sh":
            language = "bash"
        else:
            language = "text"

        lines += [
            f"### {relative}",
            "",
            f"```{language}",
            content.rstrip(),
            "```",
            "",
        ]

    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("=" * 60)
    print("Week 4 Source Extraction Completed")
    print("=" * 60)
    print("Files extracted:", len(files))
    print("Output:", OUTPUT)
    print("Size:", OUTPUT.stat().st_size, "bytes")

if __name__ == "__main__":
    main()
