# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | **Deutsch** | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

Ein Skill-Paket für Coding-Agenten mit zwei funktionsgleichen Prüfwerkzeugen in **Python (ohne externe Abhängigkeiten)** und **Rust (einzelnes Binary)**, das typische KI-Floskeln und englische Übersetzungsmuster in **9 Sprachen × 7 Genres** erkennt und entfernt:

- **9 Sprachen**: `en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7 Genres**: `ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

Funktioniert mit **Claude Code**, **Codex**, **Antigravity CLI** und **Cursor**. Das Paket entstand aus der redaktionellen Praxis für mehrsprachige Websites und technische Dokumentation sowie aus Stilanalysen muttersprachlicher Communities.

## Funktionsweise

Das Werkzeug ersetzt keine Wörter blind und bügelt nicht jeden Text auf denselben trockenen Ton herunter. Das Prinzip lautet: **Den Zweck jedes Genres bewahren und nur KI-Muster streichen.** Bei Social-Media-Beiträgen (`sns`) ersetzt es Copy-Paste-CTAs durch eine konkrete Anschlussfrage zum Thema statt die Interaktion zu löschen, und in Folien (`deck`) verdichtet es apologetische Haftungsausschlüsse zu einer sachlichen Fußnote. Der Ablauf hat drei Schritte:

1. **Vorab-Scan (`scan`)**: Der Python- oder Rust-Checker liest die Datei (überspringt Codeblöcke und Inline-Code) und meldet `warn`-Treffer (KI-Floskeln, englische Calques, regionale Begriffsfehler, genrespezifische Muster) sowie `info`-Hinweise (kontextabhängige Stilmerkmale wie Nominalstil) samt exakter Zeilennummer. Dateien werden dabei nie verändert.
2. **Genre-bewusstes Umschreiben**: Dein Coding-Agent liest sowohl [`rules/de.md`](../../rules/de.md) (oder die jeweilige Zielsprache) als auch [`genres/<genre>.md`](../../genres/sns.md) zusammen mit dem Scan-Bericht und passt den Text an Sprache und Medium an.
3. **Nachprüfung und Treuetest (`scan` + `fidelity`)**: Ein erneuter Lauf von `scan --lang <code|auto> --genre <genre>` prüft offene Warnungen, und `fidelity <original> <rewritten>` kontrolliert, ob Zahlen, URLs, Fußnoten, Codeblöcke, YAML-Felder (`slug`/`date`), JSON-Schlüssel und `{n}`-Platzhalter unverändert geblieben sind. Beide Befehle liefern bei Verstößen den Exit-Code `1` für CI oder Pre-Commit-Hooks.

## Beispiele auf Deutsch

Jedes Beispiel unten behält exakt dieselben Fakten, denselben Umfang und dieselben Zahlen (`fidelity` PASS) und passt den Ton gezielt an das jeweilige Genre an.

### 1. Produkt- und UI-Text (`--genre ui`)

Vorher:

```text
Überschrift: Schlanker Arbeitsbereich für die Bereitstellung mehrerer Projekte, nahtlos in einem Fenster.
Leerzustand: Es existieren noch keine Projekte. Erstelle jetzt eines, um mühelos neue Möglichkeiten zu entdecken!
Fehlermeldung: Ein unerwarteter Fehler ist aufgetreten. Bitte versuche es zu einem späteren Zeitpunkt erneut.
```

Nachher:

```text
Überschrift: Schlanker Arbeitsbereich, der mehrere Projekte nebeneinander in einem Fenster öffnet.
Leerzustand: Noch keine Projekte. Öffne einen Ordner, um deine erste Aufgabe zu starten.
Fehlermeldung: Die Anfrage ließ sich nicht speichern. Versuche es gleich noch einmal.
```

Warum geändert: KI-Füllwörter (`nahtlos`, `mühelos`), den schwerfälligen Nominalstil (`die Bereitstellung`) und die umständliche Fehlermeldung (`Ein unerwarteter Fehler ist aufgetreten`) durch direkte Verben und einen klaren nächsten Schritt ersetzt.

### 2. Social-Media-Beitrag (`--genre sns` · LinkedIn, X, Threads)

Vorher:

```text
Ehrlich gesagt. 🚀
Der wahre Produktivitätskiller im Team ist nicht die Arbeitslast. Es sind unnötige Regeltermine.

Darüber hinaus sparte der Wechsel von 4 wöchentlichen Meetings auf asynchrone Dokumente 3 Stunden pro Person und Woche. Eine klare Regelung spielt eine entscheidende Rolle für schnellere Entscheidungen:
✨ Termine ohne schriftliche Agenda absagen
✨ Entscheidungen in einem 5-Zeilen-Dokument festhalten
✨ Rückfragen direkt im Dokument-Thread klären

Smarter arbeiten, nicht härter. Was denkst du? Schreib es in die Kommentare! 👇
```

Was der Checker meldet:

