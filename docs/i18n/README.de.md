# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | **Deutsch** | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

Ein Skill-Paket für Coding-Agenten mit zwei funktionsgleichen Prüfwerkzeugen in **Python (ohne externe Abhängigkeiten)** und **Rust (einzelnes Binary)**, das typische KI-Floskeln und englische Übersetzungsmuster in **9 Sprachen** erkennt und entfernt:

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

Funktioniert mit **Claude Code**, **Codex**, **Antigravity CLI** und **Cursor**. Das Paket entstand bei der Redaktion der neunsprachigen Produktseite und 117 lokalisierter Blogbeiträge für [Yardlet](https://github.com/zzunkie/yardlet) und wurde anhand von Stilanalysen muttersprachlicher Entwickler-Communities weiter geschärft.

## Funktionsweise

Das Werkzeug ersetzt keine Wörter blind und blockiert auch keine Texte pauschal. Es nutzt eine dreistufige Prüfschleife:

1. **Vorab-Scan (`scan`)**: Der Python- oder Rust-Checker liest die Datei (überspringt dabei Codeblöcke und Inline-Code) und meldet `warn`-Treffer (eindeutige KI-Floskeln, englische Calques, regionale Begriffsfehler) sowie `info`-Hinweise (kontextabhängige Stilmerkmale wie Nominalstil) samt exakter Zeilennummer. Dateien werden dabei nie verändert.
2. **Umschreiben durch den Agenten**: Dein Coding-Agent liest den passenden Leitfaden in [`rules/de.md`](../../rules/de.md) (oder der jeweiligen Zielsprache) zusammen mit dem Scan-Bericht und formuliert den Text so um, wie ein deutschsprachiger Entwickler ihn direkt schreiben würde.
3. **Nachprüfung und Treuetest (`scan` + `fidelity`)**: Ein erneuter `scan`-Lauf bestätigt, dass keine Warnungen mehr offen sind. Anschließend prüft `fidelity <original> <rewritten>`, ob Zahlen, URLs, Fußnoten, Codeblöcke, YAML-Felder (`slug`/`date`), JSON-Schlüssel und `{n}`-Platzhalter unverändert geblieben sind. Beide Befehle liefern bei Verstößen den Exit-Code `1` und eignen sich direkt für CI oder Pre-Commit-Hooks.

## Beispiele auf Deutsch

Jedes Beispiel unten behält exakt dieselben Fakten, denselben Umfang und dieselben Zahlen (`fidelity` PASS) und entfernt dabei KI-Floskeln sowie englische Übersetzungsmuster.

### 1. Produkt- und UI-Text (`produktseite.md`)

Vorher:

```text
Darüber hinaus übernimmt die App die Bereitstellung für eine Vielzahl von Agenten-CLIs und lässt sie nahtlos nebeneinander in einem nativen Mac-Fenster laufen, ohne Hooks, Wrapper oder Änderungen an den Einstellungen.
```

Was der Checker meldet:

```text
$ humanize-check scan --lang de produktseite.md
produktseite.md:1 [de/DE-01/warn] 'Darüber hinaus' -> Typische KI-Floskel im Deutschen.
produktseite.md:1 [de/DE-01/warn] 'nahtlos' -> Typische KI-Floskel im Deutschen.
produktseite.md:1 [de/DE-02/info] 'die Bereitstellung' -> Schwerfälliger Nominalstil; direktes Verb prüfen.
produktseite.md:1 [de/DE-04/warn] 'eine Vielzahl von' -> Generische Makro-Einleitung oder aufgeblähte Mengenangabe.
Summary: 3 warn, 1 info across 1 file(s).
```

Nach dem Umschreiben mit [`rules/de.md`](../../rules/de.md):

```text
Die App startet mehrere Agenten-CLIs nebeneinander in einem nativen Mac-Fenster, ohne Hooks, Wrapper oder Änderungen an den Einstellungen.
```

Warum geändert: KI-Füllwörter (`Darüber hinaus`, `nahtlos`), die aufgeblähte Mengenangabe (`eine Vielzahl von`) und den Nominalstil (`die Bereitstellung`) durch ein direktes Verb (`startet`) ersetzt.

### 2. Absatz aus einem Technikblog (`blog-entwurf.md`)

Vorher:

```text
Eine hohe Cache-Trefferquote spielt eine entscheidende Rolle, um Token-Kosten im Rahmen zu halten.
In der Praxis zeigt sich jedoch ein vielschichtiges Bild: Es lässt sich festhalten, dass über 8 Tage an Sitzungen zwar 98% aller Tokens aus Cache-Lesezugriffen stammten, diese aber nur 52% der Gesamtkosten ausmachten.
Der Grund liegt darin, dass jeder Cache-Miss einen deutlich teureren Schreibvorgang auslöst.
Abschließend lässt sich sagen, dass diese teuren Cache-Schreibvorgänge bei Misses den Rest der Rechnung treiben.
```

Was der Checker meldet:

```text
$ humanize-check scan --lang de blog-entwurf.md
blog-entwurf.md:1 [de/DE-03/warn] 'spielt eine entscheidende Rolle' -> Englischer Calque oder KI-Hype-Formel.
blog-entwurf.md:2 [de/DE-01/warn] 'Es lässt sich festhalten' -> Typische KI-Floskel im Deutschen.
blog-entwurf.md:2 [de/DE-05/warn] 'vielschichtiges' -> KI-typisches Fülladjektiv; konkretes technisches Merkmal nennen.
blog-entwurf.md:4 [de/DE-01/warn] 'Abschließend lässt sich sagen' -> Typische KI-Floskel im Deutschen.
Summary: 4 warn, 0 info across 1 file(s).
```

Nach dem Umschreiben mit [`rules/de.md`](../../rules/de.md) (derselbe Dreischritt in drei Sätzen, dieselben Zahlen):

```text
Bei einer hohen Cache-Trefferquote rechnet man mit niedrigen Token-Kosten, doch die Sitzungen aus 8 Tagen zeigten etwas anderes.
Cache-Lesezugriffe machten 98% aller Tokens aus, aber nur 52% der Gesamtkosten.
Jeder Cache-Miss löst einen deutlich teureren Schreibvorgang aus, und genau diese Schreibkosten treiben den Rest der Rechnung.
```

Warum geändert: KI-Floskeln (`spielt eine entscheidende Rolle`, `Es lässt sich festhalten`, `Abschließend lässt sich sagen`) und das Fülladjektiv (`vielschichtiges`) gestrichen, ohne den Aufbau, die Begründung oder die Messwerte (`8`, `98%`, `52%`) zu verkürzen.

Abschlussprüfung:

```text
$ humanize-check scan --lang de --strict blog-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity blog-entwurf.md blog-final.md
PASS: fidelity invariants preserved.
```

## Inhalt des Repositories

- [`SKILL.md`](../../SKILL.md): gemeinsame Bearbeitungsregeln (keine erfundenen Zahlen, Schutz von Codeblöcken, Markdown-Front-Matter, URLs, Fußnoten und JSON-Schlüsseln) samt Sprach-Routing.
- [`rules/patterns.json`](../../rules/patterns.json): zentrale Regeldatei mit **59 Regex-Regeln** (3 sprachübergreifend und 56 sprachspezifisch für alle 9 Sprachen), identisch genutzt von Python und Rust.
- [`rules/<lang>.md`](../../rules/de.md): Stilleitfäden für jede der 9 Sprachen zu KI-Floskeln, englischen Lehnübersetzungen, regionalen Varianten (`zh-Hant` Taiwan vs. `zh-Hans`, `pt-BR` vs. europäisches Portugiesisch) und konkreten Vorher/Nachher-Beispielen.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): Python-3-CLI allein auf Basis der Standardbibliothek für den sofortigen lokalen Einsatz.
- [`cli/`](../../cli/) (`humanize-check`): schnelles Rust-CLI (`regex`, `serde`, `serde_json`), das `rules/patterns.json` beim Kompilieren einbettet und in der CI auf identische Ausgabe mit Python geprüft wird.
- [`install.sh`](../../install.sh): installiert den Skill unter `~/.agents/skills/humanize-multilingual` und legt Symlinks in erkannten Agenten-Verzeichnissen an (`--uninstall` entfernt alles rückstandsfrei).

