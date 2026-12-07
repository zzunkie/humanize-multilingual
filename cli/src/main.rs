use regex::{Regex, RegexBuilder};
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::collections::{BTreeMap, HashMap, HashSet};
use std::env;
use std::fs;
use std::path::{Component, Path, PathBuf};
use std::process::ExitCode;

const SUPPORTED_LANGS: &[&str] = &[
    "en", "ko", "ja", "zh-Hans", "zh-Hant", "es", "de", "fr", "pt-BR",
];

const SUPPORTED_GENRES: &[&str] = &[
    "all", "ui", "sns", "deck", "blog", "email", "report", "docs",
];

const EMBEDDED_PATTERNS: &str = include_str!("../../rules/patterns.json");

#[derive(Debug, Deserialize)]
struct PatternSpec {
    id: String,
    severity: String,
    pattern: String,
    #[serde(default)]
    ignore_case: bool,
    message: String,
    #[serde(default)]
    genres: Vec<String>,
}

#[derive(Debug, Deserialize)]
struct PatternsFile {
    #[serde(default)]
    common: Vec<PatternSpec>,
    #[serde(default)]
    languages: BTreeMap<String, Vec<PatternSpec>>,
}

struct CompiledRule {
    id: String,
    severity: String,
    regex: Regex,
    message: String,
    genres: Vec<String>,
}

struct CompiledRuleSet {
    common: Vec<CompiledRule>,
    languages: HashMap<String, Vec<CompiledRule>>,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
struct Finding {
    file: String,
    lang: String,
    rule_id: String,
    severity: String,
    line: usize,
    #[serde(rename = "match")]
    matched: String,
    message: String,
}

#[derive(Debug, Serialize)]
struct FidelityReport {
    pass: bool,
    issues: Vec<String>,
}

#[derive(Debug, Default)]
struct OrderedCounter {
    order: Vec<String>,
    counts: HashMap<String, usize>,
}

impl OrderedCounter {
    fn push(&mut self, key: String) {
        if !self.counts.contains_key(&key) {
            self.order.push(key.clone());
        }
        *self.counts.entry(key).or_insert(0) += 1;
    }

    fn from_iter<I: IntoIterator<Item = String>>(iter: I) -> Self {
        let mut c = Self::default();
        for item in iter {
            c.push(item);
        }
        c
    }

    fn subtract(&self, other: &Self) -> Vec<(String, usize)> {
        let mut out = Vec::new();
        for k in &self.order {
            let a = self.counts.get(k).copied().unwrap_or(0);
            let b = other.counts.get(k).copied().unwrap_or(0);
            if a > b {
                out.push((k.clone(), a - b));
            }
        }
        out
    }

    fn subtract_elements(&self, other: &Self) -> Vec<String> {
        let mut out = Vec::new();
        for (k, n) in self.subtract(other) {
            for _ in 0..n {
                out.push(k.clone());
            }
        }
        out
    }
}

impl PartialEq for OrderedCounter {
    fn eq(&self, other: &Self) -> bool {
        self.counts == other.counts
    }
}

impl Eq for OrderedCounter {}

fn compile_patterns_str(raw: &str) -> Result<CompiledRuleSet, String> {
    let parsed: PatternsFile =
        serde_json::from_str(raw).map_err(|e| format!("Failed to parse patterns JSON: {e}"))?;

    let compile_list = |specs: Vec<PatternSpec>| -> Result<Vec<CompiledRule>, String> {
        let mut out = Vec::with_capacity(specs.len());
        for spec in specs {
            let regex = RegexBuilder::new(&spec.pattern)
                .case_insensitive(spec.ignore_case)
                .build()
                .map_err(|e| format!("Invalid regex for rule '{}': {e}", spec.id))?;
            out.push(CompiledRule {
                id: spec.id,
                severity: spec.severity,
                regex,
                message: spec.message,
                genres: spec.genres,
            });
        }
        Ok(out)
    };

    let common = compile_list(parsed.common)?;
    let mut languages = HashMap::new();
    for (lang, specs) in parsed.languages {
        languages.insert(lang, compile_list(specs)?);
    }

    Ok(CompiledRuleSet { common, languages })
}

fn load_patterns(patterns_path: Option<&Path>) -> Result<CompiledRuleSet, String> {
    match patterns_path {
        Some(path) => {
            let raw = fs::read_to_string(path)
                .map_err(|e| format!("Failed to read patterns file '{}': {e}", path.display()))?;
            compile_patterns_str(&raw)
        }
        None => compile_patterns_str(EMBEDDED_PATTERNS),
    }
}

fn detect_lang(path: &Path, text: &str) -> String {
    let parts: HashSet<&str> = path
        .components()
        .filter_map(|c| c.as_os_str().to_str())
        .collect();
    let stem = path.file_stem().and_then(|s| s.to_str()).unwrap_or("");

    for &code in SUPPORTED_LANGS {
        if parts.contains(code)
            || stem == code
            || stem
                .strip_suffix(code)
                .is_some_and(|prefix| prefix.ends_with('.'))
        {
            return code.to_string();
        }
    }

    if text.chars().any(|c| ('\u{ac00}'..='\u{d7af}').contains(&c)) {
        return "ko".to_string();
    }
    if text.chars().any(|c| ('\u{3040}'..='\u{30ff}').contains(&c)) {
        return "ja".to_string();
    }
    if text.chars().any(|c| ('\u{4e00}'..='\u{9fff}').contains(&c)) {
        const TRAD_MARKERS: &str = "繁體軟體專案檔案預設執行時期記憶體";
        if text.chars().any(|c| TRAD_MARKERS.contains(c)) {
            return "zh-Hant".to_string();
        }
        return "zh-Hans".to_string();
    }
    "en".to_string()
}

fn strip_front_matter(text: &str) -> (HashMap<String, String>, &str, usize) {
    let mut meta = HashMap::new();
    let Some(rest) = text.strip_prefix("---\n") else {
        return (meta, text, 0);
    };
    let Some(end_idx) = rest.find("\n---\n") else {
        return (meta, text, 0);
    };

    let header = &rest[..end_idx];
    for line in header.lines() {
        if let Some((k, v)) = line.split_once(':') {
            let key = k.trim().to_string();
            let val = v
                .trim()
                .trim_matches('"')
                .trim_matches('\'')
                .to_string();
            meta.insert(key, val);
        }
    }

    let consumed_len = 4 + end_idx + 5; // "---\n" + header + "\n---\n"
    let offset_lines = text[..consumed_len].matches('\n').count();
    (meta, &text[consumed_len..], offset_lines)
}

fn mask_code_regions(text: &str) -> String {
    let fence_re = Regex::new(r"(?s)```.*?```").expect("valid fence regex");
    let inline_re = Regex::new(r"`[^`\n]+`").expect("valid inline regex");

    let masked = fence_re.replace_all(text, |caps: &regex::Captures<'_>| {
        let count = caps[0].matches('\n').count();
        "\n".repeat(count)
    });
    let masked = inline_re.replace_all(&masked, |caps: &regex::Captures<'_>| {
        let char_len = caps[0].chars().count();
        " ".repeat(char_len)
    });
    masked.into_owned()
}

