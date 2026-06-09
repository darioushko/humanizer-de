# _TEMPLATE – So baust du ein humanizer-de-Profil

Dies ist die verbindliche Vorlage für alle Domänen-Profile unter `references/profiles/`. Profile spezialisieren den universellen Skill für eine Textsorte: Sie sagen, **welche der 36 universellen Muster in dieser Domäne legitim sind (Stufe C, invertiert)** und welche zusätzlichen, domänenspezifischen Tells es gibt. Vorbild und Qualitäts-Maßstab ist `references/profiles/academic.md`.

## Konventionen

- **Dateiname = Dispatch-Token.** `references/profiles/<token>.md` wird über `/humanizer-de <token> [Text]` geladen. Token klein, ohne Leerzeichen.
- **TOC-Pflicht** ab 100 Zeilen (ein `## Inhalt`-Block oben).
- **Erbt die universelle Logik** aus SKILL.md (A/B/C-Stufen, Stufe-C-Whitelist, Über-Korrektur-Regel, Verdachts-Score, Register-Detection). Ein Profil wiederholt diese nicht, sondern **überschreibt/ergänzt** sie pro Register.
- **Mindestens 2 Eval-Fixtures** mitliefern (siehe `evals/`), davon eine als Über-Korrektur-Falle (bereits menschlicher/legitimer Text, den das Profil NICHT „reparieren“ darf).
- **Quellen mit echten URLs/DOIs.** Nichts erfinden; unsichere Quellen als solche markieren.

## Pflicht-Sektionen (13)

Die mit **(MVP)** markierten Sektionen sind das „minimum viable profile“ für dünne Domänen. Sektionen, die nicht zutreffen (z.B. Halluzinations-Check bei Marketing), dürfen entfallen – kurz vermerken, warum.

1. **Anwendungsbereich & Sub-Genres** (MVP) – Welche Textsorten deckt das Profil ab? (z.B. Anschreiben vs. Initiativbewerbung vs. LinkedIn-„Über mich“.)
2. **Methodische Grundprinzipien** (MVP) – 3–5 domänenspezifische Leitsätze.
3. **Erkennungs-Heuristiken vor dem Rewrite** (MVP) – Sub-Genre, Register und Härtegrad-Marker-Cluster erkennen.
4. **Genre-Inversion / Stufe-C-Override** (MVP, **wichtigste Sektion**) – Welche universellen Muster sind in dieser Domäne LEGITIM und dürfen nicht geflaggt werden? Jeder Eintrag mit Bedingung „kippt nach B, wenn …“. Beispiel: Marketing legitimiert Trikolon, Du, CTA-Wiederholung, „von … bis“.
5. **Domänen-spezifische KI-Tells** – durchnummeriert (z.B. `BWB1`, `BWB2` …), jeweils Erkennung + Vorher/Nachher.
6. **Single Biggest Tell** (MVP) – Ein Absatz: das verräterischste Muster der Domäne.
7. **Sub-Genre-/Verwundbarkeits-Tabelle** (MVP) – Eingriffstiefe je Textsorte.
8. **Register- & Anrede-Regeln** – Du/Sie/ihr-Default der Domäne.
9. **Safety-/Faktencheck-Guardrail** – nur wo nötig (Recht, Medizin, Finanzen): halluzinierte Paragraphen/Befunde/Beträge NICHT still umschreiben, sondern zur menschlichen Prüfung markieren. Siehe `references/profiles/_shared-safety.md`, sobald vorhanden.
10. **8–14 Vorher/Nachher-Paare** – echte deutsche Beispiele aus der Domäne.
11. **Workflow** (MVP) – Schrittfolge des Profils.
12. **Output-Format** (MVP) – was der Skill mit diesem Profil liefert.
13. **Quellen** – echte URLs/DOIs, Konfidenz markiert.

## Konkretheits-Test (gemeinsamer Anker für werbliche Profile)

Deutsche Praktiker:innen sagen übereinstimmend: Nicht das Stilmittel verrät die KI, sondern **Frequenz + Kombination + fehlender Referent**. Verankere Legitimität deshalb bedingt an einem Referenten: Eine Superlative, ein Trikolon, ein „von … bis“ ist legitim, **wenn** ein konkreter Beleg dranhängt (Zahl, Name, Feature, Quelle, Datum). Fehlt der Referent und häufen sich die Mittel, ist es Slop. „Es ist Marketing“ ist kein Freibrief, den Slop zu behalten.

## Kopiervorlage (Kopfzeile)

```markdown
# <Domäne>-Profil für humanizer-de

Erweitert den humanizer-de-Hauptskill um genre-sensitive Logik für <Textsorten>.
Aufruf: /humanizer-de <token> [Text]

## Inhalt
- Anwendungsbereich & Sub-Genres
- Methodische Grundprinzipien
- Erkennungs-Heuristiken
- Genre-Inversion (Stufe C)
- Domänen-Tells (<PREFIX>1 …)
- Single Biggest Tell
- Verwundbarkeits-Tabelle
- Register- & Anrede-Regeln
- (ggf.) Safety-Guardrail
- Vorher/Nachher-Paare
- Workflow
- Output-Format
- Quellen
```
