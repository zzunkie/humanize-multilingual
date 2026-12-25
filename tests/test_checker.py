import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "check_humanize.py"
RUST_BIN = ROOT / "cli" / "target" / "debug" / "humanize-check"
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
            "en": ("post.md", "We seamlessly delve into the landscape — right now. This laid the groundwork for growth and warrants further deliberation.\n", {"COMMON-01", "EN-01", "EN-08"}),
            "ko": ("ko.md", "이 글에서는 비침투적인 기능이 만들어지고 있습니다. 마찰을 줄이고 토대를 깔았으며 면밀한 검토가 요구됩니다.\n", {"KO-01", "KO-02", "KO-03", "KO-10", "KO-11", "KO-12"}),
            "ja": ("ja.md", "シームレスに実行することができます。フリクションを減らし、さらなる精査が求められます。\n", {"JA-01", "JA-02", "JA-08"}),
            "zh-Hans": ("zh-Hans.md", "值得注意的是，它能在当地无缝运行。这套方案旨在降低摩擦并奠定坚实基础。\n", {"ZH-01", "ZH-02", "ZH-07"}),
            "zh-Hant": ("zh-Hant.md", "值得注意的是，這個客戶端會顯示報錯。這套方案旨在降低摩擦並奠定堅實基礎。\n", {"ZHT-01", "ZHT-02", "ZHT-05"}),
            "es": ("es.md", "Cabe destacar que soporta varias APIs sin fisuras. Esto busca reducir la fricción y sentar las bases para escalar.\n", {"ES-01", "ES-02", "ES-07"}),
            "de": ("de.md", "Darüber hinaus arbeitet das Tool nahtlos. Dieser Schritt soll Reibung reduzieren und bedarf einer weiteren Prüfung.\n", {"DE-01", "DE-06"}),
            "fr": ("fr.md", "Force est de constater qu'il marche de manière transparente. Ce changement vise à réduire la friction et mérite une analyse approfondie.\n", {"FR-01", "FR-07"}),
            "pt-BR": ("pt-BR.md", "Vale ressaltar que o invólucro funciona sem esforço. Essa mudança visa reduzir o atrito e lançar as bases para escalar.\n", {"PT-01", "PT-02", "PT-07"}),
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

    def test_korean_business_writing_rules(self):
        flagged = {
            "호출 한도를 걸었습니다.": "KO-13",
            "결제 기능을 붙였습니다.": "KO-13",
            "예약 서비스를 맡아 온 개발자입니다.": "KO-14",
            "두 번째 방식이 낫다고 봅니다.": "KO-15",
            "편하게 말씀해 주시면 안내합니다.": "KO-16",
            "화면이 깨졌을 때, 문의가 밀렸을 때 찾아 주세요.": "KO-16",
            "오류를 무상 수정하며, 사용료는 실비로 청구됩니다.": "KO-17",
        }
        natural = [
            "호출 한도를 설정했습니다.",
            "결제 기능을 추가했습니다.",
            "고객에게 전화를 걸었습니다.",
            "상자에 스티커를 붙였습니다.",
            "처음 맡은 프로젝트를 마쳤습니다.",
            "문의는 메일로 보내 주세요.",
        ]
        new_ids = {"KO-13", "KO-14", "KO-15", "KO-16", "KO-17"}
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "ko.md"
            for text, rule_id in flagged.items():
                p.write_text(text + "\n", encoding="utf-8")
                self.assertIn(rule_id, {f.rule_id for f in ch.scan_file(p, "ko", genre_arg="email")}, text)
            for text in natural:
                p.write_text(text + "\n", encoding="utf-8")
                self.assertFalse(new_ids & {f.rule_id for f in ch.scan_file(p, "ko", genre_arg="email")}, text)

    def test_installer_keeps_personal_style(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, "HOME": tmp}
            root = Path(tmp) / ".agents" / "skills" / "humanize-multilingual"
            personal = root / "personal" / "ko.md"
            install = ["bash", str(ROOT / "install.sh")]
            subprocess.run(install, env=env, check=True, capture_output=True)
            personal.parent.mkdir()
            personal.write_text("내 문체\n", encoding="utf-8")
            subprocess.run(install, env=env, check=True, capture_output=True)
            self.assertTrue(personal.exists())
            subprocess.run([*install, "--uninstall"], env=env, check=True, capture_output=True)
            self.assertTrue(personal.exists())
            self.assertFalse((root / "SKILL.md").exists())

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
                "---\nslug: cache-benchmark\ndate: 2026-12-03\n---\n\n"
                "Measured 1,240 runs in [ExampleApp](https://example.com)[^1].\n",
                encoding="utf-8",
            )
            good.write_text(
                "---\nslug: cache-benchmark\ndate: 2026-12-03\n---\n\n"
                "[ExampleApp](https://example.com)에서 1,240회 측정했다[^1].\n",
                encoding="utf-8",
            )
            bad.write_text(
                "---\nslug: changed\ndate: 2026-12-03\n---\n\n"
                "Measured 1,240 runs and 999 extra.\n",
                encoding="utf-8",
            )
            self.assertEqual(ch.check_fidelity(orig, good), [])
            issues = ch.check_fidelity(orig, bad)
            self.assertGreaterEqual(len(issues), 3)

    def test_custom_patterns_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            patterns = Path(tmp) / "custom_patterns.json"
            patterns.write_text(
                json.dumps(
                    {
                        "common": [
                            {
                                "id": "CUSTOM-01",
                                "severity": "warn",
                                "pattern": r"\bsynergy\b",
                                "ignore_case": True,
                                "message": "Avoid buzzword.",
                            }
                        ],
                        "languages": {"en": []},
                    }
                ),
                encoding="utf-8",
            )
            sample = Path(tmp) / "sample.md"
            sample.write_text("Synergy seamlessly works.\n", encoding="utf-8")
            rules_set = ch.load_patterns(patterns)
            findings = ch.scan_file(sample, "en", rules_set=rules_set)
            self.assertEqual([f.rule_id for f in findings], ["CUSTOM-01"])

    def test_genre_filtering_isolates_genre_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "mixed.md"
            sample.write_text(
                "I hope this email finds you well.\n"
                "Let's be honest. Drop your thoughts in the comments.\n"
                "Figures are not guaranteed production numbers.\n"
                "An unexpected error has occurred.\n"
                "Overall positive progress this quarter.\n"
                "This tool offers effortless setup.\n"
                "What's your take on this?\n",
                encoding="utf-8",
            )

            sns_ids = {f.rule_id for f in ch.scan_file(sample, "en", genre_arg="sns")}
            self.assertTrue({"GENRE-SNS-01", "GENRE-SNS-02", "EN-07"}.issubset(sns_ids))
            self.assertNotIn("GENRE-EMAIL-01", sns_ids)
            self.assertNotIn("GENRE-DECK-01", sns_ids)
            self.assertNotIn("GENRE-UI-01", sns_ids)
            self.assertNotIn("GENRE-REPORT-01", sns_ids)
            self.assertNotIn("GENRE-DOCS-01", sns_ids)

            email_ids = {f.rule_id for f in ch.scan_file(sample, "en", genre_arg="email")}
            self.assertIn("GENRE-EMAIL-01", email_ids)
            self.assertNotIn("GENRE-SNS-01", email_ids)
            self.assertNotIn("GENRE-SNS-02", email_ids)
            self.assertNotIn("GENRE-DECK-01", email_ids)
            self.assertNotIn("EN-07", email_ids)

            deck_ids = {f.rule_id for f in ch.scan_file(sample, "en", genre_arg="deck")}
            self.assertIn("GENRE-DECK-01", deck_ids)
            self.assertNotIn("GENRE-SNS-01", deck_ids)
            self.assertNotIn("GENRE-EMAIL-01", deck_ids)

            all_ids = {f.rule_id for f in ch.scan_file(sample, "en", genre_arg="all")}
            expected_all = {
                "GENRE-SNS-01",
                "GENRE-SNS-02",
                "GENRE-DECK-01",
                "GENRE-UI-01",
                "GENRE-EMAIL-01",
                "GENRE-REPORT-01",
                "GENRE-DOCS-01",
                "EN-07",
            }
            self.assertTrue(expected_all.issubset(all_ids), f"missing {expected_all - all_ids}")

    def test_multilingual_genre_rules(self):
        samples = [
            ("ko", "sns", "솔직히 말씀드릴게요. 댓글로 의견을 나눠 주세요.\n", {"GENRE-SNS-01", "GENRE-SNS-02"}),
            ("ko", "deck", "운영 확정 수치가 아닙니다. 상황에 따라 일정은 변동될 수 있습니다.\n", {"GENRE-DECK-01"}),
            ("ko", "ui", "프로젝트가 존재하지 않습니다. 다시 시도해 주시기 바랍니다.\n", {"GENRE-UI-01"}),
            ("ko", "email", "바쁘신 와중에 연락드립니다. 귀사의 무궁한 발전을 기원합니다.\n", {"GENRE-EMAIL-01"}),
            ("ko", "report", "전반적으로 긍정적인 성과를 확인했습니다.\n", {"GENRE-REPORT-01"}),
            ("ko", "docs", "강력하고 직관적인 CLI입니다.\n", {"GENRE-DOCS-01"}),
            ("ja", "sns", "正直に言います。コメントで教えてください。\n", {"GENRE-SNS-01", "GENRE-SNS-02"}),
            ("zh-Hans", "deck", "数据仅供参考，不构成承诺。\n", {"GENRE-DECK-01"}),
            ("zh-Hant", "ui", "發生了非預期的錯誤。\n", {"GENRE-UI-01"}),
            ("es", "email", "Espero que este correo te encuentre bien.\n", {"GENRE-EMAIL-01"}),
            ("de", "sns", "Ehrlich gesagt, schreib es in die Kommentare.\n", {"GENRE-SNS-01", "GENRE-SNS-02"}),
            ("fr", "email", "J'espère que cet e-mail vous trouve bien.\n", {"GENRE-EMAIL-01"}),
            ("pt-BR", "sns", "Sendo bem sincero, conta nos comentários.\n", {"GENRE-SNS-01", "GENRE-SNS-02"}),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for idx, (lang, genre, content, expected) in enumerate(samples):
                p = Path(tmp) / f"sample_{idx}.md"
                p.write_text(content, encoding="utf-8")
                found_ids = {f.rule_id for f in ch.scan_file(p, lang, genre_arg=genre)}
                self.assertTrue(
                    expected.issubset(found_ids),
                    f"lang={lang} genre={genre}: expected {expected}, got {found_ids}",
                )


class PythonRustParityTests(unittest.TestCase):
    def _run_both(self, cli_args: list[str]) -> tuple[subprocess.CompletedProcess[str], subprocess.CompletedProcess[str]]:
        if not RUST_BIN.is_file():
            self.skipTest(f"Rust binary not built at {RUST_BIN}")
        py_proc = subprocess.run(
            [sys.executable, str(SCRIPT), *cli_args],
            capture_output=True,
            text=True,
            check=False,
        )
        rs_proc = subprocess.run(
            [str(RUST_BIN), *cli_args],
            capture_output=True,
            text=True,
            check=False,
        )
        return py_proc, rs_proc

    def test_scan_json_parity_across_languages_and_formats(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sub = root / "nested"
            sub.mkdir()

            (root / "en.md").write_text(
                "---\nslug: demo\ndate: 2026-12-03\n---\n\n"
                "- **Key takeaway:** We seamlessly delve into details — confirming that `delve` works.\n\n"
                "```python\n# seamlessly delve — ignored\n```\n",
                encoding="utf-8",
            )
            (root / "ko.md").write_text(
                "이 글에서는 비침투적인 기능을 제공합니다.\n",
                encoding="utf-8",
            )
            (root / "ja.md").write_text(
                "シームレスに実行することができます──あなたの環境で。\n",
                encoding="utf-8",
            )
            (sub / "zh-Hans.md").write_text(
                "值得注意的是，它能在当地无缝进行简单测试。\n",
                encoding="utf-8",
            )
            (sub / "zh-Hant.md").write_text(
                "值得注意的是，這個客戶端會進行簡單測試並顯示報錯。\n",
                encoding="utf-8",
            )
            (sub / "es.md").write_text(
                "Cabe destacar que soporta varias CLIs, permitiendo mejorar.\n",
                encoding="utf-8",
            )
            (sub / "de.md").write_text(
                "Darüber hinaus erleichtert es die Durchführung nahtlos.\n",
                encoding="utf-8",
            )
            (sub / "fr.md").write_text(
                "Force est de constater qu'il agit de manière transparente, permettant ainsi de gagner du temps.\n",
                encoding="utf-8",
            )
            (sub / "pt-BR.md").write_text(
                "Vale ressaltar que o invólucro funciona sem esforço, garantindo que tudo passe.\n",
                encoding="utf-8",
            )
            # Non-alphabetical JSON keys to verify key-order parity
            (root / "i18n.en.json").write_text(
                '{"zebra": "Clean line", "alpha": "Let\'s dive in — seamlessly"}\n',
                encoding="utf-8",
            )
            # Non-scannable file should be skipped by both
            (root / "ignored.py").write_text("# seamlessly delve\n", encoding="utf-8")

            py_proc, rs_proc = self._run_both(["scan", "--json", str(root)])
            self.assertEqual(py_proc.returncode, rs_proc.returncode, f"py={py_proc.stderr} rs={rs_proc.stderr}")
            self.assertEqual(json.loads(py_proc.stdout), json.loads(rs_proc.stdout))

            # Info-only strict vs non-strict parity
            info_only = root / "info_only.md"
            info_only.write_text(
                "The benchmark ran fast, confirming that the cache works.\n",
                encoding="utf-8",
            )
            py_non_strict, rs_non_strict = self._run_both(["scan", "--lang", "en", "--json", str(info_only)])
            self.assertEqual(py_non_strict.returncode, 0)
            self.assertEqual(rs_non_strict.returncode, 0)
            self.assertEqual(json.loads(py_non_strict.stdout), json.loads(rs_non_strict.stdout))

            py_strict, rs_strict = self._run_both(["scan", "--lang", "en", "--strict", "--json", str(info_only)])
            self.assertEqual(py_strict.returncode, 1)
            self.assertEqual(rs_strict.returncode, 1)
            self.assertEqual(json.loads(py_strict.stdout), json.loads(rs_strict.stdout))

            # Custom --patterns override parity
            custom = root / "custom.json"
            custom.write_text(
                json.dumps(
                    {
                        "common": [
                            {
                                "id": "CUST-01",
                                "severity": "warn",
                                "pattern": r"\bcache\b",
                                "ignore_case": True,
                                "message": "Custom test rule.",
                            }
                        ],
                        "languages": {},
                    }
                ),
                encoding="utf-8",
            )
            py_cust, rs_cust = self._run_both(
                ["scan", "--lang", "en", "--patterns", str(custom), "--json", str(info_only)]
            )
            self.assertEqual(py_cust.returncode, rs_cust.returncode)
            self.assertEqual(json.loads(py_cust.stdout), json.loads(rs_cust.stdout))

    def test_fidelity_json_parity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            orig_json = root / "orig.json"
            good_json = root / "good.json"
            bad_json = root / "bad.json"
            orig_json.write_text(
                json.dumps(
                    {
                        "title": "Read in {n} min",
                        "link": "See [post](blog:demo)",
                        "items": ["a", "b"],
                        "count": 3,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            good_json.write_text(
                json.dumps(
                    {
                        "title": "{n}분 읽기",
                        "link": "[글 보기](blog:demo)",
                        "items": ["가", "나"],
                        "count": 3,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            bad_json.write_text(
                json.dumps(
                    {
                        "title": "5분 읽기",
                        "link": "[글 보기](blog:other)",
                        "items": ["가"],
                        "extra_key": True,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            for pair in [(orig_json, good_json), (orig_json, bad_json)]:
                py_proc, rs_proc = self._run_both(["fidelity", "--json", str(pair[0]), str(pair[1])])
                self.assertEqual(py_proc.returncode, rs_proc.returncode)
                self.assertEqual(json.loads(py_proc.stdout), json.loads(rs_proc.stdout))

            orig_md = root / "orig.md"
            good_md = root / "good.md"
            bad_md = root / "bad.md"
            orig_md.write_text(
                "---\nslug: cache-benchmark\ndate: 2026-12-03\n---\n\n"
                "Measured 1,240 runs (99.5%) in [ExampleApp](https://example.com)[^1].\n\n"
                "```sh\necho 123\n```\n",
                encoding="utf-8",
            )
            good_md.write_text(
                "---\nslug: cache-benchmark\ndate: 2026-12-03\n---\n\n"
                "[ExampleApp](https://example.com)에서 1,240회(99.5%) 측정했다[^1].\n\n"
                "```sh\necho 456\n```\n",
                encoding="utf-8",
            )
            bad_md.write_text(
                "---\nslug: changed\ndate: 2026-12-03\nupdated: 2026-12-04\n---\n\n"
                "Measured 1,240 runs and 999 extra at https://other.example.\n",
                encoding="utf-8",
            )

            for pair in [(orig_md, good_md), (orig_md, bad_md)]:
                py_proc, rs_proc = self._run_both(["fidelity", "--json", str(pair[0]), str(pair[1])])
                self.assertEqual(py_proc.returncode, rs_proc.returncode)
                self.assertEqual(json.loads(py_proc.stdout), json.loads(rs_proc.stdout))

    def test_scan_genre_parity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mixed_en = root / "mixed_en.md"
            mixed_en.write_text(
                "I hope this email finds you well.\n"
                "Let's be honest. Drop your thoughts in the comments.\n"
                "Figures are not guaranteed production numbers.\n"
                "An unexpected error has occurred.\n"
                "Overall positive progress this quarter.\n"
                "Blazing-fast and effortless setup.\n"
                "What's your take on this?\n",
                encoding="utf-8",
            )
            mixed_ko = root / "mixed_ko.md"
            mixed_ko.write_text(
                "솔직히 말씀드릴게요. 댓글로 경험을 나눠 주세요.\n"
                "운영 확정 수치가 아닙니다.\n"
                "해석 시 유의사항 및 한계점.\n"
                "프로젝트가 존재하지 않습니다.\n"
                "바쁘신 와중에 연락드립니다.\n"
                "전반적으로 긍정적인 성과를 달성했습니다.\n"
                "강력하고 직관적인 도구입니다.\n"
                "마찰을 줄이고 토대를 깔았으며 면밀한 검토가 요구됩니다.\n",
                encoding="utf-8",
            )

            for lang, target in [("en", mixed_en), ("ko", mixed_ko)]:
                for genre in ch.SUPPORTED_GENRES:
                    py_proc, rs_proc = self._run_both(
                        ["scan", "--lang", lang, "--genre", genre, "--json", str(target)]
                    )
                    self.assertEqual(
                        py_proc.returncode,
                        rs_proc.returncode,
                        f"lang={lang} genre={genre} py={py_proc.stderr} rs={rs_proc.stderr}",
                    )
                    self.assertEqual(
                        json.loads(py_proc.stdout),
                        json.loads(rs_proc.stdout),
                        f"JSON mismatch for lang={lang} genre={genre}",
                    )


if __name__ == "__main__":
    unittest.main()
