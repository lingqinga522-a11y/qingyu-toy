#!/usr/bin/env python3
"""qingyu-toy —— 清屿服务器周边小玩具。

纯标准库，无第三方依赖。

    python3 toy.py            # 随便来点
    python3 toy.py --rain     # 方块雨
    python3 toy.py --steve    # Steve 像素画
    python3 toy.py --fortune  # 今日运势
    python3 toy.py --ping     # 假延迟曲线
"""

from __future__ import annotations

import argparse
import os
import random
import sys
import time

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"


def rgb(r: int, g: int, b: int) -> str:
    return f"\033[38;2;{r};{g};{b}m"


# 配色取自清屿的绿与青
GREEN = rgb(86, 227, 122)
CYAN = rgb(56, 232, 255)
SKIN = rgb(198, 134, 66)
HAIR = rgb(59, 42, 26)
WHITE = rgb(240, 246, 255)
GRAY = rgb(120, 132, 148)
DIRT = rgb(134, 96, 67)
STONE = rgb(125, 125, 125)


def clear() -> None:
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


# --------------------------------------------------------------------------- #
# 方块雨
# --------------------------------------------------------------------------- #
RAIN_COLORS = [GREEN, CYAN, STONE, DIRT]


def block_rain(seconds: float = 4.0, width: int = 56, height: int = 18) -> None:
    """终端里的方块雨。用 █ 与 ▓ 两种字符模拟下落。"""
    rng = random.Random()
    # 每一列的下落速度与相位
    cols = []
    for _ in range(width):
        cols.append(
            {
                "y": rng.uniform(-height, height),
                "speed": rng.uniform(0.6, 2.4),
                "color": rng.choice(RAIN_COLORS),
                "tail": rng.randint(2, 5),
            }
        )

    end = time.time() + seconds
    try:
        while time.time() < end:
            clear()
            grid = [[" " for _ in range(width)] for _ in range(height)]
            for x, col in enumerate(cols):
                head = int(col["y"])
                for t in range(col["tail"]):
                    yy = head - t
                    if 0 <= yy < height:
                        grid[yy][x] = "█" if t == 0 else "▓"
                col["y"] += col["speed"]
                if col["y"] > height + col["tail"]:
                    col["y"] = rng.uniform(-height, 0)
                    col["speed"] = rng.uniform(0.6, 2.4)
                    col["color"] = rng.choice(RAIN_COLORS)
                    col["tail"] = rng.randint(2, 5)

            out = []
            for row in grid:
                line = "".join(row)
                out.append(f"{GREEN}{line}{RESET}")
            sys.stdout.write("\n".join(out) + "\n")
            sys.stdout.flush()
            time.sleep(0.08)
    finally:
        clear()


# --------------------------------------------------------------------------- #
# Steve
# --------------------------------------------------------------------------- #
STEVE = [
    "HHHHHHHH",
    "HHHHHHHH",
    "SSSSSSSS",
    "SWSSSSWS",
    "SSSSSSSS",
    "SSMMMMSS",
    "SSSSSSSS",
    "SSSSSSSS",
]
PALETTE = {"H": HAIR, "S": SKIN, "W": WHITE, "M": HAIR}


def steve(scale: int = 3) -> str:
    lines = []
    for row in STEVE:
        line = ""
        for ch in row:
            line += (PALETTE.get(ch, SKIN) + "██" * scale + RESET)
        lines.append(line)
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# 运势
# --------------------------------------------------------------------------- #
FORTUNES = [
    ("大吉", "今天的红石电路会一次点亮。别问为什么，问就是玄学。"),
    ("大吉", "你会挖到钻石，但更可能先挖到岩浆。带水桶。"),
    ("中吉", "有人会夸你的建筑。大概率是想要块地。"),
    ("中吉", "今天的 TPS 很稳，稳到你会怀疑服务器是不是挂了。"),
    ("小吉", "苦力怕今天心情不错，只炸你半面墙。"),
    ("小吉", "你会在箱子里找到上周丢的东西。它一直在那儿。"),
    ("平", "适合挂机。不适合立 flag。"),
    ("平", "今天没人 @ 你。这已经是最大的好运。"),
    ("凶", "别在悬崖边搭方块。别问，照做。"),
    ("凶", "你的床被拆了。回主城吧。"),
]

LUCKY_BLOCK = ["草方块", "钻石矿", "红石火把", "橡木台阶", "漏斗", "下界合金锭"]


def fortune() -> str:
    level, text = random.choice(FORTUNES)
    color = {"大吉": GREEN, "中吉": CYAN, "小吉": CYAN, "平": GRAY, "凶": rgb(255, 120, 110)}[level]
    block = random.choice(LUCKY_BLOCK)
    return (
        f"{BOLD}{color}今日运势：{level}{RESET}\n"
        f"{text}\n\n"
        f"{DIM}幸运方块：{block}{RESET}\n"
        f"{DIM}宜：挖矿、造景、发呆{RESET}\n"
        f"{DIM}忌：立 flag、跟苦力怕贴脸{RESET}"
    )


# --------------------------------------------------------------------------- #
# 假延迟曲线
# --------------------------------------------------------------------------- #
def ping_chart(n: int = 40) -> str:
    rng = random.Random()
    values = []
    base = rng.randint(18, 45)
    for i in range(n):
        base += rng.randint(-3, 3)
        base = max(8, min(180, base))
        if rng.random() < 0.06:
            base += rng.randint(40, 120)  # 偶尔抽一下
        values.append(base)

    peak = max(values)
    lines = [f"{BOLD}模拟延迟 · 最近 {n} 次{RESET}", ""]
    for v in values:
        bar = "█" * max(1, int(v / peak * 34))
        color = GREEN if v < 60 else (CYAN if v < 100 else rgb(255, 150, 90))
        lines.append(f"{color}{bar}{RESET} {v:>3} ms")
    avg = sum(values) / len(values)
    lines.append("")
    lines.append(f"{DIM}平均 {avg:.0f} ms｜峰值 {peak} ms｜丢包 0%{RESET}")
    lines.append(f"{DIM}(全是编的，真延迟问服务器){RESET}")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# 主入口
# --------------------------------------------------------------------------- #
def main() -> None:
    parser = argparse.ArgumentParser(description="清屿服务器周边小玩具")
    parser.add_argument("--rain", action="store_true", help="方块雨动画")
    parser.add_argument("--steve", action="store_true", help="Steve 像素画")
    parser.add_argument("--fortune", action="store_true", help="今日运势")
    parser.add_argument("--ping", action="store_true", help="假延迟曲线")
    parser.add_argument("--seconds", type=float, default=4.0, help="方块雨时长")
    args = parser.parse_args()

    if args.rain:
        block_rain(args.seconds)
        return
    if args.steve:
        print(steve())
        return
    if args.fortune:
        print(fortune())
        return
    if args.ping:
        print(ping_chart())
        return

    # 什么都不带：随机来一个
    choice = random.choice(["steve", "fortune", "ping"])
    if choice == "steve":
        print(steve())
    elif choice == "fortune":
        print(fortune())
    else:
        print(ping_chart())


if __name__ == "__main__":
    main()