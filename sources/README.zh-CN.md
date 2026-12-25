# 字体是怎么画的

[English](README.md)

这些脚本用来画 [JianzipuKai.ttf](../fonts/JianzipuKai.ttf)，只有要改字体时才用得到。

## 准备

需要 Python 3.12 或更新的版本。先在这个文件夹里安装依赖：

```
pip install -r requirements.txt
```

在 Linux 上，skia 还需要系统软件包 `libegl1` 和 `libgles2`。

然后在这里新建文件夹 `src`，把下面五个字体放进去。它们都可以按 SIL 开放字体许可证使用，因为太大，没有放进仓库。

| 文件 | 版本 | 来源 | 用途 |
| --- | --- | --- | --- |
| `TW-Kai-98_1.ttf`、`TW-Kai-Ext-B-98_1.ttf` | 11401.01 | [CNS11643 全字庫正楷體](https://data.gov.tw/dataset/5961)，Debian 的软件包 `fonts-cns11643-kai` 里也有 | 毛笔笔画 |
| `LXGWWenKai-Regular.ttf`、`-Medium.ttf`、`-Light.ttf` | 1.530 | [霞鹜文楷](https://github.com/lxgw/LxgwWenKai/releases) | 拉丁字母，以及部件的布局 |

## 生成字体

在这个文件夹里依次运行，一共要一到七分钟，看电脑快慢。

```
python nudge.py      # 找出离得太近的字：nudge.json
python build.py      # 画出所有图块：drawings.pickle
python compile.py    # 生成字体：JianzipuKai.ttf
```

把生成的字体复制到 `fonts`，再回到主文件夹，重画文档里的图，然后运行测试：

```
python tools/build-images.py
python tests/test-font.py
```

减字的清单是用 JavaScript 写的，所以这两个脚本都需要 [Node.js](https://nodejs.org)。新的图要和字体一起提交，图没有更新的话 CI 会报错。

在同一个系统上，每次生成的字体都一样。发布的文件是在 Windows 上生成的，在 Linux 上生成时，8,457 个字形里可能有几个的轮廓会多一个点或者少一个点。这是取整造成的，看不出来。

## 检查改动

`python check.py old.ttf JianzipuKai.ttf` 会比较两个版本，并找出有毛病的轮廓。`python clash.py` 测量每个上半部分和下半部分之间的距离。`python review.py ../fonts/earlier/ShanZiJianZiPu.otf old.ttf JianzipuKai.ttf review` 会画出 [review](review) 里的对照图。

每次改动都要放大看，也要按乐谱里的实际大小看。有的笔画在一种大小下没问题，换一种大小就会太细，或者糊成一团。

## 工作过程

1. 布局。`shapes.py` 借助 `jz.py`、`bot.py`、`left.py` 和 `full.py`，排好全部 5,202 个图块里的部件。`record.py` 把结果存进 `layout.json`，每个部件记一个方框和一个粗细。只有要改布局时才需要运行它。
2. 单笔。`strokes.py` 沿着手工定下的线，把全字庫正楷體的 62 个字拆成 224 笔。`tracing.py` 找出每一笔的中心线，和笔画一起存进 `strokes.json`。只有要加新字，或者要换一种拆法时才需要运行它。想看每个字是从哪里切开的，可以运行 `python strokes.py strokes.png`，它会用不同颜色画出所有笔画。
3. 填满方框。`brush.py` 拉伸中心线，直到整个字填满它的方框。中心线周围的笔形按粗细缩放，跟着线转向，但不会被拉长，所以起笔、转折、钩和笔锋都能保持原样。
4. 特殊写法。`layout.py` 写明每个字由哪些笔画组成（`RECIPE`），还给其中一些笔画定了新的走向（`BEND`），比如不同高度的勹的外框。
5. 从拼写到减字。`compile.py` 写出字形和连字规则，这些规则做什么，见下一节。

## 部件怎么拼到一起

减字有几百万种组合，没法一个一个预先做好。字体像排字工人一样，用两三个图块拼出一个字：

- 下半部分是指法和里面的弦数，比如挑里面写七。每一种搭配都画了三个高度，分别用在单独出现、上面有散、上面有左手指和徽位的时候。字体会看后面跟着什么，挑出合适的那个。
- 上半部分是左手指和它的徽位、徽分，每种组合有一个图块。
- 撮的左右两半各有一套较窄的上半部分和下半部分。
- 绰和注要在旁边占位置，所以下半部分会跟着变。上和下写在右边。
- “「”、“。”和“从「再作”是独立的字，写在哪个减字旁边都不会改变那个减字。

## 拼写和 MuseScore 插件

`tools/jianzipu.js` 列出了所有减字和它们的拼写、解释。它是[插件仓库](https://github.com/Brinsleym/jianzipu-musescore4-plugin)里 `plugin/Guqin/jianzipu.js` 的副本，改的时候两边要一起改。测试靠它知道字体要能画出哪些拼写。中文解释在 `tools/zh-CN.json` 里。

插件里另外放着一份字体。要把新版本用到插件里，先把字体复制到插件的 `plugin/Guqin/fonts`，再运行插件自己的 `tools/build-images.py`。插件的弹窗要知道字体把每个部件画在哪里，这个脚本会量出来。
