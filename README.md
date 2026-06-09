# humanizer-de

**Entfernt typische KI-Schreibmuster aus deutschen Texten.** Ein Skill für Claude Code und kompatible Agenten, der ChatGPT-Slop, Werbe-Floskeln, Bürokratendeutsch, englische Lehnübersetzungen und das fehlende Sprachgefühl in KI-generierten deutschen Texten erkennt und gegen menschliche Formulierungen tauscht.

Adaptiert von der deutschen Wikipedia-Liste „Anzeichen für KI-generierte Inhalte“ und erweitert um deutsche Spezifika, die im englischen Original fehlen: Nominalstil, Funktionsverbgefüge, Calques, Modalpartikel-Verlust, Du/Sie-Register-Detection und deutsche Typografie.

## Was in Version 2 neu ist

v1 war ein einzelner 900-Zeilen-Phrasenkatalog. v2 ist ein **modularer Skill mit Schutzlogik gegen Über-Korrektur**:

- **Lean Dispatcher.** `SKILL.md` ist auf ~250 Zeilen geschrumpft (Arbeitsablauf, Schutzregeln, Index). Der vollständige Musterkatalog liegt in `references/patterns/` und wird nur bei Bedarf geladen (progressive disclosure, Anthropic-Skill-Konvention).
- **A/B/C-Härte-Stufen + Stufe-C-Whitelist.** Jedes Muster ist als A (immer entfernen), B (nur bei Häufung) oder C (legitimes Deutsch, niemals isoliert flaggen) eingestuft. Das schützt Fach-Passiv, Funktionsverbgefüge in Recht/Verwaltung, das klassische Trikolon und einzelne Korrelativ-Konstruktionen vor reflexhaftem „Wegkorrigieren“.
- **Register-Vorklassifikation + Verdachts-Score.** Der Skill ordnet den Text zuerst ein (amtlich / wissenschaftlich / journalistisch / werblich / informell / belletristisch) und arbeitet dichte-basiert statt wort-basiert.
- **10 Domänen-Profile** statt einem (siehe unten), inklusive der zwei faktenkritischen Profile `recht` und `medizin` mit einem Frozen-Token-Schutz, der erfundene oder gelöschte Substanz markiert statt sie still zu glätten.
- **Deterministisches Typografie-Tool** (`scripts/typografie.py`), eine **Eval-Suite** (`evals/`) und ein **Verantwortungs-Dokument** (`references/verantwortung-und-grenzen.md`).

## Architektur

```
humanizer-de/
  SKILL.md                       # Lean Dispatcher: Ablauf, A/B/C, Stufe-C-Whitelist, Score, Profil-Dispatch, Index
  references/
    patterns/                    # der Musterkatalog, nach Familien getrennt
      inhaltliche-muster.md       (#1–6)
      sprache-grammatik.md        (#7–13)
      stil-typografie.md          (#14–19)
      kommunikation-floskeln.md   (#20–29)
      deutsche-spezifika.md       (#30–36)
      emerging-2025-2026.md       (frische Tells: Punkt-Antithese, Doppelpunkt-Pointe, geschwächte Tells …)
    profiles/
      _TEMPLATE.md                # verbindliche 13-Sektionen-Vorlage für neue Profile
      _shared-safety.md           # Frozen-Token-/Flag-not-fix-Vertrag (recht + medizin)
      academic.md  bewerbung.md  marketing.md  varietaet.md
      medizin.md  recht.md  leichte-einfache-sprache.md
      journalismus.md  technische-doku.md  social-linkedin.md
    register-detection.md         # vollständige Du/Sie/ihr-Tabellen
    quantitativ.md                # Stilmetrik: Formeln (solide) vs. Schwellen (DE-unvalidiert), ehrliche Korpus-Lage
    komposition.md                # wie andere Skills humanizer-de als Unter-Schritt aufrufen
    verantwortung-und-grenzen.md  # Zweck/Nicht-Zweck, Detektor-Realität, Grenzen, Rechtsrahmen
    sources.md                    # Quellen und Methodik
    vollbeispiel.md               # vollständiges Vorher/Nachher
  scripts/typografie.py           # deterministischer dt. Typografie-Normalizer (--ch für Schweiz)
  evals/                          # RUBRIK.md (6 Dimensionen), SELF-AUDIT.md, cases.jsonl, README.md
```

## Was er erkennt

**36 universelle Pattern-Kategorien** in fünf Familien plus eine frische 2025/2026-Familie:

