#!/usr/bin/env python3
"""Zero-dependency multilingual AI-tell scanner and edit fidelity checker.

Supports 9 languages (en, ko, ja, zh-Hans, zh-Hant, es, de, fr, pt-BR) and 7 genres (ui, sns, deck, blog, email, report, docs).

Usage:
  python3 scripts/check_humanize.py scan [--lang auto|CODE] [--genre all|GENRE] [--json] [--strict] [--patterns FILE] <path>...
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
SUPPORTED_GENRES = ("all", "ui", "sns", "deck", "blog", "email", "report", "docs")
DEFAULT_PATTERNS_PATH = Path(__file__).resolve().parent.parent / "rules" / "patterns.json"

CompiledRule = tuple[str, str, re.Pattern[str], str, tuple[str, ...]]
CompiledRuleSet = tuple[list[CompiledRule], dict[str, list[CompiledRule]]]

_DEFAULT_RULES_CACHE: CompiledRuleSet | None = None


def _compile_rule(entry: dict[str, Any]) -> CompiledRule:
    flags = re.IGNORECASE if entry.get("ignore_case", False) else 0
    raw_genres = entry.get("genres") or ()
    genres = tuple(str(g) for g in raw_genres)
    return (
        str(entry["id"]),
        str(entry["severity"]),
        re.compile(str(entry["pattern"]), flags),
        str(entry["message"]),
        genres,
    )


def _rule_matches_genre(rule_genres: tuple[str, ...], genre_arg: str) -> bool:
    return genre_arg == "all" or not rule_genres or genre_arg in rule_genres


def load_patterns(patterns_path: Path | None = None) -> CompiledRuleSet:
    path = patterns_path if patterns_path is not None else DEFAULT_PATTERNS_PATH
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw)
    common = [_compile_rule(entry) for entry in data.get("common", [])]
    languages: dict[str, list[CompiledRule]] = {}
    for lang, entries in data.get("languages", {}).items():
        languages[lang] = [_compile_rule(entry) for entry in entries]
    return common, languages


def get_default_rules() -> CompiledRuleSet:
    global _DEFAULT_RULES_CACHE
    if _DEFAULT_RULES_CACHE is None:
        _DEFAULT_RULES_CACHE = load_patterns(DEFAULT_PATTERNS_PATH)
    return _DEFAULT_RULES_CACHE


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


def scan_file(
    path: Path,
    lang_arg: str,
    rules_set: CompiledRuleSet | Path | None = None,
    genre_arg: str = "all",
    *,
    patterns_path: Path | None = None,
) -> list[Finding]:
    if genre_arg not in SUPPORTED_GENRES:
        raise ValueError(f"Unsupported genre '{genre_arg}'; expected one of: {', '.join(SUPPORTED_GENRES)}")

    raw = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(raw)
        prose = "\n".join(extract_json_strings(data))
        line_offset = 0
    else:
        _, body, line_offset = strip_front_matter(raw)
        prose = mask_code_regions(body)

    lang = detect_lang(path, prose) if lang_arg == "auto" else lang_arg
    if patterns_path is not None:
        common_rules, lang_rules = load_patterns(patterns_path)
    elif rules_set is None:
        common_rules, lang_rules = get_default_rules()
    elif isinstance(rules_set, (Path, str)):
        common_rules, lang_rules = load_patterns(Path(rules_set))
    else:
        common_rules, lang_rules = rules_set

    rules = [
        rule
        for rule in (common_rules + lang_rules.get(lang, []))
        if _rule_matches_genre(rule[4], genre_arg)
    ]
    findings: list[Finding] = []
    for rule_id, severity, pattern, message, _ in rules:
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
    p_scan.add_argument(
        "--genre",
        default="all",
        choices=SUPPORTED_GENRES,
        help="Genre filter (default: all).",
    )
    p_scan.add_argument("--json", action="store_true", dest="as_json")
    p_scan.add_argument("--strict", action="store_true", help="Exit 1 on warnings (or info+warnings).")
    p_scan.add_argument(
        "--patterns",
        type=Path,
        default=None,
        help="Path to patterns.json file (default: rules/patterns.json).",
    )
    p_scan.add_argument("paths", nargs="+")

    p_fid = sub.add_parser("fidelity", help="Verify invariant preservation between original and rewritten files.")
    p_fid.add_argument("--json", action="store_true", dest="as_json")
    p_fid.add_argument("original")
    p_fid.add_argument("rewritten")

    args = parser.parse_args()

    if args.cmd == "scan":
        rules_set = load_patterns(args.patterns)
        files = collect_paths(args.paths)
        all_findings: list[Finding] = []
        for f in files:
            all_findings.extend(scan_file(f, args.lang, rules_set=rules_set, genre_arg=args.genre))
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
