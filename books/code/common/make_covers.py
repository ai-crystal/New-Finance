# -*- coding: utf-8 -*-
"""从 E:\\Study\\0-logo 的高清背景图裁出各册封面。

bookkit 排封面时用 images/cover.jpg 铺满 A4，并按 16:10 的画面比例裁切，
所以这里先统一成 2400x1349，避免不同来源的图在 PDF 里被截掉重点。

用法：python books/code/common/make_covers.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image

LOGO = Path(r"E:\Study\0-logo")
BOOKS = Path(__file__).resolve().parents[2]      # books/
W, H = 2400, 1349

SOURCES = {
    "intro": "logo1.png",
    "bitcoin-p2p": "logo3.png",
    "chain-eng": "logo2.png",
    "crypto-market": "logo4.png",
    "futures": "logo22.png",
}


def crop_169(im: Image.Image) -> Image.Image:
    w, h = im.size
    target = W / H
    if w / h > target:
        nw = int(h * target)
        box = ((w - nw) // 2, 0, (w + nw) // 2, h)
    else:
        nh = int(w / target)
        box = (0, (h - nh) // 2, w, (h + nh) // 2)
    return im.crop(box).resize((W, H), Image.LANCZOS)


def main() -> None:
    for book, src in SOURCES.items():
        path = LOGO / src
        out = BOOKS / book / "images" / "cover.jpg"
        out.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(path).convert("RGB")
        crop_169(im).save(out, quality=90, subsampling=1)
        print("saved", out.relative_to(BOOKS), "<-", src)


if __name__ == "__main__":
    main()
