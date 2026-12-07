# Deutsch (`de`): Stil- und Entschlackungsregeln

Entferne englische Satzmuster und typische KI-Floskeln, sodass der Text wie ein direkt auf Deutsch geschriebener Fachtext klingt.

## Typische KI-Muster und Anglizismen

1. **Aufgeblähte KI-Wörter:** Streiche oder ersetze *nahtlos*, *mühelos*, *robust*, *umfassend*, *wegweisend*, *entscheidend*, *bahnbrechend*, *darüber hinaus*, *zusammenfassend lässt sich sagen*, *es ist wichtig zu beachten*, *nicht nur X, sondern auch Y*.
2. **Unnatürlicher Nominalstil:** Löse schwerfällige Substantivketten (`die Durchführung einer Messung`, `die Bereitstellung von Unterstützung`) in klare Verben auf (`messen`, `unterstützen`).
3. **Wörtliche Übersetzungen aus dem Englischen:**
   - Passivketten und unpersönliche Füllkonstruktionen kürzen.
   - Im Deutschen bleiben geläufige Fachbegriffe (`API`, `Diff`, `Hook`, `Wrapper`, `Schema`) unverändert; zusammengesetzte Wörter korrekt durchkoppeln (`API-Aufruf`, `Standard-Modus`).
4. **Satzbau und Zeichensetzung:** Keine englischen Geviertstriche (U+2014) im Fließtext; stattdessen Kommas, Klammern oder kürzere Sätze setzen. Satzlänge variieren, statt jeden Absatz im selben Dreier-Rhythmus zu bauen.
5. **Anrede konsistent halten:** Auf Produktseiten einheitlich `Sie` oder `du` durchziehen (nicht innerhalb derselben Seite mischen).
6. **Typische KI-Floskeln, Calques und Überkopplung:** Streiche *Tauchen wir ein*, *in die Welt von*, *auf das nächste Level heben*, *Schlüsselrolle*, *Wandteppich*, *facettenreich*, *vielschichtig*, *ganzheitlich*, *eine Vielzahl von* sowie unbelegte Weichzeichner (*Experten gehen davon aus*, *in der heutigen schnelllebigen Zeit*). Normale deutsche Komposita nicht englisch durchkoppeln (`Analysewerkzeug` statt `Code-Analyse-Werkzeug`; Bindestrich nur bei Abkürzungen oder Fremdwörtern wie `API-Aufruf`).
7. **Wörtliche Übersetzungen englischer Verben und Metaphern:** Englische Ausdrücke wie *reduce friction*, *leverage*, *root cause*, *hit a ceiling* oder *end-to-end* nicht stur eins zu eins ins Deutsche übertragen, sondern fachlich sauber formulieren.
   - Bsp.: `Reibung reduzieren` → `Ablauf vereinfachen` oder `Hürden abbauen`; `hebeln` → `nutzen`; `Wurzelursache` → `Kernursache` oder `eigentlicher Grund`; `an eine Decke stoßen` → `an Grenzen stoßen` oder `stagnieren`; `Ende-zu-Ende-Messung` → `durchgängige Messung`.
8. **Gehäufte körperliche und bauliche Metaphern:** Ein einzelnes Bild (`den Grundstein legen`, `auf ein neues Niveau heben`, `Schranken durchbrechen`) ist unauffällig; häufen sich solche Ausdrücke im selben Dokument, klingt der Text sofort nach KI. Stattdessen schlichte Verben wählen (`vorbereiten`, `verbessern`, `umstellen`, `streichen`).
9. **Unnatürliche Sachsubjekte und schiefe Mittel-Zweck-Kopplungen:** Keine Datenbanken, Werkzeuge oder Dokumente künstlich als Handelnde einsetzen.
   - Bsp.: `Die Datenbank bestätigte unsere Hypothese` → `Wir haben die Hypothese anhand realer Betriebsdaten geprüft`; `3 Spezifikationen überlappten sich` → `Wir haben 3 Spezifikationen in einem Ablauf zusammengeführt`.
10. **Aufgeblasener Gutachter- und Berichtston:** Keine Prüfberichts- oder Amtsdeutsch-Floskeln in normale Arbeitsdokumente mischen.
    - Bsp.: `bedarf einer weiteren Prüfung` → `muss noch geprüft werden`; `legt eine signifikante Korrelation nahe` → `zeigt einen klaren Zusammenhang`; `am nächsten Werktag` (wenn einfach der Folgetag gemeint ist) → `am nächsten Tag`.
11. **Interne Vorbehaltsnotizen als große Überschriften:** Defensiv wirkende Hinweise («Einschränkungen und Vorbehalte», «Was diese Daten nicht belegen») nicht zu Folien- oder Abschnittstiteln aufblasen, um Sachlichkeit vorzuführen. Belegte Fakten und laufende Prüfungen schlicht getrennt aufführen.
12. **Makro-Rhythmus und Folien-Schablonen:** Selbst wenn jeder einzelne Satz sauber wirkt, verrät sich KI-Output ab mehreren Abschnitten mit identischem Satzmuster. Nicht auf jeder Folie dasselbe Titelmuster, vier riesige KPI-Karten und `01/02`-Pill-Badges in Serie wiederholen. Stattdessen Nominalphrasen mit kurzen Sätzen abwechseln und Zahlenkarten nur für echte Ergebniskennzahlen behalten.

## Beispiel

- **Vorher:** «Darüber hinaus ermöglicht diese umfassende Lösung eine nahtlose Synchronisierung mehrerer Team-Kalender.»
- **Nachher:** «Mehrere Team-Kalender werden direkt in einer Ansicht abgeglichen, ohne zusätzliche Plugins.»
