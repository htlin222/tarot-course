#!/usr/bin/env python3
"""把教學頻道的完整影片清單抓下來，離線檢索。

通用 YouTube 搜尋在塔羅這個主題訊噪比極低——「pick a card」占卜影片會淹掉教學內容。
先鎖定確認過的教學頻道，整批抓清單存進 tools/channels.json，之後所有挑片都在本地做，
不再打網路。

用法：
    python3 tools/harvest.py add @widetree_tarot @yoko …   # 抓頻道清單
    python3 tools/harvest.py find 元素 權杖                  # 離線關鍵字檢索（AND）
    python3 tools/harvest.py find --ch Benebell 旬星         # 限定頻道
    python3 tools/harvest.py stats                          # 已抓了哪些頻道
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

YTDLP = str(Path(__file__).resolve().parents[1] / ".venv" / "bin" / "yt-dlp")
STORE = Path(__file__).resolve().parent / "channels.json"


def load() -> dict:
    return json.loads(STORE.read_text()) if STORE.exists() else {}


def save(d: dict) -> None:
    STORE.write_text(json.dumps(d, ensure_ascii=False, indent=1))


def grab(handle: str) -> tuple[str, list[dict]]:
    url = handle if handle.startswith("http") else f"https://www.youtube.com/{handle}/videos"
    cmd = [YTDLP, "--flat-playlist", "--dump-json", "--ignore-errors",
           "--extractor-args", "youtubetab:approximate_date", url]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    rows = []
    for line in res.stdout.splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("id") and d.get("duration"):
            rows.append({
                "id": d["id"],
                "title": d.get("title") or "",
                "channel": d.get("channel") or d.get("uploader") or handle,
                "duration": int(d.get("duration") or 0),
                "views": int(d.get("view_count") or 0),
            })
    return handle, rows


def mmss(s: int) -> str:
    return f"{s // 60}:{s % 60:02d}"


def cmd_add(handles: list[str]) -> None:
    store = load()
    todo = [h for h in handles if h not in store]
    if not todo:
        print("全部已在快取中")
        return
    with ThreadPoolExecutor(max_workers=4) as ex:
        for handle, rows in ex.map(grab, todo):
            store[handle] = rows
            print(f"{handle:<34} {len(rows):>4} 支")
    save(store)


def cmd_find(args: list[str]) -> None:
    store = load()
    only = None
    if "--ch" in args:
        i = args.index("--ch")
        only = args[i + 1].lower()
        args = args[:i] + args[i + 2:]
    minv = 0
    if "--minv" in args:
        i = args.index("--minv")
        minv = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    terms = [t.lower() for t in args]
    hits = []
    for handle, rows in store.items():
        if only and only not in handle.lower() and only not in (rows[0]["channel"].lower() if rows else ""):
            continue
        for r in rows:
            t = r["title"].lower()
            if all(re.search(re.escape(x), t) for x in terms) and r["views"] >= minv:
                hits.append(r)
    hits.sort(key=lambda r: -r["views"])
    for r in hits[:40]:
        print(f"{r['id']} {mmss(r['duration']):>7} {r['views']:>9,} "
              f"{r['channel'][:20]:<20} {r['title'][:60]}")
    print(f"— {len(hits)} 筆")


def cmd_stats() -> None:
    store = load()
    total = 0
    for handle, rows in sorted(store.items()):
        total += len(rows)
        name = rows[0]["channel"] if rows else "?"
        print(f"{handle:<34} {len(rows):>4} 支  {name[:28]}")
    print(f"\n共 {len(store)} 個頻道 / {total} 支影片")


if __name__ == "__main__":
    sub, *rest = sys.argv[1:] or ["stats"]
    {"add": lambda: cmd_add(rest), "find": lambda: cmd_find(rest),
     "stats": cmd_stats}[sub]()
