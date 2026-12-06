# Deutsch (`de`): Stil- und Entschlackungsregeln

Entferne englische Satzmuster und typische KI-Floskeln, sodass der Text wie ein direkt auf Deutsch geschriebener Entwicklerbeitrag klingt.

## Typische KI-Muster und Anglizismen

1. **Aufgeblähte KI-Wörter:** Streiche oder ersetze *nahtlos*, *mühelos*, *robust*, *umfassend*, *wegweisend*, *entscheidend*, *bahnbrechend*, *darüber hinaus*, *zusammenfassend lässt sich sagen*, *es ist wichtig zu beachten*, *nicht nur X, sondern auch Y*.
2. **Unnatürlicher Nominalstil:** Löse schwerfällige Substantivketten (`die Durchführung einer Messung`, `die Bereitstellung von Unterstützung`) in klare Verben auf (`messen`, `unterstützen`).
3. **Wörtliche Übersetzungen aus dem Englischen:**
   - Passivketten und unpersönliche Füllkonstruktionen kürzen.
   - Im Deutschen bleiben geläufige Fachbegriffe (`CLI`, `Diff`, `Hook`, `Wrapper`, `Worktree`, `Schema`) unverändert; zusammengesetzte Wörter korrekt durchkoppeln (`Agenten-CLI`, `Standard-Modus`, `Tool-Aufruf`).
4. **Satzbau und Zeichensetzung:** Keine englischen Geviertstriche (U+2014) im Fließtext; stattdessen Kommas, Klammern oder kürzere Sätze setzen. Satzlänge variieren, statt jeden Absatz im selben Dreier-Rhythmus zu bauen.
5. **Anrede konsistent halten:** Auf Produktseiten einheitlich `Sie` oder `du` durchziehen (nicht innerhalb derselben Seite mischen).
6. **Typische KI-Floskeln, Calques und Überkopplung:** Streiche *Tauchen wir ein*, *in die Welt von*, *auf das nächste Level heben*, *Schlüsselrolle*, *Wandteppich*, *facettenreich*, *vielschichtig*, *ganzheitlich*, *eine Vielzahl von* sowie unbelegte Weichzeichner (*Experten gehen davon aus*, *in der heutigen schnelllebigen Zeit*). Normale deutsche Komposita nicht englisch durchkoppeln (`Analysewerkzeug` statt `Code-Analyse-Werkzeug`; Bindestrich nur bei Abkürzungen oder Fremdwörtern wie `CLI-Aufruf`).
7. **Wörtliche Übersetzungen englischer Verben und Produktmetaphern:** Englische Ausdrücke wie *translate*, *land*, *root cause*, *ceiling* oder *end-to-end* nicht stur eins zu eins ins Deutsche übertragen, sondern fachlich sauber formulieren.
   - Bsp.: `ein PRD in Bildschirme übersetzen` → `ein PRD in Screens ausarbeiten` oder `die Ansichten aus dem PRD ableiten`; `Landung` (für *landing*) → `Einstieg` oder `Zugriff`; `Wurzelursache` → `Kernursache` oder `eigentlicher Grund`; `Decke` (für *ceiling*) → `Grenze` oder `Stagnation`; `End-to-End-Messung` / `Ende-zu-Ende-Messung` → `Messung vom Einstieg bis zum Kauf`.
8. **Gehäufte körperliche Aktionsmetaphern:** Ein einzelnes bildhaftes Verb aus dem Umfeld von *close*, *lock*, *cut*, *lay down*, *absorb* oder *rip up* kann präzise wirken; tauchen vier oder fünf davon im selben Dokument auf, klingt der Text sofort nach KI. Stattdessen schlichte Alltagsverben wählen.
   - Bsp.: `als Fehlschlag geschlossen` → `beendet` oder `verworfen`; `Kriterien eingerastet` / `gesperrt` → `Kriterien festgelegt`; `3 Punkte abgeschnitten` → `3 Punkte gestrichen`; `den Grundstein gelegt` → `die Grundlage geschaffen`; `absorbiert in` → `übernommen in`; `ohne alles aufzureißen` → `ohne kompletten Umbau`.
9. **Unnatürliche Sachsubjekte und schiefe Mittel-Zweck-Kopplungen:** Keine Datenbanken, Werkzeuge oder Dokumente künstlich als Handelnde oder direkte Beweismittel für Produktentscheidungen einsetzen.
   - Bsp.: `Ergebnis über die Produktions-DB bestätigt` → `Ergebnis anhand realer Betriebsdaten geprüft`; `3 PRDs haben sich überlappt` → `3 Spezifikationen in einem gemeinsamen Ablauf zusammengeführt`.
10. **Aufgeblasener Gutachter- und Gerichtston:** Keine Prüfberichts-, Urteils- oder Selbstlob-Formulierungen wie «selbst verworfen» in normale Arbeitsdokumente mischen. Klar und pragmatisch bleiben.
    - Bsp.: `selbst abgewiesen` / `selbst verworfen` → `vom UI-Effekt getrennt` oder `herausgerechnet`; `Fehlaggregation` → `Zählfehler` oder `falsche Zuordnung`; `Urteil vorbehalten` → `noch nicht abschließend bewertet`; `am nächsten Werktag` (wenn einfach der Folgetag gemeint ist) → `am nächsten Tag`.
11. **Interne Vorbehaltsnotizen als große Überschriften:** Defensiv wirkende interne Selbstkommentare («Kennzahlen, die wir bewusst nicht werten / Urteil vorbehalten», «Vorsicht vor Scheineffekten») nicht zu Folien- oder Abschnittstiteln aufblasen, um besondere Ehrlichkeit zu demonstrieren. Belegte Fakten und laufende Tests schlicht getrennt aufführen.
12. **Makro-Rhythmus und Folien-Schablonen:** Selbst wenn jeder einzelne Satz sauber wirkt, verrät sich KI-Output ab drei bis vier Abschnitten mit identischem Satzmuster. Keine fünfzehn Folientitel nach demselben Schema (`[Teilsatz A], [Teilsatz B] hat X erreicht.`), keine vier riesigen KPI-Karten auf jeder Folie und keine `01/02`-Pill-Badges in Serie. Stattdessen Nominalphrasen (`Prüfung und Abschluss`) mit kurzen Sätzen (`Wir haben den Engpass gefunden.`) abwechseln und Zahlenkarten nur für echte Ergebniskennzahlen behalten.

## Beispiel

- **Vorher:** «Darüber hinaus ermöglicht diese umfassende Lösung eine nahtlose parallele Ausführung mehrerer Agenten-CLIs.»
- **Nachher:** «Mehrere Agenten-CLIs laufen nebeneinander in einem Fenster, ohne Hooks und ohne Änderungen an deren Einstellungen.»
