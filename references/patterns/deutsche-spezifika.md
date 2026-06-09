# Deutsche Spezifika (Muster 30–36)

## Inhalt
- 30 Nominalstil und Funktionsverbgefüge
- 31 Calques (Lehnübersetzungen)
- 32 Verlust der Modalpartikel
- 33 Sie-Wahn und Register-Mismatch
- 34 Wörtliche Übersetzung englischer Idiome
- 35 Grammatikfehler aus dem englischen Substrat
- 36 Übermäßiges "Menschen" als Subjekt

---

## DEUTSCHE SPEZIFIKA (im englischen Original nicht enthalten)

### 30. Nominalstil und Funktionsverbgefüge – Stufe B/C – registerabhängig

**Problem:** Das wahrscheinlich wichtigste deutsche Spezifikum. KI greift bevorzugt zum substantivierten Verb (Endsilben -ung, -keit, -ion, -ation), weil akademische und behördliche Texte im Trainingskorpus überrepräsentiert sind. Dieselbe Diagnose hat Wolf Schneider Jahrzehnte vor LLMs formuliert. Die Wolf-Schneider-KI (Reporterfabrik / Correctiv) wandelt genau diese Konstruktionen routinemäßig in Aktivsätze um.

**Wörter, auf die du achten solltest (Nominalisierungen):** Durchführung, Umsetzung, Anwendung, Berücksichtigung, Bewertung, Optimierung, Implementierung, Inanspruchnahme, Erstellung, Erarbeitung

**Funktionsverbgefüge:** zur Anwendung bringen; zur Anwendung kommen; Berücksichtigung finden; in Verbindung stehen; Anwendung finden; Verwendung finden; zum Einsatz kommen; zur Verfügung stehen; in Betracht ziehen; Rücksicht nehmen auf; eine Entscheidung treffen; Bedeutung beimessen; in Kraft treten; zur Sprache bringen; Unterstützung leisten

**Stufe-C-Schutz:** In Recht und Verwaltung sind viele Funktionsverbgefüge Standard und oft ohne knapperes Verb-Äquivalent ("in Kraft treten", "zur Anwendung kommen", "Klage erheben", "Antrag stellen", "in Betracht ziehen"). Das `academic`-Profil schützt sie für Jura ausdrücklich; die Profile `recht` und `medizin` schützen FVG/Nominalstil ebenso (medizin zusätzlich den Telegramm-/Nominalstil im Befund). Nur in werblichem/journalistischem/persönlichem Register oder bei Häufung (3+ FVG pro Absatz) auflösen.
> Im Rahmen der Durchführung der Marktanalyse wurde eine Bewertung der Wettbewerbssituation vorgenommen, wobei die Berücksichtigung aktueller Trends zur Anwendung kam.

**Nachher:**
> Wir haben den Markt analysiert und die aktuellen Trends einbezogen.

---

### 31. Calques (Lehnübersetzungen aus dem Englischen) – Stufe B (Teilmenge A)

**Problem:** ChatGPT trainiert primär monolingual englisch und transportiert englische Konzeptmuster ins Deutsche. Typische Calques:

