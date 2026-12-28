"""Desktop entry point alias so `python main.py` and `python run_app.py` both work."""

from __future__ import annotations

from run_app import main

if __name__ == "__main__":
    raise SystemExit(main())
