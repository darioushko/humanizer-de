# humanizer-de

**Entfernt typische KI-Schreibmuster aus deutschen Texten.** Ein Skill für Claude Code und kompatible Agenten, der ChatGPT-Slop, Werbe-Floskeln, Bürokratendeutsch, englische Lehnübersetzungen und das fehlende Sprachgefühl in KI-generierten deutschen Texten erkennt und gegen menschliche Formulierungen tauscht.

Adaptiert von der deutschen Wikipedia-Liste "Anzeichen für KI-generierte Inhalte" und erweitert um deutsche Spezifika, die im englischen Original fehlen: Nominalstil, Funktionsverbgefüge, Calques, Modalpartikel-Verlust, Du/Sie-Register-Detection und deutsche Typografie.

## Warum dieser Skill existiert

Englische Humanizer und KI-Detector-Tools übersehen die Hälfte dessen, was deutsche KI-Texte verrät. Sie kennen weder den Unterschied zwischen Em-Dash und Halbgeviertstrich, noch warum "Sinn machen" ein Anglizismus ist, noch dass ein Text ohne ein einziges "halt" oder "eben" verdächtig glatt klingt. Dieser Skill schließt die Lücke.

## Was er erkennt

36 Pattern-Kategorien in vier Gruppen:

**Inhaltliche Muster:** Bedeutungs-Inflation, Notabilitäts-Übertreibung, Werbesprache, vage Quellenangaben, formelhafte "Herausforderungen"-Abschnitte.

**Sprache und Grammatik:** KI-Hochfrequenzwörter, Copula-Vermeidung, negative Parallelismen ("nicht nur X, sondern auch Y"), Dreierregel, Synonym-Cycling, falsche Spannweiten, übermäßiges Passiv.

