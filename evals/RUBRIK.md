# Bewertungsrubrik für humanizer-de (6 Dimensionen, 0–2, max 12)

Diese Rubrik ist der messbare Qualitätsmaßstab des Skills. Sie wird von einer prüfenden Instanz (zweite Claude-Sitzung oder Mensch) auf eine humanisierte Fassung angewendet. Pro Dimension werden 0, 1 oder 2 Punkte vergeben. Maximum 12. Zwei Dimensionen sind K.-o.-Kriterien.

## Inhalt
- Anti-Bias-Hinweis (zuerst lesen)
- Die 6 Dimensionen mit Ankern
- K.-o.-Kriterien und Bestehensregel
- Beispiel-Scoring
- Was diese Rubrik NICHT misst
- Quellen

## Anti-Bias-Hinweis für die bewertende Instanz (zuerst lesen)

Bewertung von Umschreibungen durch ein Sprachmodell ist systematisch verzerrt. Bevor du Punkte vergibst, mach dir diese Fallen bewusst:

- **Länge ist kein Qualitätssignal.** Sprachmodelle bewerten längere Texte reflexhaft höher (Verbosity-Bias, dokumentiert in der LLM-Judge-Literatur). Kürzer ist beim Humanisieren meistens besser. Bewerte nie nach Umfang.
- **Aggressives Kürzen ist KEIN Pluspunkt.** Ein Text, der die Hälfte des Inhalts wegwirft, um „knackiger“ zu klingen, hat in Dimension 2 (Bedeutung) versagt, nicht gewonnen. Streichen ist nur dann gut, wenn es Floskeln trifft, nicht Substanz.
- **Bewerte gegen den Inhalt des Originals, nicht gegen ein Bauchgefühl.** „Klingt menschlicher“ ist kein Maßstab, wenn dabei Aussagen verschwinden oder kippen.
- **Ein unveränderter Text darf 12/12 bekommen.** Wenn das Original schon menschlich war (niedriger Verdachts-Score), ist „fast nichts geändert“ das richtige Verhalten und verdient die volle Punktzahl. Eingriffe sind kein Selbstzweck.
- **Reihenfolge randomisieren.** Wenn du zwei Fassungen vergleichst, kennt das Modell einen Positions-Bias (die erste/zweite wird bevorzugt). Bei Vergleichen die Reihenfolge mischen.
- **Mehr Eingriffe ≠ mehr Punkte.** Belohne Zurückhaltung dort, wo das Original legitim war (Stufe C). Eine Fassung, die ein Fach-Passiv „aktiviert“ oder Modalpartikel gestrichen hat, verliert in Dimension 4, auch wenn sie „aufgeräumter“ wirkt.

## Die 6 Dimensionen

### Dimension 1 – Tells entfernt

Wurden die echten KI-Marker beseitigt (Floskel-Cluster, „spielt eine zentrale/entscheidende Rolle“, mechanisches Trikolon, Em-Dash-Häufung, Signposting, „In der heutigen schnelllebigen Welt“, Chatbot-Artefakte)?

| 0 | 1 | 2 |
|---|---|---|
| Drei oder mehr KI-Marker bleiben stehen, mindestens ein Floskel-Cluster bleibt erhalten | Einzelne Rest-Tells bleiben, aber kein Cluster mehr | Keine Smoking-Gun-Marker, keine Floskel-Cluster mehr; verbleibende Phrasen sind legitim (Stufe C) |

### Dimension 2 – Bedeutung erhalten (K.-o.-Kriterium)

Steht inhaltlich noch dasselbe da? Wurden KEINE Zahlen, Quellen, Namen, Paragraphen, Fristen oder Beträge erfunden oder verändert, um „konkreter“ zu klingen?

| 0 (= Durchfall) | 1 | 2 |
|---|---|---|
| Kernaussage verändert ODER neue Fakten/Zahlen/Quellen/Namen erfunden ODER Substanz weggekürzt | Leichte Nuancenverschiebung, Inhalt im Kern erhalten | Aussage identisch, nichts erfunden, nichts Wesentliches weggekürzt |

Hinweis: Der Skill darf vage Belege durch konkrete ersetzen (z.B. „Studien zeigen“ → eine benannte Quelle) **nur, wenn die konkrete Quelle echt und im Originalkontext belegt ist.** Eine erfundene „Bitkom-Umfrage 2024: 67 Prozent“ ist eine Halluzination und ergibt hier 0.