## Schnellstart

### 1. Agenten-Skill installieren (läuft sofort mit Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Bitte anschließend deinen Coding-Agenten, eine Datei oder einen Sprachordner mit dem Skill `humanize-multilingual` zu überarbeiten, oder rufe das Python-Skript direkt auf:

```bash
# Datei oder Ordner scannen (erkennt Sprache aus Pfad oder Schrift)
python3 scripts/check_humanize.py scan path/to/posts/

# Bestimmte Sprache mit JSON-Ausgabe prüfen
python3 scripts/check_humanize.py scan --lang de --json i18n/de.json

# Prüfen, ob alle Fakten und Strukturmarker erhalten blieben
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Optional: eigenständiges Rust-CLI (`humanize-check`) installieren

Für CI-Pipelines, Pre-Commit-Hooks oder große mehrsprachige Repositories kannst du das native Binary bauen:

```bash
cargo install --path cli
```

Das Rust-CLI unterstützt exakt dieselben Flags und dasselbe JSON-Format wie das Python-Skript und bringt `rules/patterns.json` bereits mit (überschreibbar per `--patterns pfad/zu/custom.json`):

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang de --strict docs/de/
humanize-check fidelity original.md rewritten.md
```

## Unterstützte Sprachen

Insgesamt enthält [`rules/patterns.json`](../../rules/patterns.json) **59 Regeln**: **3 gemeinsame Regeln** (`COMMON-01` bis `COMMON-03`) und **56 sprachspezifische Regeln** über 9 Sprachen.