| Calque (KI-typisch) | Korrektes Deutsch |
|---|---|
| Sinn machen (← make sense) | Sinn ergeben, sinnvoll sein |
| in 2024 (← in 2024) | 2024, im Jahr 2024 |
| am Ende des Tages (← at the end of the day) | letztlich, schlussendlich |
| auf das nächste Level heben (← take to the next level) | verbessern, weiterentwickeln |
| das volle Potenzial entfesseln (← unlock potential) | Möglichkeiten erschließen |
| eine entscheidende Rolle spielen (← play a crucial role) | wichtig sein |
| wertvolle Einblicke (← valuable insights) | hilfreiche Erkenntnisse |
| tauchen Sie ein (← dive in) | schauen Sie sich an |
| einen tiefen Atemzug nehmen (← take a deep breath) | tief durchatmen |
| Ich bin begeistert, bekannt geben zu können (← excited to announce) | Ich freue mich, dass ... |
| Game-Changer (← game-changer) | Wendepunkt, Durchbruch |
| es geht nicht um X, sondern um Y (Antithesen-Hook) | → kanonisch in Muster #9 behandelt |
| eine Entscheidung machen (← make a decision) | eine Entscheidung treffen |
| Ich erinnere, dass (← I remember that) | Ich erinnere mich, dass |
| Was ist falsch mit dir? (← what's wrong with you) | Was ist mit dir los? |
| ein guter Job (← a good job) | gute Arbeit |
| Realisieren (← realize, im Sinne von "merken") | merken, bemerken |
| Adressieren (← address, im Sinne von "angehen") | angehen, behandeln |
| Es braucht (← it takes) | nötig sind, erforderlich sind |

---

### 32. Verlust der Modalpartikel – Stufe B (registerabhängig: kein Tell in amtlich/wissenschaftlich)

**Problem:** Modalpartikel ("halt, eben, ja, doch, mal, schon, eh, eigentlich, zwar, denn") machen deutsche Sprache lebendig und tragen feine pragmatische Information. KI-Texte sind partikelarm bis partikellos, weil Modalpartikel sich nicht 1:1 ins Englische übersetzen lassen und im englisch-dominierten Trainingskorpus fehlen.

**Vorher:**
> Das Konzept ist durchaus interessant und kann erfolgreich umgesetzt werden, wobei verschiedene Aspekte zu berücksichtigen sind.

**Nachher:**
> Das Konzept ist halt nur dann gut, wenn man's wirklich konsequent durchzieht. Sonst bringt's eh nichts.

Hinweis: Modalpartikel sind nur in informellen und neutralen Registern angebracht, nicht in juristischen oder amtlichen Texten. Aber wenn der Kontext sie zulässt, sind sie ein starkes Authentizitäts-Signal.

---

### 33. Sie-Wahn und Register-Mismatch – Stufe B/C – registerabhängig

**Problem:** Im englischen Trainingskorpus gibt es kein Du/Sie. KI defaultet im Deutschen meist auf das überhöflich-formelle Sie, auch wenn der Kontext eine Du-Form oder neutrale Formulierung verlangt. Falsch in: Schüleraufsätzen, jungen Marken, Du-geprägten Communities, Newsletter junger Brands, Gaming, Dating-Apps. (Stufe C, wo Sie tatsächlich korrekt ist: B2B, Behörde, Bewerbung, formelle Reklamation.)

**Bei Antwort-Schreiben:** Folge IMMER der Anrede des Originals. Siehe die Kernregel in SKILL.md und die vollständigen Tabellen in `references/register-detection.md`. Häufige Fehler: Sie-Antwort auf Du-Anfrage, "du können" oder "du kannst sich melden" (Konjugationsmischung), Sie-Anrede mit Vornamen ohne Nachname.

**Vorher (Sneaker-Newsletter):**
> Wir freuen uns, Ihnen unsere neue Kollektion vorstellen zu dürfen. Tauchen Sie ein in die Welt urbaner Eleganz und entdecken Sie maßgeschneiderte Designs für anspruchsvolle Träger.

**Nachher:**
> Neue Kollektion ist da. Drei Modelle, alle in Berlin entworfen. Schau sie dir an.

---

### 34. Wörtliche Übersetzung englischer Idiome – Stufe A

**Problem:** KI übersetzt englische Idiome wörtlich, was im Deutschen entweder absurd oder bestenfalls steif klingt.

**Beispiele:**
- "Sie nahm einen tiefen Atemzug" (← she took a deep breath) → korrekt: "Sie atmete tief durch"
- "Lass es uns ins Gesicht sehen" (← let's face it) → korrekt: "Seien wir ehrlich"
- "Ich fühle dich" (← I feel you) → korrekt: "Ich verstehe dich"
- "Verlobungsködern" (← engagement bait) → korrekt: "Klick-Köder"
- "Wir nehmen dich mit auf eine Reise" (← we take you on a journey) → korrekt: "Wir zeigen dir, wie es geht"

---

### 35. Grammatikfehler aus dem englischen Substrat – Stufe A

**Problem:** Weil das Trainingskorpus englisch-dominiert ist, machen LLMs im Deutschen systematische Fehler bei Phänomenen, die im Englischen anders funktionieren.

**Typische Fehler:**
- Verbstellung im Nebensatz: "Ich bin müde, weil ich habe schlecht geschlafen" → korrekt: "weil ich schlecht geschlafen habe" (Verb final)
- Reflexivpronomen verloren: "Ich erinnere, dass ..." → korrekt: "Ich erinnere mich, dass ..."
- Falscher Kasus: "Ich habe einen Idee" → korrekt: "eine Idee"
- Komposita-Trennung nach englischem Muster: "AI Modelle" → korrekt: "AI-Modelle" oder "KI-Modelle"; "Deep Learning Technologie" → "Deep-Learning-Technologie"
- Falsche Pluralformen: "Igels" statt "Igel"
- Fehlende Kommata vor "dass"-Sätzen: "Ich glaube dass ..." → korrekt: "Ich glaube, dass ..."
- Genusfehler bei selten benutzten Substantiven: "eine EBITDA" (falsch) statt "das EBITDA"

---

### 36. Übermäßiges "Menschen" als Subjekt – Stufe B

**Problem:** KI nutzt "Menschen" als generisches Pseudo-Subjekt, wo ein konkreter Akteur hingehörte. Eology nennt das als auffälligen Tell deutscher ChatGPT-Texte.

**Vorher:**
> Immer mehr Menschen fragen sich, wie sie mit KI umgehen sollen. Viele Menschen wollen produktiver sein. Menschen wünschen sich klare Antworten.

**Nachher:**
> Drei Mittelständler aus der Region haben mir letzte Woche dieselbe Frage gestellt: Wie integriere ich ChatGPT, ohne Datenschutz zu verletzen?

---

