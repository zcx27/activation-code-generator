# 激活码生成器 - Android APK 构建指南

## 快速上手（用 GitHub Actions 自动打包）

### 第1步：上传到 GitHub

```bash
# 在 GitHub 上新建一个仓库（例如 activation-code-generator）
# 然后在本地执行：
cd D:\tmp\激活码生成器_APK项目
git init
git add .
git commit -m "init"
git remote add origin https://github.com/你的用户名/activation-code-generator.git
git push -u origin main
```

### 第2步：自动构建

1. 打开仓库页面 → 点 **Actions** 标签
2. 左侧点 **Build APK**
3. 点 **Run workflow** → 点绿色的 **Run workflow** 按钮
4. 等几分钟（第一次比较慢，要下载 Android SDK）
5. 构建完成后，点进这个 workflow，底部有 **激活码生成器-APK** 下载链接

### 第3步：安装到手机

- 下载的 `.apk` 文件传到手机
- 手机打开「允许安装未知来源应用」
- 点击安装即可

## 本地构建（如果你有 Linux 环境）

```bash
cd 激活码生成器_APK项目
buildozer android debug
# APK 生成在 bin/ 目录下
```

## 私钥说明

当前密钥：`KUCOOL_CLEANER_2026_V6`

如需修改，同步改两个地方：
1. `main.py` 中的 `PRIVATE_KEY`
2. 桌面版 `activation_generator_gui.py` 中的 `PRIVATE_KEY`
