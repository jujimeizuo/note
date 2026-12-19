"""Refresh the checked-in web fonts after building the site.

Run from the repository root with Python 3.9+ and fonttools[woff].
The CDN source directory contains maple/files and lxgw/files.
"""

import argparse
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont


def write_font(source, family, style, characters):
    font = TTFont(source, recalcTimestamp=False)
    options = subset.Options()
    options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 13, 14]
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=characters)
    subsetter.subset(font)

    # Use distinct family and PostScript names for the modified fonts.
    stem = family.replace(" ", "") + "-" + style
    names = {1: family, 2: style, 3: stem, 4: family + " " + style, 6: stem}
    for entry in font["name"].names:
        if entry.nameID in names:
            entry.string = names[entry.nameID].encode(entry.getEncoding())

    font.flavor = "woff2"
    target = Path("docs/assets/fonts") / (stem + ".woff2")
    font.save(target)
    print(f"{target}: {len(font.getBestCmap())} characters, {target.stat().st_size:,} bytes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cdn", type=Path)
    parser.add_argument("--site", type=Path, default=Path("site"))
    args = parser.parse_args()
    home = args.site / "index.html"
    homepage = set(map(ord, home.read_text(encoding="utf-8")))
    pages = set()
    for page in args.site.rglob("*.html"):
        pages.update(map(ord, page.read_text(encoding="utf-8")))

    # Include Latin-1 and box drawing for new code examples. Keep other
    # symbols used by the site, but leave out unused Nerd Font icons.
    mono = args.cdn / "maple/files"
    chars = pages | set(range(0x20, 0x100)) | set(range(0x2500, 0x2580))
    for style in ("Regular", "Bold", "Italic"):
        write_font(mono / f"MapleMono-NF-{style}.woff2", "Note Mono", style, chars)

    kai = args.cdn / "lxgw/files/LXGWWenKaiScreen.ttf"
    write_font(kai, "Note Kai Home", "Regular", homepage)
    write_font(kai, "Note Kai", "Regular", pages)


if __name__ == "__main__":
    main()
