# qingyu-toy

清屿服务器周边小玩具。纯 Python 标准库，零依赖，复制走就能跑。

```bash
python3 toy.py            # 随便来一个
python3 toy.py --rain     # 方块雨动画
python3 toy.py --steve    # Steve 像素画
python3 toy.py --fortune  # 今日运势
python3 toy.py --ping     # 模拟延迟曲线
```

## 效果

```text
今日运势：中吉
今天的 TPS 很稳，稳到你会怀疑服务器是不是挂了。

幸运方块：橡木台阶
宜：挖矿、造景、发呆
忌：立 flag、跟苦力怕贴脸
```

```text
模拟延迟 · 最近 40 次

███████  19 ms
██████   16 ms
████████████████████████  58 ms
```

方块雨用 24-bit ANSI 颜色，在支持真彩色的终端里效果最好（Windows Terminal、iTerm2、大部分 Linux 终端）。

## 说明

- 纯标准库：`argparse` / `random` / `time`，不需要 pip install
- 延迟曲线是编的，别拿去测服务器
- 运势也是编的，但比延迟准一点

## License

MIT