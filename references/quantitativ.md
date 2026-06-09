# Quantitative Stilmetrik für humanizer-de – Formeln vs. Schwellen

Diese Datei ist die **korpuslinguistische Grundlage** für jede Zahl im Skill. Sie trennt physisch und stilistisch zwei Dinge, die man nie verwechseln darf:

- **FORMELN** sind mathematisch definiert und sprachneutral. Sie stimmen.
- **SCHWELLEN** (welche Zahl „auffällig“ heißt) sind beratend und für Deutsch **nicht** validiert.

Eine Formel zu kennen heißt nicht, dass eine bestimmte Zahl „KI“ bedeutet. Die ganze Datei steht unter einem Vorbehalt, der sie eröffnet UND schließt: **Niedrige Werte sind eine Stildiagnose, kein KI-Urteil** (Goodhart, siehe Sektion 4).

> Diese Datei ist eine Referenz, kein Profil. Sie wird von Profilen und vom Dispatcher zitiert, nicht über `/humanizer-de quantitativ` geladen. Sie korrigiert und ergänzt den Verdachts-Score aus SKILL.md und liefert die deutschen Genre-Basisraten, die academic.md L744 als Forschungslücke benennt.

## Inhalt
- 0. Vorbehalt zuerst (kein Beweis)
- 1. Formeln (solide, sprachunabhängig)
- 2. Schwellen (beratend, NICHT für Deutsch validiert)
- 3. Was wir für Deutsch WIRKLICH wissen [VERIFIZIERT-DE]
- 3a. Modalpartikel-Rate (register-gebändert, HEURISTISCH)
- 4. Die ehrliche Lücke + Goodhart
- 5. Lesbarkeit ist NICHT KI-Erkennung
- 6. Selbst prüfen statt raten [SELBST-PRÜFBAR-DWDS]
- Tag-Legende
- Quellen

---

## 0. Vorbehalt zuerst (kein Beweis)

Bevor irgendeine Zahl fällt: Eine Kennzahl beweist nie, dass ein Text von einer KI stammt. Detektoren liegen unter 80 Prozent Trefferquote (Weber-Wulff et al. 2023) und markieren 61,3 Prozent der Texte von Nicht-Muttersprachlern fälschlich als KI (Liang et al. 2023). Eine niedrige Längen-Streuung oder ein magerer Wortschatz ist ein **Hinweis auf fehlenden Rhythmus oder dünnen Stil** – die Reaktion ist, den Stil zu verbessern, nicht den Text zu verurteilen.

**Tag-Legende** (jede Schwelle trägt genau einen Tag):

| Tag | Bedeutung |
|---|---|
| `[VERIFIZIERT-DE]` | durch eine deutsche, peer-reviewte Quelle gedeckt |
| `[HEURISTISCH-EN]` | aus englischen Detektoren abgeleitet, für Deutsch unbestätigt |
| `[HEURISTISCH]` | Erfahrungswert, keine Quelle pro/contra |
| `[STRUKTUR-HEURISTIK]` | strukturell plausibel, nicht aus einem Korpus geeicht |
| `[SELBST-PRÜFBAR-DWDS]` | per DWDS/DeReKo selbst nachschlagbar (Sektion 6) |

---

## 1. Formeln (solide, sprachunabhängig)

Diese Größen sind mathematisch definiert und sprachneutral. „Solide“ heißt: die **Formel** stimmt – nicht, dass eine bestimmte Zahl „KI“ bedeutet. Die Zahlen-Interpretation steht in Sektion 2.

