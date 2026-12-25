#!/usr/bin/env python3
"""USB 继电器插件测试入口：python tests/run_all.py（需 DEVMUX_MAIN_ROOT 指向主仓根）。"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / 'tests'
for entry in (str(ROOT), str(TESTS)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

import test_usb_relay  # noqa: E402


def main():
    ok = test_usb_relay.run()
    print(f'  -> {"PASS" if ok else "FAIL"}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
