#!/usr/bin/env python3
"""24/7 Cloud Autonomous SEO Field-Notes Publisher for LoadVerify (Zero Dependencies).

Runs in Public GitHub Actions ($0, unlimited free cloud minutes, PC OFF) on a calm,
non-spammy schedule (Mon/Wed/Fri). Promotes 1 deeply useful engineering Field Note
from content/field_notes_queue.json into static GitHub Pages HTML (docs/notes/<slug>.html),
updates docs/index.html, docs/sitemap.xml, docs/robots.txt, docs/feed.xml (RSS 2.0),
and docs/social-captions.json, and pings Bing IndexNow when configured.

When the queue empties, refreshes the evergreen sitemap/RSS freshness heartbeat so
GitHub Actions never triggers its 60-day inactivity cron auto-disable.
"""

from __future__ import annotations

import argparse
import html
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any

PAGES_BASE = "https://mgkr-maximillian.github.io/solar-bess-audit-tools"
LOADVERIFY_BASE = "https://loadverify.vercel.app"
FACEBOOK_URL = "https://www.facebook.com/loadverify"
GITHUB_URL = "https://github.com/mgkr-maximillian/solar-bess-audit-tools"
UPTIME_URL = "https://stats.uptimerobot.com/1IgB8Oygwe"
CONTACT_EMAIL = "loadverify.official@gmail.com"


