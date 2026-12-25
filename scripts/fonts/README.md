# UI font subsets

Montserrat covers the initial Spanish and French catalogs. The theme and
`FontManager.getFont()` add missing glyphs without changing its metrics.
Direct references to `lv.font_montserrat_*` bypass these fallbacks.

Regenerate the Latin supplement from Noto Sans Regular (Ubuntu
`fonts-noto-core` 20201225-2build1) with fonttools 4.69.1. The SIL Open
Font License and copyright notice ship beside the subset.

```sh
pyftsubset /usr/share/fonts/truetype/noto/NotoSans-Regular.ttf \
    --text='ŒœŸŐőŰű' --output-file=internal_filesystem/builtin/res/fonts/latin.ttf \
    --no-hinting --layout-features='' --name-IDs='0,1,2,4,6,13,14'
```

Run `./scripts/test_runner.py tests/test_graphical_font_languages.py` to
check LVGL glyph resolution and the inherited theme font.
