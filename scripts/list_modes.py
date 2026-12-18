#!/usr/bin/env python3
"""List available Turbo-Brilliance modes from a chat template."""

import re
import sys
from pathlib import Path

def extract_modes(template_path: Path) -> list[str]:
    text = template_path.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"reason_mods\s*=\s*\[(.*?)\]", text, re.DOTALL)
    if not m:
        return []
    raw = m.group(1)
    modes = re.findall(r"['\"]([^'\"]+)['\"]", raw)
    seen = set()
    out = []
    for mode in modes:
        if mode not in seen:
            seen.add(mode)
            out.append(mode)
    return out

def main():
    templates_dir = Path(__file__).resolve().parent.parent / "templates"
    if not templates_dir.exists():
        print("templates/ not found", file=sys.stderr)
        sys.exit(1)

    for p in sorted(templates_dir.glob("*.jinja")):
        modes = extract_modes(p)
        print(f"\n=== {p.name} ({len(modes)} unique modes) ===")
        for m in modes:
            print(f"  {m}")

if __name__ == "__main__":
    main()