| Größe | Formel | Quelle / Status |
|---|---|---|
| **Burstiness (CV)** | `sd(Satzlänge) / mean(Satzlänge)` | Variationskoeffizient; Formel solide, Schwelle in §2 |
| **Absatz-CV** | `sd(Sätze pro Absatz) / mean(Sätze pro Absatz)` | analoge Uniformitäts-Messung |
| **Roher TTR** | `Types / Tokens` | NUR Info – längenabhängig, NIE als Schwelle (s. u.) |
| **MTLD** | mittlere Tokenzahl, bis der gleitende TTR unter den Faktor **0,720** fällt; vorwärts und rückwärts gemittelt | McCarthy & Jarvis 2010, doi:10.3758/BRM.42.2.381 |
| **MATTR** | gemittelter TTR über ein gleitendes Fenster (z. B. 50 Tokens) | längenrobust; McCarthy & Jarvis 2010 |
| **HD-D** | hypergeometrische Wahrscheinlichkeit, dass ein Type in einer Zufallsstichprobe (Default 42 Tokens) auftritt | McCarthy & Jarvis 2010; braucht Mindestlänge |
| **Konnektor-Anteil** | `(häufigster Konnektor an Absatzanfängen) / (Absätze gesamt)` | Pasch et al. 2003 liefert die geschlossene Liste, nicht die Schwelle |
| **Interpunktions-Entropie** | Shannon-Entropie über die Verteilung `. , ; : ! ? –` | Maß für Strukturmonotonie |
| **LIX** | `(Wörter / Sätze) + (lange Wörter [>6 Buchst.] · 100 / Wörter)` | Björnsson 1968; braucht KEINE Silbenzählung |
| **Flesch-Amstad (FRE)** | `180 − ASL − (58,5 · ASW)` (ASL = Wörter/Satz, ASW = Silben/Wort) | Amstad 1978; deutsche Adaption |
| **Wiener Sachtextformel 1 (WSTF1)** | `0,1935·MS + 0,1672·SL + 0,1297·IW − 0,0327·ES − 0,875` | Bamberger/Vanecek 1984; Skala 4–15 = Schulstufe |

WSTF-Variablen: MS = Anteil Wörter mit ≥3 Silben (%), SL = mittlere Satzlänge in Wörtern, IW = Anteil Wörter mit >6 Buchstaben (%), ES = Anteil einsilbiger Wörter (%). Es gibt vier Wiener Formeln (WSTF1–WSTF4); WSTF1 ist die vollständige.

**Warum roher TTR keine Schwelle sein darf:** Type-Token-Ratio sinkt mechanisch mit der Textlänge – ein 200-Wörter-Text hat fast immer einen höheren TTR als ein 2000-Wörter-Text desselben Autors. Ein Vergleich „TTR < x = KI“ misst also die Länge, nicht den Wortschatz. Genau dieses „erste Längenproblem“ lösen MTLD, MATTR und HD-D (Validierung: McCarthy & Jarvis 2010; Längen-Stabilität: Cogent Arts & Humanities 2025 [likely]; arXiv:2307.04626 [likely]). Diversitätsmaße sind unterhalb von ca. 100–200 Tokens unzuverlässig – auf kurzen Texten **keinen** MTLD/HD-D-Wert ausgeben.

---

## 2. Schwellen (beratend, NICHT für Deutsch validiert)

Jede Zahl hier ist ein Richtwert, kein Grenzwert. Tag beachten. Eine überschrittene Schwelle erhöht den Verdacht, **beweist** aber nichts (Sektion 0 + 4).

| Kennzahl | Richtwert (auffällig, wenn …) | Tag |
|---|---|---|
| Burstiness CV | < 0,40 auffällig, < 0,30 stark auffällig | `[HEURISTISCH-EN]` |
| Absatz-CV | < 0,20 (alle Absätze fast gleich lang) | `[HEURISTISCH]` |
| MTLD | erst ab ~200 Tokens berechnen; „niedrig“ = **kein DE-Grenzwert publiziert** | `[HEURISTISCH]` |
| MATTR (Fenster 50) | erst ab ~100 Tokens; absolute KI-Grenze unbekannt | `[HEURISTISCH]` |
| Konnektor-Anteil | ein Konnektor > 50 % der Absatzanfänge = Monokultur | `[STRUKTUR-HEURISTIK]` |
| Interpunktions-Entropie | sehr niedrig (nur `.` und `,`) = monotone Struktur | `[HEURISTISCH]` |
| Modalpartikel /1000 Tokens | siehe Register-Tabelle §3a | `[HEURISTISCH]` |
| Einzelwort „überstrapaziert“ | gegen reale Frequenz pro Million prüfen | `[SELBST-PRÜFBAR-DWDS]` |

