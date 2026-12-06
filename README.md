# qingyu-toy

清屿服务器周边小玩具。终端版纯 Python 标准库、零依赖；网页版纯前端、无依赖。

**在线体验：https://lingqinga522-a11y.github.io/qingyu-toy/**

## 网页版

打开上面的链接即可，包含：

- 方块雨背景（Canvas）
- 今日运势（随机，别当真）
- Steve 像素画（8×8 手工摆的）
- 模拟延迟曲线

## 终端版

```bash
python3 toy.py            # 随便来一个
python3 toy.py --rain     # 方块雨动画
python3 toy.py --steve    # Steve 像素画
python3 toy.py --fortune  # 今日运势
python3 toy.py --ping     # 模拟延迟曲线
```

```text
今日运势：中吉
今天的 TPS 很稳，稳到你会怀疑服务器是不是挂了。

幸运方块：橡木台阶
宜：挖矿、造景、发呆
忌：立 flag、跟苦力怕贴脸
```

方块雨用 24-bit ANSI 颜色，在支持真彩色的终端里效果最好（Windows Terminal、iTerm2、大部分 Linux 终端）。

## 说明

- 终端版纯标准库：`argparse` / `random` / `time`
- 网页版纯前端：Canvas + 原生 JS，无构建步骤
- 延迟曲线和运势都是编的

## License

MIT