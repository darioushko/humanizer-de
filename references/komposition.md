# Komposition – humanizer-de als Unter-Schritt aus anderen Skills aufrufen

Mehrere Geschwister-Skills erzeugen deutschen Text und wollen ihn am Ende durch humanizer-de schicken: `ne-linkedin-writer` (delegiert deutsche Posts bereits mit dokumentiertem Fallback), `kleinanzeigen-umzuege`, `sales-enablement`, und spiegelbildlich der englische `humanizer`. Skills rufen sich **nicht** programmatisch auf – das hier ist ein **Prosa-Protokoll**, kein API-Vertrag. Es legt fest, welche Felder eine aufrufende Instanz mitgeben sollte und was zurückkommt, damit das Ergebnis vorhersehbar ist.

## Eingabe-Feldset (was die aufrufende Instanz mitgibt)

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `text` | ja | der zu humanisierende deutsche Text |
| `profil` | nein | Dispatch-Token (z.B. `bewerbung`, `marketing`); leer = universeller Skill |
| `anrede` | **ja, wenn Korrespondenz** | `du` / `sie` / `ihr`. Beim Aufruf aus einem anderen Skill gibt es kein Original zum Scannen, darum muss die Anrede explizit mitkommen (sonst rät der Skill und kann sie kippen) |
| `intensitaet` | nein | `leicht` / `mittel`. Default für Aufrufe ist **leicht** (nur Stufe-A-Treffer + klare Cluster), weil der aufrufende Skill den Text meist schon gestaltet hat |
| `fix_facts` | nein | Liste von Tokens, die wörtlich erhalten bleiben müssen (Preise, Namen, Termine, §, Dosierungen). Identisch mit dem Frozen-Token-Konzept aus `references/profiles/_shared-safety.md` – dort liegt die Mechanik, hier nur der Verweis |
| `sprache` | nein | `de` (Default). Gemischtsprachiger Input: englische Zitate/Fachbegriffe bleiben unangetastet (siehe Muster #19/Code-Schutz) |
| `diff` | nein | `true` = zusätzlich eine knappe Änderungsliste nach Muster-Nummern zurückgeben |

## Rückgabe (was humanizer-de zurückliefert)

1. Die humanisierte Fassung (im angefragten Register).
2. Bei `diff: true`: eine kurze, nach Muster-Nummern kategorisierte Änderungsliste.
3. **Geschützte Spannen:** was bewusst unverändert blieb (Stufe C, `fix_facts`, Code/URLs).
4. **Hinweis bei Verdacht:** wenn der Verdachts-Score niedrig war (Text schon menschlich), die ehrliche Rückmeldung „kaum/nichts geändert“ statt erzwungener Eingriffe.

## Intensität ↔ Verdachts-Score

Die `intensitaet` bindet an die Score-Bänder aus SKILL.md:
- `leicht` → nur Stufe-A-Treffer und eindeutige Cluster anfassen (entspricht Band 0–2/3 zurückhaltend). Default für Aufrufe.
- `mittel` → zusätzlich Stufe-B-Treffer im Cluster ersetzen (Band 3–5).
- Eine „aggressive“ Stufe gibt es bewusst nicht: durchgreifendes Umschreiben (Band 6+) ist eine Nutzer-Entscheidung im Vordergrund, kein stiller Default für Aufrufe (die Vokabel „aggressiv“ trägt zudem eine Detektor-Umgehungs-Konnotation, die der Skill meidet – siehe `references/verantwortung-und-grenzen.md`).

## no-double-humanize

Wenn ein Text bereits durch humanizer-de gelaufen ist (oder von einem Skill stammt, der auf Anti-Slop achtet), **nicht erneut durchgreifend humanisieren**. Mehrfaches Glätten frisst Stimme und erzeugt genau die Gleichförmigkeit, die der Skill bekämpft. Im Zweifel `intensitaet: leicht` und der Über-Korrektur-Regel folgen.

## Beispiel (aus ne-linkedin-writer gedacht)

> profil: `social-linkedin`, anrede: `du`, intensitaet: `leicht`, fix_facts: [„N&E Innovations“, „ViKANG“], diff: false
> → humanizer-de entfernt Antithese-Hook/Engagement-Bait, lässt Marken-Tokens wörtlich stehen, hält das Du, fakt keine Authentizität vor.