- **Inhaltliche Muster:** Bedeutungs-Inflation, Notabilitäts-Übertreibung, Werbesprache, vage Quellenangaben, formelhafte „Herausforderungen“-Abschnitte.
- **Sprache und Grammatik:** KI-Hochfrequenzwörter, Copula-Vermeidung, negative Parallelismen, Trikolon, Synonym-Cycling, falsche Spannweiten, Passiv.
- **Stil und Typografie:** Em-Dash-Übernutzung, Fettdruck-Inflation, Inline-Header-Listen, Title Case, Emojis, falsche Typografie (gerade Anführungszeichen statt „…“).
- **Kommunikation und Hedging:** Chatbot-Artefakte, Knowledge-Cutoff-Disclaimer, Sykophantie, Füllphrasen, übermäßiges Hedging, generische Schlüsse, Autoritäts-Topoi, Wegweiser-Phrasen.
- **Deutsche Spezifika:** Nominalstil und Funktionsverbgefüge, Calques („Sinn machen“, „in 2024“), Modalpartikel-Verlust, Sie-Wahn und Register-Mismatch, wörtliche Idiom-Übersetzungen, Grammatikfehler aus dem englischen Substrat, übermäßiges „Menschen“ als Subjekt.
- **Frisch (2025/2026):** punktgetrennte Antithese („Es geht nicht um X. Es geht um Y.“), Doppelpunkt-Pointe, Bold-Keyword-Listen, gespielte Lässigkeit, Markdown-Bluten. Plus eine Kalibrierung „geschwächter“ Tells (Em-Dash ist seit OpenAIs Opt-in-Fix vom November 2025 ein schwächerer Tell).

Jedes Muster trägt eine **A/B/C-Einstufung** und, wo nötig, einen **Stufe-C-Schutz** mit der Bedingung „kippt nach B, wenn …“.

## Profile

Aufruf: `/humanizer-de [profil] [Text]`.

