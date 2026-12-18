#!/usr/bin/env python3
"""
Minimal illustrative server for Turbo-Brilliance modes.
This is a sketch – expand into a full MCP server as needed.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
MODES_MD = ROOT / "references" / "modes.md"

def list_modes() -> list[str]:
    primary = TEMPLATES / "chat_template.jinja"
    if not primary.exists():
        return []
    text = primary.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"reason_mods\s*=\s*\[(.*?)\]", text, re.DOTALL)
    if not m:
        return []
    modes = re.findall(r"['\"]([^'\"]+)['\"]", m.group(1))
    seen = set()
    out = []
    for mode in modes:
        if mode not in seen:
            seen.add(mode)
            out.append(mode)
    return out

def get_help_text() -> str:
    if MODES_MD.exists():
        return MODES_MD.read_text(encoding="utf-8")
    return "See templates/ and original DavidAU model cards."

if __name__ == "__main__":
    print("Available modes:")
    for m in list_modes():
        print(f"  - {m}")
    print("\n--- modes.md preview ---")
    print(get_help_text()[:1500])