**Wichtig zum Burstiness-CV:** Der CV ist **unabhängig vom Mittelwert**. Ein niedriger CV (gleichförmiger Satzrhythmus) ist das Tell – **nicht** ein bestimmter mittlerer Satzwert. Deutsche Genre-Mittel reichen von ~6 (Dialog) bis ~29 (Linguistik) Wörter (Sektion 3); ein Mittel von 18 ist also genauso „menschlich“ wie eines von 8, solange die **Streuung** stimmt.

Die Verdachts-Score-Gewichte aus SKILL.md (+3 für A, +1 für B, +2 strukturell) sind eine **willkürliche Heuristik, nicht aus DWDS/DeReKo geeicht**. Sie sind kein Wahrscheinlichkeitswert. Der Companion-Gedanke gilt für jede Kennzahl: eine Zählung gekreuzter Schwellen ist eine Zählung, kein Prozentsatz.

---

## 3. Was wir für Deutsch WIRKLICH wissen [VERIFIZIERT-DE]

### LLM-Deutsch ist lexikalisch ärmer

Schepens, Woloszyn, Marx & Gagl (2025, *Open Mind* 9, 1597–1656, doi:10.1162/OPMI.a.30) ist die **nächste deutsche Entsprechung zu Kobak**. Verglichen wurde LLM-generiertes Deutsch (GPT-3.5-turbo, Llama-3.3-70B, DeepSeek-V3) mit dem natürlichen childLex-Korpus:

| Größe | LLM-Korpus | natürliches Deutsch (childLex) | Differenz |
|---|---|---|---|
| Types | 46.409 | 182.454 | ~75 % weniger |
| Lemmata | 34.519 | 117.952 | ~71 % weniger |
| Hapax-Anteil (% der Types) | 33,03 % | 48,74 % | ~32 % niedriger |

Das belegt die **RICHTUNG** (KI-Deutsch ist wortärmer und nutzt weniger Einzelvorkommen), **nicht** einen Pro-Text-Grenzwert. Zwei Vorbehalte: (1) childLex ist Kinder-/Jugendliteratur, nicht Fach- oder Pressetext; (2) das sind Korpus-Aggregate über viele Texte, kein MTLD-Schwellenwert für ein einzelnes Dokument. Schepens 2025 rechtfertigt also das Diversitäts-Signal als Richtungs-Indiz – es liefert keine Zahl, ab der ein einzelner Text „KI“ ist.

### Deutsche Satzlängen je Genre

Best (Quantitative Linguistik. Ein internationales Handbuch, de Gruyter **2005**, S. 298–304; arithmetisches Mittel) und Pieper (1979, Median) zeigen: Satzlängen-Mittel sind genreabhängig und reichen weit auseinander. (Hinweis: Median und Mittel sind verschiedene Statistiken – bei schiefen Längenverteilungen liegt der Pieper-Median systematisch unter dem Best-Mittel; jede Zeile ist unten markiert.)

| Genre | Wert (Wörter/Satz) | Statistik |
|---|---|---|
| Roman-Dialog | 6,01 | Median (Pieper) |
| Drama | 6,49 | Median (Pieper) |
| Hörspiel | 6,64 | Median (Pieper) |
| Kinder-/Jugendprosa (Spanne) | 6,21–12,66 | Mittel (Best) |
| Diskussion | 11,83 | Median (Pieper) |
| Roman-Erzähltext | 12,98 | Median (Pieper) |
| Briefe | 13,63 | Median (Pieper) |
| Sportbericht | 15,09 | Median (Pieper) |
| Zeitung (eigener Bericht) | 16,37 | Median (Pieper) |
| Feuilleton | 16,89 | Median (Pieper) |
| Presse (Spanne) | 9,62–22,91 | Mittel (Best) |
| Wissenschaftstext | 19,22 | Median (Pieper) |
| Literarische Prosa (Spanne) | 7,08–19,62 | Mittel (Best) |
| Rechtstext (allgemein) | 23,04 | Median (Pieper) |
| Agenturmeldung | 23,23 | Median (Pieper) |
| Linguistik-Fachtext (Spanne) | 25,67–28,73 | Mittel (Best) |

**Merksatz:** Ein hoher ODER niedriger MITTELWERT ist je nach Genre normal. Das KI-Tell ist die geringe **STREUUNG** (CV). Bring nicht den Mittelwert auf eine Zielzahl, sondern Rhythmus (Varianz) in den Text – kurze und lange Sätze mischen.

