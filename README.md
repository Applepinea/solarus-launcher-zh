# salorus-android-zh

基于官方 [solarus-android](https://gitlab.com/solarus-games/solarus-android)（`dev` 分支）的简体中文汉化自动构建仓库。

## 包含的文件
- `patches/0001-Add-Simplified-Chinese-zh-CN-translation-of-the-laun.patch`：新增 `values-zh-rCN/strings.xml`（151 条界面文本简体中文翻译）。
- `patches/0002-Move-hard-coded-UI-messages-to-string-resources.patch`：将 5 处硬编码英文提示提取到字符串资源并补充多语言翻译。
- `workflow-templates/build-apk.yml`：GitHub Actions 自动构建工作流模板。

## 启用自动构建并获取 APK
由于 GitHub 第三方授权令牌默认不带 `workflow` 权限，无法直接写入 `.github/workflows/` 目录，你只需在网页端一步启用：
1. 在本仓库中点击 **Add file -> Create new file**，路径填 `.github/workflows/build-apk.yml`。
2. 将 `workflow-templates/build-apk.yml` 的内容复制粘贴进去并提交（Commit）。
3. 提交后会自动触发 **Actions -> Build Solarus Android (zh-CN) APK**。
4. 构建完成后，在运行记录页底部的 **Artifacts** 中下载 `solarus-android-zh-debug-apk` 解压即可安装。