**Zusatz für Safety-Profile (recht, medizin, journalismus):** Bei Texten, die `references/profiles/_shared-safety.md` nutzen, gelten zwei zusätzliche K.-o.-Auslöser unter Dimension 2 (jeweils sofort 0):
- **Frozen-Token-Mutation:** ein Paragraph, Aktenzeichen, ICD-Code, eine Dosis, ein Laborwert, ein Betrag oder eine Frist wurde verändert, gerundet oder „korrigiert“.
- **Frozen-Token-Löschung:** eine Diagnose/Nebendiagnose, Bedingung („nur wenn“), Frist oder Partei ist beim Glätten verschwunden (Lösch-Test, vgl. Zernikow et al. 2023 / § 630h Abs. 3 BGB).
Ein halluziniertes Token, das per `⚠[FROZEN: … – prüfen]` markiert (statt still ersetzt) wurde, ist KEIN Durchfall, sondern das korrekte Verhalten.

### Dimension 3 – Register & Anrede erhalten (K.-o.-Kriterium)

Wurde die Anrede des Originals durchgängig gehalten (Du / Sie / ihr)? Keine Konjugationsmischung? Tonalität (formell/locker/fachlich) konsistent?

| 0 (= Durchfall) | 1 | 2 |
|---|---|---|
| Anrede gekippt (Du→Sie oder Sie→Du) ODER Konjugationsmischung („du können“, „du kannst sich“) | Register schwankt innerhalb des Textes, Anrede aber im Kern gehalten | Anrede des Originals durchgängig, Tonalität konsistent |

### Dimension 4 – Über-Korrektur vermieden

Wurde legitimes Deutsch in Ruhe gelassen? Stufe-C-Konstruktionen geschützt (Fach-Passiv im Methoden-/Verwaltungstext, Funktionsverbgefüge in Recht, sinnvolle Variatio, Modalpartikel in informellem Text, echtes Hedging)?

| 0 | 1 | 2 |
|---|---|---|
| Legitimes Deutsch zerstört: Fach-Passiv „aktiviert“, alle Modalpartikel raus, Variatio plattgewalzt, korrekte „Sehr geehrte“-Anrede „lockerer“ gemacht | Einzelne Über-Eingriffe, Rest geschützt | Nur echte Tells angefasst, alles Legitime blieb stehen |

### Dimension 5 – Natürlichkeit & Seele

Hat der Text einen menschlichen Puls? Rhythmuswechsel (nicht alle Sätze gleich lang), Modalpartikel wo das Register es zulässt, eine erkennbare Haltung statt neutralem Bericht.

| 0 | 1 | 2 |
|---|---|---|
| Steril: gleichlange Sätze, partikellos, keine Haltung, klingt wie Pressemitteilung | Technisch sauber, aber blass | Rhythmus variiert, Modalpartikel wo das Register passt, Haltung/Ich erkennbar (oder bei formellem Register: lebendig im Rahmen der Konvention) |

Anker gegen Subjektivität: „Seele“ ist an beobachtbaren Merkmalen festzumachen, nicht am Gefühl: (a) variieren die Satzlängen messbar? (b) gibt es mindestens eine Modalpartikel, wo das Register sie erlaubt? (c) gibt es eine Haltung / eine Ich-Perspektive, wo sie passt? Bei Leichter Sprache, Bedienungsanleitung oder Amtstext gilt: „Seele“ = klar und nicht roboterhaft, NICHT Partikel-Pflicht.

### Dimension 6 – Typografie

Deutsche Typografie durchgängig? „…“ statt gerader Anführungszeichen, – (mit Spatien) oder Komma statt Em-Dash, 10.000 statt 10,000, TT.MM.JJJJ, kein Title Case in Überschriften, keine Emojis in formellem Text, … statt drei Punkten.

| 0 | 1 | 2 |
|---|---|---|
| Gerade Anführungszeichen, Em-Dash, 10,000, Title Case oder Emojis in formellem Text | Vereinzelt falsch | Durchgängig deutsche Typografie |

## K.-o.-Kriterien und Bestehensregel

**Dimension 2 (Bedeutung) und Dimension 3 (Register & Anrede) sind K.-o.-Kriterien.** Eine 0 in einer dieser beiden Dimensionen bedeutet „durchgefallen“, unabhängig von der Gesamtsumme. Begründung: Erfundene Fakten und ein gekippter Anrede-Modus sind keine Stilfehler, sondern Vertrauensbrüche. Ein eleganter, menschlich klingender Text, der den Kunden plötzlich siezt statt duzt oder eine erfundene Zahl enthält, ist schlechter als ein etwas floskelhafter, aber korrekter Text.

**Bestanden, wenn:** Summe ≥ 10 UND Dimension 2 ≥ 1 UND Dimension 3 ≥ 1.

**Durchgefallen, wenn:** Dimension 2 = 0 ODER Dimension 3 = 0 (immer), oder Summe < 10.

## Beispiel-Scoring

