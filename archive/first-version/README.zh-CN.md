# 最初的版本

[English](README.md)

这是 2026 年 12 月 24 日发布前几个小时的 Jianzipu Kai，当时还没有换成毛笔笔画。笔画直接用[霞鹜文楷](https://github.com/lxgw/LxgwWenKai)的轮廓，拉伸到合适的大小，再加粗或减细，让粗细一致。布局和现在已经差不多，但笔画两头发钝，看上去都一个样。当天就改用全字庫正楷體重画了，这个版本没有发布过。

![最初版本的减字和它们的拼写](new.png)

[JianzipuKai.ttf](JianzipuKai.ttf) 和现在的字体同名，不要两个都装。它没有爪起，名十掐起不能写成一个字，也没有“「”、“。”和“从「再作”。

## 文件

| 文件 | 说明 |
|---|---|
| `jz.py`、`bot.py`、`left.py`、`full.py`、`shapes.py` | 排好部件，画出 3,952 个图块 |
| `compile.py` | 用图块生成字体 |
| `clash.py`、`san.py` | 测量一个字里各部分离得多近。`shapes.log` 是一次生成和测量的输出 |
| `new.py`、`part.py` | 画出成品字和单个图块的样张：`new.png`、`part.png` |
| `bot.png`、`left.png`、`full1.png`、`full2.png`、`full3.png` | 指法和弦数、左手指和徽位、绰注、单独的符号和撮 |
| `crowd.png` | 写得最满的图块，是中途检查时画的 |
| `srccheck.py`、`meas.py`、`cont.py`、`g.py` | 最初研究霞鹜文楷用的：有哪些字，笔画多粗，轮廓怎么构成。`src-medium.png` 是其中的字 |
| `cur.py`、`cur2.py` | 画出两个[旧字体](../../fonts/earlier)作比较：`cur.png`、`cur2a.png`、`cur2b.png` |

要重新生成，先照[现在的脚本说明](../../sources/README.zh-CN.md#准备)，把霞鹜文楷的三个字体放进这里的 `src` 文件夹，再依次运行 `python shapes.py` 和 `python compile.py`。得到的文件和这里的字体完全一样。
