#!/usr/bin/env python3
"""Run the upstream renderer with a stable root and native lxml when available."""
from __future__ import annotations

import os
import runpy
import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    os.environ.setdefault("NRS_ROOT", str(root))
    sys.path.insert(0, str(root / "scripts"))

    try:
        import lxml.etree  # noqa: F401
    except Exception as exc:
        if os.name != "nt":
            raise SystemExit(
                "[fatal] native lxml is unavailable. Install it with "
                "`python3 -m pip install lxml`, then rerun "
                "scripts/run_review_renderer.py."
            ) from exc

    renderer = root / "scripts" / "render_review_docx.py"
    sys.argv = [str(renderer), *sys.argv[1:]]
    runpy.run_path(str(renderer), run_name="__main__")


if __name__ == "__main__":
    main()
