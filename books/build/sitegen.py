# -*- coding: utf-8 -*-
"""生成站点导航：各册 README.md、_sidebar.md 与系列根 _sidebar.md。

章节顺序与标题都从 structure.json 与各章一级标题读取，不依赖文件名排序。
用法：python books/build/sitegen.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"
SITE = "https://ai-crystal.github.io/New-Finance"

CN = "零一二三四五六七八九十"


def cn_num(n: int) -> str:
    if n <= 10:
        return CN[n] if n < 10 else "十"
    if n < 20:
        return "十" + CN[n - 10]
    return str(n)


def struct_of(book: Path) -> dict:
    return json.loads((book / "structure.json").read_text(encoding="utf-8"))


def chapter_files(book: Path) -> list[Path]:
    struct = struct_of(book)
    out = []
    for part in struct.get("parts", []):
        for ch in part.get("chapters", []):
            out.append(book / "chapters" / (ch if ch.endswith(".md") else ch + ".md"))
    return out


def title_of(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return path.stem
    m = re.search(r"^#\s+(.+)$", text, re.M)
    if not m:
        return path.stem
    t = m.group(1).strip()
    t = re.sub(r"^第\s*[0-9一二三四五六七八九十百零〇]+\s*章[\s　]*", "", t)
    return t


def part_title(path: Path) -> str:
    try:
        m = re.search(r"^#\s+(.+)$", path.read_text(encoding="utf-8"), re.M)
        return m.group(1).strip() if m else path.stem
    except Exception:
        return path.stem


def appendix_files(book: Path) -> list[Path]:
    struct = struct_of(book)
    out = []
    for a in struct.get("appendix", []):
        f = a["file"] if isinstance(a, dict) else a
        out.append(book / (f if f.endswith(".md") else f + ".md"))
    return out


def write_book(book: Path) -> None:
    meta = json.loads((book / "book.json").read_text(encoding="utf-8"))
    name = book.name
    parts = struct_of(book).get("parts", [])
    n = 0
    entries = []
    for part in parts:
        pf = book / part["file"]
        items = []
        for ch in part["chapters"]:
            n += 1
            f = book / "chapters" / (ch if ch.endswith(".md") else ch + ".md")
            items.append((n, title_of(f), f))
        entries.append((part_title(pf), items))

    lines = ["# %s" % meta["title"], "", "> %s" % meta["subtitle"], ""]
    blurb = meta.get("blurb")
    if isinstance(blurb, list):
        lines.extend([p + "\n" for p in blurb])
    elif blurb:
        lines.extend([blurb, ""])
    lines.append("共 %d 章" % n)
    lines.append("")
    lines.append("[从第 1 章开始](chapters/ch01.md)　·　<a href=\"../../output/%s\" target=\"_blank\" "
                 "rel=\"noopener\" data-router-ignore>下载本册 PDF</a>" % meta["pdf"])
    lines.append("")
    lines.append("## 目录")
    lines.append("")
    for ptitle, items in entries:
        lines.append("### %s" % ptitle)
        lines.append("")
        for num, title, f in items:
            lines.append("- [第 %d 章　%s](%s)" % (num, title, f.relative_to(book).as_posix()))
        lines.append("")
    apps = appendix_files(book)
    if apps:
        lines.append("### 附录")
        lines.append("")
        for p in apps:
            title = title_of(p).replace("附录　", "")
            lines.append("- [%s](%s)" % (title, p.relative_to(book).as_posix()))
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("[返回系列首页](../../README.md)")
    lines.append("")

    sb = ["- [系列首页](/)", "- [本册首页](/books/%s/README.md)" % name, "",
          "- [前言](/books/%s/front/preface.md)" % name, ""]
    for ptitle, items in entries:
        sb.append("- **%s**" % ptitle)
        for num, title, f in items:
            sb.append("  - [第 %d 章　%s](/books/%s/chapters/%s)"
                      % (num, title, name, f.name))
        sb.append("")
    if apps:
        sb.append("- **附录**")
        for p in apps:
            title = title_of(p).replace("附录　", "")
            sb.append("  - [%s](/books/%s/appendix/%s)" % (title, name, p.name))
        sb.append("")
    sb.append("- [下载 PDF](%s/output/%s ':ignore')" % (SITE, meta["pdf"]))
    sb.append("")
    (book / "README.md").write_text("\n".join(lines), encoding="utf-8")
    (book / "_sidebar.md").write_text("\n".join(sb), encoding="utf-8")


def write_root() -> None:
    metas = []
    for d in sorted(BOOKS.iterdir()):
        if (d / "book.json").exists():
            metas.append((d, json.loads((d / "book.json").read_text(encoding="utf-8"))))
    metas.sort(key=lambda x: x[1].get("volume_no", 99))
    lines = ["- [系列首页](/)", ""]
    for d, meta in metas:
        title = meta.get("volume_full") or meta.get("volume", meta["title"])
        lines.append("- **%s**" % title)
        lines.append("  - [本册首页](/books/%s/README.md)" % d.name)
        lines.append("  - [下载 PDF](%s/output/%s ':ignore')" % (SITE, meta["pdf"]))
        lines.append("")
    (ROOT / "_sidebar.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    for d in sorted(BOOKS.iterdir()):
        if (d / "book.json").exists():
            write_book(d)
            print("ok", d.name)
    write_root()