> **Hintergrund (in academic.md bereits umgesetzt):** Eine frühere Fassung listete „Sätze gleicher Länge (alle 15 bis 25 Wörter)“ als Symmetrie-Tell. Das war doppelt unsauber: erstens ist ein Mittel von 15–25 Wörtern selbst kein Tell (es liegt mitten in den normalen Genre-Mitteln), zweitens ist das eigentliche Signal die niedrige **Varianz** (CV), unabhängig vom Mittelwert. academic.md formuliert das jetzt korrekt; diese Datei liefert die Begründung.

### 3a. Modalpartikel-Rate (register-gebändert, HEURISTISCH)

Gezählte Partikel (geschlossene Liste): `halt, eben, ja, doch, mal, schon, eh, eigentlich, zwar, denn, wohl, ruhig, nun, etwa, bloß`.

| Register | Erwartete Rate /1000 Tokens | Wenn nahe 0 |
|---|---|---|
| Locker (Blog, Newsletter-Du, Chat) | 8–20 | KI-Verdacht → Partikel gezielt einbauen |
| Neutral (Sachtext, Reportage) | 3–8 | leicht auffällig |
| Formell (Jura-Gutachten, Methodenteil, Behörde) | 0–2 | **KORREKT – nichts tun** |

Grundlage: Modalpartikel sind in der gesprochenen Alltagssprache rund 3× häufiger als in geschriebener literarischer Sprache (korpuslinguistischer Konsens; kanonische Inventarquelle Thurmair 1989). Eine exakte publizierte Rate pro Register und 1000 Tokens existiert **nicht** – die Bänder sind heuristisch.

**Register-Gate (konsistent mit academic.md E17):** Im formellen Register ist eine niedrige Partikelrate KEIN Tell. Niemals künstlich Partikel in ein Jura-Gutachten, einen naturwissenschaftlichen Methodenteil oder einen Behördentext einbauen.

**Homographen-Warnung:** Die Zählung ist ungefähr. `ja, mal, schon, eben, denn, wohl, etwa` kommen auch nicht-partikelhaft vor („ja“ als Bejahung, „mal“ als Multiplikation/„einmal“, „schon“ temporal). Eine reale Basisrate eines Worts prüft man selbst (Sektion 6).

> Profile, die diese Tabelle nutzen (bewerbung, marketing, journalismus, recht): die zutreffende Zeile kopieren und die Homographen- plus „nahe-0-ist-korrekt“-Hinweise mitnehmen.

---

## 4. Die ehrliche Lücke + Goodhart

### Es gibt (Stand 2026) keine deutsche Kobak-Entsprechung

Es existiert **keine peer-reviewte Excess-Vocabulary-Studie über DWDS/DeReKo** für deutsche Fach- oder Pressetexte – kein deutsches Pendant zur Methode von Kobak, González-Márquez, Horvát & Lause (2024/2025, *Science Advances*; arXiv:2406.07016). Deren Befunde sind **englisch und auf PubMed** (über 14 Mio. biomedizinische Abstracts): „delve“ +28×, „underscore“ +1000 %, „intricate“ +700 % (2022→2024).

Konsequenzen:

1. Diese englischen Wörter **nicht** 1:1 als deutsche Tells übertragen. Ein deutsches „eintauchen“ oder „unterstreichen“ ist erst dann verdächtig, wenn die reale deutsche Frequenz (Sektion 6) und die Häufung im Text es stützen.
2. Schepens 2025 (Sektion 3) ist das nächste, was wir an deutscher Evidenz haben – und es liefert eine Richtung, keinen Grenzwert.
3. Die Verdachts-Score-Gewichte (SKILL.md) sind **nicht** geeicht; academic.md L744 listet diese Lücke korrekt als offen. Diese Datei schließt sie nicht, sie macht sie ehrlich sichtbar.

### Goodhart

> „Sobald eine Kennzahl zum Ziel wird, ist sie keine gute Kennzahl mehr.“ (Goodharts Gesetz)

