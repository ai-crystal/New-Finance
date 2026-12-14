# -*- coding: utf-8 -*-
"""下载本系列引用到的公开资料到 papers/。

只下载公开发布的白皮书、协议提案与机构文档，保存原始文件，不改内容。
下载结果写进 papers/list.txt 与 papers/README.md。
用法：python books/build/fetch_papers.py
"""
from __future__ import annotations

import json
import ssl
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPERS = ROOT / "papers"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")

ITEMS = [
    # (文件名, 标题, 来源 URL, 说明)
    ("2008-nakamoto-bitcoin.pdf", "Bitcoin: A Peer-to-Peer Electronic Cash System",
     "https://bitcoin.org/bitcoin.pdf", "比特币白皮书，九页，本系列多处引用"),
    ("2014-buterin-ethereum-whitepaper.pdf", "Ethereum White Paper",
     "https://ethereum.org/content/whitepaper/whitepaper-pdf/Ethereum_Whitepaper_-_Buterin_2014.pdf",
     "以太坊白皮书，账户模型与智能合约的设计动机"),
    ("ethereum-yellowpaper.pdf", "Ethereum Yellow Paper",
     "https://ethereum.github.io/yellowpaper/paper.pdf", "EVM 的形式化规范，gas 计量与状态转移"),
    ("2002-maymounkov-kademlia.pdf", "Kademlia: A Peer-to-peer Information System Based on the XOR Metric",
     "https://pdos.csail.mit.edu/~petar/papers/maymounkov-kademlia-lncs.pdf", "DHT 路由算法"),
    ("2001-stoica-chord.pdf", "Chord: A Scalable Peer-to-peer Lookup Service for Internet Applications",
     "https://pdos.csail.mit.edu/papers/ton:chord/paper-ton.pdf", "一致性哈希与环状路由"),
    ("2003-cohen-bittorrent.pdf", "Incentives Build Robustness in BitTorrent",
     "http://www.bittorrent.org/bittorrentecon.pdf", "分片交换与 tit-for-tat 激励"),
    ("2002-douceur-sybil.pdf", "The Sybil Attack",
     "https://www.freehaven.net/anonbib/cache/sybil.pdf",
     "女巫攻击的原始论文"),
    ("2015-heilman-eclipse.pdf", "Eclipse Attacks on Bitcoin's Peer-to-Peer Network",
     "https://www.usenix.org/system/files/conference/usenixsecurity15/sec15-paper-heilman.pdf",
     "日食攻击的实测与分析"),
    ("2014-eyal-selfish-mining.pdf", "Majority is not Enough: Bitcoin Mining is Vulnerable",
     "https://www.cs.cornell.edu/~ie53/publications/btcProcFC.pdf", "自私挖矿"),
    ("2001-haber-stornetta-timestamp.pdf", "How to Time-Stamp a Digital Document",
     "https://link.springer.com/content/pdf/10.1007/BF00196791.pdf", "链式时间戳的前身"),
    ("bip-0032.mediawiki", "BIP 32: Hierarchical Deterministic Wallets",
     "https://raw.githubusercontent.com/bitcoin/bips/master/bip-0032.mediawiki", "分层确定性钱包"),
    ("bip-0039.mediawiki", "BIP 39: Mnemonic code for generating deterministic keys",
     "https://raw.githubusercontent.com/bitcoin/bips/master/bip-0039.mediawiki", "助记词"),
    ("bip-0141.mediawiki", "BIP 141: Segregated Witness",
     "https://raw.githubusercontent.com/bitcoin/bips/master/bip-0141.mediawiki", "隔离见证"),
    ("bip-0341.mediawiki", "BIP 341: Taproot",
     "https://raw.githubusercontent.com/bitcoin/bips/master/bip-0341.mediawiki", "Taproot 与 Schnorr 签名"),
    ("eip-20.html", "ERC-20 Token Standard",
     "https://eips.ethereum.org/EIPS/eip-20", "同质化代币接口"),
    ("eip-721.html", "ERC-721 Non-Fungible Token Standard",
     "https://eips.ethereum.org/EIPS/eip-721", "非同质化代币接口"),
    ("eip-1559.md", "EIP-1559: Fee market change",
     "https://raw.githubusercontent.com/ethereum/EIPs/master/EIPS/eip-1559.md", "基础费与小费"),
    ("eip-1967.html", "EIP-1967: Standard Proxy Storage Slots",
     "https://eips.ethereum.org/EIPS/eip-1967", "可升级代理"),
    ("uniswap-v2-whitepaper.pdf", "Uniswap v2 Core",
     "https://uniswap.org/whitepaper.pdf", "恒定乘积做市商"),
    ("2021-bis-crypto-quarterly.pdf", "BIS Quarterly Review: Crypto trading and emerging market",
     "https://www.bis.org/publ/qtrpdf/r_qt2112b.pdf", "国际清算银行对加密市场的分析"),
    ("2016-bis-quarterly-commodities.pdf", "BIS Quarterly Review: Commodity markets",
     "https://www.bis.org/publ/qtrpdf/r_qt1603b.pdf", "商品市场结构与期货价格"),
    ("2019-iosco-commodity-derivatives.pdf", "IOSCO: Commodity Derivatives",
     "https://www.iosco.org/library/pubdocs/pdf/IOSCOPD591.pdf", "商品衍生品市场监管报告"),
]


def fetch(url: str, out: Path) -> tuple[bool, str]:
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "application/pdf,text/html,*/*",
    })
    try:
        with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
            data = r.read()
    except Exception as ex:  # noqa: BLE001
        return False, str(ex)
    if len(data) < 2000:
        return False, "too small: %d bytes" % len(data)
    out.write_bytes(data)
    return True, "%d bytes" % len(data)


def main() -> None:
    PAPERS.mkdir(parents=True, exist_ok=True)
    ok, bad = [], []
    for name, title, url, note in ITEMS:
        out = PAPERS / name
        if out.exists() and out.stat().st_size > 2000:
            ok.append((name, title, url, note, out.stat().st_size))
            print("[skip]", name)
            continue
        good, msg = fetch(url, out)
        print(("[ok]   " if good else "[fail] ") + name + "  " + msg)
        if good:
            ok.append((name, title, url, note, out.stat().st_size))
        else:
            bad.append((name, title, url, msg))
            if out.exists():
                out.unlink()
        time.sleep(0.6)

    lines = ["# 参考资料清单", "",
             "本目录存放书稿写作期间查阅并下载的公开资料，只做存档，不改原文。", "",
             "| 文件 | 标题 | 说明 |", "| --- | --- | --- |"]
    for name, title, url, note, size in ok:
        lines.append("| %s | %s | %s |" % (name, title, note))
    lines.append("")
    (PAPERS / "README.md").write_text("\n".join(lines), encoding="utf-8")

    lst = []
    for name, title, url, note, size in ok:
        lst.append("%s\t%s\t%s" % (name, title, url))
    for name, title, url, msg in bad:
        lst.append("（未获取）%s\t%s\t%s" % (name, title, url))
    (PAPERS / "list.txt").write_text("\n".join(lst) + "\n", encoding="utf-8")
    print("\n成功 %d 个，失败 %d 个" % (len(ok), len(bad)))


if __name__ == "__main__":
    main()
