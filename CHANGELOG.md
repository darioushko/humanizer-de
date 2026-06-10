# Changelog

Alle nennenswerten Änderungen an humanizer-de. Format lose nach Keep-a-Changelog, Versionierung nach SemVer.

## [2.1.0]

Wissens-Refresh (Stand Juni 2026): Nachrecherche über den Januar-2026-Wissensstand hinaus plus Abgleich mit der aktuellen Modell-Generation. Drei Recherche-Stränge (Modell-Landschaft/Tells, Skill-Format-Docs, Watermarking/AI-Act/Detektoren).

### emerging-2025-2026.md
- **Modell-Signaturen-Tabelle generalüberholt:** GPT-5.2 (Dez 2025, Stakkato-Empathie „Stop. Take a breath.“) / GPT-5.3 („Anti-Cringe“, März 2026) / GPT-5.5 (Default ab Mai 2026); Claude-4.5-Generation mit per System Card belegter Sykophanz-Reduktion plus Praktiker-Stilbefunden; Claude 4.6–4.8/Fable 5 als dokumentierte Lücke; Gemini 3/3.5 (alte „Gemini 2.x“-Beobachtung als nicht mehr bestätigt markiert, SynthID-Hinweis); DeepSeek V3.2; Mistral Large 3. Selbstreferenz aktualisiert (Skill läuft auf Fable 5).
- **Neues Kombinations-Tell B6:** Em-Dash + Adjektiv-Trikolon (ContentConsultants 05/2026, „fast 100 %“).
- **Era-Tagging für Gruppe F (Warm-Therapeutik):** stark in Texten Winter 2025/26 (GPT-5.2), schwächer ab März 2026 (GPT-5.3-Fix); bei Claude 4.5+ ohnehin schwaches Signal.
- **LinkedIn-Enforcement präzisiert:** Drosselung statt Löschung (Mai 2026), 94 %-Eigenangabe als unverifiziert gekennzeichnet, False-Positive-Rate unbekannt.
- Kalibrierung bestätigt: Em-Dash-Fix auch Mitte 2026 nicht Default; DWDS/DeReKo-Lücke besteht weiter (Negativbefund datiert).

### verantwortung-und-grenzen.md
- **Neue Grenze „Umschreiben zerstört Wasserzeichen“:** SynthID-Text (Nature 2024, produktiv in Gemini), OpenAIs Nicht-Rollout, EU-Markierungspflichten – der Skill darf nicht zur Unterlaufung von Kennzeichnung eingesetzt werden.
- **Detektor-Bild differenziert:** Jabarian & Imas (2025, NBER 34223) – bester kommerzieller Detektor nahezu null Falsch-Positive (Englisch); deutsche Evaluationslücke bleibt; „detektor-sicher“ damit noch unseriöser. Deutsche Hochschul-Stellungnahme (Baresel/Horn/Schorer 2025, DOI) ergänzt.
- **Rechtsrahmen aktualisiert:** Digital-Omnibus-Übergangsfrist (Art. 50 Abs. 2 bis 02.12.2026), Code of Practice „KI“-Label mit Redaktionsverantwortungs-Ausnahme, KI-MIG/Bundesnetzagentur/KoKIVO, DFG-Begutachtungs-Leitlinie (April 2026), KI-Monitor 2025 (87 % angepasste Eigenständigkeitserklärungen) und bwDigiRecht-KI-Verzeichnis als Best Practice.

### Sonstiges
- Frontmatter gegen die aktuellen Skill-Docs verifiziert (arguments/$ARGUMENTS-Wiring, Bash-Grant-Syntax, 1.232/1.536 Zeichen Beschreibungs-Cap): keine Änderungen nötig.
- Neuer Eval-Fall `blog-emerging-antithese-01`: testet die frischen 2025/26-Muster im universellen Skill (ohne Profil). Suite: 34 Fälle.

## [2.0.0]

Großer Umbau vom Einzeldatei-Phrasenkatalog zum modularen Skill mit Schutzlogik gegen Über-Korrektur. Grundlage: zwei Runden Multi-Agent-Recherche (Korpuslinguistik, Branchenanalysen, Uni-/Standard-Leitlinien) plus eine adversariale Review je Bauwelle.

