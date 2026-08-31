"""喫茶ひだまり サイトのスモークテスト。

静的サイト（ビルドツールなし）向けの軽量チェックです。標準ライブラリのみを使用し、
外部依存はありません。

実行方法:
    python3 tests/test_site.py
"""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"


def read_index() -> str:
    return INDEX_HTML.read_text(encoding="utf-8")


class SiteSmokeTests(unittest.TestCase):
    def setUp(self):
        self.html = read_index()

    def test_index_html_exists(self):
        self.assertTrue(INDEX_HTML.exists(), "index.html が見つかりません")

    def test_referenced_local_assets_exist(self):
        """<link href> / <script src> で参照しているローカルファイルが実在するか確認する。"""
        local_refs = re.findall(r'(?:href|src)="([^"./][^"]*\.(?:css|js))"', self.html)
        self.assertTrue(local_refs, "ローカルアセットへの参照が見つかりませんでした")
        for ref in local_refs:
            asset_path = ROOT / ref
            self.assertTrue(asset_path.exists(), f"参照されているファイルが存在しません: {ref}")

    def test_no_duplicate_ids(self):
        """id 属性が重複していないか確認する（重複するとアンカーリンクや ARIA が壊れる）。"""
        ids = re.findall(r'\bid="([^"]+)"', self.html)
        duplicates = {i for i in ids if ids.count(i) > 1}
        self.assertFalse(duplicates, f"重複した id があります: {duplicates}")

    def test_internal_anchor_links_resolve(self):
        """href="#..." のリンクが、対応する id を持つ要素に解決できるか確認する。"""
        ids = set(re.findall(r'\bid="([^"]+)"', self.html))
        anchors = set(re.findall(r'href="#([^"]+)"', self.html))
        missing = anchors - ids
        self.assertFalse(missing, f"対応する id が存在しないアンカーリンクがあります: {missing}")

    def test_nav_toggle_has_accessible_label(self):
        """モバイルナビの開閉ボタンに aria-label が設定されているか確認する。"""
        self.assertRegex(self.html, r'class="nav-toggle"[^>]*aria-label="[^"]+"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
