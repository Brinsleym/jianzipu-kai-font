<div align="center">

<img src="docs/images/logo.svg" width="112" height="112" alt="">

# Jianzipu Kai

**A brush font for guqin tablature / Jianzipu (古琴减字谱).**

[![CI](https://github.com/Brinsleym/jianzipu-kai-font/actions/workflows/ci.yml/badge.svg)](https://github.com/Brinsleym/jianzipu-kai-font/actions/workflows/ci.yml)
[![Font license: OFL 1.1](https://img.shields.io/badge/font-OFL%201.1-2f8a45)](OFL.txt)
[![Script license: GPL v3](https://img.shields.io/badge/scripts-GPLv3-blue)](LICENSE)

[中文](README.zh-CN.md) · [Download](#download) · [Typing a character](#typing-a-character) · [Tour of the font](docs/font.md) · [Character reference](docs/characters.md) · [How it is drawn](sources/README.md)

</div>

![Four large characters in the red squares of a copybook](docs/images/font/copybook.svg)

Type `\6t/da^7/9` in this font and the first character above appears: 挑 on string 6, with the left thumb at hui 7.9. The font puts every character together from its parts while you type. The tests go through more than 430,000 of them.

Jianzipu Kai was made for [Jianzipu Notation](https://github.com/Brinsleym/jianzipu-musescore4-plugin), a plugin for MuseScore Studio 4. If you want to write scores, get the plugin. It installs the font, and you choose the characters in a popup without typing any spellings.

This repository is for the font alone. It has the font file, the strokes and scripts it is drawn with, its earlier versions and its documentation.

## Download

[Download JianzipuKai.ttf](https://github.com/Brinsleym/jianzipu-kai-font/raw/main/fonts/JianzipuKai.ttf), open the file and install it. It works in programs that support ligatures, and has been tried in LibreOffice Writer and in web pages in Chromium. A web page needs only this:

```html
<style>
  @font-face { font-family: "Jianzipu Kai"; src: url("JianzipuKai.ttf"); }
  .jianzipu { font-family: "Jianzipu Kai"; font-size: 48px; }
</style>
<p class="jianzipu">\6t/da^7/9 \5mg/mi^10 \7/da^7/6||\6/s</p>
```

## Typing a character

A spelling starts with a backslash, the string and the technique. The left hand comes after a slash. Put a space between two characters.

| Spelling | Meaning |
|---|---|
| `\3` | String 3 |
| `\3g` | String 3 with 勾 |
| `\3g/da` | … stopped by the left thumb |
| `\3g/da^7/6` | … at hui 7 and 6 tenths |
| `\3g/da^7/6/ch` | … with 绰 |
| `\3g/da^9-s-z7-6` | At hui 9, then sliding up to hui 7.6 |
| `\6g\|\|\1` | Strings 6 and 1 pinched together |
| `\yin` | The sign 吟 |
| `\qia/mi^10` | 掐起 while the ring finger holds hui 10 |
| `\3g/gui^5/6` | The bent ring finger, 跪, at hui 5.6 |
| `\s-z7-9` | A slide on its own, up to hui 7.9. `\s/ch-z7-9` has 绰 above it |
| `[\3g.]` | 「 before a character, 。 and 从「再作 after it. Each can also stand alone |

The [character reference](docs/characters.md) lists the spelling of every string, technique, finger and sign.

<img src="docs/images/anatomy.svg" width="640" alt="The parts of one character: da is the left thumb, qi and liu are hui 7 and 6 tenths, gou is the middle finger pulling inward, san is string 3">

## A page of music

These are the first ten bars of *Jiu Kuang* (酒狂), in columns from right to left like an old handbook. The [tour of the font](docs/font.md) has more pictures, from single brush strokes to the fullest pinches.

![Six full columns of jianzipu and a shorter one on cream paper, read from right to left, ending with the sign for a repeat](docs/images/font/jiu-kuang.svg)

## Changing the font

The [guide to the scripts](sources/README.md) explains how the strokes were taken from TW-Kai, and how to build and check the font. You need Python and five source fonts. A build takes a few minutes.

Jianzipu Kai looked different at first. That version was never released, and is kept [with its scripts](archive/first-version/README.md). The plugin also comes with two older fonts by other people, which old scores still use. They are in [`fonts/earlier`](fonts/earlier). Changes are listed in the [changelog](CHANGELOG.md).

## Known limits

- 滚 and 短锁 aren't included yet.

If a character is wrong or missing, please [open an issue](https://github.com/Brinsleym/jianzipu-kai-font/issues/new). A photo or scan of the printed notation helps a lot.

## Credits

- The brush strokes are from [TW-Kai](https://data.gov.tw/dataset/5961) (全字庫正楷體) by Taiwan's Ministry of Digital Affairs.
- The Latin letters are from [LXGW WenKai](https://github.com/lxgw/LxgwWenKai), which is based on [Klee](https://github.com/fontworks-fonts/Klee). LXGW WenKai's shapes were also used to work out where each part goes.
- [Yijun Hu](https://github.com/Adrakaris/guqin-jianzipu-font) made the Noto Qin Jianzipu font and the spellings that this font still uses.
- [Frank Leng](https://github.com/franklenglw/Guqin) made the ShanZiJianZiPu font.

## License

The fonts, and the strokes in `sources/strokes.json`, are under the [SIL Open Font License 1.1](OFL.txt). You can use them for free, also in scores and books that you sell. If you change the font and pass it on, it has to stay under the same license. The scripts and the documentation are under the [GNU General Public License v3.0](LICENSE).

## AI disclaimer

This project was made with the help of AI. The scripts that draw the font and the documentation, including the Chinese pages, were written with Claude by Anthropic. There may be mistakes, so if a character, an explanation or a translation looks wrong, please [open an issue](https://github.com/Brinsleym/jianzipu-kai-font/issues/new).