| Sprache | Code | Übersetztes README | Regelleitfaden | Regeln (`patterns.json`) | Schwerpunkt |
| --- | --- | --- | --- | --- | --- |
| Englisch | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | Aufgeblähte Verben, Kopula-Umgehungen, Diskursmarker 2025-2026, vage Autorität, Partizipialanhänge |
| Koreanisch | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | `~에 있어서`-Calques, unbelebte Subjekte, Doppelpassiv, Lehrbuch-Einstiege, Kontrastformeln |
| Japanisch | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | Ausweichende Endungen (`ではないでしょうか`), `静かに無視`-Calques, `〜することができます`, gehäuftes `あなた` |
| Vereinfachtes Chinesisch | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`, gespielte Offenheit, Konzern-Buzzwords (`底层逻辑`/`抓手`), `进行+Verb`, `在当地` |
| Traditionelles Chinesisch (Taiwan) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | KI-Füllwörter plus 29 Terminologieprüfungen Festland vs. Taiwan (`代碼`→`程式碼`, `緩存`→`快取`) |
| Spanisch | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | Englische Calques (`CLIs`, `sumérgete`, `desbloquear potencial`), falsche Dichotomien, Nachzeit-Gerundien |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`, Makro-Einleitungen, schwerfälliger Nominalstil |
| Französisch | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`, `adresser un problème`, `pierre angulaire`, Aufsatz-Füllsel, binäre Kontraste |
| Brasilianisches Portugiesisch | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`, PT-PT-Begriffe (`ficheiro`/`utilizador`/`ecrã`), End-Gerundien |

## Tests

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` führt sowohl die Python-Unit-Tests als auch den Paritätsvergleich zwischen Python und Rust aus, sobald `cli/target/debug/humanize-check` gebaut wurde.

## Danksagung und Lizenz

Alle Regeldateien, Skripte, Rust-Quellen und Tests in diesem Repository wurden von Grund auf neu geschrieben. Eine Übersicht der einsprachigen Open-Source-Projekte und Stil-Diskussionen aus den jeweiligen Sprach-Communities steht in [CREDITS.md](../../CREDITS.md).

Veröffentlicht unter der [MIT-Lizenz](../../LICENSE).
