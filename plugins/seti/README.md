# Seti 文件图标（VS Code）

把 VS Code 默认的 Seti 文件图标带到 Winc。打开 Git 更改列表时，即使文件名末尾被截断，也能用蓝色 TS 和橙色 TS 区分实现文件与测试文件。

| 文件 | 图标 |
| --- | --- |
| `cart.service.ts` | 蓝色 TS |
| `cart.service.spec.ts`、`cart.test.ts` | 橙色 TS |
| `app.js`、`app.test.js` | 黄色 JS、橙色 JS |
| `Panel.tsx`、`Panel.spec.tsx` | 蓝色、橙色 React 标志 |
| `tsconfig.json`、`vite.config.ts`、`README.md` | 各自的配置或文档图标 |

## 使用

在 Winc 0.4.0 或更新版本中启用插件，文件树、编辑器标签页、Git 更改和搜索结果就会使用这套图标。若仍看到其他图标，请停用匹配相同文件的图标插件，包括旧版 Seti Dark、Seti Light 和 TypeScript Test Icons。

深色和浅色背景共用一套配色。直接在 Winc 切换外观即可，无需重装或切换插件。Winc 0.4.0 只能为一条规则指定一张 SVG，切换外观时图标颜色保持固定。

## 覆盖范围

插件已将 VS Code 1.151.0 自带 Seti 的字形转换成 192 个 SVG。完整文件名优先，其次匹配最长的复合后缀，最后匹配普通后缀。文件名区分大小写，扩展名不区分大小写。未匹配的文件继续使用 Winc 的图标。

这是文件图标主题，保留 Winc 的文件夹、工具栏和编辑器配色。图标随插件分发，无需安装 VS Code，无需联网、运行外部程序或授予权限。插件不读取本机 VS Code 设置，也不导入第三方图标主题。

## 来源

基于 [Seti UI](https://github.com/jesseweed/seti-ui) 和 [VS Code 内置 Seti 主题](https://github.com/microsoft/vscode/tree/main/extensions/theme-seti)，按 MIT 许可证分发。可在[项目主页](https://github.com/lianliana/winc-vscode-seti)查看预览、转换工具和安装说明。
