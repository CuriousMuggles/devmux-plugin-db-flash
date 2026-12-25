# 插件开发约定

- 本仓是 DevMux 官方插件 `db-flash` 的独立仓库；宿主 SDK 与打包/发布工具在主仓 `DevMux`。
- 规则入口：位于 repo 工作区时先读工作区根 `AGENTS.md`，再读本文件；改代码前 `repo start codex/<任务> plugins/db-flash` 或 `git switch -c codex/<任务>`，不直接提交 detached HEAD。
- 插件运行期只允许依赖 Python 标准库、`plugin_sdk`、本仓模块与已登记的第三方依赖（`usb`、`crcmod`）；禁止导入主仓内部模块（`windows_executor`、`pty_host` 等）；`db_flash_preview.py` 作为开发预览工具可经 `DEVMUX_MAIN_ROOT` 引用主仓 `plugin_assets`。
- 单仓自足：`python tools/dev.py bootstrap` 按 `devmux.json` 把锁定主仓拉到 `.deps/DevMux`，之后统一走 `python tools/dev.py ci`（check + pack + test），测试入口为 `tests/run_all.py`；跨仓联调可设置 `DEVMUX_MAIN_ROOT`。
- `db_download_host.py` 与主仓副本保持一致；不把 `build/`、`dist/`、`.deps/`、`.agent-runtime/` 录入仓库。
- 修改 `manifest.json` 需同步递增 `version` 并在提交说明写明。
- 基线与发布：本仓提交后由 `devmux-manifest` 更新 `<project revision>` 并打发布 tag；不要在本仓或主仓手改 manifest/lock。
- 文档：`README.md`、`AGENTS.md` 随本仓维护；引用主仓文档写文字路径，不写跨仓相对链接。
- 提交前展示完整 message 并取得明确确认，首行格式 `NEW/FIX/ENH：简单内容`。
