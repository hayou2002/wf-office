#!/usr/bin/env python3
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def candidate_oil_slide_dirs() -> list[Path]:
    candidates: list[Path] = []
    configured = os.environ.get("OIL_SLIDE_HOME", "").strip()
    if configured:
        candidates.append(Path(configured))
    home = Path.home()
    candidates.extend(
        [
            home / ".agents" / "skills" / "oil-slide",
            home / ".codex" / "skills" / "oil-slide",
            home / ".config" / "magpie" / "library" / "skills" / "oil-slide",
        ]
    )
    return candidates


def find_oil_slide() -> Path | None:
    for path in candidate_oil_slide_dirs():
        if (path / "SKILL.md").is_file():
            return path
    return None


def python_module(name: str) -> bool:
    return importlib.util.find_spec(name) is not None


def node_version() -> str | None:
    executable = shutil.which("node")
    if not executable:
        return None
    try:
        result = subprocess.run(
            [executable, "-v"],
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    version = result.stdout.strip().lstrip("v")
    return version or None


def find_libreoffice() -> str | None:
    executable = shutil.which("soffice")
    if executable:
        return executable
    candidates = [
        Path(r"C:\Program Files\LibreOffice\program\soffice.exe"),
        Path(r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"),
    ]
    for path in candidates:
        if path.is_file():
            return str(path)
    return None


def build_report() -> dict:
    oil_slide = find_oil_slide()
    deps = {name: python_module(name) for name in ("PIL", "pptx", "playwright")}
    node = node_version()
    node_major = int(node.split(".", 1)[0]) if node and node[0].isdigit() else None
    libreoffice = find_libreoffice()
    warnings: list[str] = []

    if oil_slide is None:
        warnings.append("oil-slide 未找到；先安装 oil-slide 再走 PPT 流程。")
    if not all(deps.values()):
        missing = ", ".join(name for name, ready in deps.items() if not ready)
        warnings.append(f"Python 依赖缺失：{missing}；先安装 Pillow、python-pptx、playwright。")
    if node is None:
        warnings.append("Node.js 未找到；只能使用宿主生图工具或仅提示词模式。")
    elif node_major is None or node_major < 22:
        warnings.append(f"Node.js {node} 低于 22；随附生图脚本可能不可用。")
    if libreoffice is None:
        warnings.append("LibreOffice 未找到；PPTX 只能做结构核验，不能声称视觉核验通过。")

    return {
        "ok": oil_slide is not None and all(deps.values()) and libreoffice is not None,
        "oil_slide": str(oil_slide) if oil_slide else None,
        "python": sys.version.split()[0],
        "python_deps": deps,
        "node": node,
        "node_ok": node_major is not None and node_major >= 22,
        "libreoffice": libreoffice,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check the local environment required by the wf-office PPT lane."
    )
    parser.add_argument("--json", action="store_true", help="Print JSON only.")
    args = parser.parse_args()

    report = build_report()
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("PPT 环境检查")
        print(f"- oil-slide: {report['oil_slide'] or '未找到'}")
        print(f"- Python: {report['python']} {report['python_deps']}")
        print(f"- Node: {report['node'] or '未找到'}")
        print(f"- LibreOffice: {report['libreoffice'] or '未找到'}")
        if report["warnings"]:
            print("- 提醒:")
            for warning in report["warnings"]:
                print(f"  - {warning}")
        else:
            print("- 全部就绪")
        if report["ok"]:
            print("结论：通过（退出码 0：PPT 环境全部就绪）")
        else:
            print(f"结论：命中（退出码 1：{len(report['warnings'])} 项需要处理）")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
