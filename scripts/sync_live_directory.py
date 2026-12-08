"""Sync live LoadVerify calculator links and verified uptime into the public reference repo."""

from __future__ import annotations

import json
import re
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SITE_URL = "https://loadverify-six.vercel.app"
API_URL = "https://loadverify-api.onrender.com"
TOOL_LINK_RE = re.compile(
    r"^- \[([^\]]+)\]\((https://loadverify-six\.vercel\.app/tools/([a-z0-9-]+))\)",
    re.MULTILINE,
)
START_MARKER = "<!-- AUTO-SYNC-CALCULATORS:START -->"
END_MARKER = "<!-- AUTO-SYNC-CALCULATORS:END -->"
BADGE_RE = re.compile(
    r"https://img\.shields\.io/badge/\d+_Free_Calculators-Explore-0A0D0E\?style=for-the-badge"
)


def fetch_text(url: str, timeout: float = 60.0) -> tuple[str, int]:
    req = urllib.request.Request(
        url, headers={"User-Agent": "LoadVerify-Public-Directory-Sync/1.0"}
    )
    t0 = time.monotonic()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("utf-8", errors="replace")
        return body, int((time.monotonic() - t0) * 1000)


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    llms_body, web_ms = fetch_text(f"{SITE_URL}/llms.txt", timeout=30.0)
    api_body, api_ms = fetch_text(f"{API_URL}/api/health", timeout=90.0)
    api_json = json.loads(api_body)

    tools = TOOL_LINK_RE.findall(llms_body)
    if not tools:
        raise RuntimeError("No calculator links found in live llms.txt")

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    table_rows = [
        "| Tool / Calculator | Direct Link |",
        "|---|---|",
        f"| **8,760h Audit Studio (CSV / Excel)** | [loadverify-six.vercel.app/studio]({SITE_URL}/studio) |",
        f"| **Playable 10-Device Microgrid Sandbox** | [loadverify-six.vercel.app/#sandbox]({SITE_URL}/#sandbox) |",
    ]
    for title, full_url, slug in tools:
        table_rows.append(f"| **{title}** | [/tools/{slug}]({full_url}) |")

    block = f"{START_MARKER}\n" + "\n".join(table_rows) + f"\n{END_MARKER}"

    readme_path = repo_root / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    readme = BADGE_RE.sub(
        f"https://img.shields.io/badge/{len(tools)}_Free_Calculators-Explore-0A0D0E?style=for-the-badge",
        readme,
    )
    if START_MARKER in readme and END_MARKER in readme:
        readme = re.sub(
            rf"{re.escape(START_MARKER)}[\s\S]*?{re.escape(END_MARKER)}",
            block,
            readme,
        )
    else:
        readme = readme.rstrip() + "\n\n## Live Calculator Index\n\n" + block + "\n"
    readme_path.write_text(readme, encoding="utf-8")

    status_md = (
        "# LoadVerify — Live Verified Production Status\n\n"
        f"- **Last Verified (UTC):** `{now_utc}`\n"
        f"- **Live Web Studio:** [{SITE_URL}]({SITE_URL}) (`{web_ms} ms`)\n"
        f"- **Live Engineering API:** `{api_json.get('status', 'unknown').upper()}` (`{api_ms} ms`)\n"
        f"- **Zero-Retention RAM Architecture:** `{api_json.get('zero_retention')}`\n"
        f"- **Live Free Engineering Calculators Indexed:** `{len(tools)}` ([Browse All Calculators]({SITE_URL}/tools))\n"
    )
    (repo_root / "LIVE_STATUS.md").write_text(status_md, encoding="utf-8")
    print(f"Synced {len(tools)} live calculators at {now_utc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