```text
$ humanize-check scan --lang de --genre sns sns-entwurf.md
sns-entwurf.md:1 [de/GENRE-SNS-02/warn] 'Ehrlich gesagt' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-entwurf.md:4 [de/DE-01/warn] 'Darüber hinaus' -> Typische KI-Floskel im Deutschen.
sns-entwurf.md:4 [de/DE-03/warn] 'spielt eine entscheidende Rolle' -> Englischer Calque oder KI-Hype-Formel.
sns-entwurf.md:9 [de/GENRE-SNS-01/warn] 'Schreib es in die Kommentare' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
Summary: 4 warn, 0 info across 1 file(s).
```

Nach dem Umschreiben mit [`rules/de.md`](../../rules/de.md) + [`genres/sns.md`](../../genres/sns.md):

```text
4 wöchentliche Meetings durch kurze asynchrone Dokumente zu ersetzen, hat uns 3 Stunden pro Person und Woche gespart.

Wir halten uns an drei einfache Regeln: Ohne schriftliche Agenda fällt der Termin aus, Entscheidungen landen in einem 5-Zeilen-Dokument und Rückfragen bleiben im Thread.

Ohne diese Meetings fallen Entscheidungen deutlich schneller. Welchen Regeltermin hat dein Team zuerst gestrichen?
```

Warum geändert: Den theatralischen Einstieg (`Ehrlich gesagt. 🚀`), KI-Floskeln (`Darüber hinaus`, `spielt eine entscheidende Rolle`), die Emoji-Liste und den Slogan (`Smarter arbeiten, nicht härter`) gestrichen und den Standard-CTA (`Schreib es in die Kommentare!`) durch eine konkrete Frage zum Thema ersetzt, statt die Diskussion abzuschneiden.

Abschlussprüfung:

```text
$ humanize-check scan --lang de --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-entwurf.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. Angebot / Präsentationsfolie (`--genre deck`)

Vorher:

```text
Titel: Initiative zur API-Latenzoptimierung: Erwartete Wirkung von Edge-Caching
Text: Zu Stoßzeiten überschreiten 38% der Produktkatalog-Anfragen 800 ms. Dieser ganzheitliche Ansatz führt Edge-Caching für den 64%-Anteil reiner Leseanfragen nahtlos ein.
Fußnote: Hinweis: Die Zahlen stammen aus einer 30-tägigen Staging-Stichprobe und sind keine verbindlichen Produktionswerte. Der Rollout von 2 Wochen kann je nach Infrastruktur-Bereitschaft abweichen.
```

Nachher:

```text
Titel: 38% der Katalog-Anfragen zu Stoßzeiten dauern länger als 800 ms. Edge-Caching deckt den 64%-Leseanteil ab.
Text: Hohe Kataloglast bremst die Checkout-Seiten aus. Werden Leseantworten am Edge zwischengespeichert, bleibt der Median unter 120 ms.
Fußnote: 30-Tage-Staging-Stichprobe · Standard-Rollout in 2 Wochen.
```

Warum geändert: Den Doppelpunkt-Titel in eine klare Kernaussage verwandelt, KI-Füllwörter (`ganzheitliche`, `nahtlos`) gestrichen und defensive Einschränkungen (`keine verbindlichen Produktionswerte`, `kann je nach Infrastruktur-Bereitschaft abweichen`) zu einer sachlichen Fußnote verdichtet.

## Unterstützte Genres (`--genre`)

| Genre | Leitfaden | Bewahrter Zweck | Was entfernt wird |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | Kurze Beschriftungen, klarer nächster Schritt | Wörtliche UI-Calques, gestelzte Fehlermeldungen, Jubel-Leerzustände |
| `sns` | [genres/sns.md](../../genres/sns.md) | Persönlicher Ton, themenbezogene Anschlussfrage | Theatralische Einstiege, Emoji-Listen, Scheinkontraste, Copy-Paste-CTAs |
| `deck` | [genres/deck.md](../../genres/deck.md) | Sofort erfassbare Aussagen, sachliche Rahmenangaben | Doppelpunkt-Titel, apologetische Haftungsausschlüsse, B2B-Füllphrasen |
| `blog` | [genres/blog.md](../../genres/blog.md) | Eigene Autorenstimme, vollständiges Argument und Messwerte | Lehrbuch-Einleitungen, unbelebte Subjekte, künstliche Schlussabsätze |
| `email` | [genres/email.md](../../genres/email.md) | Höflicher Ton, klares Anliegen und Frist | Standardfloskeln (`Ich hoffe, diese E-Mail erreicht Sie wohlbehalten`), unterwürfige Schlussformeln |
| `report` | [genres/report.md](../../genres/report.md) | Fazit zuerst (BLUF), Zuständige und Termine | Vage Bewertungen (`insgesamt positive Entwicklung`), ausweichendes Passiv |
| `docs` | [genres/docs.md](../../genres/docs.md) | Genaue Befehle, Standardwerte und Grenzen | Marketing-Adjektive (`leistungsstark und intuitiv`), Motivations-Intros |

## Inhalt des Repositories

- [`SKILL.md`](../../SKILL.md): gemeinsame Bearbeitungsregeln plus Routing über **9 Sprachen × 7 Genres**.
- [`rules/patterns.json`](../../rules/patterns.json): zentrale Regeldatei mit **83 Regex-Regeln** (11 gemeinsame Regeln, davon 8 genrespezifisch, plus 72 sprachspezifische Regeln für alle 9 Sprachen), identisch genutzt von Python und Rust.
- [`rules/<lang>.md`](../../rules/de.md) und [`genres/<genre>.md`](../../genres/ui.md): eigenständige Stilleitfäden für jede Sprache und jedes Dokumentgenre.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): Python-3-CLI allein auf Basis der Standardbibliothek für den sofortigen lokalen Einsatz.
- [`cli/`](../../cli/) (`humanize-check`): schnelles Rust-CLI (`regex`, `serde`, `serde_json`), das `rules/patterns.json` beim Kompilieren einbettet und in der CI auf identische Ausgabe mit Python geprüft wird.
- [`install.sh`](../../install.sh): installiert den Skill (`SKILL.md`, `rules/`, `genres/`, `scripts/`) unter `~/.agents/skills/humanize-multilingual` und legt Symlinks in erkannten Agenten-Verzeichnissen an (`--uninstall` entfernt alles rückstandsfrei).

## Schnellstart

### 1. Agenten-Skill installieren (läuft sofort mit Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Rufe den Python-Checker direkt auf oder bitte deinen Coding-Agenten, `humanize-multilingual` zu nutzen:

```bash
# Datei oder Ordner nach Sprache und Genre scannen
python3 scripts/check_humanize.py scan --lang de --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# Prüfen, ob alle Fakten und Strukturmarker erhalten blieben
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Optional: eigenständiges Rust-CLI (`humanize-check`) installieren

