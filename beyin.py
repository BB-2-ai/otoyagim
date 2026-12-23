#!/usr/bin/env python3
"""Proje-local beyin wrapper — .beyin/manifest.json okur, _SISTEM/ çalıştırır."""
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
DISPATCHER = PROJECT_ROOT.parents[1] / "_SISTEM" / "scripts" / "proje_komut_yonlendirici.py"

def main():
    if not DISPATCHER.is_file():
        print(f"❌ Merkezî komut yönlendiricisi yok: {DISPATCHER}", file=sys.stderr)
        return 1
    try:
        result = subprocess.run(
            [sys.executable, str(DISPATCHER), str(PROJECT_ROOT), *sys.argv[1:]],
            check=False,
        )
    except KeyboardInterrupt:
        print("\n⏹️  İptal edildi")
        return 130
    except OSError as error:
        print(f"❌ Komut yönlendiricisi başlatılamadı: {error}", file=sys.stderr)
        return 1
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
