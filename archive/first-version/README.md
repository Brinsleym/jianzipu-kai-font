# The first version

[中文](README.zh-CN.md)

This is Jianzipu Kai as it was on 24 December 2026, a few hours before its release and before it had brush strokes. Its strokes are outlines of [LXGW WenKai](https://github.com/lxgw/LxgwWenKai), stretched to fit and thickened or thinned to an even weight. The layout was already nearly the one of today, but the ends of the strokes looked blunt and all alike. The font was redrawn from TW-Kai the same day, and this version was never released.

![Characters in the first version of the font, with their spellings](new.png)

[JianzipuKai.ttf](JianzipuKai.ttf) has the same name as the current font, so don't install both. It has no 爪起, no 名十掐起 in one character and none of the signs 「, 。 and 从「再作.

## Files

| File | What it is |
|---|---|
| `jz.py`, `bot.py`, `left.py`, `full.py`, `shapes.py` | Arrange the parts and draw the 3,952 drawings |
| `compile.py` | Makes the font from the drawings |
| `clash.py`, `san.py` | Measure how close the parts of a character come to each other. `shapes.log` is the output of a build with these measurements |
| `new.py`, `part.py` | Draw sheets of finished characters and of single drawings: `new.png`, `part.png` |
| `bot.png`, `left.png`, `full1.png`, `full2.png`, `full3.png` | Techniques with strings, left-hand positions, tones, signs and pinches |
| `crowd.png` | The most crowded drawings, halfway through the work |
| `srccheck.py`, `meas.py`, `cont.py`, `g.py` | First looks at LXGW WenKai: which letters it has, how thick its strokes are, how its outlines are built. `src-medium.png` shows the letters |
| `cur.py`, `cur2.py` | Draw the two [earlier fonts](../../fonts/earlier) for comparison: `cur.png`, `cur2a.png`, `cur2b.png` |

To build it, put the three LXGW WenKai fonts into a folder `src` here, as described in the [guide to the current scripts](../../sources/README.md#set-up). Then run `python shapes.py` and `python compile.py`. The result is identical to the font file here.
