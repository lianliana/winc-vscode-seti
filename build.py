"""Build Winc 0.4 file icon plugins from the installed VS Code Seti theme."""

import json
import subprocess
from argparse import ArgumentParser
from collections import defaultdict
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont


HERE = Path(__file__).resolve().parent
PLUGIN = HERE / "plugins/seti"

# Keep the hues recognizable while meeting 3:1 against #1e1e1e and #fafafa.
BALANCED = {
    "#519aba": "#5093b3", "#e37933": "#d56f2e", "#8dc149": "#6b9942",
    "#cbcb41": "#919127", "#d4d7d6": "#80898a", "#4d5a5e": "#64747b",
    "#41535b": "#62747e", "#cccccc": "#798383",
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def associations(theme, languages):
    # Seti filename and extension rules take precedence over language detection.
    ext = dict(theme["fileExtensions"])
    names = dict(theme["fileNames"])
    by_id = theme["languageIds"]
    for lang in languages:
        icon = by_id.get(lang["id"], theme["file"])
        for suffix in lang.get("extensions", []):
            if "*" not in suffix and "?" not in suffix:
                ext.setdefault(suffix.removeprefix(".").lower(), icon)
        exact = lang.get("filenames", []) + lang.get("filenamePatterns", [])
        for name in exact:
            if not any(c in name for c in "*?/"):
                names.setdefault(name, names.get(name.lower(), icon))

    # Additional Seti languages and common concrete cases of VS Code globs.
    for language, suffixes in {
        "argdown": "adown argdn", "mustache": "mst mu", "nunjucks": "tmpl",
        "ocaml": "mll mly eliom eliomi", "terraform": "hcl", "postcss": "pcss postcss",
        "blade": "blade.php", "django-html": "django-html", "jinja": "j2",
        "plaintext": "txt text",
    }.items():
        for suffix in suffixes.split():
            ext.setdefault(suffix, by_id.get(language, theme["file"]))
    for ending in ("yml", "yaml"):
        for stem in ("compose", "docker-compose", "docker-compose.override", "compose.override"):
            names[f"{stem}.{ending}"] = by_id["dockercompose"]
    for variant in ("local", "development", "production", "test", "staging", "example"):
        names[f".env.{variant}"] = by_id["dotenv"]
        names[f".env.{variant}.local"] = by_id["dotenv"]
    for variant in ("dev", "prod", "test", "local", "development", "production"):
        names[f"Dockerfile.{variant}"] = by_id["dockerfile"]
    # Winc matches exact names case-sensitively. A leading dot alone is not a stem.
    for suffix, icon in ext.items():
        names.setdefault("." + suffix, icon)
    for name, icon in list(names.items()):
        if not name.startswith("."):
            stem, dot, tail = name.partition(".")
            for alias in (name.lower(), name.capitalize(), stem.upper() + dot + tail):
                names.setdefault(alias, icon)
    for alias in ("CMakeLists.txt", "QMakefile", "OMakefile", "Gruntfile.js",
                  "Gruntfile.coffee", "Gulpfile.js", "Jenkinsfile", ".DS_Store",
                  ".Rhistory", ".Rprofile", "ReadMe.md"):
        if alias.lower() in names:
            names[alias] = names[alias.lower()]
    return ext, names


def svg(glyphs, glyph, color, em):
    # Seti's 150% font size gives a 2/3 em canvas. Keep wide marks inside the edge.
    bounds = BoundsPen(glyphs)
    glyph.draw(bounds)
    left, bottom, right, top = bounds.bounds
    edge = max(em / 1.5, 1.04 * (right - left), 1.04 * (top - bottom))
    x, y = (left + right - edge) / 2, -(bottom + top + edge) / 2
    pen = SVGPathPen(glyphs)
    glyph.draw(pen)
    path = pen.getCommands()
    if len(path) > 16000:
        # Twig has over a thousand tiny segments. Fit Winc's 16 KiB limit.
        pen = SVGPathPen(glyphs, ntos=lambda n: str(round(n / 8)))
        glyph.draw(pen)
        path = pen.getCommands()
        x, y, edge = x / 8, y / 8, edge / 8
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.3f} {y:.3f} {edge:.3f} {edge:.3f}">'
            f'<path fill="{color}" transform="scale(1 -1)" '
            f'd="{path}"/></svg>\n')


def build(data, languages, font):
    extensions, names = associations(data, languages)
    entries = defaultdict(dict)
    for field, mapping in (("extensions", extensions), ("fileNames", names)):
        for key, icon in sorted(mapping.items()):
            entries[icon].setdefault(field, []).append(key)

    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    icons = []
    (PLUGIN / "icons").mkdir(exist_ok=True)
    definitions = data["iconDefinitions"]
    for key, rules in sorted(entries.items()):
        definition = definitions[key]
        light = definitions.get(key + "_light", definition)
        if light["fontCharacter"] != definition["fontCharacter"]:
            raise ValueError(f"Separate light glyph for {key}")
        glyph = glyphs[cmap[int(definition["fontCharacter"][1:], 16)]]
        dark = definition.get("fontColor", "#cccccc")
        color = BALANCED.get(dark, dark)
        image = svg(glyphs, glyph, color, font["head"].unitsPerEm)
        filename = "icons/" + key[1:].lower() + ".svg"
        (PLUGIN / filename).write_text(image, encoding="utf-8")
        icons.append({"icon": filename, **rules})
    missing = {key.removesuffix("_light") for key in definitions} - entries.keys()
    if missing:
        raise ValueError(f"Unmapped Seti icons: {sorted(missing)}")
    manifest = {
        "$schema": "https://winc.si/schema/plugin.schema.json",
        "manifestVersion": 1, "type": "declarative",
        "id": "lianliana.seti", "name": "%name%",
        "version": "1.0.0", "winc": ">=0.4.0", "license": "MIT",
        "description": "%description%", "categories": ["themes"],
        "contributes": {"fileIcons": icons},
    }
    (PLUGIN / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(len(entries), "icons,", len(extensions), "extensions,", len(names), "filenames")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, default="/Applications/Visual Studio Code.app/Contents/Resources/app")
    parser.add_argument("--winc", default="/Applications/winc.app/Contents/MacOS/winc")
    args = parser.parse_args()
    extensions = args.app / "extensions"
    source = extensions / "theme-seti"
    theme = read(source / "icons/vs-seti-icon-theme.json")
    languages = [lang for package in sorted(extensions.glob("*/package.json"))
                 for lang in read(package).get("contributes", {}).get("languages", [])]
    with TTFont(source / "icons/seti.woff") as font:
        build(theme, languages, font)
    subprocess.run([args.winc, "plugin", "pack", PLUGIN, "-o", HERE / "Seti.zip"], check=True)


if __name__ == "__main__":
    main()