fn extract_json_strings(val: &Value, out: &mut Vec<String>) {
    match val {
        Value::String(s) => out.push(s.clone()),
        Value::Array(arr) => {
            for item in arr {
                extract_json_strings(item, out);
            }
        }
        Value::Object(map) => {
            for v in map.values() {
                extract_json_strings(v, out);
            }
        }
        _ => {}
    }
}

fn has_json_ext(path: &Path) -> bool {
    path.extension()
        .and_then(|e| e.to_str())
        .is_some_and(|e| e.eq_ignore_ascii_case("json"))
}

fn is_scannable_ext(path: &Path) -> bool {
    path.extension()
        .and_then(|e| e.to_str())
        .is_some_and(|e| {
            e.eq_ignore_ascii_case("md")
                || e.eq_ignore_ascii_case("txt")
                || e.eq_ignore_ascii_case("json")
        })
}

fn rule_matches_genre(rule_genres: &[String], genre_arg: &str) -> bool {
    genre_arg == "all"
        || rule_genres.is_empty()
        || rule_genres.iter().any(|g| g == genre_arg)
}

fn scan_file(
    path: &Path,
    lang_arg: &str,
    genre_arg: &str,
    rules_set: &CompiledRuleSet,
) -> Result<Vec<Finding>, String> {
    let raw = fs::read_to_string(path)
        .map_err(|e| format!("Failed to read '{}': {e}", path.display()))?;

    let (prose, line_offset) = if has_json_ext(path) {
        let data: Value = serde_json::from_str(&raw)
            .map_err(|e| format!("Invalid JSON in '{}': {e}", path.display()))?;
        let mut strings = Vec::new();
        extract_json_strings(&data, &mut strings);
        (strings.join("\n"), 0usize)
    } else {
        let (_, body, offset) = strip_front_matter(&raw);
        (mask_code_regions(body), offset)
    };

    let lang = if lang_arg == "auto" {
        detect_lang(path, &prose)
    } else {
        lang_arg.to_string()
    };

    let mut rules: Vec<&CompiledRule> = rules_set
        .common
        .iter()
        .filter(|r| rule_matches_genre(&r.genres, genre_arg))
        .collect();
    if let Some(lang_rules) = rules_set.languages.get(&lang) {
        rules.extend(
            lang_rules
                .iter()
                .filter(|r| rule_matches_genre(&r.genres, genre_arg)),
        );
    }

    let file_str = path.to_string_lossy().into_owned();
    let mut findings = Vec::new();

    for rule in rules {
        for m in rule.regex.find_iter(&prose) {
            let line_no = line_offset + prose[..m.start()].matches('\n').count() + 1;
            findings.push(Finding {
                file: file_str.clone(),
                lang: lang.clone(),
                rule_id: rule.id.clone(),
                severity: rule.severity.clone(),
                line: line_no,
                matched: m.as_str().trim().to_string(),
                message: rule.message.clone(),
            });
        }
    }

    findings.sort_by(|a, b| a.line.cmp(&b.line).then_with(|| a.rule_id.cmp(&b.rule_id)));
    Ok(findings)
}