Wer einen Text gezielt auf CV > 0,5 oder MTLD > 70 hin-optimiert, misst nichts mehr – er füllt die Kennzahl, nicht den Stil. Niedrige Burstiness ist eine **Stildiagnose** (es fehlt Rhythmus), kein KI-Urteil. Die richtige Reaktion ist, echte Varianz herzustellen (Sätze wirklich kürzen und längen, Gedanken unterschiedlich tief ausführen), nicht Füllwörter einzustreuen, bis die Zahl passt. Ein Eval soll prüfen, ob die Kennzahl sich als **Nebeneffekt** besseren Rhythmus verbessert hat, nie ob sie direkt anvisiert wurde.

**Beschuldige nie einen Text allein anhand von Zahlen** (Weber-Wulff et al. 2023: Detektoren < 80 %; Liang et al. 2023: 61,3 % Falsch-Positive bei Nicht-Muttersprachlern).

---

## 5. Lesbarkeit ist NICHT KI-Erkennung

```text
┌────────────────────────────────────────────────────────────────┐
│  LIX, Wiener Sachtextformel und Flesch-Amstad messen            │
│  VERSTÄNDLICHKEIT (Schwierigkeit) – NICHT Mensch vs. KI.         │
│                                                                  │
│  Ein niedriger Flesch-Wert heißt „schwer lesbar“, nicht „KI“.    │
│  Diese Formeln NIEMALS als KI-Detektor verwenden.               │
└────────────────────────────────────────────────────────────────┘
```

Lesbarkeitsindizes quantifizieren, wie schwer ein Text zu lesen ist, gemessen an Satz- und Wortlänge. Das ist orthogonal zur Frage, ob ein Mensch oder eine KI ihn geschrieben hat. Eine KI kann gut lesbar schreiben, ein Mensch unverständlich.

LIX-Genre-Bänder (echte deutsche/skandinavische Normen, Björnsson 1968):

| LIX | Textsorte |
|---|---|
| < 40 | Kinder- und Jugendliteratur |
| 40–50 | Belletristik |
| 50–60 | Sachliteratur |
| > 60 | Fachliteratur |

LIX braucht **keine** Silbenzählung (nur Satzlänge + Anteil Wörter > 6 Buchstaben) und ist explizit sprachübergreifend portabel – daher für Deutsch robuster als Flesch.

**Wofür diese Formeln nützlich sind:** für das geplante Profil **leichte-einfache-sprache** (siehe SKILL.md Profil-Roadmap). Dort sind WSTF und LIX das **richtige** Werkzeug – Zielwerte etwa: niedrige WSTF-Schulstufe, LIX < 40, kurze Sätze, hohe Verständlichkeit. In der KI-Erkennung sind sie es nicht. → Forward-Link: `references/profiles/leichte-einfache-sprache.md` (geplant).

---

## 6. Selbst prüfen statt raten [SELBST-PRÜFBAR-DWDS]

Statt zu raten, ob ein Wort „zu häufig“ ist, schlag die reale deutsche Basisrate nach. Das verwandelt „Übernutzung“ von einem Bauchgefühl in eine prüfbare Aussage.

| Werkzeug | Was es zeigt | URL |
|---|---|---|
| DWDS-Wortverlaufskurve | Frequenz pro Million Wörter (normalisiert), über die Zeit | https://www.dwds.de/d/plot |
| DWDS-Wortprofil (2026v1, ~13 Mio. Texte, ~7,5 Mrd. Textwörter) | typische Kookkurrenzen eines Worts | https://www.dwds.de/d/wortprofil |
| COSMAS II / DeReKo (IDS Mannheim, > 50 Mrd. Tokens) | Belege im größten deutschen Referenzkorpus | https://www.ids-mannheim.de/digspra/kl/projekte/korpora/ |

**Regel:** Wenn ein Wort im echten deutschen Korpus normal häufig ist, ist es **kein** Tell – egal, was eine englische Liste sagt. Wenn das Modell Webzugriff hat, kann es diese Lookups selbst durchführen; sonst weist es die Nutzerin auf die Links hin. Dasselbe gilt für Modalpartikel-Homographen (§3a) und für die englischen Kobak-Wörter (§4).

---

## Quellen

