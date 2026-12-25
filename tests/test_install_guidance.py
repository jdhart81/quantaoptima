"""The PyPI name `quantaoptima` is not ours, so nothing here may tell people to install it."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BARE_INSTALL = re.compile(r"pip3? install (?:-U |--upgrade )?['\"]?quantaoptima(?![\w.-]*\.whl)")
SUFFIXES = {".md", ".sh", ".py", ".txt", ".html", ".toml"}
# AGENTS.md and the changelog name the command only to forbid it; this file defines it.
EXEMPT = {"AGENTS.md", "CHANGELOG.md", "tests/test_install_guidance.py"}


def test_no_bare_pypi_install_instruction():
    hits = []
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if not path.is_file() or path.suffix not in SUFFIXES or rel.as_posix() in EXEMPT:
            continue
        if any(part.startswith(".") or part in {"build", "dist", "venv"} for part in rel.parts):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if BARE_INSTALL.search(line):
                hits.append(f"{rel}:{number}")
    assert not hits, f"bare PyPI install instructions: {hits}"


def test_the_pattern_catches_the_command():
    assert BARE_INSTALL.search("pip install quantaoptima")
    assert BARE_INSTALL.search("pip install quantaoptima[benchmarks]")
    assert not BARE_INSTALL.search("pip install https://example.com/quantaoptima-0.4.0-py3-none-any.whl")
