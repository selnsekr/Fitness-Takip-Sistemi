"""Fitness Takip Sistemi — masaüstü GUI giriş noktası.

Çalıştırmak için:
    python main.py
"""

from __future__ import annotations
import sys

from fitness.arayuz_gui import FitnessUygulamasi


def main() -> int:
    try:
        FitnessUygulamasi().mainloop()
    except KeyboardInterrupt:
        return 130
    except Exception:
        import traceback
        traceback.print_exc()
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
