#!/usr/bin/env python3
"""策展用的 YouTube 搜尋快取。

一次跑一組查詢，結果存進 tools/pool.json，再用 --show 以緊湊格式列出候選。
同一個查詢跑第二次直接讀快取，不重打網路——策展要反覆比較，不該每次都等。

用法：
    python3 tools/ytsearch.py -n 10 "查詢一" "查詢二" …   # 搜尋並列出
    python3 tools/ytsearch.py --show "查詢一"              # 只列快取
    python3 tools/ytsearch.py --meta VIDEOID …            # 補單支影片中繼資料
"""

from __future__ import annotations

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

YTDLP = str(Path(__file__).resolve().parents[1] / ".venv" / "bin" / "yt-dlp")
POOL = Path(__file__).resolve().parent / "pool.json"
FIELDS = ("id", "title", "channel", "duration", "view_count")


def load() -> dict:
    return json.loads(POOL.read_text()) if POOL.exists() else {}


def save(pool: dict) -> None:
    POOL.write_text(json.dumps(pool, ensure_ascii=False, indent=1))


def search(query: str, n: int) -> list[dict]:
    cmd = [YTDLP, "--flat-playlist", "--dump-json", "--ignore-errors",
           f"ytsearch{n}:{query}"]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    out = []
    for line in res.stdout.splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("id"):
            out.append({k: d.get(k) for k in FIELDS})
    return out


def meta(vid: str) -> dict | None:
    """單支影片的權威中繼資料，用來產 video-meta.json。"""
    cmd = [YTDLP, "--dump-json", "--skip-download", "--ignore-no-formats-error",
           f"https://www.youtube.com/watch?v={vid}"]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    try:
        d = json.loads(res.stdout)
    except json.JSONDecodeError:
        return None
    return {"status": "OK", "seconds": int(d.get("duration") or 0),
            "views": int(d.get("view_count") or 0),
            "channel": d.get("channel") or "", "title": d.get("title") or ""}


def mmss(sec) -> str:
    if not sec:
        return "?"
    return f"{int(sec) // 60}:{int(sec) % 60:02d}"


def show(query: str, rows: list[dict]) -> None:
    print(f"\n### {query}")
    for r in rows:
        v = r.get("view_count") or 0
        flag = "!" if v < 3000 else " "
        print(f"{flag}{r['id']} {mmss(r.get('duration')):>6} {v:>9,} "
              f"{(r.get('channel') or '')[:18]:<18} {(r.get('title') or '')[:52]}")


def main() -> int:
    args = sys.argv[1:]
    pool = load()

    if "--meta" in args:
        vids = [a for a in args if a != "--meta"]
        with ThreadPoolExecutor(max_workers=6) as ex:
            got = dict(zip(vids, ex.map(meta, vids)))
        print(json.dumps({k: v for k, v in got.items() if v}, ensure_ascii=False))
        return 0

    show_only = "--show" in args
    args = [a for a in args if a != "--show"]
    n = 8
    if "-n" in args:
        i = args.index("-n")
        n = int(args[i + 1])
        args = args[:i] + args[i + 2:]

    todo = [q for q in args if not show_only and q not in pool]
    if todo:
        with ThreadPoolExecutor(max_workers=5) as ex:
            for q, rows in zip(todo, ex.map(lambda q: search(q, n), todo)):
                pool[q] = rows
        save(pool)

    for q in args:
        show(q, pool.get(q, []))
    return 0


if __name__ == "__main__":
    sys.exit(main())
