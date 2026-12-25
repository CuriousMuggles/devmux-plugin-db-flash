# db-flash

DevMux 官方插件：DB 固化包识别、烧写计划与后台执行。独立 Git 仓库，宿主 SDK 与打包工具由主仓提供。

## 单仓开发与 CI

只克隆本仓即可编译与跑测试，`tools/dev.py` 会按 `devmux.json` 把主仓依赖拉到 `.deps/DevMux`：

```powershell
python tools/dev.py bootstrap
python -m pip install -r .deps/DevMux/requirements.txt
python tools/dev.py check          # 校验 manifest
python tools/dev.py pack           # 生成 dist/db-flash.dmp
python tools/dev.py test           # 运行 tests/run_all.py
python tools/dev.py ci             # check + pack + test
```

- `tests/test_db_flash_app_ui.py` 为历史主应用集成入口，在主仓基线 `v3.3.5-plugin.1` 上已存在等待页面超时失败，暂未纳入 `tests/run_all.py`。
- 主仓 revision 默认跟随 `devmux.json` 的 `master`，可用 `DEVMUX_HOST_REVISION` 固定；跨仓联调可设置 `DEVMUX_MAIN_ROOT`。
- 预览工具 `db_flash_preview.py` 通过 `DEVMUX_MAIN_ROOT`（或工作区同级 `DevMux`）定位主仓 `plugin_assets`。

## 目录

- `db_flash.py`、`db_flash_extension.py`、`index.html`、`db-flash.js`、`db-flash.css`：插件主体
- `db_flash_preview.py`：独立预览页（开发工具）
- `db_download_host.py`：旧下载脚本辅助进程（与主仓副本保持一致）
- `tests/`：插件测试与 `run_all.py` 入口
- `manifest.json`：插件清单（版本 1.0.4）