**Deutsche Evidenz [VERIFIZIERT-DE]:**
- Schepens, J., Woloszyn, H., Marx, N. & Gagl, B. (2025): „Can Large Language Models Generate Useful Linguistic Corpora? A Case Study of the Word Frequency Effect in Young German Readers.“ *Open Mind* 9, 1597–1656. https://doi.org/10.1162/OPMI.a.30 – LLM-Deutsch ~75 % weniger Types, ~32 % weniger Hapax (childLex). Richtung, kein Pro-Text-Grenzwert.
- Best, K.-H. (2005): „Satzlänge.“ In: Köhler/Altmann/Piotrowski (Hrsg.), *Quantitative Linguistik / Quantitative Linguistics. Ein internationales Handbuch.* de Gruyter, S. 298–304. (Mittel je Genre.) Übersicht: https://de.wikipedia.org/wiki/Satzl%C3%A4nge
- Pieper, U. (1979): *Über die Aussagekraft statistischer Methoden für die linguistische Stilanalyse.* Narr, Tübingen. (Median je Genre.)
- Thurmair, M. (1989): *Modalpartikeln und ihre Kombinationen.* Niemeyer, Tübingen. (Geschlossenes Partikel-Inventar; gesprochen ~3× häufiger als geschrieben.) https://de.wikipedia.org/wiki/Modalpartikel

**Methoden (sprachneutral, solide):**
- McCarthy, P. M. & Jarvis, S. (2010): „MTLD, vocd-D, and HD-D: A validation study of sophisticated approaches to lexical diversity assessment.“ *Behavior Research Methods* 42(2), 381–392. https://doi.org/10.3758/BRM.42.2.381 – MTLD-Faktor 0,720; roher TTR längenabhängig.
- „Text length requirements for stable and genre-sensitive lexical diversity measurement.“ *Cogent Arts & Humanities* (2025) [Konfidenz: likely]. https://www.tandfonline.com/doi/full/10.1080/23311983.2025.2584418
- „Measuring Lexical Diversity in Texts: The Twofold Length Problem.“ arXiv:2307.04626 [Konfidenz: likely]. https://arxiv.org/abs/2307.04626
- Pasch, R., Brauße, U., Breindl, E. & Waßner, U. H. (2003): *Handbuch der deutschen Konnektoren.* de Gruyter. https://www.degruyter.com/document/doi/10.1515/9783110891805/html – geschlossene Konnektorliste; **keine** Pro-Register-Frequenznorm (Schwelle bleibt Struktur-Heuristik).

**Lesbarkeit (Verständlichkeit, NICHT KI):**
- Lesbarkeitsindex (Flesch-Amstad, Wiener Sachtextformel 1–4, LIX/Björnsson 1968): https://de.wikipedia.org/wiki/Lesbarkeitsindex
- Flesch-Amstad: `FRE = 180 − ASL − 58,5·ASW`. WSTF1: `0,1935·MS + 0,1672·SL + 0,1297·IW − 0,0327·ES − 0,875`. LIX: `Wörter/Sätze + lange Wörter·100/Wörter`.

**Die Lücke (englisch/PubMed, KEIN deutsches Pendant):**
- Kobak, D., González-Márquez, R., Horvát, E.-Á. & Lause, J. (2024/2025): „Delving into LLM-assisted writing in biomedical publications through excess vocabulary.“ *Science Advances.* arXiv:2406.07016. https://arxiv.org/abs/2406.07016 – Gold-Standard-Methode, deren deutsche DWDS/DeReKo-Replikation **nicht** existiert.

**Selbst-Check:**
- DWDS-Wortverlaufskurve https://www.dwds.de/d/plot · DWDS-Wortprofil https://www.dwds.de/d/wortprofil · DeReKo/COSMAS II (IDS Mannheim) https://www.ids-mannheim.de/digspra/kl/projekte/korpora/

**Über-Korrektur / kein Beweis:**
- Weber-Wulff, D. et al. (2023): „Testing of detection tools for AI-generated text.“ *Int. J. for Educational Integrity* 19(1). https://doi.org/10.1007/s40979-023-00146-z – Detektoren < 80 %.
- Liang, W. et al. (2023): „GPT detectors are biased against non-native English writers.“ (arXiv:2304.02819) – 61,3 % Falsch-Positive bei Nicht-Muttersprachlern.
