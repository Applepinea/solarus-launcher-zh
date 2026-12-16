# solarus-launcher-zh

Solarus 简体中文汉化版发布仓库，提供 **Android**、**Windows**、**Linux** 与 **macOS** 多平台安装包与汉化补丁。

## 下载使用

前往本仓库的 **[Releases](https://github.com/Applepinea/solarus-launcher-zh/releases)** 页面下载对应平台的安装包：

- **Android**：下载 `.apk` 文件直接安装（基于官方 [`solarus-android`](https://gitlab.com/solarus-games/solarus-android) `dev` 分支自动构建）。
- **Windows**：下载 `solarus-v2.1.4-zh_CN-patch.zip`，解压后覆盖到官方原版 `solarus-v2.1.4-windows-x64` 根目录即可（内含启动器与编辑器重校汉化及字体优化脚本）。
- **Linux**：下载对应版本的 Linux 安装包或翻译补丁（基于官方 [`solarus`](https://gitlab.com/solarus-games/solarus) 源码）。
- **macOS**：下载对应版本的 macOS 安装包（DMG）或翻译补丁（基于官方 [`solarus`](https://gitlab.com/solarus-games/solarus) 源码）。

## 仓库内容

- `patches/0001-Add-Simplified-Chinese-zh-CN-translation-of-the-laun.patch`：Android 启动器简体中文界面翻译（`values-zh-rCN/strings.xml`）。
- `patches/0002-Move-hard-coded-UI-messages-to-string-resources.patch`：提取 Android 端 5 处硬编码提示至字符串资源并补充多语言翻译。
- `.github/workflows/build-apk.yml`：GitHub Actions 自动构建工作流，拉取官方 `solarus-android` 源码、应用补丁并将 `.apk` 自动发布到 Releases。

## 自动构建与发布

推送到 `main` 分支、创建 `v*` 标签（如 `v2.1.4-zh.1`）或在 Actions 页面手动触发工作流，都会自动构建 Android APK 并发布到对应的 GitHub Release。