#[derive(Debug, PartialEq, Eq)]
enum JsonShapeVal {
    List(usize),
    Scalar(&'static str),
}

fn json_key_shape(val: &Value, prefix: &str, out: &mut BTreeMap<String, JsonShapeVal>) {
    match val {
        Value::Object(map) => {
            for (k, v) in map {
                let key = if prefix.is_empty() {
                    k.clone()
                } else {
                    format!("{prefix}.{k}")
                };
                json_key_shape(v, &key, out);
            }
        }
        Value::Array(arr) => {
            out.insert(prefix.to_string(), JsonShapeVal::List(arr.len()));
            for (i, v) in arr.iter().enumerate() {
                if v.is_object() || v.is_array() {
                    let sub_key = format!("{prefix}[{i}]");
                    json_key_shape(v, &sub_key, out);
                }
            }
        }
        Value::String(_) => {
            out.insert(prefix.to_string(), JsonShapeVal::Scalar("str"));
        }
        Value::Bool(_) => {
            out.insert(prefix.to_string(), JsonShapeVal::Scalar("bool"));
        }
        Value::Number(n) => {
            let ty = if n.is_i64() || n.is_u64() {
                "int"
            } else {
                "float"
            };
            out.insert(prefix.to_string(), JsonShapeVal::Scalar(ty));
        }
        Value::Null => {
            out.insert(prefix.to_string(), JsonShapeVal::Scalar("NoneType"));
        }
    }
}

fn py_repr_str(s: &str) -> String {
    let use_double = s.contains('\'') && !s.contains('"');
    let quote = if use_double { '"' } else { '\'' };
    let mut out = String::with_capacity(s.len() + 2);
    out.push(quote);
    for ch in s.chars() {
        match ch {
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if c == quote => {
                out.push('\\');
                out.push(c);
            }
            c => out.push(c),
        }
    }
    out.push(quote);
    out
}

fn py_repr_opt_str(v: Option<&String>) -> String {
    match v {
        Some(s) => py_repr_str(s),
        None => "None".to_string(),
    }
}

fn py_repr_str_list(items: &[String]) -> String {
    let mut out = String::from("[");
    for (i, item) in items.iter().enumerate() {
        if i > 0 {
            out.push_str(", ");
        }
        out.push_str(&py_repr_str(item));
    }
    out.push(']');
    out
}

fn py_repr_count_dict(items: &[(String, usize)]) -> String {
    let mut out = String::from("{");
    for (i, (k, v)) in items.iter().enumerate() {
        if i > 0 {
            out.push_str(", ");
        }
        out.push_str(&py_repr_str(k));
        out.push_str(": ");
        out.push_str(&v.to_string());
    }
    out.push('}');
    out
}

fn is_ascii_ident(c: char) -> bool {
    c.is_ascii_alphanumeric() || c == '_'
}

/// Extract numbers matching Python's `(?<![0-9A-Za-z_])\d+(?:[.,]\d+)*%?(?![0-9A-Za-z_])`
/// without requiring regex lookarounds.
fn extract_numbers(text: &str) -> Vec<String> {
    let digit_run_re = Regex::new(r"\d+").expect("valid digit run regex");
    let runs: Vec<(usize, usize)> = digit_run_re
        .find_iter(text)
        .map(|m| (m.start(), m.end()))
        .collect();

    let mut out = Vec::new();
    let mut i = 0;

    while i < runs.len() {
        let start = runs[i].0;
        if text[..start].chars().next_back().is_some_and(is_ascii_ident) {
            i += 1;
            continue;
        }

        // Extend greedily across [.,]\d+ segments.
        let mut k = i;
        while k + 1 < runs.len() {
            let sep = &text[runs[k].1..runs[k + 1].0];
            if sep == "." || sep == "," {
                k += 1;
            } else {
                break;
            }
        }

        // Build candidate endpoints in longest-first order (matching greedy regex backtracking):
        // optional trailing '%', then each run end from k down to i.
        let mut matched: Option<(usize, usize)> = None;

        let last_end = runs[k].1;
        if text[last_end..].starts_with('%') {
            let pct_end = last_end + 1;
            if !text[pct_end..].chars().next().is_some_and(is_ascii_ident) {
                matched = Some((pct_end, k));
            }
        }

        if matched.is_none() {
            for m in (i..=k).rev() {
                let end = runs[m].1;
                if !text[end..].chars().next().is_some_and(is_ascii_ident) {
                    matched = Some((end, m));
                    break;
                }
            }
        }

        if let Some((end, m)) = matched {
            out.push(text[start..end].to_string());
            i = m + 1;
        } else {
            i += 1;
        }
    }

    out
}

fn check_fidelity(orig_path: &Path, new_path: &Path) -> Result<Vec<String>, String> {
    let mut issues = Vec::new();
    let orig_raw = fs::read_to_string(orig_path)
        .map_err(|e| format!("Failed to read '{}': {e}", orig_path.display()))?;
    let new_raw = fs::read_to_string(new_path)
        .map_err(|e| format!("Failed to read '{}': {e}", new_path.display()))?;

    if has_json_ext(orig_path) {
        let orig_json: Value = serde_json::from_str(&orig_raw)
            .map_err(|e| format!("Invalid JSON in '{}': {e}", orig_path.display()))?;
        let new_json: Value = serde_json::from_str(&new_raw)
            .map_err(|e| format!("Invalid JSON in '{}': {e}", new_path.display()))?;

        let mut orig_shape = BTreeMap::new();
        let mut new_shape = BTreeMap::new();
        json_key_shape(&orig_json, "", &mut orig_shape);
        json_key_shape(&new_json, "", &mut new_shape);

        if orig_shape != new_shape {
            let missing: Vec<String> = orig_shape
                .keys()
                .filter(|k| !new_shape.contains_key(*k))
                .cloned()
                .collect();
            let extra: Vec<String> = new_shape
                .keys()
                .filter(|k| !orig_shape.contains_key(*k))
                .cloned()
                .collect();
            let changed: Vec<String> = orig_shape
                .iter()
                .filter_map(|(k, v)| match new_shape.get(k) {
                    Some(nv) if nv != v => Some(k.clone()),
                    _ => None,
                })
                .collect();

            if !missing.is_empty() {
                let slice = &missing[..missing.len().min(10)];
                issues.push(format!("JSON missing keys: {}", py_repr_str_list(slice)));
            }
            if !extra.is_empty() {
                let slice = &extra[..extra.len().min(10)];
                issues.push(format!("JSON extra keys: {}", py_repr_str_list(slice)));
            }
            if !changed.is_empty() {
                let slice = &changed[..changed.len().min(10)];
                issues.push(format!(
                    "JSON type/length changed: {}",
                    py_repr_str_list(slice)
                ));
            }
        }

        let token_re =
            Regex::new(r"\{[a-zA-Z0-9_]+\}|\((?:blog:[a-z0-9-]+|dl_intel|home|privacy)\)")
                .expect("valid token regex");
        let orig_serialized =
            serde_json::to_string(&orig_json).map_err(|e| format!("JSON serialize error: {e}"))?;
        let new_serialized =
            serde_json::to_string(&new_json).map_err(|e| format!("JSON serialize error: {e}"))?;
        let orig_tokens = OrderedCounter::from_iter(
            token_re
                .find_iter(&orig_serialized)
                .map(|m| m.as_str().to_string()),
        );
        let new_tokens = OrderedCounter::from_iter(
            token_re
                .find_iter(&new_serialized)
                .map(|m| m.as_str().to_string()),
        );
        if orig_tokens != new_tokens {
            let orig_diff = orig_tokens.subtract(&new_tokens);
            let new_diff = new_tokens.subtract(&orig_tokens);
            issues.push(format!(
                "Placeholder/link token drift: orig={} new={}",
                py_repr_count_dict(&orig_diff),
                py_repr_count_dict(&new_diff)
            ));
        }

        return Ok(issues);
    }

    let (orig_meta, orig_body, _) = strip_front_matter(&orig_raw);
    let (new_meta, new_body, _) = strip_front_matter(&new_raw);
    for key in ["slug", "date", "updated"] {
        if orig_meta.get(key) != new_meta.get(key) {
            issues.push(format!(
                "Front matter '{}' changed: {} -> {}",
                key,
                py_repr_opt_str(orig_meta.get(key)),
                py_repr_opt_str(new_meta.get(key))
            ));
        }
    }

    let fence_re = Regex::new(r"(?m)^```[^\n]*").expect("valid fence regex");
    let orig_fence_count = fence_re.find_iter(orig_body).count();
    let new_fence_count = fence_re.find_iter(new_body).count();
    if orig_fence_count != new_fence_count {
        issues.push(format!(
            "Code/diagram fence count changed: {orig_fence_count} -> {new_fence_count}"
        ));
    }

    let url_re = Regex::new(r#"https?://[^\s)\]>\"']+"#).expect("valid url regex");
    let orig_urls =
        OrderedCounter::from_iter(url_re.find_iter(orig_body).map(|m| m.as_str().to_string()));
    let new_urls =
        OrderedCounter::from_iter(url_re.find_iter(new_body).map(|m| m.as_str().to_string()));
    if orig_urls != new_urls {
        let missing_urls = orig_urls.subtract_elements(&new_urls);
        let extra_urls = new_urls.subtract_elements(&orig_urls);
        if !missing_urls.is_empty() {
            let slice = &missing_urls[..missing_urls.len().min(5)];
            issues.push(format!("Dropped URLs: {}", py_repr_str_list(slice)));
        }
        if !extra_urls.is_empty() {
            let slice = &extra_urls[..extra_urls.len().min(5)];
            issues.push(format!("Added URLs: {}", py_repr_str_list(slice)));
        }
    }

    let fn_re = Regex::new(r"\[\^[a-zA-Z0-9_-]+\]").expect("valid footnote regex");
    let orig_fns =
        OrderedCounter::from_iter(fn_re.find_iter(orig_body).map(|m| m.as_str().to_string()));
    let new_fns =
        OrderedCounter::from_iter(fn_re.find_iter(new_body).map(|m| m.as_str().to_string()));
    if orig_fns != new_fns {
        let orig_diff = orig_fns.subtract(&new_fns);
        let new_diff = new_fns.subtract(&orig_fns);
        issues.push(format!(
            "Footnote count mismatch: orig={} new={}",
            py_repr_count_dict(&orig_diff),
            py_repr_count_dict(&new_diff)
        ));
    }

    let orig_nums = OrderedCounter::from_iter(extract_numbers(&mask_code_regions(orig_body)));
    let new_nums = OrderedCounter::from_iter(extract_numbers(&mask_code_regions(new_body)));
    let added_nums = new_nums.subtract_elements(&orig_nums);
    if !added_nums.is_empty() {
        let slice = &added_nums[..added_nums.len().min(10)];
        issues.push(format!(
            "New numbers introduced in prose: {}",
            py_repr_str_list(slice)
        ));
    }

    Ok(issues)
}

fn normalize_path(path: &Path) -> PathBuf {
    let mut comps = path.components().peekable();
    let mut out = PathBuf::new();
    while let Some(c) = comps.next() {
        if matches!(c, Component::CurDir) && out.as_os_str().is_empty() && comps.peek().is_some() {
            continue;
        }
        out.push(c.as_os_str());
    }
    if out.as_os_str().is_empty() {
        PathBuf::from(".")
    } else {
        out
    }
}

fn walk_dir_recursive(dir: &Path, out: &mut Vec<PathBuf>) -> Result<(), String> {
    let entries = fs::read_dir(dir)
        .map_err(|e| format!("Failed to read directory '{}': {e}", dir.display()))?;
    for entry in entries {
        let entry = entry.map_err(|e| format!("Failed to read entry in '{}': {e}", dir.display()))?;
        let path = entry.path();
        let file_type = entry
            .file_type()
            .map_err(|e| format!("Failed to inspect '{}': {e}", path.display()))?;
        if file_type.is_dir() {
            walk_dir_recursive(&path, out)?;
        } else if file_type.is_file() || (file_type.is_symlink() && path.is_file()) {
            if is_scannable_ext(&path) {
                out.push(path);
            }
        }
    }
    Ok(())
}

fn collect_paths(raw_paths: &[String]) -> Result<Vec<PathBuf>, String> {
    let mut files = Vec::new();
    for item in raw_paths {
        let p = normalize_path(Path::new(item));
        if p.is_dir() {
            let mut dir_files = Vec::new();
            walk_dir_recursive(&p, &mut dir_files)?;
            dir_files.sort_by(|a, b| a.components().cmp(b.components()));
            files.extend(dir_files);
        } else if p.is_file() {
            files.push(p);
        } else {
            return Err(format!("Path not found: {item}"));
        }
    }
    Ok(files)
}

fn print_main_help() {
    println!(
        "Multilingual AI-tell scanner and fidelity checker.\n\n\
         Usage:\n  \
         humanize-check scan [--lang auto|CODE] [--genre all|GENRE] [--json] [--strict] [--patterns FILE] <path>...\n  \
         humanize-check fidelity [--json] <original> <rewritten>"
    );
}

fn print_scan_help() {
    println!(
        "Usage: humanize-check scan [--lang auto|CODE] [--genre all|GENRE] [--json] [--strict] [--patterns FILE] <path>...\n\n\
         Options:\n  \
         --lang CODE        Language code or 'auto' (default: auto)\n  \
         --genre GENRE      Genre filter: all, ui, sns, deck, blog, email, report, docs (default: all)\n  \
         --json             Output findings as JSON\n  \
         --strict           Exit 1 on any finding (including info)\n  \
         --patterns FILE    Path to custom patterns.json"
    );
}

fn print_fidelity_help() {
    println!(
        "Usage: humanize-check fidelity [--json] <original> <rewritten>\n\n\
         Options:\n  \
         --json             Output fidelity report as JSON"
    );
}

fn is_valid_lang(lang: &str) -> bool {
    lang == "auto" || SUPPORTED_LANGS.contains(&lang)
}

fn is_valid_genre(genre: &str) -> bool {
    SUPPORTED_GENRES.contains(&genre)
}

fn run_scan(args: &[String]) -> ExitCode {
    let mut lang = "auto".to_string();
    let mut genre = "all".to_string();
    let mut as_json = false;
    let mut strict = false;
    let mut patterns_path: Option<PathBuf> = None;
    let mut raw_paths: Vec<String> = Vec::new();

    let mut i = 0;
    let mut positional_only = false;
    while i < args.len() {
        let arg = &args[i];
        if !positional_only {
            match arg.as_str() {
                "-h" | "--help" => {
                    print_scan_help();
                    return ExitCode::SUCCESS;
                }
                "--json" => {
                    as_json = true;
                    i += 1;
                    continue;
                }
                "--strict" => {
                    strict = true;
                    i += 1;
                    continue;
                }
                "--lang" => {
                    i += 1;
                    if i >= args.len() {
                        eprintln!("error: --lang requires a value");
                        return ExitCode::from(2);
                    }
                    lang = args[i].clone();
                    i += 1;
                    continue;
                }
                "--genre" => {
                    i += 1;
                    if i >= args.len() {
                        eprintln!("error: --genre requires a value");
                        return ExitCode::from(2);
                    }
                    genre = args[i].clone();
                    i += 1;
                    continue;
                }
                "--patterns" => {
                    i += 1;
                    if i >= args.len() {
                        eprintln!("error: --patterns requires a file path");
                        return ExitCode::from(2);
                    }
                    patterns_path = Some(PathBuf::from(&args[i]));
                    i += 1;
                    continue;
                }
                "--" => {
                    positional_only = true;
                    i += 1;
                    continue;
                }
                s if s.starts_with("--lang=") => {
                    lang = s["--lang=".len()..].to_string();
                    i += 1;
                    continue;
                }
                s if s.starts_with("--genre=") => {
                    genre = s["--genre=".len()..].to_string();
                    i += 1;
                    continue;
                }
                s if s.starts_with("--patterns=") => {
                    patterns_path = Some(PathBuf::from(&s["--patterns=".len()..]));
                    i += 1;
                    continue;
                }
                s if s.starts_with('-') => {
                    eprintln!("error: unrecognized argument: {s}");
                    return ExitCode::from(2);
                }
                _ => {}
            }
        }
        raw_paths.push(arg.clone());
        i += 1;
    }

    if !is_valid_lang(&lang) {
        eprintln!(
            "error: invalid --lang '{}'; expected 'auto' or one of: {}",
            lang,
            SUPPORTED_LANGS.join(", ")
        );
        return ExitCode::from(2);
    }

    if !is_valid_genre(&genre) {
        eprintln!(
            "error: invalid --genre '{}'; expected one of: {}",
            genre,
            SUPPORTED_GENRES.join(", ")
        );
        return ExitCode::from(2);
    }

    if raw_paths.is_empty() {
        eprintln!("error: scan requires at least one path");
        return ExitCode::from(2);
    }

    let rules_set = match load_patterns(patterns_path.as_deref()) {
        Ok(r) => r,
        Err(e) => {
            eprintln!("{e}");
            return ExitCode::FAILURE;
        }
    };

    let files = match collect_paths(&raw_paths) {
        Ok(f) => f,
        Err(e) => {
            eprintln!("{e}");
            return ExitCode::FAILURE;
        }
    };

    let mut all_findings = Vec::new();
    for file in &files {
        match scan_file(file, &lang, &genre, &rules_set) {
            Ok(mut f) => all_findings.append(&mut f),
            Err(e) => {
                eprintln!("{e}");
                return ExitCode::FAILURE;
            }
        }
    }

    if as_json {
        match serde_json::to_string_pretty(&all_findings) {
            Ok(json) => println!("{json}"),
            Err(e) => {
                eprintln!("Failed to serialize findings: {e}");
                return ExitCode::FAILURE;
            }
        }
    } else if all_findings.is_empty() {
        println!("PASS: 0 findings across {} file(s).", files.len());
    } else {
        for x in &all_findings {
            println!(
                "{}:{} [{}/{}/{}] {} -> {}",
                x.file,
                x.line,
                x.lang,
                x.rule_id,
                x.severity,
                py_repr_str(&x.matched),
                x.message
            );
        }
        let warns = all_findings.iter().filter(|x| x.severity == "warn").count();
        let infos = all_findings.iter().filter(|x| x.severity == "info").count();
        println!(
            "Summary: {} warn, {} info across {} file(s).",
            warns,
            infos,
            files.len()
        );
    }

    let has_warn = all_findings.iter().any(|x| x.severity == "warn");
    if (strict && !all_findings.is_empty()) || has_warn {
        ExitCode::FAILURE
    } else {
        ExitCode::SUCCESS
    }
}

fn run_fidelity(args: &[String]) -> ExitCode {
    let mut as_json = false;
    let mut positional: Vec<String> = Vec::new();
    let mut positional_only = false;

    for arg in args {
        if !positional_only {
            match arg.as_str() {
                "-h" | "--help" => {
                    print_fidelity_help();
                    return ExitCode::SUCCESS;
                }
                "--json" => {
                    as_json = true;
                    continue;
                }
                "--" => {
                    positional_only = true;
                    continue;
                }
                s if s.starts_with('-') => {
                    eprintln!("error: unrecognized argument: {s}");
                    return ExitCode::from(2);
                }
                _ => {}
            }
        }
        positional.push(arg.clone());
    }

    if positional.len() != 2 {
        eprintln!("error: fidelity requires exactly 2 arguments: <original> <rewritten>");
        return ExitCode::from(2);
    }

    let issues = match check_fidelity(Path::new(&positional[0]), Path::new(&positional[1])) {
        Ok(issues) => issues,
        Err(e) => {
            eprintln!("{e}");
            return ExitCode::FAILURE;
        }
    };

    if as_json {
        let report = FidelityReport {
            pass: issues.is_empty(),
            issues: issues.clone(),
        };
        match serde_json::to_string_pretty(&report) {
            Ok(json) => println!("{json}"),
            Err(e) => {
                eprintln!("Failed to serialize fidelity report: {e}");
                return ExitCode::FAILURE;
            }
        }
    } else if issues.is_empty() {
        println!("PASS: fidelity invariants preserved.");
    } else {
        for issue in &issues {
            println!("FAIL: {issue}");
        }
    }

    if issues.is_empty() {
        ExitCode::SUCCESS
    } else {
        ExitCode::FAILURE
    }
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    if args.is_empty() {
        print_main_help();
        return ExitCode::from(2);
    }

    match args[0].as_str() {
        "-h" | "--help" => {
            print_main_help();
            ExitCode::SUCCESS
        }
        "-V" | "--version" => {
            println!("humanize-check {}", env!("CARGO_PKG_VERSION"));
            ExitCode::SUCCESS
        }
        "scan" => run_scan(&args[1..]),
        "fidelity" => run_fidelity(&args[1..]),
        other => {
            eprintln!("error: unknown command '{other}' (expected 'scan' or 'fidelity')");
            ExitCode::from(2)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::time::{SystemTime, UNIX_EPOCH};

    fn make_temp_dir(label: &str) -> PathBuf {
        let nanos = SystemTime::now()
            .duration_since(UNIX_EPOCH)
            .expect("time went backwards")
            .as_nanos();
        let dir = env::temp_dir().join(format!(
            "humanize_check_test_{}_{}_{}",
            label,
            std::process::id(),
            nanos
        ));
        fs::create_dir_all(&dir).expect("create temp dir");
        dir
    }

    #[test]
    fn embedded_patterns_compile_cleanly() {
        let rules = load_patterns(None).expect("embedded patterns should compile");
        assert!(!rules.common.is_empty());
        for &lang in SUPPORTED_LANGS {
            assert!(
                rules.languages.contains_key(lang),
                "missing language rules for {lang}"
            );
        }
    }

    #[test]
    fn masks_code_blocks_and_inline_code() {
        let dir = make_temp_dir("mask");
        let file = dir.join("en-sample.md");
        fs::write(
            &file,
            "---\nslug: demo\ndate: 2026-12-03\n---\n\n\
             Clean sentence with `seamlessly` inside inline code.\n\n\
             ```text\nThis seamlessly uses delve — inside a code block.\n```\n",
        )
        .unwrap();

        let rules = load_patterns(None).unwrap();
        let findings = scan_file(&file, "en", "all", &rules).unwrap();
        assert!(findings.is_empty(), "expected no findings, got {findings:?}");
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn detects_all_nine_languages() {
        let dir = make_temp_dir("langs");
        let rules = load_patterns(None).unwrap();
        let samples: &[(&str, &str, &str, &[&str])] = &[
            (
                "en",
                "post.md",
                "We seamlessly delve into the landscape — right now.\n",
                &["COMMON-01", "EN-01"],
            ),
            (
                "ko",
                "ko.md",
                "이 글에서는 비침투적인 기능이 만들어지고 있습니다.\n",
                &["KO-01", "KO-02", "KO-03"],
            ),
            (
                "ja",
                "ja.md",
                "シームレスに実行することができます。\n",
                &["JA-01", "JA-02"],
            ),
            (
                "zh-Hans",
                "zh-Hans.md",
                "值得注意的是，它能在当地无缝运行。\n",
                &["ZH-01", "ZH-02"],
            ),
            (
                "zh-Hant",
                "zh-Hant.md",
                "值得注意的是，這個客戶端會顯示報錯。\n",
                &["ZHT-01", "ZHT-02"],
            ),
            (
                "es",
                "es.md",
                "Cabe destacar que soporta varias APIs sin fisuras.\n",
                &["ES-01", "ES-02"],
            ),
            (
                "de",
                "de.md",
                "Darüber hinaus arbeitet das Tool nahtlos.\n",
                &["DE-01"],
            ),
            (
                "fr",
                "fr.md",
                "Force est de constater qu'il marche de manière transparente.\n",
                &["FR-01"],
            ),
            (
                "pt-BR",
                "pt-BR.md",
                "Vale ressaltar que o invólucro funciona sem esforço.\n",
                &["PT-01", "PT-02"],
            ),
        ];

        for &(lang, name, content, expected) in samples {
            let p = dir.join(name);
            fs::write(&p, content).unwrap();
            let findings = scan_file(&p, lang, "all", &rules).unwrap();
            let found_ids: HashSet<&str> = findings.iter().map(|f| f.rule_id.as_str()).collect();
            for &exp in expected {
                assert!(
                    found_ids.contains(exp),
                    "lang={lang}: missing expected {exp}, got {found_ids:?}"
                );
            }
        }
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn cjk_safe_number_extraction_matches_python() {
        assert_eq!(extract_numbers("1,240회 측정했다"), vec!["1,240"]);
        assert_eq!(extract_numbers("v2 runs 2x faster at 99.5%"), vec!["99.5%"]);
        assert_eq!(extract_numbers("50%off and user_1"), vec!["50"]);
        assert_eq!(extract_numbers("abc123.45 and 123.45foo.67"), vec!["45", "123", "67"]);
    }

    #[test]
    fn fidelity_json_and_markdown() {
        let dir = make_temp_dir("fidelity");

        let orig_json = dir.join("orig.json");
        let good_json = dir.join("good.json");
        let bad_json = dir.join("bad.json");
        fs::write(
            &orig_json,
            r#"{"title": "Read in {n} min", "link": "See [post](blog:demo)"}"#,
        )
        .unwrap();
        fs::write(
            &good_json,
            r#"{"title": "{n}분 읽기", "link": "[글 보기](blog:demo)"}"#,
        )
        .unwrap();
        fs::write(
            &bad_json,
            r#"{"title": "5분 읽기", "link": "[글 보기](blog:other)"}"#,
        )
        .unwrap();

        assert!(check_fidelity(&orig_json, &good_json).unwrap().is_empty());
        assert!(!check_fidelity(&orig_json, &bad_json).unwrap().is_empty());

        let orig_md = dir.join("orig.md");
        let good_md = dir.join("good.md");
        let bad_md = dir.join("bad.md");
        fs::write(
            &orig_md,
            "---\nslug: cache-benchmark\ndate: 2026-12-03\n---\n\n\
             Measured 1,240 runs in [ExampleApp](https://example.com)[^1].\n",
        )
        .unwrap();
        fs::write(
            &good_md,
            "---\nslug: cache-benchmark\ndate: 2026-12-03\n---\n\n\
             [ExampleApp](https://example.com)에서 1,240회 측정했다[^1].\n",
        )
        .unwrap();
        fs::write(
            &bad_md,
            "---\nslug: changed\ndate: 2026-12-03\n---\n\n\
             Measured 1,240 runs and 999 extra.\n",
        )
        .unwrap();

        assert!(check_fidelity(&orig_md, &good_md).unwrap().is_empty());
        let bad_issues = check_fidelity(&orig_md, &bad_md).unwrap();
        assert!(bad_issues.len() >= 3, "expected >= 3 issues, got {bad_issues:?}");

        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn front_matter_line_offsets_are_accurate() {
        let dir = make_temp_dir("offsets");
        let file = dir.join("post.md");
        fs::write(
            &file,
            "---\nslug: test\ndate: 2026-12-03\n---\n\nLine six has delve here.\n",
        )
        .unwrap();
        let rules = load_patterns(None).unwrap();
        let findings = scan_file(&file, "en", "all", &rules).unwrap();
        assert_eq!(findings.len(), 1);
        assert_eq!(findings[0].line, 6);
        assert_eq!(findings[0].rule_id, "EN-01");
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn genre_filtering_isolates_genre_rules() {
        let dir = make_temp_dir("genres");
        let file = dir.join("mixed.md");
        fs::write(
            &file,
            "I hope this email finds you well.\n\
             Let's be honest. Drop your thoughts in the comments.\n\
             Figures are not guaranteed production numbers.\n\
             An unexpected error has occurred.\n\
             Overall positive progress this quarter.\n\
             This tool offers effortless setup.\n",
        )
        .unwrap();

        let rules = load_patterns(None).unwrap();

        let sns_ids: HashSet<String> = scan_file(&file, "en", "sns", &rules)
            .unwrap()
            .into_iter()
            .map(|f| f.rule_id)
            .collect();
        assert!(sns_ids.contains("GENRE-SNS-01"));
        assert!(sns_ids.contains("GENRE-SNS-02"));
        assert!(!sns_ids.contains("GENRE-EMAIL-01"));
        assert!(!sns_ids.contains("GENRE-DECK-01"));
        assert!(!sns_ids.contains("GENRE-UI-01"));
        assert!(!sns_ids.contains("GENRE-REPORT-01"));
        assert!(!sns_ids.contains("GENRE-DOCS-01"));

        let email_ids: HashSet<String> = scan_file(&file, "en", "email", &rules)
            .unwrap()
            .into_iter()
            .map(|f| f.rule_id)
            .collect();
        assert!(email_ids.contains("GENRE-EMAIL-01"));
        assert!(!email_ids.contains("GENRE-SNS-01"));
        assert!(!email_ids.contains("GENRE-SNS-02"));
        assert!(!email_ids.contains("GENRE-DECK-01"));

        let all_ids: HashSet<String> = scan_file(&file, "en", "all", &rules)
            .unwrap()
            .into_iter()
            .map(|f| f.rule_id)
            .collect();
        for expected in [
            "GENRE-SNS-01",
            "GENRE-SNS-02",
            "GENRE-DECK-01",
            "GENRE-UI-01",
            "GENRE-EMAIL-01",
            "GENRE-REPORT-01",
            "GENRE-DOCS-01",
        ] {
            assert!(
                all_ids.contains(expected),
                "expected {expected} under --genre all, got {all_ids:?}"
            );
        }

        let _ = fs::remove_dir_all(&dir);
    }
}
