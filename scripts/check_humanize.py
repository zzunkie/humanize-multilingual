#!/usr/bin/env python3
"""Zero-dependency multilingual AI-tell scanner and edit fidelity checker.

Supports 9 languages: en, ko, ja, zh-Hans, zh-Hant, es, de, fr, pt-BR.

Usage:
  python3 scripts/check_humanize.py scan [--lang auto|CODE] [--json] [--strict] <path>...
  python3 scripts/check_humanize.py fidelity [--json] <original> <rewritten>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

SUPPORTED_LANGS = ("en", "ko", "ja", "zh-Hans", "zh-Hant", "es", "de", "fr", "pt-BR")

# Each rule: (rule_id, severity, compiled_regex, message)
COMMON_RULES: list[tuple[str, str, re.Pattern[str], str]] = [
    ("COMMON-01", "warn", re.compile(r"—"), "Em dash (—); prefer commas, parentheses, or separate sentences."),
    (
        "COMMON-02",
        "info",
        re.compile(r"(?m)^\s*[-*]\s+\*\*[^*\n]{2,40}[:：]\*\*"),
        "Bold-colon bullet pattern; vary with plain prose or subheadings when overused.",
    ),
]

LANG_RULES: dict[str, list[tuple[str, str, re.Pattern[str], str]]] = {
    "en": [
        (
            "EN-01",
            "warn",
            re.compile(
                r"\b(delve|seamlessly|effortlessly|game-changing|cutting-edge|tapestry|pivotal|underscore|foster)\b",
                re.I,
            ),
            "Inflated AI cliché word.",
        ),
        (
            "EN-02",
            "warn",
            re.compile(
                r"\b(in today's fast-paced|let's dive in|in conclusion|going forward|one honest caveat|even more telling)\b",
                re.I,
            ),
            "Staged throat-clearing or boilerplate wrap-up.",
        ),
        (
            "EN-03",
            "info",
            re.compile(r",\s+(confirming|highlighting|ensuring|enabling|underscoring)\s+that\b", re.I),
            "Participial tail; consider splitting into a direct sentence.",
        ),
    ],
    "ko": [
        (
            "KO-01",
            "warn",
            re.compile(r"(되어지|보여지|만들어지|이루어지)"),
            "이중 피동 또는 불필요한 피동 표현.",
        ),
        (
            "KO-02",
            "warn",
            re.compile(r"(비침투적|심리스하게|간섭하지 않으면서도|혁신적인|압도적인|게임체인저)"),
            "영어 직역 또는 과장 형용사.",
        ),
        (
            "KO-03",
            "warn",
            re.compile(r"(이 글에서는|결론적으로|결국 남는 것은|여기서 핵심은|주목할 점은)"),
            "서두 예고·결말 요약 상투구.",
        ),
        (
            "KO-04",
            "info",
            re.compile(r"(을|를)\s+제공(합니다|한다|하고 있)"),
            "범용 동사 '제공하다'; 실제 동작 동사로 교체 검토.",
        ),
    ],
    "ja": [
        (
            "JA-01",
            "warn",
            re.compile(r"(シームレス|強力[なで]|不可欠|浮き彫り|物語って|と言えるでしょう|結論として|まとめると)"),
            "AI定型語・誇張表現。",
        ),
        (
            "JA-02",
            "warn",
            re.compile(r"(することができます|を提供しています|を可能にします)"),
            "冗長な翻訳調述語。",
        ),
        (
            "JA-03",
            "info",
            re.compile(r"あなたの"),
            "英語直訳の「あなたの」; 文脈上不要なら省略または言い換えを検討。",
        ),
        (
            "JA-04",
            "warn",
            re.compile(r"──"),
            "全角ダッシュ（──）; 句点や括弧への言い換えを検討。",
        ),
    ],
    "zh-Hans": [
        (
            "ZH-01",
            "warn",
            re.compile(r"(无缝|赋能|极致|至关重要|值得注意的是|总而言之|归根结底|截然不同的真相|显而易见)"),
            "常见中文 AI 套词或空泛修饰。",
        ),
        (
            "ZH-02",
            "warn",
            re.compile(r"在当地"),
            "疑似将 local 误译为「在当地」（技术语境通常为「本地」）。",
        ),
        (
            "ZH-03",
            "info",
            re.compile(r"进行.{1,4}(测试|测量|处理|分析|部署|运行)"),
            "「进行 + 动词」名词化表达；可改为直接动词。",
        ),
    ],
    "zh-Hant": [
        (
            "ZHT-01",
            "warn",
            re.compile(r"(無縫|賦能|極致|至關重要|值得注意的是|總而言之|歸根結底|截然不同的真相)"),
            "常見 AI 套詞或空泛修飾。",
        ),
        (
            "ZHT-02",
            "warn",
            re.compile(r"(進程|客戶端|補丁|默認|內存|軟件|報錯|智能體)"),
            "混入中國大陸慣用語；建議改為台灣常用技術詞（行程、用戶端、修補、預設、記憶體、軟體、顯示錯誤、代理）。",
        ),
        (
            "ZHT-03",
            "info",
            re.compile(r"進行.{1,4}(測試|測量|處理|分析|部署|執行)"),
            "「進行 + 動詞」名詞化表達；可改為直接動詞。",
        ),
    ],
    "es": [
        (
            "ES-01",
            "warn",
            re.compile(
                r"\b(sin fisuras|cabe destacar|es fundamental|en última instancia|de manera fluida|solución integral)\b",
                re.I,
            ),
            "Muletilla o adjetivo inflado de IA.",
        ),
        (
            "ES-02",
            "warn",
            re.compile(r"\b(CLIs|APIs|SDKs|URLs)\b"),
            "Plural anglicado en sigla; en español usar el artículo plural (las CLI, las API).",
        ),
        (
            "ES-03",
            "info",
            re.compile(r",\s+(permitiendo|confirmando|garantizando|ofreciendo)\b", re.I),
            "Gerundio de posterioridad; conviene dividir la oración.",
        ),
    ],
    "de": [
        (
            "DE-01",
            "warn",
            re.compile(
                r"\b(nahtlos|mühelos|bahnbrechend|wegweisend|zusammenfassend lässt sich sagen|es ist wichtig zu beachten|darüber hinaus)\b",
                re.I,
            ),
            "Typische KI-Floskel im Deutschen.",
        ),
        (
            "DE-02",
            "info",
            re.compile(r"\b(die Durchführung|die Bereitstellung|die Gewährleistung)\b"),
            "Schwerfälliger Nominalstil; direktes Verb prüfen.",
        ),
    ],
    "fr": [
        (
            "FR-01",
            "warn",
            re.compile(
                r"\b(de manière transparente|sans couture|force est de constater|il convient de noter|incontournable|en somme)\b",
                re.I,
            ),
            "Tournure stéréotypée d'IA en français.",
        ),
        (
            "FR-02",
            "info",
            re.compile(r",\s+(permettant|confirmant|garantissant|offrant)\s+(ainsi\s+)?(de|que|un|une)\b", re.I),
            "Participe présent en queue de phrase ; couper en deux phrases.",
        ),
    ],
    "pt-BR": [
        (
            "PT-01",
            "warn",
            re.compile(
                r"\b(vale ressaltar|sem esforço|em suma|fundamentalmente|eis o que|experiência fluida|solução abrangente)\b",
                re.I,
            ),
            "Expressão batida de IA em português.",
        ),
        (
            "PT-02",
            "warn",
            re.compile(r"\b(invólucro|transcrito|transcritos)\b", re.I),
            "Calque literal do inglês; prefira wrapper / transcrição.",
        ),
        (
            "PT-03",
            "info",
            re.compile(r",\s+(garantindo|permitindo|confirmando|possibilitando)\s+(que|a|o|um|uma)\b", re.I),
            "Gerundismo raso no fim da frase; considere dividir a frase.",
        ),
    ],
}


@dataclass
class Finding:
    file: str
    lang: str
    rule_id: str
    severity: str
    line: int
    match: str
    message: str


def detect_lang(path: Path, text: str) -> str:
    parts = set(path.parts)
    stem = path.stem
    for code in SUPPORTED_LANGS:
        if code in parts or stem == code or stem.endswith(f".{code}"):
            return code
    if re.search(r"[\uac00-\ud7af]", text):
        return "ko"
    if re.search(r"[\u3040-\u30ff]", text):
        return "ja"
    if re.search(r"[\u4e00-\u9fff]", text):
        if re.search(r"[繁體軟體專案檔案預設執行時期記憶體]", text):
            return "zh-Hant"
        return "zh-Hans"
    return "en"


def strip_front_matter(text: str) -> tuple[dict[str, str], str, int]:
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text, 0
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip().strip('"').strip("'")
    offset_lines = m.group(0).count("\n")
    return meta, text[m.end() :], offset_lines


def mask_code_regions(text: str) -> str:
    """Replace fenced code blocks and inline code with spaces of the same line count."""
    def _blank_lines(m: re.Match[str]) -> str:
        return "\n" * m.group(0).count("\n")

    masked = re.sub(r"```.*?```", _blank_lines, text, flags=re.S)
    masked = re.sub(r"`[^`\n]+`", lambda m: " " * len(m.group(0)), masked)
    return masked


def extract_json_strings(obj: Any) -> list[str]:
    out: list[str] = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, list):
        for item in obj:
            out.extend(extract_json_strings(item))
    elif isinstance(obj, dict):
        for val in obj.values():
            out.extend(extract_json_strings(val))
    return out


def scan_file(path: Path, lang_arg: str) -> list[Finding]:
    raw = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(raw)
        prose = "\n".join(extract_json_strings(data))
        line_offset = 0
    else:
        _, body, line_offset = strip_front_matter(raw)
        prose = mask_code_regions(body)

    lang = detect_lang(path, prose) if lang_arg == "auto" else lang_arg
    rules = COMMON_RULES + LANG_RULES.get(lang, [])
    findings: list[Finding] = []
    for rule_id, severity, pattern, message in rules:
        for m in pattern.finditer(prose):
            line_no = line_offset + prose.count("\n", 0, m.start()) + 1
            findings.append(
                Finding(
                    file=str(path),
                    lang=lang,
                    rule_id=rule_id,
                    severity=severity,
                    line=line_no,
                    match=m.group(0).strip(),
                    message=message,
                )
            )
    findings.sort(key=lambda f: (f.line, f.rule_id))
    return findings


def json_key_shape(obj: Any, prefix: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else k
            out.update(json_key_shape(v, key))
    elif isinstance(obj, list):
        out[prefix] = ("list", len(obj))
        for i, v in enumerate(obj):
            if isinstance(v, (dict, list)):
                out.update(json_key_shape(v, f"{prefix}[{i}]"))
    else:
        out[prefix] = type(obj).__name__
    return out


def check_fidelity(orig_path: Path, new_path: Path) -> list[str]:
    issues: list[str] = []
    orig_raw = orig_path.read_text(encoding="utf-8")
    new_raw = new_path.read_text(encoding="utf-8")

    if orig_path.suffix.lower() == ".json":
        orig_json = json.loads(orig_raw)
        new_json = json.loads(new_raw)
        orig_shape = json_key_shape(orig_json)
        new_shape = json_key_shape(new_json)
        if orig_shape != new_shape:
            missing = sorted(set(orig_shape) - set(new_shape))
            extra = sorted(set(new_shape) - set(orig_shape))
            changed = sorted(k for k in set(orig_shape) & set(new_shape) if orig_shape[k] != new_shape[k])
            if missing:
                issues.append(f"JSON missing keys: {missing[:10]}")
            if extra:
                issues.append(f"JSON extra keys: {extra[:10]}")
            if changed:
                issues.append(f"JSON type/length changed: {changed[:10]}")

        token_re = re.compile(r"\{[a-zA-Z0-9_]+\}|\((?:blog:[a-z0-9-]+|dl_intel|home|privacy)\)")
        orig_tokens = Counter(token_re.findall(json.dumps(orig_json, ensure_ascii=False)))
        new_tokens = Counter(token_re.findall(json.dumps(new_json, ensure_ascii=False)))
        if orig_tokens != new_tokens:
            issues.append(f"Placeholder/link token drift: orig={dict(orig_tokens - new_tokens)} new={dict(new_tokens - orig_tokens)}")
        return issues

    orig_meta, orig_body, _ = strip_front_matter(orig_raw)
    new_meta, new_body, _ = strip_front_matter(new_raw)
    for key in ("slug", "date", "updated"):
        if orig_meta.get(key) != new_meta.get(key):
            issues.append(f"Front matter '{key}' changed: {orig_meta.get(key)!r} -> {new_meta.get(key)!r}")

    orig_fences = re.findall(r"^```([^\n]*)", orig_body, re.M)
    new_fences = re.findall(r"^```([^\n]*)", new_body, re.M)
    if len(orig_fences) != len(new_fences):
        issues.append(f"Code/diagram fence count changed: {len(orig_fences)} -> {len(new_fences)}")

    url_re = re.compile(r"https?://[^\s)\]>\"']+")
    orig_urls = Counter(url_re.findall(orig_body))
    new_urls = Counter(url_re.findall(new_body))
    if orig_urls != new_urls:
        missing_urls = list((orig_urls - new_urls).elements())
        extra_urls = list((new_urls - orig_urls).elements())
        if missing_urls:
            issues.append(f"Dropped URLs: {missing_urls[:5]}")
        if extra_urls:
            issues.append(f"Added URLs: {extra_urls[:5]}")

    fn_re = re.compile(r"\[\^[a-zA-Z0-9_-]+\]")
    orig_fns = Counter(fn_re.findall(orig_body))
    new_fns = Counter(fn_re.findall(new_body))
    if orig_fns != new_fns:
        issues.append(f"Footnote count mismatch: orig={dict(orig_fns - new_fns)} new={dict(new_fns - orig_fns)}")

    num_re = re.compile(r"(?<![0-9A-Za-z_])\d+(?:[.,]\d+)*%?(?![0-9A-Za-z_])")
    orig_nums = Counter(num_re.findall(mask_code_regions(orig_body)))
    new_nums = Counter(num_re.findall(mask_code_regions(new_body)))
    added_nums = list((new_nums - orig_nums).elements())
    if added_nums:
        issues.append(f"New numbers introduced in prose: {added_nums[:10]}")

    return issues


def collect_paths(raw_paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for item in raw_paths:
        p = Path(item)
        if p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file() and child.suffix.lower() in {".md", ".txt", ".json"}:
                    files.append(child)
        elif p.is_file():
            files.append(p)
        else:
            sys.exit(f"Path not found: {item}")
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Multilingual AI-tell scanner and fidelity checker.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_scan = sub.add_parser("scan", help="Scan files or folders for language-specific AI tells.")
    p_scan.add_argument("--lang", default="auto", choices=("auto",) + SUPPORTED_LANGS)
    p_scan.add_argument("--json", action="store_true", dest="as_json")
    p_scan.add_argument("--strict", action="store_true", help="Exit 1 on warnings (or info+warnings).")
    p_scan.add_argument("paths", nargs="+")

    p_fid = sub.add_parser("fidelity", help="Verify invariant preservation between original and rewritten files.")
    p_fid.add_argument("--json", action="store_true", dest="as_json")
    p_fid.add_argument("original")
    p_fid.add_argument("rewritten")

    args = parser.parse_args()

    if args.cmd == "scan":
        files = collect_paths(args.paths)
        all_findings: list[Finding] = []
        for f in files:
            all_findings.extend(scan_file(f, args.lang))
        if args.as_json:
            print(json.dumps([asdict(x) for x in all_findings], ensure_ascii=False, indent=2))
        else:
            if not all_findings:
                print(f"PASS: 0 findings across {len(files)} file(s).")
            else:
                for x in all_findings:
                    print(f"{x.file}:{x.line} [{x.lang}/{x.rule_id}/{x.severity}] {x.match!r} -> {x.message}")
                warns = sum(1 for x in all_findings if x.severity == "warn")
                infos = sum(1 for x in all_findings if x.severity == "info")
                print(f"Summary: {warns} warn, {infos} info across {len(files)} file(s).")
        has_warn = any(x.severity == "warn" for x in all_findings)
        return 1 if (args.strict and all_findings) or has_warn else 0

    issues = check_fidelity(Path(args.original), Path(args.rewritten))
    if args.as_json:
        print(json.dumps({"pass": not issues, "issues": issues}, ensure_ascii=False, indent=2))
    else:
        if not issues:
            print("PASS: fidelity invariants preserved.")
        else:
            for issue in issues:
                print(f"FAIL: {issue}")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