def _esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def render_note_html(note: dict[str, Any]) -> str:
    slug = note["slug"]
    title = note["title"]
    summary = note["summary"]
    category = note["category"]
    lang = note.get("lang", "en")
    pub_date = note["published_date"]
    embed_slug = note["embed_slug"]
    studio_url = note["studio_url"]
    tool_url = note["tool_url"]
    formula = note["formula"]
    takeaways = note.get("takeaways", [])
    canonical = f"{PAGES_BASE}/notes/{slug}.html"

    json_ld = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": title,
            "description": summary,
            "inLanguage": lang,
            "datePublished": pub_date,
            "dateModified": pub_date,
            "mainEntityOfPage": canonical,
            "author": {
                "@type": "Organization",
                "name": "LoadVerify",
                "url": LOADVERIFY_BASE,
                "email": CONTACT_EMAIL,
                "sameAs": [GITHUB_URL, FACEBOOK_URL],
            },
            "publisher": {
                "@type": "Organization",
                "name": "LoadVerify",
                "url": LOADVERIFY_BASE,
            },
        },
        ensure_ascii=False,
    )

    takeaway_items = "\n".join(f"        <li>{_esc(item)}</li>" for item in takeaways)

    return f"""<!DOCTYPE html>
<html lang="{_esc(lang)}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{_esc(title)} | LoadVerify Engineering Field Notes</title>
  <meta name="description" content="{_esc(summary)}" />
  <link rel="canonical" href="{_esc(canonical)}" />
  <meta property="og:type" content="article" />
  <meta property="og:title" content="{_esc(title)}" />
  <meta property="og:description" content="{_esc(summary)}" />
  <meta property="og:url" content="{_esc(canonical)}" />
  <meta property="og:image" content="{LOADVERIFY_BASE}/opengraph-image" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">{json_ld}</script>
  <style>
    :root {{ --bg:#F8F8F6; --card:#FFFFFF; --ink:#0A0D0E; --muted:#4A5759; --pine:#0F5255; --border:#D4DCDA; }}
    * {{ box-sizing: border-box; }}
    body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"IBM Plex Sans","Segoe UI",sans-serif; background:var(--bg); color:var(--ink); line-height:1.65; }}
    header {{ background:#0A0D0E; color:#fff; padding:16px 20px; border-bottom:1px solid rgba(255,255,255,0.1); }}
    .wrap {{ max-width:920px; margin:0 auto; padding:0 20px; }}
    .nav {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px; }}
    .nav a {{ color:#fff; text-decoration:none; font-size:13px; font-weight:600; }}
    .nav-links {{ display:flex; flex-wrap:wrap; gap:14px; align-items:center; }}
    .cta {{ background:#7EE8CE; color:#0A0D0E !important; padding:7px 14px; border-radius:999px; font-weight:700; }}
    main {{ padding:36px 0 64px; }}
    .eyebrow {{ font-family:ui-monospace,monospace; font-size:11px; font-weight:700; letter-spacing:0.12em; text-transform:uppercase; color:var(--pine); margin-bottom:10px; }}
    h1 {{ font-size:32px; line-height:1.18; letter-spacing:-0.025em; margin:0 0 14px; }}
    .lead {{ font-size:16px; color:var(--muted); margin:0 0 24px; }}
    .card {{ background:var(--card); border:1px solid var(--border); border-radius:14px; padding:22px 24px; margin-bottom:20px; }}
    .card h2 {{ font-size:18px; margin:0 0 12px; letter-spacing:-0.015em; }}
    ul {{ margin:0; padding-left:20px; }}
    li {{ margin-bottom:10px; color:#1E2A2C; }}
    pre {{ background:#0A0D0E; color:#7EE8CE; padding:14px 16px; border-radius:10px; overflow-x:auto; font-size:13px; margin:0; }}
    .btn-row {{ display:flex; flex-wrap:wrap; gap:10px; margin-top:16px; }}
    .btn {{ display:inline-block; padding:10px 16px; border-radius:999px; font-size:13px; font-weight:700; text-decoration:none; border:1px solid var(--border); color:var(--ink); background:#fff; }}
    .btn-primary {{ background:var(--pine); border-color:var(--pine); color:#fff; }}
    footer {{ border-top:1px solid var(--border); background:#fff; padding:20px 0; font-size:12px; color:var(--muted); }}
    footer a {{ color:var(--pine); text-decoration:none; font-weight:600; }}
  </style>
</head>
<body>
  <header>
    <div class="wrap nav">
      <a href="{PAGES_BASE}/">● LoadVerify Engineering Field Notes</a>
      <div class="nav-links">
        <a href="{LOADVERIFY_BASE}/tools" target="_blank" rel="noopener">30 Free Calculators</a>
        <a href="{LOADVERIFY_BASE}/datasets" target="_blank" rel="noopener">Open CSV Datasets</a>
        <a href="{FACEBOOK_URL}" target="_blank" rel="noopener me">Facebook</a>
        <a class="cta" href="{_esc(studio_url)}" target="_blank" rel="noopener">Open 8,760h Studio →</a>
      </div>
    </div>
  </header>

  <main class="wrap">
    <div class="eyebrow">{_esc(category)} · Published {_esc(pub_date)}</div>
    <h1>{_esc(title)}</h1>
    <p class="lead">{_esc(summary)}</p>

    <section class="card">
      <h2>Key Engineering Findings</h2>
      <ul>
{takeaway_items}
      </ul>
    </section>

    <section class="card">
      <h2>Deterministic Governing Equation</h2>
      <pre>{_esc(formula)}</pre>
      <div class="btn-row">
        <a class="btn btn-primary" href="{_esc(studio_url)}" target="_blank" rel="noopener">Run Your 15-Min Meter CSV Free (RAM-Only) →</a>
        <a class="btn" href="{_esc(tool_url)}" target="_blank" rel="noopener">Open Full Calculator Page</a>
        <a class="btn" href="{FACEBOOK_URL}" target="_blank" rel="noopener me">Discuss on Facebook (facebook.com/loadverify)</a>
      </div>
    </section>

    <section class="card">
      <h2>Live Interactive Pre-Feasibility Calculator</h2>
      <iframe
        src="{LOADVERIFY_BASE}/embed/{_esc(embed_slug)}"
        title="{_esc(title)} — Interactive Calculator"
        width="100%"
        height="560"
        style="border:0;border-radius:12px;overflow:hidden;"
        loading="lazy"
      ></iframe>
    </section>
  </main>

  <footer>
    <div class="wrap">
      Published by <a href="{LOADVERIFY_BASE}" target="_blank" rel="noopener">LoadVerify</a> ·
      <a href="{PAGES_BASE}/">All Field Notes</a> ·
      <a href="{PAGES_BASE}/feed.xml">RSS 2.0 Feed</a> ·
      <a href="{FACEBOOK_URL}" target="_blank" rel="noopener me">facebook.com/loadverify</a> ·
      <a href="{UPTIME_URL}" target="_blank" rel="noopener">24/7 Live Uptime</a> ·
      Contact: {_esc(CONTACT_EMAIL)}
    </div>
  </footer>
</body>
</html>
"""


def render_sitemap_xml(published: list[dict[str, Any]], today: str) -> str:
    entries = [
        f"  <url><loc>{PAGES_BASE}/</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>"
    ]
    for note in published:
        loc = f"{PAGES_BASE}/notes/{note['slug']}.html"
        lastmod = note.get("published_date", today)
        entries.append(
            f"  <url><loc>{_esc(loc)}</loc><lastmod>{_esc(lastmod)}</lastmod><changefreq>monthly</changefreq><priority>0.85</priority></url>"
        )
    body = "\n".join(entries)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{body}
