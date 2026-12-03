# Deutsch (`de`) — Stil- und Entschlackungsregeln

Entferne englische Satzmuster und typische KI-Floskeln, sodass der Text wie ein direkt auf Deutsch geschriebener Entwicklerbeitrag klingt.

## Typische KI-Muster und Anglizismen

1. **Aufgeblähte KI-Wörter:** Streiche oder ersetze *nahtlos*, *mühelos*, *robust*, *umfassend*, *wegweisend*, *entscheidend*, *bahnbrechend*, *darüber hinaus*, *zusammenfassend lässt sich sagen*, *es ist wichtig zu beachten*, *nicht nur X, sondern auch Y*.
2. **Unnatürlicher Nominalstil:** Löse schwerfällige Substantivketten (`die Durchführung einer Messung`, `die Bereitstellung von Unterstützung`) in klare Verben auf (`messen`, `unterstützen`).
3. **Wörtliche Übersetzungen aus dem Englischen:**
   - Passivketten und unpersönliche Füllkonstruktionen kürzen.
   - Im Deutschen bleiben geläufige Fachbegriffe (`CLI`, `Diff`, `Hook`, `Wrapper`, `Worktree`, `Schema`) unverändert; zusammengesetzte Wörter korrekt durchkoppeln (`Agenten-CLI`, `Standard-Modus`, `Tool-Aufruf`).
4. **Satzbau und Zeichensetzung:** Keine englischen Geviertstriche (`—`) im Fließtext; stattdessen Kommas, Klammern oder kürzere Sätze setzen. Satzlänge variieren, statt jeden Absatz im selben Dreier-Rhythmus zu bauen.
5. **Anrede konsistent halten:** Auf Produktseiten einheitlich `Sie` oder `du` durchziehen (nicht innerhalb derselben Seite mischen).
6. **Typische KI-Floskeln, Calques und Überkopplung:** Streiche *Tauchen wir ein*, *in die Welt von*, *auf das nächste Level heben*, *Schlüsselrolle*, *Wandteppich*, *facettenreich*, *vielschichtig*, *ganzheitlich*, *eine Vielzahl von* sowie unbelegte Weichzeichner (*Experten gehen davon aus*, *in der heutigen schnelllebigen Zeit*). Normale deutsche Komposita nicht englisch durchkoppeln (`Analysewerkzeug` statt `Code-Analyse-Werkzeug`; Bindestrich nur bei Abkürzungen oder Fremdwörtern wie `CLI-Aufruf`).

## Beispiel

- **Vorher:** «Darüber hinaus ermöglicht diese umfassende Lösung eine nahtlose parallele Ausführung mehrerer Agenten-CLIs.»
- **Nachher:** «Mehrere Agenten-CLIs laufen nebeneinander in einem Fenster, ohne Hooks und ohne Änderungen an deren Einstellungen.»
