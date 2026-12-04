#!/usr/bin/env python3
"""Sync latest bilingual articles from aisubmart.com RSS feeds into README.md,
README.en.md, and latest-posts.json. Zero external dependencies (stdlib only).
"""

from __future__ import annotations

import email.utils
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEEDS = {
    "zh": "https://aisubmart.com/feed.xml",
    "en": "https://aisubmart.com/en/feed.xml",
}
MAX_ITEMS = 10
USER_AGENT = "ai-subscription-prices-sync/1.0 (+https://github.com/Eric-zou9527/ai-subscription-prices)"


def fetch_feed(url: str, limit: int = MAX_ITEMS) -> list[dict[str, str]]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read()
    root = ET.fromstring(raw)
    items: list[dict[str, str]] = []
    for node in root.findall("./channel/item")[:limit]:
        title = (node.findtext("title") or "").strip()
        link = (node.findtext("link") or "").strip()
        pub_raw = (node.findtext("pubDate") or "").strip()
        desc = (node.findtext("description") or "").strip()
        date_str = ""
        if pub_raw:
            try:
                dt = email.utils.parsedate_to_datetime(pub_raw)
                date_str = dt.strftime("%Y-%m-%d")
            except (TypeError, ValueError):
                date_str = pub_raw[:10]
        if title and link:
            items.append(
                {
                    "date": date_str,
                    "title": title,
                    "url": link,
                    "summary": desc,
                }
            )
    return items


def format_markdown_list(items: list[dict[str, str]]) -> str:
    lines = []
    for item in items:
        prefix = f"`{item['date']}` · " if item["date"] else ""
        # Escape brackets in titles if any
        title = item["title"].replace("[", "\\[").replace("]", "\\]")
        lines.append(f"- {prefix}[{title}]({item['url']})")
    return "\n".join(lines)


def replace_block(text: str, marker: str, body: str) -> str:
    start_tag = f"<!-- {marker}:START -->"
    end_tag = f"<!-- {marker}:END -->"
    pattern = re.compile(
        re.escape(start_tag) + r".*?" + re.escape(end_tag),
        flags=re.DOTALL,
    )
    replacement = f"{start_tag}\n{body}\n{end_tag}"
    if not pattern.search(text):
        raise RuntimeError(f"Missing marker pair {start_tag} / {end_tag}")
    return pattern.sub(lambda _: replacement, text, count=1)


def sync_verified_date(text: str, verified: str, is_en: bool) -> str:
    if is_en:
        return re.sub(
            r"(\*\*Last verified:\*\*\s*)\d{4}-\d{2}-\d{2}",
            rf"\g<1>{verified}",
            text,
            count=1,
        )
    return re.sub(
        r"(\*\*最新核对日期\*\*：\s*)\d{4}-\d{2}-\d{2}",
        rf"\g<1>{verified}",
        text,
        count=1,
    )


def main() -> int:
    prices_path = ROOT / "prices.json"
    prices = json.loads(prices_path.read_text(encoding="utf-8"))
    verified = prices.get("last_verified", "")

    zh_items = fetch_feed(FEEDS["zh"])
    en_items = fetch_feed(FEEDS["en"])

    if not zh_items or not en_items:
        print("Error: RSS feed returned empty items; aborting.", file=sys.stderr)
        return 1

    zh_readme = ROOT / "README.md"
    zh_text = zh_readme.read_text(encoding="utf-8").replace("\r\n", "\n")
    if verified:
        zh_text = sync_verified_date(zh_text, verified, is_en=False)
    zh_text = replace_block(zh_text, "AUTO-LATEST-ZH", format_markdown_list(zh_items))
    zh_readme.write_text(zh_text, encoding="utf-8", newline="\n")

    en_readme = ROOT / "README.en.md"
    en_text = en_readme.read_text(encoding="utf-8").replace("\r\n", "\n")
    if verified:
        en_text = sync_verified_date(en_text, verified, is_en=True)
    en_text = replace_block(en_text, "AUTO-LATEST-EN", format_markdown_list(en_items))
    en_readme.write_text(en_text, encoding="utf-8", newline="\n")

    latest_date = max(
        [i["date"] for i in zh_items + en_items if i["date"]],
        default=verified,
    )
    latest_json = {
        "latest_post_date": latest_date,
        "source_zh": FEEDS["zh"],
        "source_en": FEEDS["en"],
        "zh": zh_items,
        "en": en_items,
    }
    (ROOT / "latest-posts.json").write_text(
        json.dumps(latest_json, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    print(f"Synced {len(zh_items)} ZH + {len(en_items)} EN posts (latest: {latest_date}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
