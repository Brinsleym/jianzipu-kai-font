# Changelog

[中文](CHANGELOG.zh-CN.md)

The version is the one written in the font file.

## 1.100 (not released yet)

- 拂 and 蠲, drawn with every string, position and tone, and in pinches. 拂 can name the string where it ends, as in `\1f/s-zhi-3`. 蠲 can have two strings, as in `\2j-3/s`.
- 长锁 and 急锁. `\csuo` and `\jsuo` alone are small signs. With a string they fill the character, as in `\3csuo/da^9`.
- 至 with a string, as in `\zhi-3`, to stand under a later note.
- 打摘 with every string, as in `\5dz/mi^10`.
- 跪, the bent ring finger, wherever 大, 食, 中 and 名 can stand, as in `\3g/gui^5/6`.
- 上 and 下 on their own, to stand under the note that a slide reaches, as in `\s-z7-9`. With 绰 above it is `\s/ch-z7-9`.
- 四 has more height under 抹挑 and 抹勾, and so have the other numbers there.
- The number under 抹 is taller, and both are narrower. The number inside 挑 is smaller and keeps clear of what is above it.
- 散 is narrower, with a thinner level stroke.
- In a pinch the left hand stands lower, clear of the bar, and the numbers beside it are a little smaller.

All spellings of 1.000 still work. Apart from these changes to 抹挑, 抹勾, 抹, 挑, 散 and pinches, their characters look the same.

滚 and 短锁 are missing. 长锁, 急锁, 拂 with its last string and 蠲 on two strings can't be part of a pinch, and 长锁 and 急锁 can't have 绰 or 注.

## 1.000 (2026-12-24)

The first release. It came out with version 1.2.0 of the [MuseScore plugin](https://github.com/Brinsleym/jianzipu-musescore4-plugin/releases/tag/v1.2.0), and replaced ShanZiJianZiPu there.

- The strokes are written with a brush. They come from TW-Kai and keep their entries, shoulders, hooks and tapers at every size.
- Finger, hui and tenths fill the width of the character. In the earlier fonts they were tiny.
- The parts of a character no longer touch or overlap, whatever the combination.
- 爪起 has a sign of its own, and 掐起 can carry a finger, a hui and tenths, as in 名十掐起.
- 「, 从「再作 and 。 mark repeats and phrases beside any character.
- The spellings of the earlier fonts still work, with one exception: hui 10 to 13 now need a `^`, as in `\6t/da^10` and not `\6t/da/10`.

拂, 长锁, 急锁 and 蠲 are missing. 四 is rather flat under 抹挑 and 抹勾.

## Before the release

The [first version](archive/first-version/README.md), from earlier the same day, was drawn with outlines of LXGW WenKai.
