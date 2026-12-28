# Seti File Icons (VS Code)

Bring VS Code’s default Seti file icons to Winc. Orange test icons stand out beside implementation files even when a narrow Git changes panel cuts off the end of a filename.

| File | Icon |
| --- | --- |
| `cart.service.ts` | Blue TS |
| `cart.service.spec.ts`, `cart.test.ts` | Orange TS |
| `app.js`, `app.test.js` | Yellow JS and orange JS |
| `Panel.tsx`, `Panel.spec.tsx` | Blue and orange React marks |
| `tsconfig.json`, `vite.config.ts`, `README.md` | Dedicated configuration and documentation icons |

## Use

Enable the plugin in Winc 0.4.0 or later. Look in the file tree, editor tabs, Git changes and search results. If another plugin already handles the same file names, disable it first. This includes older Seti Dark, Seti Light and TypeScript Test Icons packages.

Switch between light and dark appearances directly in Winc. The same palette stays visible on both backgrounds. Winc 0.4.0 takes one SVG per rule, so the installed icons keep their colors when you change appearance.

## Coverage

The plugin ships 192 SVGs converted from the Seti glyphs bundled with VS Code 1.151.0. An exact filename wins over the longest compound extension, which wins over a simple extension. Filenames are case-sensitive. Extensions are case-insensitive. Unmatched files retain Winc’s icons.

Folder icons, workbench controls and editor colors stay unchanged. The plugin runs no commands, needs no permissions and works offline without VS Code installed. It does not read your VS Code settings or import third-party icon themes.

## Credits

Based on [Seti UI](https://github.com/jesseweed/seti-ui) and the [VS Code Seti theme](https://github.com/microsoft/vscode/tree/main/extensions/theme-seti), distributed under MIT. Visit the [project](https://github.com/lianliana/winc-vscode-seti) for a preview, the conversion tool and installation instructions.
