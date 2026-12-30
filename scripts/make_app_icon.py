#!/usr/bin/env python3
"""앱 아이콘: 길찾기 시리즈와 같은 열차 정면. 색과 앞 유리창만 이 나라 것.
파랑 바탕(#0055A4). 유리창은 하늘빛에 산 둘, 머리 위 표시판만 파랑 · 하양 · 빨강: 삼색기를 떠올리게만

  python3 scripts/make_app_icon.py

열차 모양은 일본길찾기 · KORA 와 같다. 모양을 고치면 시리즈 전부를 같이 고친다.
국기를 그대로 옮기지 않는다: 떠올리게만 한다.
"""
import math
import pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[1]
S = 4
N = 1024 * S
TOP = (30, 118, 214)
BOTTOM = (0, 85, 164)
LAMP = (0, 85, 164)
SIGN = (239, 65, 53)
WHITE = (255, 255, 255)
# 앞 유리창
WX, WY, WW, WH = 330, 304, 364, 216


def s(*v):
    return [round(x * S) for x in v]


def flag(d):
    """유리창 안 그림. 좌표는 유리창 왼쪽 위가 (0, 0), 크기 WW x WH."""
    # 하늘빛 유리창 너머로 산 둘
    d.rectangle(s(0, 0, WW, WH), fill=(150, 200, 250))
    d.polygon(s(0, WH, WW * 0.45, WH * 0.35, WW * 0.62, WH), fill=(110, 175, 240))
    d.polygon(s(WW * 0.40, WH, WW * 0.75, WH * 0.50, WW, WH), fill=(125, 185, 245))


def main():
    img = Image.new("RGB", (N, N))
    d = ImageDraw.Draw(img)
    for y in range(N):
        t = y / (N - 1)
        d.line([(0, y), (N, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(TOP, BOTTOM)))
    d.rounded_rectangle(s(272, 176, 752, 760), radius=120 * S, fill=WHITE)
    # 표시판만 삼색: 파랑, 하양(차체와 구분되게 옅은 회색), 빨강
    for i, color in enumerate(((0, 85, 164), (226, 230, 240), (239, 65, 53))):
        d.rounded_rectangle(s(402 + i * 76, 222, 470 + i * 76, 262), radius=14 * S, fill=color)
    window = Image.new("RGB", (WW * S, WH * S))
    flag(ImageDraw.Draw(window))
    mask = Image.new("L", window.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, WW * S - 1, WH * S - 1], radius=48 * S, fill=255)
    img.paste(window, (WX * S, WY * S), mask)
    for cx in (392, 632):
        d.ellipse(s(cx - 38, 610, cx + 38, 686), fill=LAMP)
    for x0, x1 in ((392, 330), (632, 694)):
        d.line(s(x0, 740, x1, 852), fill=WHITE, width=44 * S)
        d.ellipse(s(x1 - 22, 830, x1 + 22, 874), fill=WHITE)
    d.rounded_rectangle(s(232, 852, 792, 892), radius=20 * S, fill=WHITE)
    out = ROOT / "FranceTransit/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon.png"
    img.resize((1024, 1024), Image.LANCZOS).save(out)
    print(out)


if __name__ == "__main__":
    main()
