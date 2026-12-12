#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""复刻“中国数字人核心市场规模 2017-2030”柱状图。"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


SCALE = 2  
W, H = 1080 * SCALE, 608 * SCALE

FONT_PATH = "/System/Library/Fonts/PingFang.ttc"
FONT_REGULAR_INDEX = 2
FONT_MEDIUM_INDEX = 5


def px(value: float) -> int:
    return int(round(value * SCALE))


def font(size: float, medium: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(
        FONT_PATH,
        px(size),
        index=FONT_MEDIUM_INDEX if medium else FONT_REGULAR_INDEX,
    )



BG = (13, 17, 21)
GRID = (28, 34, 40)
AXIS = (38, 47, 52)
TEXT_MAIN = (211, 216, 220)
TEXT_SUB = (168, 178, 188)
TEXT_DIM = (126, 137, 147)
RED = (229, 72, 54)
RED_DIM = (174, 55, 43)
BAR_HIST = (43, 109, 126)
BAR_FORECAST = (34, 74, 71)


YEARS = list(range(2017, 2031))
VALUES = [8.1, 12.4, 20.5, 34.6, 62.2, 120.8, 205.2, 339.2, 480.6,
          572.9, 657.7, 770.5, 854.3, 935.6]
FORECAST_START = 2026  


img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img)

f_top = font(9)
f_title = font(30, medium=True)
f_intro = font(13)
f_meta = font(9)
f_unit = font(10.5, medium=True)
f_axis = font(10.5)
f_value = font(10.5, medium=True)
f_value_small = font(9.5, medium=True)
f_xlabel = font(10.5)
f_xlabel_bold = font(10.5, medium=True)


def text(x, y, s, f, fill, anchor="lt"):
    draw.text((px(x), px(y)), s, font=f, fill=fill, anchor=anchor)



text(18, 16, "数据", f_top, RED_DIM)
text(41, 16, "/  MARKET", f_top, TEXT_DIM)
draw.line([(px(18), px(29)), (px(232), px(29))], fill=(45, 53, 59), width=px(1))


title_x, title_y = 22, 47
segments = [
    ("9 年，从 ", TEXT_MAIN),
    ("8.1 亿", RED),
    ("到 ", TEXT_MAIN),
    ("480.6 亿", RED),
]
for s, color in segments:
    draw.text((px(title_x), px(title_y)), s, font=f_title, fill=color, anchor="lt")
    title_x += draw.textlength(s, font=f_title) / SCALE

text(22, 130,
     "根据艾媒咨询《2025年中国数字人产业发展报告》，中国数字人核心市场规模从 2017 年的 8.1 亿元增",
     f_intro, TEXT_SUB)
text(22, 156,
     "长至 2024 年的 339.2 亿元，2025 年测算值达到 480.6 亿元。九年时间，规模扩大了约 59 倍。",
     f_intro, TEXT_SUB)


text(843, 56, "中国数字人核心市场规模", f_meta, TEXT_DIM)
text(843, 73, "2017-2025   年均增长率   66.60%", f_meta, TEXT_DIM)


plot_left, plot_right = 87, 1012
y_top, y_bottom = 259, 557  
max_value = 1000

text(77, 219, "单位：亿元   ·   年均增长率 66.60%（2017-2025）", f_unit, RED)


for value in (0, 250, 500, 750, 1000):
    y = y_bottom - (value / max_value) * (y_bottom - y_top)
    color = AXIS if value == 0 else GRID
    draw.line([(px(plot_left), px(y)), (px(plot_right), px(y))], fill=color, width=px(1))
    text(72, y, str(value), f_axis, TEXT_DIM, anchor="rm")


split_x = 671
draw.line([(px(split_x), px(234)), (px(split_x), px(y_bottom))],
          fill=RED_DIM, width=px(1))
for y in range(234, int(y_bottom), 8):
    draw.rectangle([(px(split_x), px(y)), (px(split_x) + px(2), px(y) + px(4))], fill=RED_DIM)
text(679, 233, "预测区间 →", f_axis, RED_DIM)


bar_width = 24
first_center = 107
spacing = 67.6
bar_height_scale = (y_bottom - y_top) / max_value

for i, (year, value) in enumerate(zip(YEARS, VALUES)):
    cx = first_center + i * spacing
    x0, x1 = cx - bar_width / 2, cx + bar_width / 2
    y0 = y_bottom - value * bar_height_scale

    color = BAR_HIST if year < FORECAST_START else BAR_FORECAST
    draw.rectangle([(px(x0), px(y0)), (px(x1), px(y_bottom))], fill=color)

    label_font = f_value_small if value < 100 else f_value
    label_color = TEXT_MAIN if year <= 2025 else TEXT_SUB
    text(cx, y0 - 15, f"{value:.1f}", label_font, label_color, anchor="mb")

    xfont = f_xlabel_bold if year in (2025, 2030) else f_xlabel
    xcolor = TEXT_MAIN if year in (2025, 2030) else TEXT_DIM
    text(cx, 571, str(year), xfont, xcolor, anchor="mt")


output_dir = Path(__file__).resolve().parent
output_hd = output_dir / "china_digital_human_market_2x.png"
output_sd = output_dir / "china_digital_human_market.png"
img.save(output_hd)
img.resize((W // SCALE, H // SCALE), Image.Resampling.LANCZOS).save(output_sd)

print(f"已生成：{output_hd}")
print(f"已生成：{output_sd}")
