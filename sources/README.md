# How the font is drawn

[中文](README.zh-CN.md)

These scripts draw [JianzipuKai.ttf](../fonts/JianzipuKai.ttf). You only need them to change the font.

## Set up

You need Python 3.12 or later. Install the packages in this folder:

```
pip install -r requirements.txt
```

On Linux, skia also needs the system packages `libegl1` and `libgles2`.

Then make a folder `src` here and put these five fonts into it. All of them are available under the SIL Open Font License. They are too large to keep in the repository.

| File | Version | From | Used for |
| --- | --- | --- | --- |
| `TW-Kai-98_1.ttf`, `TW-Kai-Ext-B-98_1.ttf` | 11401.01 | [CNS11643 全字庫正楷體](https://data.gov.tw/dataset/5961), also in Debian's package `fonts-cns11643-kai` | The brush strokes |
| `LXGWWenKai-Regular.ttf`, `-Medium.ttf`, `-Light.ttf` | 1.530 | [LXGW WenKai](https://github.com/lxgw/LxgwWenKai/releases) | Latin letters, and the layout |

## Build

Run these in this folder. Together they take between one and seven minutes, depending on the computer.

```
python nudge.py      # finds letters that come too close to each other: nudge.json
python build.py      # all drawings: drawings.pickle
python compile.py    # the font: JianzipuKai.ttf
```

Copy the font to `fonts`. Then go to the main folder, draw the pictures of the documentation again and run the test:

```
python tools/build-images.py
python tests/test-font.py
```

Both need [Node.js](https://nodejs.org), because the list of characters is in JavaScript. Commit the new pictures together with the font. CI fails if they are out of date.

The scripts always give the same font on the same system. Built on Linux, a few of its 8,457 glyphs may have one outline point more or fewer than in the released file, which was built on Windows. That comes from rounding and can't be seen.

## Check a change

`python check.py old.ttf JianzipuKai.ttf` compares two versions and looks for faulty outlines. `python clash.py` measures the distance between every upper and lower block. `python review.py ../fonts/earlier/ShanZiJianZiPu.otf old.ttf JianzipuKai.ttf review` draws the sheets in [review](review).

Look at every change large and at the size of a score. A stroke that looks fine at one size can be too thin or clogged at the other.

## How it works

1. **Where things go.** `shapes.py` arranges the parts of all 5,202 drawings, using `jz.py`, `bot.py`, `left.py` and `full.py`. `record.py` keeps the result, one box and one weight for each part, in `layout.json`. Run it only to change the arrangement.
2. **Single strokes.** `strokes.py` takes 62 letters of TW-Kai apart into 224 strokes, along lines set by hand. `tracing.py` finds the centre line of each stroke and saves both in `strokes.json`. Run it only to add a letter or to change how one is taken apart. `python strokes.py strokes.png` draws all strokes in colour, to see where the cuts are.
3. **Fitting.** `brush.py` stretches the centre lines until the letter fills its box. The mark of the brush around them is scaled to the weight and turned with the line, but never stretched, so entries, shoulders, hooks and tapers keep their form.
4. **Special forms.** `layout.py` says which strokes make up each letter (`RECIPE`) and gives some of them a new course (`BEND`), such as the frame of 勹 for each height.
5. **From a spelling to a character.** `compile.py` writes the glyphs and the ligature rules. The next section says what the rules do.

## How the parts come together

There are millions of possible characters, so the font can't hold them all ready-made. It puts each one together from two or three drawings, the way a typesetter would:

- **The lower block** is the string number inside the technique, such as 七 in 挑. There is a drawing for each pair, in three heights: alone, under 散, and under a left-hand position. The font looks at what follows and picks the right one.
- **The upper block** is the finger with its hui and tenths. There is a drawing for each combination.
- **Pinches** have their own narrow versions of both blocks, for the left and the right half.
- **绰** and **注** change the lower block, because they need room beside it. **上** and **下** stand to the right.
- **「**, **。** and **从「再作** are letters of their own. They stand beside any character without changing it.

## Spellings and the MuseScore plugin

`tools/jianzipu.js` lists all characters with their spellings and explanations. It is a copy of `plugin/Guqin/jianzipu.js` in the [plugin's repository](https://github.com/Brinsleym/jianzipu-musescore4-plugin), so change both together. The test reads it to know which spellings the font has to draw. The Chinese explanations are in `tools/zh-CN.json`.

The plugin has its own copy of the font. To bring a new version there, copy the font to its `plugin/Guqin/fonts` and run its own `tools/build-images.py`. The plugin's popup needs to know where the font draws each part, and that script measures it.