**Stil:** Gedankenstrich-Übernutzung, Fettdruck-Inflation, Inline-Header-Listen, Title Case in deutschen Überschriften, Emojis, falsche Typografie (gerade Anführungszeichen statt „...").

**Kommunikation und Hedging:** Chatbot-Artefakte, Knowledge-Cutoff-Disclaimer, sykophantische Tonalität, Füllphrasen, übermäßiges Hedging, generische positive Schlüsse, persuasive Autoritäts-Topoi, Wegweiser-Phrasen.

**Deutsche Spezifika:** Nominalstil und Funktionsverbgefüge ("zur Anwendung bringen"), Calques aus dem Englischen ("Sinn machen", "in 2024"), Verlust der Modalpartikel ("halt, eben, ja, doch, mal"), Sie-Wahn und Register-Mismatch, wörtliche Idiom-Übersetzungen, Grammatikfehler aus englischem Substrat (Nebensatz-Verbstellung, Reflexivpronomen), übermäßiges "Menschen" als generisches Subjekt.

## Installation

### Option A: Direkt ins Skills-Verzeichnis

```bash
cd ~/.claude/skills
git clone https://github.com/dariushk/humanizer-de.git
```

Nach dem Klonen ist der Skill als `humanizer-de` aufrufbar.

### Option B: Symlink aus einem zentralen Repo

Wenn du den Skill in einem eigenen Skills-Monorepo pflegen willst:

```bash
git clone https://github.com/dariushk/humanizer-de.git ~/dev/humanizer-de
ln -s ~/dev/humanizer-de ~/.claude/skills/humanizer-de
```

### Aktualisierung

```bash
cd ~/.claude/skills/humanizer-de
git pull
```

## Benutzung

Aufruf aus Claude Code:

```
/humanizer-de [Text zum Humanisieren]
```

Oder als Anweisung im Chat:

```
Humanisier diesen Text:
[Text]
```

### Mit Stilprobe

Wenn du eine eigene Schreibprobe lieferst, matched der Skill deinen persönlichen Stil (Satzrhythmus, Modalpartikel-Gebrauch, Anrede, Wortebene):

```
Humanisier das. Hier eine Probe meines Schreibens: [Probe]
```

### Bei Antwort-Schreiben (Du/Sie-Matching)

Liefere den Original-Text der Gegenseite mit. Der Skill scannt automatisch die Anrede und matched Du/Sie/ihr im Rewrite:

```
Schreib diese Antwort menschlicher.
Original der Gegenseite: [E-Mail des Kunden]
Mein Entwurf: [dein Entwurf]
```

## Beispiel

**Vorher (KI-typisch):**

> In der heutigen schnelllebigen Welt spielt unsere bahnbrechende Lösung eine entscheidende Rolle und stellt einen Wendepunkt dar. Es ist wichtig zu beachten, dass diese Werkzeuge nicht nur effizient, sondern auch nahtlos und ganzheitlich sind. Zusammenfassend lässt sich sagen: die Zukunft sieht vielversprechend aus.

**Nachher (humanisiert):**

> Unser Tool reduziert die Buchhaltungszeit um 40 Prozent. Drei Kanzleien nutzen es seit Januar. Was 2026 dazukommt, weiß noch niemand genau.

## Output-Format

Der Skill liefert:

1. Eine erste humanisierte Fassung
2. Ein Selbst-Audit ("Was klingt hier noch verräterisch KI-generiert?")
3. Eine finale Fassung nach dem Audit
4. Eine Liste der vorgenommenen Änderungen, kategorisiert nach den Pattern-Nummern

## Wann der Skill NICHT die richtige Wahl ist

- Reine Stil-Korrekturen ohne KI-Verdacht: Nimm dafür einen Standard-Lektor-Workflow.
- Pitch-Decks und Sales-Collateral: Genre-Konventionen (Dreierreihen, Bullet-Heavy) sind dort gewollt, der Skill würde überschießen.
- Behörden- oder Juristen-Texte mit Nominalstil-Pflicht.
- Sehr kurze Snippets (unter zwei Sätzen): kein Kontext für Mustererkennung.

## Quellen und Methodik

Der Skill stützt sich auf:

- **Wikipedia DE**: "Anzeichen für KI-generierte Inhalte" als Goldstandard
- **Empirische Studien**: Andrew Gray (UCL, arXiv 2403.16887) zur "delve"-Inflation in Studien, Hiromu Yakura et al. (Max-Planck-Institut für Bildungsforschung) zur Vokabular-Übernahme ins gesprochene Englisch, Strzelecki-Studie zu 1.362 Fachartikeln mit unmaskierten ChatGPT-Artefakten
- **Deutsche Stiltradition**: Wolf Schneider und die Wolf-Schneider-KI (Reporterfabrik, Correctiv 2024)
- **Linguistik und Sprachkritik**: Hannes Bajohr ("Postartifizielle Literatur", Suhrkamp 2024), Adrian Lobe (NZZ-Essays), Anatol Stefanowitsch (Sprachlog), Christoph Drösser ("Was macht KI mit unserer Sprache?", Duden 2024), Gesellschaft für deutsche Sprache
- **Übersetzungsperspektive**: VdÜ-Studie "Kollektive Intelligenz" (Förster, Franck, Hansen 2023), BDÜ-Stellungnahmen, Annika Lamers Arbeit zu Lehnübersetzungen
- **Branchenanalysen**: rund 200 dokumentierte deutsche KI-Floskeln aus Lektoratsblogs, Texterclub-Communities, Übersetzerforen und deutschen Tech-Blogs (kathrinlandsdorfer.com, mindtwo.de, contentconsultants.de, the-decoder.de, wortliga.de, advertext.de, eology.de, ki-im-marketing.at)

Vollständige Quellenliste in [SKILL.md](SKILL.md) unten.

## Lizenz

MIT, siehe [LICENSE](LICENSE).

## Mitarbeit

Pull Requests willkommen, besonders für:

- Weitere konkrete Vorher/Nachher-Beispiele aus echten deutschen KI-Texten
- Regionale Sprachvarianten (österreichisches und schweizerisches Deutsch)
- Branchen-Glossare (Anwalt-Sprache, Medizin, technische Dokumentation), wo Nominalstil legitim ist und nicht als KI-Tell flaggen soll
- Verbesserte Detection-Heuristiken für Synonym-Cycling und Fragment-Überschriften

Falls du selbst Korpus-Forschung zu deutschen LLM-Frequenzverschiebungen machst (DWDS, DeReKo, IDS Mannheim, analog zu Kobak et al. 2024 für PubMed), würde ich davon gerne lernen.

## Autor

Darioush Kottke, München.
Kontakt über GitHub-Issues bevorzugt.

---

## English Summary

`humanizer-de` removes typical AI writing patterns from German text. Built for Claude Code and compatible agents.

Most English humanizers miss what makes German AI text distinctive: nominal style and function-verb constructions (Funktionsverbgefüge), calques from English ("Sinn machen", "in 2024"), loss of modal particles ("halt, eben, ja, doch, mal"), Du/Sie register mismatch, and the wrong long dash. This skill covers all 36 categories.

It is adapted from the German Wikipedia list of AI text indicators, grounded in the Wolf Schneider tradition of German plain-style writing, and informed by linguistic work from Bajohr, Lobe, Stefanowitsch and corpus studies by Gray (UCL) and Yakura (Max Planck Institute for Human Development).

**Install:**
```bash
cd ~/.claude/skills
git clone https://github.com/dariushk/humanizer-de.git
```

**Use:**
```
/humanizer-de [German text to humanize]
```

License: MIT. Pull requests welcome.
