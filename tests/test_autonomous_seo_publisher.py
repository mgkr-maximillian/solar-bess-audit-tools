from __future__ import annotations

import json
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.autonomous_seo_publisher import run_publisher


REPO_ROOT = Path(__file__).resolve().parent.parent


class TestAutonomousSeoPublisher(unittest.TestCase):
    def test_publishes_clean_html_sitemap_rss_and_zero_pii(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(REPO_ROOT / "content", root / "content")
            shutil.copytree(REPO_ROOT / "docs", root / "docs")
            if (root / "content" / "field_notes_published.json").exists():
                (root / "content" / "field_notes_published.json").unlink()

            res = run_publisher(root, publish_one=True, today_override="2026-12-10")
            self.assertIsNotNone(res["newly_published"])
            self.assertEqual(res["total_published"], 1)

            note_html = (root / "docs" / "notes" / f"{res['newly_published']}.html").read_text(encoding="utf-8")
            self.assertIn("TechArticle", note_html)
            self.assertIn("https://loadverify.vercel.app/embed/", note_html)
            self.assertIn("https://www.facebook.com/loadverify", note_html)
            self.assertIn("loadverify.official@gmail.com", note_html)
            self.assertNotIn("mgkr.maximillian@gmail.com", note_html)

            # Validate sitemap.xml and RSS 2.0 feed.xml parse cleanly as XML
            sm_root = ET.fromstring((root / "docs" / "sitemap.xml").read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(list(sm_root)), 2)

            rss_root = ET.fromstring((root / "docs" / "feed.xml").read_text(encoding="utf-8"))
            self.assertEqual(rss_root.tag, "rss")

            captions = json.loads((root / "docs" / "social-captions.json").read_text(encoding="utf-8"))
            self.assertEqual(len(captions["items"]), 1)


if __name__ == "__main__":
    unittest.main()