### Architektur
- `SKILL.md` von ~905 auf ~250 Zeilen verschlankt (Lean Dispatcher). Vollständiger Musterkatalog nach `references/patterns/` ausgelagert (progressive disclosure), verbatim verschoben und per Diff verifiziert.
- Frontmatter überarbeitet: third-person `description` mit Trigger-Phrasen, `when_to_use`, `argument-hint`/`arguments` für den Profil-Dispatch; `version`/`license`/`compatibility` in einen `metadata:`-Block verschoben.
- Verzeichnisstruktur `references/{patterns,profiles}/`, `scripts/`, `evals/` eingeführt.

### Qualität der universellen Schicht
- **A/B/C-Härte-Stufen** in die universelle Schicht portiert; alle 36 Muster eingestuft.
- **Universelle „Stufe C – niemals isoliert flaggen“-Whitelist** (Passiv, FVG, echte Spannweiten, klassisches Trikolon, einzelne Korrelativ-Konstruktionen, notwendiges Hedging, Modalpartikel) mit „kippt nach B, wenn …“-Triggern.
- **„Über-Korrektur vermeiden“-Regel** und **Register-Vorklassifikation** ergänzt.
- **Kombinations-Heuristik** vom binären 3-Marker-Test zu einem gewichteten **Verdachts-Score** mit Bändern umgebaut.
- **Profil-Override-Hook**: Profile können „Seele“/Modalpartikel abschalten oder umdefinieren und die strukturellen Score-Signale invertieren.
- Überreichweite in #10/#12/#13/#26/#30 mit Stufe-C-Schutz entschärft; Redundanz bereinigt (#9 ist kanonischer Ort für Antithesen; „Im Wesentlichen“ nur noch in #23); schwache/selbstwidersprüchliche Beispiele in #2/#11/#24 ersetzt; Pattern-19-Schlusszeichen-Bug behoben.

### Neue Profile (zusätzlich zu academic)
- `bewerbung`, `marketing` (inkl. Cold-Email), `varietaet` (de-AT/de-CH), `medizin`, `recht`, `leichte-einfache-sprache` (leicht/einfach/amt), `journalismus`, `technische-doku`, `social-linkedin`.
- `_TEMPLATE.md` (13-Sektionen-Vorlage) und `_shared-safety.md` (Frozen-Token-Schutz + Vorher/Nachher-Token-DIFF zur Löschungs-Erkennung + einheitliche Marker-Syntax) eingeführt.

### Neue Referenzen und Werkzeuge
- `references/patterns/emerging-2025-2026.md` (frische Tells + „geschwächte Tells“-Kalibrierung).
- `references/quantitativ.md` (Stilmetrik: Formeln vs. DE-unvalidierte Schwellen, ehrliche DWDS/DeReKo-Lücke).
- `references/verantwortung-und-grenzen.md` (Responsible-Use, Detektor-Realität, Grenzen, Rechtsrahmen).
- `references/komposition.md` (Aufruf als Unter-Schritt aus anderen Skills).
- `scripts/typografie.py` (deterministischer Typografie-Normalizer, stdlib, `--ch`, `--selftest` mit 39 Fällen).
- `evals/` mit `RUBRIK.md` (6 Dimensionen, K.-o.-Kriterien), `SELF-AUDIT.md` und 33 `cases.jsonl`-Fällen inkl. Über-Korrektur- und Substanz-Integritäts-Fallen.

### Korrekturen
- Zitathygiene: „Wuthrich et al. 2024“ war dieselbe Arbeit wie Doru et al. 2025 (gleiche PMC-ID) – vereinheitlicht.
- Symmetrie-Tell präzisiert: nicht „alle 15 bis 25 Wörter“, sondern niedrige Längen-Varianz (CV) unabhängig vom Mittelwert.
- Durchgängige deutsche Typografie in allen Skill-eigenen Dateien (en-dash statt em-dash, korrektes „ “ mit U+201C-Schlusszeichen), außer in bewusst gezeigten Negativbeispielen.

## [1.0.0]

Erste Veröffentlichung: 36 Pattern-Kategorien plus `academic`-Profil in einer `SKILL.md`.
