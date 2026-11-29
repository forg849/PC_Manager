from __future__ import annotations

import sys
from pathlib import Path

if __package__ in (None, ""):
    project_root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(project_root))

from PC_Manager.ui.main_window import run


if __name__ == "__main__":
    raise SystemExit(run())