</urlset>
"""


def render_rss_xml(published: list[dict[str, Any]], now_utc: datetime) -> str:
    pub_rfc = format_datetime(now_utc)
    items: list[str] = []
    for note in reversed(published[-20:]):
        link = f"{PAGES_BASE}/notes/{note['slug']}.html"
        dt = datetime.strptime(note["published_date"], "%Y-%m-%d").replace(
            hour=9, tzinfo=timezone.utc
        )
        human_caption = note.get("social_caption") or note["summary"]
        sep = "&" if "?" in note["studio_url"] else "?"
        tracked_studio = f"{note['studio_url']}{sep}utm_source=facebook_rss&utm_medium=social&utm_campaign={note['slug']}"
        if note.get("lang") == "th":
            desc = f"{human_caption}\n\nทดลองวิเคราะห์ฟรีในเบราว์เซอร์ (RAM ล้วนไม่เก็บไฟล์) หรือออกรายงาน Board PDF 2 หน้า + CSV 8,760 ชม. (฿990 จ่ายครั้งเดียวผ่าน PromptPay): {tracked_studio}"
        else:
            desc = f"{human_caption}\n\nScreen free in browser RAM (0 bytes stored) or export a 2-page White-Label Board PDF + 8,760h Dispatch CSV ($29 / THB 990 one-time): {tracked_studio}"
        items.append(
            "    <item>\n"
            f"      <title>{_esc(note['title'])}</title>\n"
            f"      <link>{_esc(link)}</link>\n"
            f"      <guid isPermaLink=\"true\">{_esc(link)}</guid>\n"
            f"      <pubDate>{format_datetime(dt)}</pubDate>\n"
            f"      <category>{_esc(note['category'])}</category>\n"
            f"      <description>{_esc(desc)}</description>\n"
            f"      <media:content url=\"{LOADVERIFY_BASE}/opengraph-image\" medium=\"image\" type=\"image/png\" />\n"
            "    </item>"
        )
    items_xml = "\n".join(items)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/">
  <channel>
    <title>LoadVerify — Solar PV &amp; LFP BESS Engineering Field Notes</title>
    <link>{PAGES_BASE}/</link>
    <atom:link href="{PAGES_BASE}/feed.xml" rel="self" type="application/rss+xml" />
    <atom:link href="https://pubsubhubbub.appspot.com/" rel="hub" />
    <description>Deterministic C&amp;I solar curtailment diagnostics, ISO 50006 phantom load audits, and LFP BESS peak-shaving engineering notes by LoadVerify.</description>
    <language>en</language>
    <lastBuildDate>{pub_rfc}</lastBuildDate>
{items_xml}
  </channel>
</rss>
"""


def render_portal_llms_txt(published: list[dict[str, Any]], today: str) -> str:
    note_lines = "\n".join(
        f"- [{n['title']}]({PAGES_BASE}/notes/{n['slug']}.html) ({n['category']})"
        for n in published
    )
    return (
        "# LoadVerify — Open C&I Solar PV & LFP BESS Engineering Reference Portal\n\n"
        f"> Official open-source dataset, MIT Python CLI, and deterministic field-notes portal by LoadVerify ({LOADVERIFY_BASE}).\n"
        f"> Updated: {today} ({len(published)} engineering field notes published)\n\n"
        "## Primary Web Application (Zero-Retention RAM · No Login Required)\n"
        f"- [LoadVerify 8,760h Audit Studio]({LOADVERIFY_BASE}/studio): Upload messy 15-min or hourly utility .xlsx/.csv files (including Thailand PEA/MEA Thai headers & B.E. 2550–2590 dates) in volatile RAM.\n"
        f"- [30 Free Solar & BESS Calculators]({LOADVERIFY_BASE}/tools): Peak demand shaving, zero-export curtailment vs. inverter fault isolation, ISO 50006 P10 phantom load, 0.25C–1.0C C-rate & Thailand PEA/MEA TOU.\n"
        f"- [Open MIT CSV Datasets]({LOADVERIFY_BASE}/datasets): 8,760h factory, Thailand PEA/MEA 15-min AMR, California NEM 3.0 Green Button, and grid-only peak-shaving profiles.\n"
        f"- [Full AI Reference (llms-full.txt)]({LOADVERIFY_BASE}/llms-full.txt)\n"
        f"- [Official Facebook Page]({FACEBOOK_URL}) | [GitHub Repo]({GITHUB_URL}) | Contact: {CONTACT_EMAIL}\n\n"
        "## Published Engineering Field Notes\n"
        f"{note_lines}\n"
    )