```bash
cargo install --path cli
```

Das Binary unterstützt exakt dieselben Flags (`--lang`, `--genre`, `--json`, `--strict`, `--patterns`) wie das Python-Skript:

```bash
humanize-check scan --lang de --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. Optional: eigenen Stil hinzufügen

Lege deine Schreibregeln in `~/.agents/skills/humanize-multilingual/personal/` ab. Der Skill liest `<Sprachcode>.md` (zum Beispiel `de.md`) nach den mitgelieferten Leitfäden und prüft den Text ein zweites Mal mit `patterns.json`. Das Format entspricht [`rules/patterns.json`](../../rules/patterns.json). Der Ordner bleibt bei Neuinstallation und `--uninstall` erhalten und wird von Git ignoriert.

## Unterstützte Sprachen (`--lang`)

Insgesamt enthält [`rules/patterns.json`](../../rules/patterns.json) **83 Regeln**: **11 gemeinsame Regeln** (3 allgemeine und 8 genrespezifische) sowie **72 sprachspezifische Regeln** über 9 Sprachen.

| Sprache | Code | Übersetztes README | Regelleitfaden | Regeln (`patterns.json`) | Schwerpunkt |
| --- | --- | --- | --- | --- | --- |
| Englisch | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | Aufgeblähte Verben, Kopula-Umgehungen, Diskursmarker 2025-2026, vage Autorität, Partizipialanhänge |
| Koreanisch | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | `~에 있어서`-Calques, unbelebte Subjekte, Doppelpassiv, Lehrbuch-Einstiege, Kontrastformeln |
| Japanisch | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | Ausweichende Endungen (`ではないでしょうか`), `静かに無視`-Calques, `〜することができます`, gehäuftes `あなた` |
| Vereinfachtes Chinesisch | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`, gespielte Offenheit, Konzern-Buzzwords (`底层逻辑`/`抓手`), `进行+Verb`, `在当地` |
| Traditionelles Chinesisch (Taiwan) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | KI-Füllwörter plus 29 Terminologieprüfungen Festland vs. Taiwan (`代碼`→`程式碼`, `緩存`→`快取`) |
| Spanisch | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | Englische Calques (`APIs`, `sumérgete`, `desbloquear potencial`), falsche Dichotomien, Nachzeit-Gerundien |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`, Makro-Einleitungen, schwerfälliger Nominalstil |
| Französisch | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`, `adresser un problème`, `pierre angulaire`, Aufsatz-Füllsel, binäre Kontraste |
| Brasilianisches Portugiesisch | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`, PT-PT-Begriffe (`ficheiro`/`utilizador`/`ecrã`), End-Gerundien |

## Tests

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` führt sowohl die Python-Unit-Tests als auch den Paritätsvergleich zwischen Python und Rust (einschließlich aller `--genre`-Filter) aus, sobald `cli/target/debug/humanize-check` gebaut wurde.

## Danksagung und Lizenz

Alle Regeldateien, Genre-Leitfäden, Skripte, Rust-Quellen und Tests in diesem Repository wurden von Grund auf neu geschrieben. Eine Übersicht der einsprachigen Open-Source-Projekte und Stil-Diskussionen aus den jeweiligen Sprach-Communities steht in [CREDITS.md](../../CREDITS.md).

Veröffentlicht unter der [MIT-Lizenz](../../LICENSE).