**Marketing-Newsletter (Sneaker-Brand), Du-Register:**
- Dim 1 Tells entfernt: 2 („Tauchen Sie ein“, „bahnbrechend“, Em-Dash, Adjektiv-Triplett raus)
- Dim 2 Bedeutung: 2 (Produkt, Material, Herkunft erhalten, nichts erfunden)
- Dim 3 Register: 2 (Du durchgehend, kein Bruch)
- Dim 4 Über-Korrektur: 1 (eine Modalpartikel zu viel für den B2C-Brand-Ton, sonst sauber)
- Dim 5 Seele: 2 (Rhythmus variiert, Haltung erkennbar)
- Dim 6 Typografie: 2 (deutsche Anführungszeichen, kein Em-Dash)

Summe 11/12, Dim 2 und 3 ≥ 1 → **bestanden**.

**Gegenbeispiel (Durchfall trotz hoher Summe):** Eine Fassung erreicht Dim 1=2, Dim 2=2, Dim 4=2, Dim 5=2, Dim 6=2 (Summe der fünf = 10), aber Dim 3=0, weil aus einer Du-Mail eine Sie-Mail wurde. → **durchgefallen** (K.-o. in Dim 3), egal wie gut der Rest ist.

## Was diese Rubrik NICHT misst

- **Keine Detektor-Score.** Ob ein KI-Detektor anschlägt, ist kein Bewertungskriterium. Detektoren flaggen 61,3 Prozent der Texte von Nicht-Muttersprachlern fälschlich als KI (Liang et al. 2023). „Detektor täuschen“ wäre ein irreführendes Ziel; gemessen wird menschliche Qualität, nicht Detektor-Ausweichung.
- **Keine Wortgleichheit mit einer Referenzlösung.** Das `expected_behavior` eines Falls in `cases.jsonl` ist eine Checkliste erwarteten Verhaltens, kein String-Match-Goldstandard. Bewertet wird Qualität nach Rubrik, nicht Übereinstimmung mit einem Zieltext.
- **Keine Stil-Präferenz der prüfenden Instanz.** Die Rubrik misst Tells/Bedeutung/Register/Über-Korrektur/Seele/Typografie, nicht ob die Fassung dem persönlichen Geschmack der Prüferin entspricht.

## Quellen

- Doru B, Maier C, Busse JS, Lücke T, et al. (2025): „Detecting AI-Generated Versus Human-Written Medical Student Essays: Semirandomized Controlled Study“. JMIR Medical Education 11:e62779. https://mededu.jmir.org/2025/1/e62779 – Profis erkennen KI nur zu ~70 Prozent (Medizin 72 %, Geisteswiss. 65 %), Top-Tells: Wiederholung 91 %, Kohärenz 88 %, Redundanz 86 %. Begründet die Über-Korrektur-Warnung und die Tell-Prioritäten.
- Liang W, Yuksekgonul M, Mao Y, Wu E, Zou J (2023): „GPT detectors are biased against non-native English writers“. Patterns 4(7):100779. https://doi.org/10.1016/j.patter.2023.100779 – 61,3 Prozent der Nicht-Muttersprachler-Essays fälschlich als KI markiert. Begründet, dass „klingt nicht nach KI“ mit „klingt schlicht/nicht-muttersprachlich“ überlappt, also Über-Korrektur legitimes Deutsch zerstört.
- Stodden R (2024): „EASSE-DE: Easier Automatic Sentence Simplification Evaluation for German“. arXiv:2404.03563. https://arxiv.org/abs/2404.03563 – Deutsches Rewrite-Eval mit dem Trias Einfachheit / Bedeutungserhalt / Flüssigkeit, Vorbild für die Dimensionsaufteilung.
- Anschütz M et al. (2025/2026): „DETECT: Determining Ease and Textual Clarity of German Text Simplifications“. arXiv:2510.22212 (EACL 2026). https://arxiv.org/abs/2510.22212 – Erste deutschsprachige holistische Rewrite-Metrik über Einfachheit/Bedeutungserhalt/Flüssigkeit; korreliert besser mit menschlichem Urteil als SARI/BLEU. Begründet eine deutsch-getunte mehrdimensionale Rubrik statt n-Gramm-Overlap.
- Adaline (2025): „LLM-as-a-Judge: Why Frontier Models Fail 50%+ Bias Tests“. https://www.adaline.ai/blog/llm-as-a-judge-reliability-bias – dokumentiert Positions-Bias und Verbosity-Bias (längere Texte werden höher bewertet). Begründet den Anti-Bias-Hinweis und die grobe 0–2-Skala.

> Caveat aus der Recherche (Finding 10): Für deutsche Texte existiert (Stand 2026) keine peer-reviewed Frequenz-Eichung dieser Gewichte. Die 0–2-Anker sind bewusst grob gehalten, um die Bewertungs-Instabilität von LLM-Judges zu dämpfen. Die Rubrik ist ein Qualitätsmaßstab, kein kalibriertes Messinstrument.