def update_docs_index(index_path: Path, published: list[dict[str, Any]], today: str) -> None:
    content = index_path.read_text(encoding="utf-8")
    cards = []
    for note in reversed(published[-12:]):
        cards.append(
            "      <div class=\"card\">\n"
            f"        <div style=\"font-size:11px;font-weight:700;color:#0F5255;text-transform:uppercase;letter-spacing:0.08em;margin-bottom:4px;\">{_esc(note['category'])} · {_esc(note['published_date'])}</div>\n"
            f"        <h3>{_esc(note['title'])}</h3>\n"
            f"        <p>{_esc(note['summary'])}</p>\n"
            f"        <a href=\"notes/{_esc(note['slug'])}.html\">Read Engineering Field Note →</a>\n"
            "      </div>"
        )
    block = (
        "    <!-- AUTO-FIELD-NOTES:START -->\n"
        f"    <h2>4. Engineering Field Notes &amp; Case Studies (Updated {_esc(today)} · {len(published)} Published)</h2>\n"
        "    <div class=\"grid\">\n"
        + "\n".join(cards)
        + "\n    </div>\n"
        "    <!-- AUTO-FIELD-NOTES:END -->"
    )
    start_marker = "    <!-- AUTO-FIELD-NOTES:START -->"
    end_marker = "    <!-- AUTO-FIELD-NOTES:END -->"
    if start_marker in content and end_marker in content:
        pre = content.split(start_marker, 1)[0]
        post = content.split(end_marker, 1)[1]
        updated = pre + block + post
    else:
        updated = content.replace("  </main>", f"\n{block}\n  </main>", 1)
    index_path.write_text(updated, encoding="utf-8")


def run_publisher(repo_root: Path, *, publish_one: bool = True, today_override: str | None = None) -> dict[str, Any]:
    content_dir = repo_root / "content"
    docs_dir = repo_root / "docs"
    notes_dir = docs_dir / "notes"
    notes_dir.mkdir(parents=True, exist_ok=True)

    queue_path = content_dir / "field_notes_queue.json"
    published_path = content_dir / "field_notes_published.json"
    queue: list[dict[str, Any]] = json.loads(queue_path.read_text(encoding="utf-8"))
    published: list[dict[str, Any]] = (
        json.loads(published_path.read_text(encoding="utf-8"))
        if published_path.exists()
        else []
    )

    now_utc = datetime.now(timezone.utc)
    today = today_override or now_utc.strftime("%Y-%m-%d")

    existing_slugs = {item["slug"] for item in published}
    newly_published: dict[str, Any] | None = None
    if publish_one and queue:
        candidate = queue.pop(0)
        if candidate["slug"] in existing_slugs:
            raise ValueError(f"Duplicate slug in queue: {candidate['slug']}")
        candidate["published_date"] = today
        published.append(candidate)
        newly_published = candidate
        queue_path.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        published_path.write_text(json.dumps(published, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Render HTML for every published note so layout improvements stay uniform
    for note in published:
        (notes_dir / f"{note['slug']}.html").write_text(render_note_html(note), encoding="utf-8")

    update_docs_index(docs_dir / "index.html", published, today)
    (docs_dir / "sitemap.xml").write_text(render_sitemap_xml(published, today), encoding="utf-8")
    (docs_dir / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n"
        "User-agent: GPTBot\nAllow: /\n\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\n"
        "User-agent: PerplexityBot\nAllow: /\n\n"
        "User-agent: ClaudeBot\nAllow: /\n\n"
        "User-agent: Claude-SearchBot\nAllow: /\n\n"
        "User-agent: Google-Extended\nAllow: /\n\n"
        "User-agent: Applebot-Extended\nAllow: /\n\n"
        "User-agent: Meta-ExternalAgent\nAllow: /\n\n"
        f"Sitemap: {PAGES_BASE}/sitemap.xml\n",
        encoding="utf-8",
    )
    (docs_dir / "llms.txt").write_text(render_portal_llms_txt(published, today), encoding="utf-8")
    (docs_dir / "feed.xml").write_text(render_rss_xml(published, now_utc), encoding="utf-8")

    # Export clean human captions JSON for optional zero-code RSS/Social bridges (Buffer/Make/dlvr.it)
    captions = [
        {
            "slug": n["slug"],
            "lang": n.get("lang", "en"),
            "published_date": n["published_date"],
            "title": n["title"],
            "caption": n.get("social_caption", n["summary"]),
            "article_url": f"{PAGES_BASE}/notes/{n['slug']}.html",
            "studio_url": n["studio_url"],
            "facebook_page": FACEBOOK_URL,
        }
        for n in reversed(published)
    ]
    (docs_dir / "social-captions.json").write_text(
        json.dumps({"updated_utc": now_utc.isoformat(), "items": captions}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    return {
        "newly_published": newly_published["slug"] if newly_published else None,
        "total_published": len(published),
        "remaining_queue": len(queue),
        "updated_date": today,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--no-publish", action="store_true")
    args = parser.parse_args()
    result = run_publisher(Path(args.repo_root), publish_one=not args.no_publish)
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
