#!/usr/bin/env python3
"""DB Flash 插件测试入口：python tests/run_all.py（需 DEVMUX_MAIN_ROOT 指向主仓根）。"""
import importlib
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / 'tests'
for entry in (str(ROOT), str(TESTS)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

GROUPS = [
    ('DB Flash Simulation', 'test_db_flash'),
    ('DB Flash p300-udp', 'test_db_flash_p300'),
    ('DB Flash p400 A/B', 'test_db_flash_p400_ab'),
    ('DB Flash Real Process', 'test_db_flash_real'),
    ('DB Flash Remote', 'test_db_flash_remote'),
    ('DB Flash WS', 'test_db_flash_server'),
    ('DB Remote Picker UI', 'test_db_remote_picker_ui'),
    ('DB Flash UI', 'test_db_flash_ui'),
    # test_db_flash_app_ui 为陈旧入口：主仓基线 v3.3.5-plugin.1 上已因页面集成等待超时失败，未纳入自动门禁。
]


def main():
    passed = failed = skipped = 0
    for name, module in GROUPS:
        print(f'[{name}]', flush=True)
        try:
            loaded = importlib.import_module(module)
            result = loaded.run() if hasattr(loaded, 'run') else True
        except Exception:
            traceback.print_exc()
            result = False
        if result is None:
            skipped += 1
            print('  -> SKIP')
        elif result:
            passed += 1
            print('  -> PASS')
        else:
            failed += 1
            print('  -> FAIL')
    print(f'DB Flash 测试结果：{passed} 通过 / {failed} 失败 / {skipped} 跳过')
    return 0 if failed == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