| Profil | Wofür | Besonderheit |
|---|---|---|
| `academic` | Hausarbeiten, Thesen, Paper | disziplin-/genre-sensitiv, 20 akad. Tells, Halluzinations-Check |
| `bewerbung` | Anschreiben, Motivationsschreiben, LinkedIn-„Über mich“ | killt Recruiter-Floskeln, Anti-Fabrikations-Guard |
| `marketing` | Copy, Landingpage, E-Commerce, Newsletter, Cold-Email | invertiert Trikolon/Du/CTA als legitime Craft, UWG/DSGVO-Hinweis |
| `varietaet` | Österreichisches / Schweizer Deutsch (`at`/`ch`) | opt-in-gated, CH-Typografie (ß→ss, » «, 10'000) |
| `medizin` | Arztbrief, Befund, Patienteninfo | Frozen-Token-Schutz, Lösch-Erkennung, „übersetzen nicht deuten“ |
| `recht` | Mandantenkommunikation, Schriftsatz, AGB | Frozen-Token-Schutz, keine Rechtsberatung (RDG) |
| `leichte-einfache-sprache` | Leichte/Einfache Sprache, Amtston (`leicht`/`einfach`/`amt`) | Architektur-Inversion: Seele aus, kurze Sätze sind das Ziel |
| `journalismus` | Nachricht, Reportage, Kommentar, Glosse | genre-abhängige A/B/C-Inversion, Presserat-Sorgfalt |
| `technische-doku` | Bedienungsanleitung, Sicherheitshinweis, UI-Hilfe | invertiert Synonym-Cycling: Konsistenz ist Pflicht (tekom) |
| `social-linkedin` | LinkedIn, Instagram, X, TikTok-Caption | Kombinations-Gate, markiert Faux-Authentizität als Tell |

**Eigenes Profil bauen:** `references/profiles/_TEMPLATE.md` gibt die 13-Sektionen-Struktur vor. Ein Profil erbt die universelle A/B/C-Logik, deklariert nötigenfalls einen Profil-Override (Seele aus/umdefiniert) und/oder importiert `_shared-safety.md`, und liefert mindestens zwei Fälle in `evals/cases.jsonl` mit.

## Installation

```bash
cd ~/.claude/skills
git clone https://github.com/dariushk/humanizer-de.git
```

Aktualisierung: `cd ~/.claude/skills/humanizer-de && git pull`.

## Benutzung

```
/humanizer-de [Text zum Humanisieren]
/humanizer-de academic [wissenschaftlicher Text]
/humanizer-de varietaet ch [Text fürs Schweizer Publikum]
/humanizer-de leichte-einfache-sprache leicht [zu vereinfachender Text]
```

Oder als Anweisung im Chat: „Humanisier diesen Text: …“.

**Mit Stilprobe:** Liefere eine Schreibprobe mit, dann matched der Skill Satzrhythmus, Modalpartikel-Gebrauch und Anrede. **Bei Antworten** (E-Mail-Reply): liefere den Original-Text der Gegenseite mit, der Skill scannt die Anrede und matched Du/Sie/ihr.

## Deterministisches Typografie-Tool

```
python3 scripts/typografie.py [--ch] datei.txt
```

Normalisiert gerade Anführungszeichen → „ “, Em-Dash → – (oder Komma), `...` → …, `10,000` → `10.000`, US-Datumsformate und Apostroph; mit `--ch` die Schweizer Varietät (ß→ss, » «, 10'000). Schützt Code-Blöcke, URLs und englische Zitate, ändert nur Typografie, nie den Inhalt. `--selftest` prüft 39 Fälle inklusive Idempotenz. Wo keine Skript-Ausführung erlaubt ist, wendet der Skill Muster #19 manuell an.

## Qualitätssicherung

`evals/` macht Qualität messbar und schützt gegen die zwei Fehlermodi (Tells übersehen vs. legitimes Deutsch zerstören):

- **`RUBRIK.md`** – 6 Dimensionen (Tells / Bedeutung / Register / Über-Korrektur / Seele / Typografie), je 0–2. Bedeutung und Register sind K.-o.-Kriterien; bei Safety-Profilen zusätzlich Frozen-Token-Mutation und -Löschung.
- **`SELF-AUDIT.md`** – die fillbare Checkliste, die der Skill am Ende selbst durchgeht.
- **`cases.jsonl`** – 33 replaybare Testfälle, genre-gebucketet, darunter mehrere **Über-Korrektur-Fallen** (bereits menschlicher/legitimer Text, den der Skill nicht „reparieren“ darf).

## Verantwortung und Grenzen

humanizer-de ist ein **Lektorats-Werkzeug für echte menschliche Autorschaft**, kein Mittel zur Detektor-Umgehung, zum Tarnen erfundener oder plagiierter Inhalte oder zum Astroturfing. KI-Detektoren sind unzuverlässig (Liang et al. 2023: 61 Prozent der Nicht-Muttersprachler-Texte fälschlich als KI markiert; Weber-Wulff et al. 2023). Der Skill unterstellt nie, ein Text „sei KI“. Vollständige Haltung, Grenzen, Bias-Hinweis und DACH-Rechtsrahmen: `references/verantwortung-und-grenzen.md`.

## Wann der Skill NICHT die richtige Wahl ist

- Reine Stil-Korrektur ohne KI-Verdacht: Standard-Lektorat genügt.
- Faktenprüfung: Der Skill markiert Verdachtsstellen (`recht`/`medizin`), prüft aber keine Inhalte – das verantwortet die Fachperson.
- Zertifizierte Leichte Sprache: Der Skill liefert einen Entwurf, keine geprüfte Fassung (eine Prüfgruppe ist nicht automatisierbar).

## Quellen und Methodik

Wikipedia DE als Goldstandard; empirische Studien (Kobak 2024, Liang 2023, Yakura/Max-Planck, Doru et al. 2025, Weber-Wulff 2023, Schepens et al. 2025); die Wolf-Schneider-Tradition (Reporterfabrik/Correctiv); Linguistik und Sprachkritik (Bajohr, Lobe, Stefanowitsch); rund 200 dokumentierte deutsche KI-Floskeln aus Lektorats- und Übersetzer-Communities. Pro Profil eigene, mit URL/DOI belegte Quellen. Vollständige Liste in `references/sources.md` und in den Profil-Dateien.

## Lizenz

MIT, siehe [LICENSE](LICENSE).

## Mitarbeit

Pull Requests willkommen, besonders für: weitere Vorher/Nachher-Beispiele aus echten deutschen KI-Texten; neue Domänen-Profile nach `_TEMPLATE.md` (mit Eval-Fällen); korpuslinguistische Belege für die Schwellenwerte in `quantitativ.md` (die DWDS/DeReKo-Lücke ist real).

## Autor

Darioush Kottke, München. Kontakt über GitHub-Issues bevorzugt.

---

## English Summary

`humanizer-de` removes typical AI writing patterns from German text. Built for Claude Code and compatible agents.

Most English humanizers miss what makes German AI text distinctive: nominal style and function-verb constructions, calques from English, loss of modal particles, Du/Sie register mismatch, and the wrong long dash. Version 2 turns the original single-file phrase catalog into a modular skill: a lean dispatcher (`SKILL.md`), a pattern catalog split into `references/patterns/`, an A/B/C hardness model with a false-positive whitelist (its single biggest quality gain – it stops the skill from destroying legitimate German), 10 domain profiles (including fact-safety profiles for legal and medical text that flag invented or deleted substance instead of silently smoothing it), a deterministic typography normalizer, an evaluation suite, and an explicit responsible-use document.

It is grounded in the German Wikipedia list of AI text indicators, the Wolf Schneider plain-style tradition, and empirical corpus studies (Kobak, Liang, Doru, Weber-Wulff, Schepens). It is an editing aid for genuine human authorship, not a tool to evade AI detectors.

**Install:** `git clone https://github.com/dariushk/humanizer-de.git` into `~/.claude/skills`.
**Use:** `/humanizer-de [profil] [German text]`.

License: MIT. Pull requests welcome.
