# Seti 文件图标 · Winc

把 VS Code 默认的 **Seti 文件图标**带到 Winc。Git 更改列表太窄时，即使看不到文件名末尾的 `.spec.ts`，也能通过图标分清实现和测试。

![同一组 Seti 图标在深色与浅色背景上的对照](preview.png)

## 安装

适用于 Winc 0.4.0 及以上版本。按以下任一种方式安装，再启用 **Seti 文件图标（VS Code）**。

- **Git 地址**　在「设置 → 插件 → 添加插件 → 从 Git 地址安装」中输入 `https://github.com/lianliana/winc-vscode-seti`。
- **ZIP 压缩包**　[下载源码 ZIP](https://github.com/lianliana/winc-vscode-seti/archive/refs/heads/main.zip)，在「添加插件 → 选择 ZIP 压缩包」中选中它，无需解压。自行构建的 `Seti.zip` 也可直接安装。

如果安装过旧版 Seti Dark、Seti Light 或 TypeScript Test Icons，请先停用旧版，避免同一个文件匹配到其他插件的规则。

## 怎么看

| 文件 | 看到的图标 |
| --- | --- |
| `cart.service.ts` | 蓝色 TS |
| `cart.service.spec.ts`、`cart.test.ts` | 橙色 TS |
| `app.js`、`app.test.js` | 黄色 JS、橙色 JS |
| `Panel.tsx`、`Panel.spec.tsx` | 蓝色、橙色 React 标志 |
| `vite.config.ts`、`tsconfig.json`、`README.md` | Vite、TypeScript 配置、说明文档各自的图标 |

插件内置 192 个 SVG，覆盖 Git 更改列表、文件树、标签页和搜索结果。直接在 Winc 切换深色或浅色外观即可。两个背景共用一套调过对比度的配色，图标颜色固定，无需切换插件或启动后台程序。

## 匹配规则

Winc 先匹配完整文件名，再匹配最长的复合后缀，最后匹配普通后缀。例如 `vite.config.ts` 使用 Vite 图标，`cart.spec.ts` 使用测试图标，`cart.ts` 使用普通 TS 图标。

完整文件名区分大小写，扩展名不区分大小写。VS Code 中按语言模式和路径匹配的部分规则已转换成常用文件名与后缀。未匹配的文件继续显示 Winc 自带图标。文件夹、工具栏和编辑器配色保持原样。

## 重新从 VS Code 迁移

日常使用只需安装插件，无需安装 VS Code 或 Python。插件无需额外权限，不联网，不运行脚本。它移植的是 Seti，不读取用户设置，也不导入其他第三方图标主题。

仓库中的 `build.py` 供维护者从本机 VS Code 重新提取 Seti 字形和文件关联。使用 Python 3.10 及以上版本和 Winc 命令行，在 macOS 上进入仓库根目录运行以下命令。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install fonttools==4.69.1
.venv/bin/python build.py
```

其他安装路径可通过 `--app` 指定 VS Code 包含 `extensions/theme-seti` 的资源目录，通过 `--winc` 指定 Winc 可执行文件。脚本更新 `plugins/seti` 下的清单和 SVG，再调用 Winc 校验并生成 `Seti.zip`。

## 来源和许可

本社区插件由 [VS Code 内置的 Seti 主题](https://github.com/microsoft/vscode/tree/main/extensions/theme-seti)和 [Jesse Weed 的 Seti UI](https://github.com/jesseweed/seti-ui) 转换而来，采用 [MIT 许可证](LICENSE)。当前图标来自 VS Code 1.151.0。为适配 Winc，转换时居中了字形、调整了配色，并压缩了 Twig 图标的坐标精度。
