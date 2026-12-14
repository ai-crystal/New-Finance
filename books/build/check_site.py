# -*- coding: utf-8 -*-
"""站点与交付体检：链接能否落地、站点配置是否统一、PDF 是否为 bookkit 产物。

用法：python books/build/check_site.py
退出码 1 表示有问题。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"
PDF_DIR = ROOT / "output"

MD_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
IMG_LINK = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")


def check_links(md: Path, problems: list[str]) -> None:
    text = md.read_text(encoding="utf-8")
    for raw in MD_LINK.findall(text) + IMG_LINK.findall(text):
        if raw.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        target = raw.split("#")[0].split(" ")[0]
        if not target:
            continue
        if target.startswith("/"):
            p = ROOT / target.lstrip("/")
        else:
            p = (md.parent / target).resolve()
        if not p.exists():
            problems.append("%s -> %s 不存在" % (md.relative_to(ROOT).as_posix(), raw))


def main() -> None:
    problems: list[str] = []
    warns: list[str] = []

    for md in [ROOT / "README.md", ROOT / "_coverpage.md", ROOT / "_sidebar.md"]:
        if not md.exists():
            problems.append("缺 %s" % md.name)
        else:
            check_links(md, problems)

    metas = {}
    for d in sorted(BOOKS.iterdir()):
        if not (d / "book.json").exists():
            continue
        meta = json.loads((d / "book.json").read_text(encoding="utf-8"))
        metas[d.name] = meta
        for name in ("README.md", "_sidebar.md"):
            f = d / name
            if not f.exists():
                problems.append("%s 缺 %s" % (d.name, name))
            else:
                check_links(f, problems)
        if not (d / "images" / "cover.jpg").exists():
            problems.append("%s 缺封面图" % d.name)
        n_ch = sum(len(p.get("chapters", []))
                   for p in json.loads((d / "structure.json").read_text(encoding="utf-8")).get("parts", []))
        n_md = len(list((d / "chapters").glob("ch*.md")))
        if n_ch != n_md:
            problems.append("%s structure 有 %d 章，目录里有 %d 个 md" % (d.name, n_ch, n_md))
        figs = len(list((d / "images").glob("ch*/*.png")))
        if figs < n_ch:
            warns.append("%s 插图 %d 张，少于章数 %d" % (d.name, figs, n_ch))

    idx = ROOT / "index.html"
    if not idx.exists():
        problems.append("缺 index.html")
    else:
        t = idx.read_text(encoding="utf-8")
        for need in ("katex@0.16.11", "auto-render", "assets/bookkit.js", "docsify@4.13.1"):
            if need not in t:
                problems.append("index.html 缺 %s" % need)
        if "docsify-katex" in t:
            problems.append("index.html 仍在用 docsify-katex")
        if not (ROOT / "assets" / "bookkit.js").exists():
            problems.append("缺 assets/bookkit.js")
        if not (ROOT / ".nojekyll").exists():
            problems.append("缺 .nojekyll")

    total_pages = 0
    for name, meta in metas.items():
        pdf = PDF_DIR / meta["pdf"]
        if not pdf.exists():
            problems.append("缺 PDF %s" % meta["pdf"])
            continue
        doc = pymupdf.open(pdf)
        producer = (doc.metadata or {}).get("producer", "")
        pages = doc.page_count
        doc.close()
        total_pages += pages
        if "Skia" not in producer:
            problems.append("%s 不是 bookkit 产物（producer=%s）" % (meta["pdf"], producer))
        size_mb = pdf.stat().st_size / 1048576
        if size_mb > 20:
            problems.append("%s 体积 %.1f MB，超过 20 MB" % (meta["pdf"], size_mb))
        print("  %-32s %3d 页  %5.1f MB" % (meta["pdf"], pages, size_mb))

    print("\n册数 %d，合计 %d 页" % (len(metas), total_pages))
    for w in warns:
        print("   ~", w)
    for p in problems:
        print("   -", p)
    print("问题 %d 个，提示 %d 条" % (len(problems), len(warns)))
    if problems:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
