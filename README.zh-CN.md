<div align="center">

<img src="docs/images/logo.svg" width="112" height="112" alt="">

# Jianzipu Kai

毛笔楷体的古琴减字谱字体

[![CI](https://github.com/Brinsleym/jianzipu-kai-font/actions/workflows/ci.yml/badge.svg)](https://github.com/Brinsleym/jianzipu-kai-font/actions/workflows/ci.yml)
[![Font license: OFL 1.1](https://img.shields.io/badge/font-OFL%201.1-2f8a45)](OFL.txt)
[![Script license: GPL v3](https://img.shields.io/badge/scripts-GPLv3-blue)](LICENSE)

[English](README.md) · [下载](#下载) · [怎么输入](#怎么输入) · [字体介绍](docs/font.zh-CN.md) · [减字一览](docs/characters.zh-CN.md) · [字体是怎么画的](sources/README.zh-CN.md)

</div>

![红色米字格里的四个大字](docs/images/font/copybook.svg)

用这个字体输入 `\6t/da^7/9`，出来的就是上面第一个字：大指按七徽九分，挑六弦。每个减字都是输入时由字体用部件现拼的，项目的测试会检查四十三万多个。

Jianzipu Kai 是为 MuseScore Studio 4 的插件 [Jianzipu Notation](https://github.com/Brinsleym/jianzipu-musescore4-plugin) 做的。想打谱的话，直接装插件就行，它会把字体一起装好，减字在弹窗里选，不用输入拼写。

这个仓库只放字体：字体文件、画字体用的笔画和脚本、以前的版本，还有文档。

## 下载

下载 [JianzipuKai.ttf](https://github.com/Brinsleym/jianzipu-kai-font/raw/main/fonts/JianzipuKai.ttf)，打开后安装。软件要支持连字（ligature）才能用，目前在 LibreOffice Writer 和 Chromium 的网页里试过。放到网页里只要这几行：

```html
<style>
  @font-face { font-family: "Jianzipu Kai"; src: url("JianzipuKai.ttf"); }
  .jianzipu { font-family: "Jianzipu Kai"; font-size: 48px; }
</style>
<p class="jianzipu">\6t/da^7/9 \5mg/mi^10 \7/da^7/6||\6/s</p>
```

## 怎么输入

拼写以反斜杠开头，先写弦数和指法，左手的部分写在斜杠后面。两个减字之间空一格。

| 拼写 | 意思 |
|---|---|
| `\3` | 三弦 |
| `\3g` | 三弦，勾 |
| `\3g/da` | 加上左手大指 |
| `\3g/da^7/6` | 按在七徽六分 |
| `\3g/da^7/6/ch` | 再加上绰 |
| `\3g/da^9-s-z7-6` | 按在九徽，弹后上到七徽六分 |
| `\6g\|\|\1` | 六弦和一弦的撮 |
| `\yin` | 单独的吟 |
| `\qia/mi^10` | 名指按十徽时的掐起 |
| `\3g/gui^5/6` | 跪指按在五徽六分 |
| `\s-z7-9` | 单独的走音，上到七徽九分。`\s/ch-z7-9` 上面加绰 |
| `[\3g.]` | 减字前面有“「”，后面有“。”和“从「再作”，这三个也都可以单独用 |

每根弦、每种指法、每个手指和符号的拼写，都列在[减字一览](docs/characters.zh-CN.md)里。

<img src="docs/images/anatomy.zh-CN.svg" width="640" alt="一个减字的各个部分：大是左手大指，七和六是七徽六分，勾是中指向内弹，三是三弦">

## 一页琴谱

《酒狂》的前十小节，照老琴谱的样子从右往左竖排。[字体介绍](docs/font.zh-CN.md)里还有更多图，从单独一笔到写得最满的撮都有。

![米黄色纸上从右往左竖排的减字，六列写满，第七列较短，最后是反复符号](docs/images/font/jiu-kuang.svg)

## 修改字体

笔画怎样从全字庫正楷體里取出来，字体怎么生成、怎么检查，都写在[脚本说明](sources/README.zh-CN.md)里。需要 Python 和五个来源字体，生成一次要几分钟。

Jianzipu Kai 最初不是现在这个样子。那个版本没有发布过，[连同脚本](archive/first-version/README.zh-CN.md)一起保留了下来。插件里还带着别人做的两个旧字体，以前的谱子要用到，都放在 [`fonts/earlier`](fonts/earlier) 里。各版本的改动见[更新日志](CHANGELOG.zh-CN.md)。

## 已知限制

- 还没有滚和短锁。

发现哪个字写错了、漏了，请[提一个 issue](https://github.com/Brinsleym/jianzipu-kai-font/issues/new)。能附上原谱的照片或扫描件最好。

## 致谢

- 笔画取自台湾数位发展部的 [TW-Kai](https://data.gov.tw/dataset/5961)（全字庫正楷體）。
- 拉丁字母取自[霞鹜文楷](https://github.com/lxgw/LxgwWenKai)（LXGW WenKai），霞鹜文楷又是以 [Klee](https://github.com/fontworks-fonts/Klee) 为基础的。各个部件该放在哪里，也参考了它的字形。
- [Yijun Hu](https://github.com/Adrakaris/guqin-jianzipu-font) 制作了 Noto Qin Jianzipu 字体和一套减字拼写，这个字体现在还在用这套拼写。
- [Frank Leng](https://github.com/franklenglw/Guqin) 制作了 ShanZiJianZiPu 字体。

## 许可证

字体和 `sources/strokes.json` 里的笔画采用 [SIL 开放字体许可证 1.1](OFL.txt)，可以免费使用，用在要出售的乐谱和书里也可以。如果修改了字体再分发，仍然要用同一个许可证。脚本和文档采用 [GNU 通用公共许可证 v3.0](LICENSE)。

## AI 使用说明

这个项目是在 AI 协助下完成的。画字体的脚本和文档（包括中文页面）都是用 Anthropic 的 Claude 协助写的。里面可能有错，如果觉得哪个减字、解释或译文不对，请[提一个 issue](https://github.com/Brinsleym/jianzipu-kai-font/issues/new)。
