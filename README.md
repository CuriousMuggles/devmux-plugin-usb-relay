# usb-relay

DevMux 官方插件：USB 继电器控制与诊断。独立 Git 仓库，宿主 SDK 与打包工具由主仓提供。

## 单仓开发与 CI

只克隆本仓即可编译与跑测试，`tools/dev.py` 会按 `devmux.json` 把主仓依赖拉到 `.deps/DevMux`：

```powershell
python tools/dev.py bootstrap
python -m pip install -r .deps/DevMux/requirements.txt
python tools/dev.py check          # 校验 manifest 与 pack 声明
python tools/dev.py pack           # 生成 dist/usb-relay.dmp
python tools/dev.py test           # 运行 tests/run_all.py
python tools/dev.py ci             # check + pack + test
```

- 主仓 revision 默认跟随 `devmux.json` 的 `master`，可用环境变量 `DEVMUX_HOST_REVISION` 固定到 tag/提交。
- 跨仓联调或工作区模式可设置 `DEVMUX_MAIN_ROOT` 复用已有主仓目录。
- 打包前构建 `tools/build_native.py` 需要 .NET Framework 4 的 x86 `csc.exe`，生成 `native/RelayProbe.exe` 与 `native/usb_relay_device.dll` 到 `.dmp`。

## 目录

- `usb_relay.py`：继电器服务与设备操作
- `native/RelayProbe.cs`、`tools/build_native.py`：x86 读取程序源码与构建脚本
- `vendor/`：上游 DLL 与源码快照
- `tests/`：插件测试与 `run_all.py` 入口
- `manifest.json`：插件清单（版本 1.0.2）与 `pack` 声明
