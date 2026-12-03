import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_humanize as ch  # noqa: E402


class CheckerTests(unittest.TestCase):
    def test_code_blocks_and_inline_code_are_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "en-sample.md"
            p.write_text(
                "---\nslug: demo\ndate: 2026-12-03\n---\n\n"
                "Clean sentence with `seamlessly` inside inline code.\n\n"
                "```text\nThis seamlessly uses delve — inside a code block.\n```\n",
                encoding="utf-8",
            )
            findings = ch.scan_file(p, "en")
            self.assertEqual(findings, [])

    def test_detects_language_specific_tells(self):
        samples = {
            "en": ("post.md", "We seamlessly delve into the landscape — right now.\n", {"COMMON-01", "EN-01"}),
            "ko": ("ko.md", "이 글에서는 비침투적인 기능이 만들어지고 있습니다.\n", {"KO-01", "KO-02", "KO-03"}),
            "ja": ("ja.md", "シームレスに実行することができます。\n", {"JA-01", "JA-02"}),
            "zh-Hans": ("zh-Hans.md", "值得注意的是，它能在当地无缝运行。\n", {"ZH-01", "ZH-02"}),
            "zh-Hant": ("zh-Hant.md", "值得注意的是，這個客戶端會顯示報錯。\n", {"ZHT-01", "ZHT-02"}),
            "es": ("es.md", "Cabe destacar que soporta varias CLIs sin fisuras.\n", {"ES-01", "ES-02"}),
            "de": ("de.md", "Darüber hinaus arbeitet das Tool nahtlos.\n", {"DE-01"}),
            "fr": ("fr.md", "Force est de constater qu'il marche de manière transparente.\n", {"FR-01"}),
            "pt-BR": ("pt-BR.md", "Vale ressaltar que o invólucro funciona sem esforço.\n", {"PT-01", "PT-02"}),
        }
        with tempfile.TemporaryDirectory() as tmp:
            for lang, (name, content, expected_ids) in samples.items():
                p = Path(tmp) / name
                p.write_text(content, encoding="utf-8")
                found_ids = {f.rule_id for f in ch.scan_file(p, lang)}
                self.assertTrue(
                    expected_ids.issubset(found_ids),
                    f"lang={lang}: expected {expected_ids}, got {found_ids}",
                )

    def test_json_fidelity_catches_key_and_placeholder_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            orig = Path(tmp) / "orig.json"
            good = Path(tmp) / "good.json"
            bad = Path(tmp) / "bad.json"
            orig.write_text(
                json.dumps({"title": "Read in {n} min", "link": "See [post](blog:demo)"}, ensure_ascii=False),
                encoding="utf-8",
            )
            good.write_text(
                json.dumps({"title": "{n}분 읽기", "link": "[글 보기](blog:demo)"}, ensure_ascii=False),
                encoding="utf-8",
            )
            bad.write_text(
                json.dumps({"title": "5분 읽기", "link": "[글 보기](blog:other)"}, ensure_ascii=False),
                encoding="utf-8",
            )
            self.assertEqual(ch.check_fidelity(orig, good), [])
            issues = ch.check_fidelity(orig, bad)
            self.assertTrue(issues)

    def test_markdown_fidelity_checks_front_matter_urls_and_numbers(self):
        with tempfile.TemporaryDirectory() as tmp:
            orig = Path(tmp) / "orig.md"
            good = Path(tmp) / "good.md"
            bad = Path(tmp) / "bad.md"
            orig.write_text(
                "---\nslug: code-mode\ndate: 2026-12-03\n---\n\n"
                "Measured 4,459 runs in [Yardlet](https://yardlet.app)[^1].\n",
                encoding="utf-8",
            )
            good.write_text(
                "---\nslug: code-mode\ndate: 2026-12-03\n---\n\n"
                "[Yardlet](https://yardlet.app)에서 4,459회 측정했다[^1].\n",
                encoding="utf-8",
            )
            bad.write_text(
                "---\nslug: changed\ndate: 2026-12-03\n---\n\n"
                "Measured 4,459 runs and 999 extra.\n",
                encoding="utf-8",
            )
            self.assertEqual(ch.check_fidelity(orig, good), [])
            issues = ch.check_fidelity(orig, bad)
            self.assertGreaterEqual(len(issues), 3)


if __name__ == "__main__":
    unittest.main()
