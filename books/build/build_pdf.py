# -*- coding: utf-8 -*-
"""调用 _bookkit 排版本系列的 PDF。

用法：
    python books/build/build_pdf.py             # 全部册
    python books/build/build_pdf.py intro       # 只排某一册
    python books/build/build_pdf.py intro chain-eng

输出写到 <项目根>/output/<book.json 的 pdf 字段>。
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

KIT = Path(r"E:\Study\_bookkit")
sys.path.insert(0, str(KIT))
import bookkit as K  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"


def main() -> None:
    names = sys.argv[1:]
    dirs = [d for d in sorted(BOOKS.iterdir()) if (d / "book.json").exists()]
    if names:
        dirs = [d for d in dirs if d.name in names]
    if not dirs:
        raise SystemExit("没有找到书稿目录")
    chrome = K.find_chrome()
    node = K.find_node()
    failed = []
    for book in dirs:
        meta = json.loads((book / "book.json").read_text(encoding="utf-8"))
        out = ROOT / "output" / meta["pdf"]
        cfg = {"cover": meta.get("cover"), "cover_overlay": bool(meta.get("cover_overlay", True))}
        t0 = time.time()
        print("[build] %-14s -> output/%s" % (book.name, meta["pdf"]), flush=True)
        try:
            bk = K.load_book(book, ROOT)
            res = K.build(bk, out, chrome, node, cfg=cfg)
            print("        %d 页，%d 条目录，%.1fs"
                  % (res["pages"], res["toc"], time.time() - t0), flush=True)
        except Exception as ex:  # noqa: BLE001
            print("        失败：%s" % ex)
            failed.append(book.name)
    if failed:
        print("失败 %d 册：%s" % (len(failed), ", ".join(failed)))
        raise SystemExit(1)
    print("完成 %d 册" % len(dirs))


if __name__ == "__main__":
    main()
