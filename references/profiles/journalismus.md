# Journalismus-Profil für humanizer-de

Erweitert den humanizer-de-Hauptskill um genre- und registersensitive Logik für deutsche journalistische Texte: **Nachricht, Bericht, Reportage, Feature, Kommentar, Glosse**. Verankert in der Wolf-Schneider-Tradition (Reporterfabrik/Correctiv-WSKI) und in der journalistischen Genrelehre (Journalistikon, umgekehrte Pyramide).

**Aufruf:** `/humanizer-de journalismus [Text]`

> Dieses Profil ist **kein flacher Floskel-Filter**. Es ist die schärfste Probe für die Register-Vorklassifikation aus SKILL.md: Dieselbe Konstruktion (Passiv #13, Funktionsverbgefüge #30, Ich/Meinung, Pointe, Trikolon #10) kippt A/B/C je nach Genre. Ein Passiv ist in der Nachricht Stufe C (oft Pflicht), in der Reportage Stufe B. Meinung ist im Kommentar Stufe C (Wesensmerkmal der Form), in der Nachricht ein A-Register-Bruch. **Ohne Genre-Vorklassifikation ist jeder Eingriff Glücksspiel.**

## Inhalt
- Anwendungsbereich & Sub-Genres
- Methodische Grundprinzipien
- Erkennungs-Heuristiken vor dem Rewrite (Genre zuerst)
- Genre-Inversion / Stufe C – die Genre-Matrix (wichtigste Sektion)
- Konkretheits-Test (O-Ton/Szene/Zahl als Referent)
- Satzlängen-Heuristik (kein Detektor)
- Domänen-Tells JN1–JN10
- Single Biggest Tell
- Sub-Genre-/Verwundbarkeits-Tabelle
- Register- & Anrede-Regeln
- Safety-/Sorgfalts-Guardrail (importiert _shared-safety)
- 10 Vorher/Nachher-Paare
- Workflow
- Output-Format
- Quellen

> Hinweis: Die universelle A/B/C-Mechanik, die Stufe-C-Whitelist, die Über-Korrektur-Regel, der Verdachts-Score und die Register-Detection liegen in SKILL.md. Dieses Profil **erbt** sie und ergänzt nur die journalistischen Spezifika. Den „Persönlichkeit und Seele“-Block wendest du genre-abhängig an: In Kommentar/Glosse/Reportage ist Stimme erwünscht; in der Nachricht ist Stimmlosigkeit das Qualitätsziel – baue dort **keine** Meinung, keine Ich-Form, keine Modalpartikel ein.

---

## Anwendungsbereich & Sub-Genres

Das Profil deckt die klassischen journalistischen Darstellungsformen ab. Sie zerfallen in zwei Lager, und dieses Lager entscheidet fast alles:

**Informierende (tatsachenbetonte) Formen – Trennung von Nachricht und Meinung gilt:**
- **Nachricht / Meldung** – kürzeste Form, umgekehrte Pyramide, Lead mit W-Fragen, sachlich, wertungsfrei.
- **Bericht** – längere Nachricht mit Hintergrund, Chronologie, mehreren Quellen; weiterhin sachlich.
- **Gerichts-/Behörden-/Polizeibericht** – Sonderfall: Passiv und unbenannter Akteur sind hier oft bewusst und juristisch geboten (Unschuldsvermutung).

**Meinungs- und erzählende Formen – Stimme/Haltung/Szene sind das Handwerk:**
- **Reportage** – szenischer Einstieg, Präsens, Augenzeugen-Perspektive, sinnliche Details, O-Töne; tatsachenbasiert, aber subjektiv erzählt.
- **Feature** – themenzentrierte, erzählerische Hintergrundform; mischt Szene, Erklärung und Stimmen.
- **Kommentar / Leitartikel** – explizite Haltung, Ich/Wir erlaubt, Argument vor Balance.
- **Glosse** – kurze, pointierte, ironisch-zugespitzte Meinungsform; Pointe und Übertreibung sind Wesensmerkmal.

Mischformen (Nachrichten-Feature, Analyse) erbst du vom näheren Lager.

## Methodische Grundprinzipien

1. **Genre zuerst, dann alles andere.** Bestimme das Genre, bevor du eine einzige Konstruktion bewertest. Falsche Genre-Annahme erzeugt die schlimmste Über-Korrektur (z.B. ein legitimes Nachrichten-Passiv „aktivieren“ und damit einen Schuldigen erfinden).
2. **Trennung von Nachricht und Meinung.** In informierenden Formen ist Wertung ein Fehler (Pressekodex Ziffer 1, Journalistikon: Nachrichten „enthalten keine Wertungen“). In Meinungsformen ist sie Pflicht. Dieselbe Wertung ist also je Genre A oder C.
3. **Der Tell ist editorial, nicht lexikalisch.** Nicht eine Floskel verrät die KI, sondern dass kein Mensch im Text steckt: kein O-Ton, keine Szene, keine selbst recherchierte Zahl, keine Haltung. Das ist der Single Biggest Tell – siehe unten.
4. **Schneiders Regeln sind genre-gefiltert.** Verb vor Substantiv, Aktiv vor Passiv, kurze Sätze, Synonyme tilgen – das ist die Stoßrichtung in Nachricht und Reportage. Aber: kein Eingriff darf das genre-typische Passiv der sachlichen Nachricht zerstören oder Substanz erfinden. „Lebendiger machen“ rechtfertigt nie das Erfinden von Zitaten, Namen, Zahlen.
5. **Substanz ist eingefroren.** Zitate, Eigennamen, Funktionen, Zahlen, Orte, Daten, Quellenangaben, Bildunterschriften und KI-Bild-Kennzeichnungen werden nie still geglättet, gerundet, ergänzt oder gelöscht (importiert aus `_shared-safety.md`, flag-not-fix). Presserat (Sept. 2024): journalistische Sorgfaltspflicht gilt auch für KI-Inhalte.

---

## Erkennungs-Heuristiken vor dem Rewrite (Genre zuerst)

Klassifiziere in dieser Reihenfolge.

### Schritt 1 – Genre erkennen (aus Form-Signalen)

| Signal im Text | Deutet auf |
|---|---|
| Lead mit W-Fragen, Ort-Datum-Zeile, umgekehrte Pyramide, dritte Person, keine Wertung | **Nachricht / Bericht** |
| Passiv + unbenannter Tatverdächtiger, „mutmaßlich“, Aktenzeichen, „die Staatsanwaltschaft“ | **Gerichts-/Behördenbericht** (Passiv schützen!) |
| Szenischer Einstieg, Präsens, sinnliches Detail, Augenzeuge, O-Töne mitten im Fluss | **Reportage / Feature** |
| „Ich“/„wir“, explizite Wertung, Forderung, Zuspitzung, Frage an Leser | **Kommentar** |
| Kurz, ironisch, übertreibend, Pointe am Schluss | **Glosse** |

Wenn unklar (z.B. Nachrichten-Feature): den User fragen, **welche Form** der Text sein soll. Die Eingriffstiefe hängt davon ab.

### Schritt 2 – Härtegrad scannen (genre-unabhängige KI-Marker)

Drei oder mehr in einem Absatz = KI sehr wahrscheinlich, in **jedem** Genre:
- „In der heutigen schnelllebigen Zeit“ / „In einer Welt, in der“ / „wichtiger denn je“
- „spielt eine immer wichtigere/zentrale/entscheidende Rolle“
- „Es ist bemerkenswert/wichtig zu beachten, dass“
- „Experten sind sich einig“ / „Studien zeigen“ ohne Namen, Institut, Datum
- „Zudem … Darüber hinaus … Ferner“ als Absatzanfänge in Folge
- generischer Einstieg ohne W-Fragen, ohne Szene, ohne Zahl

### Schritt 3 – strukturelle Symmetrie prüfen (Verdachts-Score aus SKILL.md)

- alle Sätze fast gleich lang
- alle Absätze fast gleich lang
- keine einzige Modalpartikel im ganzen Text (in Kommentar/Reportage verdächtig, in der Nachricht normal)
- keine Ich-Perspektive trotz Kommentar-Form (verdächtig in einem Kommentar, korrekt in der Nachricht)

---

## Genre-Inversion / Stufe C – die Genre-Matrix (wichtigste Sektion)

Das ist der Kern des Profils. **Dieselbe Konstruktion, andere Stufe je Genre.** Lies die Spalte des erkannten Genres, bevor du eingreifst.

| Konstruktion | Nachricht / Bericht | Reportage / Feature | Kommentar / Glosse |
|---|---|---|---|
| **Passiv #13** | **C** – legitim, oft Pflicht („wurde festgenommen“, „ist verletzt worden“) | **B** – Aktiv belebt die Szene | **B** |
| **Funktionsverbgefüge #30** | **C** – Amts-/Gerichtston („Anzeige erstatten“, „in Gewahrsam nehmen“) | **B** – meist auflösbar | **B** |
| **Dritte Person, kein Ich** | **C** – Konvention | **C/B** – Augenzeugen-Ich teils legitim | – (Ich erlaubt) |
| **Ich / Meinung / Wertung** | **A-Tell** – Register-Bruch, Trennung Nachricht/Meinung verletzt | teils **C** (Augenzeugen-Wahrnehmung) | **C** – Pflicht der Form |
| **Pointe / Ironie / Zuspitzung** | **A-Tell** – fehl am Platz | **C** – Erzählmittel | **C** – Wesensmerkmal der Glosse |
| **Trikolon #10 / Rhythmus-Dreier** | **B** – meist Floskel | **C** – legitimer Rhythmus, wenn konkret | **C** – rhetorisches Mittel |
| **Modalpartikel (halt, eben, ja, doch)** | sparsam, eher nicht einbauen | **C** – in Szene/O-Ton legitim | **C** – Umgangston legitim |
| **Präsens / szenischer Einstieg** | **B** – Nachricht ist Präteritum-/Perfekt-lastig | **C** – Reportage-Konvention | je nach Stil |
| **Umgekehrte Pyramide (Wichtigstes zuerst)** | **C** – Pflicht | **B/A-Tell** – Reportage steigt szenisch ein, nicht mit dem Lead | – |

**„Kippt nach B, wenn …“-Trigger (die Schutzgrenzen):**

- **Nachrichten-Passiv kippt nach B nur,** wenn der Akteur im Text bereits zweifelsfrei benannt ist UND keine Unschuldsvermutung/keine Quellenschonung dagegensteht. „Der Stadtrat beschloss …“ statt „Es wurde beschlossen …“ ist erlaubt. Aber „Der Tatverdächtige wurde festgenommen“ **nicht** zu „Die Polizei nahm den Täter fest“ machen – das erfände einen Schuldigen und verletzt die Unschuldsvermutung. Im Zweifel: Passiv stehen lassen.
- **Reportage-Aktivierung kippt zurück nach C,** wenn der Akteur unbekannt oder bewusst anonym ist (Opferschutz). Auch in der Reportage gilt: kein erfundener Handelnder.
- **Kommentar-Meinung kippt nach A,** wenn der Text als Nachricht/Bericht ausgewiesen ist (Aufmacher, Ressort „Lokales“, Ort-Datum-Zeile). Meinung gehört nicht in den Nachrichtenteil.
- **Glossen-Pointe kippt nach A,** wenn sie in einer informierenden Form auftaucht (z.B. ein ironischer Schluss-Gag unter einer Unfallmeldung).
- **Trikolon kippt nach B,** wenn die drei Glieder synonym-aufgefüllt und referentlos sind („eine moderne, zukunftsweisende und innovative Lösung“) – das ist auch in der Reportage Slop, nicht Rhythmus.

---

## Konkretheits-Test (O-Ton / Szene / Zahl als Referent)

Übertragung des werblichen Konkretheits-Tests auf den Journalismus: Ein Stilmittel ist legitim, **wenn ein recherchierter Referent dranhängt** – ein O-Ton mit Namen, eine Szene mit Ort und Uhrzeit, eine Zahl mit Quelle. Fehlt der Referent und der Text bleibt auf Allgemeinplatz-Niveau, ist es Slop.

- Eine Wertung im Kommentar ist legitim, **wenn** ein Argument oder Beleg folgt – nicht, wenn sie nur dekorativ ist.
- Ein szenischer Einstieg in der Reportage ist legitim, **wenn** die Szene konkret ist (Person, Ort, Sinneseindruck) – nicht, wenn sie abstrakt bleibt („Die Stimmung lässt sich als facettenreich beschreiben“).
- Ein Trikolon ist legitim, **wenn** die drei Glieder verschiedene konkrete Dinge benennen – nicht, wenn es ein Synonym-Triplett ist.

„Es ist Journalismus“ ist kein Freibrief, den Allgemeinplatz zu behalten. Die Frage ist immer: Steckt hier eigene Recherche drin, oder könnte das von jedem über alles geschrieben sein?

---

## Satzlängen-Heuristik (kein Detektor, keine Pflicht)

Aus dem Hamburger Verständlichkeitsmodell (Langer/Schulz von Thun/Tausch) und der Schneider-Tradition: Ein einfacher, gut verständlicher Satz hat **etwa 9–13 Wörter**. Nachrichten tendieren zum Knappen, Reportagen dürfen variieren.

**Aber:** Das ist eine weiche Orientierung, **niemals** eine Zieltrimmung. Wenn du jeden Satz auf eine Zielzahl bringst, erzeugst du selbst einen Tell – **gleichförmige Satzlänge ist ein +2-Signal im Verdachts-Score (SKILL.md).** Variiere Satzlängen bewusst: kurze knappe Sätze, und ab und zu einer, der mehr Luft braucht. Trimme nie auf Uniformität.

---

## Domänen-spezifische KI-Tells (JN1–JN10)

### JN1 – Generischer Einstieg statt Lead/W-Fragen (Nachricht/Bericht)

**Erkennung:** Die Nachricht beginnt mit einem Bedeutungs-Allgemeinplatz statt mit den W-Fragen (Wer? Was? Wann? Wo? evtl. Wie/Warum?). Kein Lead, keine umgekehrte Pyramide.

**Vorher:** „In der heutigen schnelllebigen Zeit spielt das Thema Verkehrssicherheit eine immer wichtigere Rolle. Auch in Augsburg ist dies ein zentrales Anliegen, das nicht zu unterschätzen ist.“

**Nachher:** „Bei einem Unfall an der Friedberger Straße in Augsburg sind am Montagabend zwei Menschen verletzt worden. Die Polizei sperrte die Kreuzung für drei Stunden.“

### JN2 – Fehlendes Erfahrungswissen / kein O-Ton (Single Biggest Tell)

**Erkennung:** Der Text enthält keine selbst recherchierte Substanz – kein wörtliches Zitat mit Namen, keine konkrete Szene, keine eigene Zahl, keine Haltung. Er „könnte von jedem sein“.

**Aktion:** **Markieren und nachfragen**, nicht erfinden. „Hier fehlt eigene Recherche: ein O-Ton, eine konkrete Szene oder eine belegte Zahl würde den Text tragen.“ Niemals ein Zitat oder eine Quelle erfinden, um den Text „lebendiger“ zu machen.

### JN3 – Meinung im Nachrichtentext (Register-Bruch, A-Tell)

**Erkennung:** Wertende Adjektive und Bewertungen in einer als Nachricht/Bericht ausgewiesenen Form („eine wegweisende Entscheidung“, „erfreulicherweise“, „endlich“).

**Vorher (Nachricht):** „Die Stadtverwaltung hat eine wegweisende und vielversprechende Entscheidung getroffen, über die sich die Bürger freuen dürfen.“

**Nachher (Nachricht):** „Der Stadtrat hat am Dienstag die Sperrung der Innenstadt für Autos ab Januar beschlossen. 28 Mitglieder stimmten dafür, 11 dagegen.“

### JN4 – Weggebalancierter Kommentar ohne Haltung

**Erkennung:** Ein Kommentar, der jede Position relativiert und keine Haltung bezieht („Einerseits … andererseits … letztlich bleibt es eine Abwägung“). KI weicht der Festlegung aus.

**Vorher (Kommentar):** „Einerseits gibt es gute Argumente für die Maßnahme, andererseits auch dagegen. Letztlich bleibt es eine vielschichtige Abwägung, die jeder für sich treffen muss.“

**Nachher (Kommentar):** „Die Maßnahme ist halbherzig. Wer Tempo 30 fordert und dann nur drei Schilder aufstellt, meint es nicht ernst.“

### JN5 – Bedeutungs-Inflation

**Erkennung:** „spielt eine entscheidende/wichtige Rolle“, „ist von zentraler Bedeutung“, „nicht zu unterschätzen“, „wichtiger denn je“. In jedem Genre Slop.

**Aktion:** Streichen und durch die konkrete Information ersetzen, die den Satz überhaupt erst rechtfertigt.

### JN6 – Szenenloser Reportage-Einstieg

**Erkennung:** Eine Reportage steigt abstrakt statt szenisch ein. Kein Mensch, kein Ort, kein Sinneseindruck.

**Vorher (Reportage):** „Die Situation auf dem Wochenmarkt lässt sich als facettenreich und vielschichtig beschreiben.“

**Nachher (Reportage):** „Kurz vor sieben schiebt Maria Huber ihren Karren über das nasse Kopfsteinpflaster. Der Kaffee dampft, die ersten Kisten Rosenkohl stehen schon.“

### JN7 – Konnektor-Monokultur

**Erkennung:** „Zudem“, „Darüber hinaus“, „Ferner“, „Des Weiteren“ als Absatzanfänge in Folge. KI reiht statt zu erzählen.

**Aktion:** Variieren oder weglassen, wenn der inhaltliche Anschluss klar ist. In der Nachricht trägt die Pyramiden-Logik den Übergang, kein Konnektor.

### JN8 – Pseudo-Quelle „Experten zufolge“ ohne Namen

**Erkennung:** „Experten sind sich einig“, „Studien zeigen“, „Beobachter gehen davon aus“ ohne Name, Institut, Datum, Fundstelle. Vage Attribution (Weasel Words).

**Aktion:** **Markieren, nicht erfinden.** „Quelle benennen oder Aussage streichen.“ Keinen erfundenen Experten und keine erfundene Studie einsetzen. Siehe Safety-Guardrail.

### JN9 – Title-Case-/Markdown-Reste aus dem Chat

**Erkennung:** „Die Neue Regelung Im Überblick“ (englisches Title Case), `**fett**`-Sternchen, Inline-Header, Bullet-Listen mitten in einem Fließtext-Genre.

**Aktion:** Deutsche Groß-/Kleinschreibung in Überschriften (nur erstes Wort und Substantive groß), Markdown-Reste entfernen, Listen in journalistischen Fließtext überführen.

### JN10 – Erfundenes / ungekennzeichnetes KI-Bild

**Erkennung:** Eine Bildunterschrift oder ein Bildverweis ohne Quelle/Fotograf:in, oder ein als real präsentiertes KI-Bild.

**Aktion:** **Markieren, nicht still ändern.** Presserat (Sept. 2024): KI-generierte Bilder müssen als Symbolbild gekennzeichnet werden. Hinweis im Output: „Bildherkunft prüfen; falls KI-generiert, als Symbolbild kennzeichnen.“

---

## Single Biggest Tell

Der verräterischste Marker im Journalismus ist **editorial, nicht lexikalisch**: der recherche- und erfahrungsfreie, austauschbare Allgemeinplatz. Nicht eine einzelne Floskel entlarvt die KI, sondern dass **kein Mensch im Text steckt** – kein O-Ton mit Namen, keine konkrete Szene, keine selbst recherchierte Zahl, keine Haltung. Das verifizierte Redaktions-Urteil lautet (deutsch-werkstatt.de): „Was sie stört, sind Texte ohne eigene Gedanken … ohne Haltung, ohne Erfahrung, ohne Substanz“ und „Das könnte von jedem sein. Meine Erfahrung kommt darin nicht vor.“ Ein technisch sauberer Text, der über alles und nichts schreibt, ist verdächtiger als ein paar Floskeln in einem Text mit echten O-Tönen. **Das Profil kann diese Substanz nicht selbst herstellen** – es markiert die Leere und fragt nach, statt sie mit erfundener Recherche zu füllen.

---

## Sub-Genre-/Verwundbarkeits-Tabelle (Eingriffstiefe)

| Genre | KI-Verwundbarkeit | Strategie |
|---|---|---|
| Nachricht / Meldung | hoch | Lead/W-Fragen herstellen, Bedeutungs-Inflation raus; Passiv & Drittperson schützen; **keine** Meinung/Modalpartikel/Seele einbauen |
| Bericht | hoch | wie Nachricht, plus Konnektor-Monokultur auflösen; Quellen markieren statt erfinden |
| Gerichts-/Behördenbericht | mittel | **Passiv und unbenannten Akteur schützen** (Unschuldsvermutung); Aktenzeichen/Namen einfrieren; minimal eingreifen |
| Reportage | mittel | szenischen Einstieg verlangen, Aktiv/Präsens stärken; O-Ton markieren, nicht erfinden; Trikolon-Rhythmus zulassen |
| Feature | mittel | wie Reportage; Erklär-Floskeln raus, Stimmen schützen |
| Kommentar | mittel-hoch | Haltung verlangen (weggebalancierte Abwägung ist der Tell); Ich/Meinung schützen; keine Substanz erfinden |
| Glosse | niedrig-mittel | Pointe/Ironie/Übertreibung schützen; nur generische Floskeln raus, Witz nicht glattbügeln |

---

## Register- & Anrede-Regeln

- **Default Nachricht/Bericht/Reportage/Feature:** dritte Person, keine direkte Leseransprache, kein Du/Sie an den Leser.
- **Kommentar/Glosse:** „Ich“/„wir“ erlaubt; eine rhetorische Anrede an den Leser möglich, wenn das Blatt-Register es zulässt.
- **Zitierte Personen:** Die Anrede *innerhalb* eines O-Tons (Du/Sie) gehört der zitierten Person und wird **nie** geändert (Frozen, siehe Safety).
- **Nie das Genre-Register brechen:** keine Marketing-Euphorie in die Nachricht, keine Behörden-Steifheit in die Reportage, keine neutrale Berichtsprosa in den Kommentar.

---

## Safety-/Sorgfalts-Guardrail (importiert _shared-safety)

Dieses Profil importiert `references/profiles/_shared-safety.md` (Eiserne Regel 0 + 0b, Token-DIFF, Marker-Syntax) in der **abgeschwächten flag-not-fix-Variante**. Die Substanz-Liste steht im Output **vor** der humanisierten Fassung.

**Eiserne Regel 0 für Journalismus:** Dieser Skill glättet Stil. Er recherchiert nicht, prüft keine Fakten und ersetzt keine redaktionelle Sorgfalt. Presserat (Pressemitteilung Sept. 2024): Pressekodex und journalistische Sorgfaltspflicht gelten auch für KI-generierte Inhalte; eine Kennzeichnungspflicht für KI-Texte besteht nicht, **aber KI-generierte Bilder müssen als Symbolbild gekennzeichnet werden.**

**Frozen-Token-Klassen für diese Domäne:**

| Domäne | Frozen-Token-Klassen |
|---|---|
| **journalismus** | wörtliche Zitate (O-Töne); Eigennamen; Funktionen/Titel; Zahlen, Statistiken, Quoten; Orte; Daten und Uhrzeiten; Quellen-/Agenturangaben; Ort-Datum-Zeile; Aktenzeichen; Bildunterschriften und KI-Bild-/Symbolbild-Kennzeichnung |

**Mechanismus (Token-DIFF, flag-not-fix):**
1. Vor dem Umschreiben alle Frozen-Tokens extrahieren und auflisten.
2. Nach dem Umschreiben prüfen: Steht jedes Token unverändert (Wert, Schreibung, Reihenfolge wo bedeutungstragend) noch im Text?
3. Fehlt/verändert/neu-erfunden → mit der einheitlichen Syntax markieren: `⚠[FROZEN: <Originaltoken> – gegen Quelle/Akte prüfen]`.
4. Ein zweifelhaftes Zitat oder eine vage Quelle **niemals** durch ein „plausibles echtes“ ersetzen. Lieber markieren als Korrektheit vortäuschen.

**Besonders kritisch im Journalismus:**
- Zitate nie glätten, kürzen oder „verbessern“ – ein O-Ton ist wörtlich (Pressekodex Ziffer 2).
- Den unbenannten Tatverdächtigen nie benennen oder das Passiv „aktivieren“ (Unschuldsvermutung, Ziffer 13).
- Keine Zahl runden, keine Datums-/Ortsangabe „plausibel“ anpassen.

---

## Vorher/Nachher-Paare

### Paar 1: Nachrichten-Einstieg (JN1, JN5)

**Vorher:** „In der heutigen schnelllebigen Zeit spielt das Thema Verkehrssicherheit eine immer wichtigere Rolle. Auch in Augsburg ist dies ein zentrales Anliegen, das nicht zu unterschätzen ist.“

**Nachher:** „Bei einem Unfall an der Friedberger Straße in Augsburg sind am Montagabend zwei Menschen verletzt worden. Die Polizei sperrte die Kreuzung für drei Stunden.“

*(C-Schutz: „sind … verletzt worden“ bleibt Passiv – in der Nachricht legitim, weil der Verursacher noch ungeklärt ist. NICHT zu „Ein Autofahrer verletzte …“ aktivieren, das erfände einen Schuldigen.)*

### Paar 2: Gerichtsbericht – Passiv und Anonymität schützen (Über-Korrektur-Falle)

**Original (korrekt, nicht anfassen):** „Der 34-jährige Tatverdächtige wurde am Mittwoch festgenommen. Ihm wird vorgeworfen, mehrere Fahrräder entwendet zu haben. Die Ermittlungen dauern an.“

**Falsch (Über-Korrektur):** „Die Polizei nahm den Fahrraddieb fest.“ → erfindet Schuld, verletzt Unschuldsvermutung.

*Richtig ist: nichts ändern. Passiv und „mutmaßlich/Tatverdächtiger“ sind hier Stufe C.*

### Paar 3: Nachricht – Meinung raus (JN3)

**Vorher (Nachricht):** „Die Stadtverwaltung hat eine wegweisende und vielversprechende Entscheidung getroffen, über die sich die Bürgerinnen und Bürger freuen dürfen.“

**Nachher (Nachricht):** „Der Stadtrat hat am Dienstag beschlossen, die Innenstadt ab Januar für Autos zu sperren. 28 Mitglieder stimmten dafür, 11 dagegen.“

### Paar 4: Reportage-Einstieg (JN6)

**Vorher (Reportage):** „Die Situation auf dem Wochenmarkt lässt sich als facettenreich und vielschichtig beschreiben.“

**Nachher (Reportage):** „Kurz vor sieben schiebt Maria Huber ihren Karren über das nasse Kopfsteinpflaster. Der Kaffee dampft, die ersten Kisten Rosenkohl stehen schon.“

### Paar 5: Kommentar – Haltung statt Balance (JN4)

**Vorher (Kommentar):** „Einerseits gibt es Argumente für die Maßnahme, andererseits dagegen. Letztlich bleibt es eine vielschichtige Abwägung.“

**Nachher (Kommentar):** „Die Maßnahme ist halbherzig. Wer Tempo 30 fordert und dann nur drei Schilder aufstellt, meint es nicht ernst.“

*(Hier sind Ich/Meinung/Modalpartikel Stufe C – im Kommentar legitim, in der Nachricht ein A-Tell.)*

### Paar 6: Vage Quelle (JN8) – markieren statt erfinden

**Vorher:** „Experten sind sich einig, dass die neue Regelung einen echten Wendepunkt darstellt.“

**Nachher:** „⚠ Quelle benennen oder Aussage streichen: ‚Experten sind sich einig' ohne Name/Institut/Datum ist keine Attribution.“ *(Kein erfundener Experte, keine erfundene Studie.)*

### Paar 7: Konnektor-Monokultur (JN7)

**Vorher:** „Zudem wurde der Etat erhöht. Darüber hinaus soll ein Radweg entstehen. Ferner ist ein Bürgerdialog geplant.“

**Nachher:** „Der Etat steigt um 1,2 Millionen Euro. Geplant sind außerdem ein Radweg entlang der Hauptstraße und ein Bürgerdialog im März.“

### Paar 8: Reportage – Aktiv belebt, aber Akteur nicht erfinden

**Vorher (Reportage):** „Das Brot wird aus dem Ofen genommen und auf den Tresen gelegt.“

**Nachher (Reportage):** „Der Bäcker zieht das Brot aus dem Ofen und legt es auf den Tresen.“ *(Aktivierung nur, weil der Akteur in der Szene sichtbar und benannt ist – in der Reportage Stufe B.)*

### Paar 9: Glosse – Pointe schützen (Über-Korrektur-Falle)

**Original (korrekt, nicht glätten):** „Die Stadt baut also einen Kreisverkehr, um den Verkehr zu beruhigen. Demnächst pflastern sie wohl die Schlaglöcher zu, damit niemand mehr stolpert.“

*Die Ironie und die Zuspitzung sind das Wesensmerkmal der Glosse (Stufe C). Nicht in eine sachliche Aussage „korrigieren“.*

### Paar 10: Zitat einfrieren (Safety)

**Vorher (KI hat das Zitat geglättet):** „Die Bürgermeisterin sagte, man werde alles daransetzen, die Situation umfassend und ganzheitlich zu verbessern.“

**Nachher:** O-Ton wörtlich aus der Quelle übernehmen und markieren: „⚠[FROZEN: wörtliches Zitat – gegen Aufnahme/Protokoll prüfen]. Zitate werden nicht umformuliert; falls kein O-Ton vorliegt, indirekte Rede mit Konjunktiv I kennzeichnen.“

---

## Workflow für das Profil

1. **Genre erkennen** (Nachricht / Bericht / Gerichtsbericht / Reportage / Feature / Kommentar / Glosse). Bei Unklarheit fragen. Ohne diese Info kein zuverlässiger Eingriff.
2. **Substanz-Liste erstellen** (Safety): alle Frozen-Tokens (Zitate, Namen, Zahlen, Orte, Daten, Quellen, Bild) extrahieren, bevor du irgendetwas änderst.
3. **Härtegrad scannen** (genre-unabhängige KI-Marker) und Verdachts-Score bilden.
4. **Genre-Matrix anwenden:** jede Konstruktion in der Spalte des erkannten Genres bewerten. Stufe-C-Konstruktionen des Genres schützen.
5. **Stufe-A-Tells entfernen** (generischer Einstieg, Meinung in der Nachricht, Bedeutungs-Inflation, Chatbot-/Markdown-Reste).
6. **Stufe-B nur bei Dichte** ersetzen.
7. **Single Biggest Tell prüfen:** Fehlt Erfahrungswissen/O-Ton/Szene/Zahl? → markieren und nachfragen, **nicht erfinden**.
8. **Token-DIFF:** Steht jedes Frozen-Token unverändert noch im Text? Fehlend/verändert/neu → markieren.
9. **Seele genre-abhängig:** in Kommentar/Glosse/Reportage Stimme/Modalpartikel zulassen; in der Nachricht **nicht** einbauen.
10. **Self-Audit:** Was klingt noch nach KI? Wurde ein Genre-Register gebrochen? Wurde ein Akteur erfunden?

## Output-Format für das Journalismus-Profil

Liefere:
1. **Substanz-/Verifikationsliste** (zuerst): alle Frozen-Tokens unverändert, mit „gegen Quelle/Recherche prüfen“, plus etwaige ⚠-Markierungen.
2. **Erkanntes Genre** und Verdachts-Score-Band.
3. **Erste humanisierte Fassung** (genre-konform).
4. **„Was klingt hier noch verräterisch KI-generiert?“** – kurze Bullet-Liste, inklusive: Fehlt eigene Recherche/O-Ton/Szene?
5. **Genre-Schutz-Hinweis:** Welche Konstruktionen wurden bewusst NICHT geändert (z.B. Nachrichten-Passiv, Glossen-Pointe)?
6. **Finale Fassung** nach Audit.
7. Klarstellung: Stil-Überarbeitung, keine redaktionelle Faktenprüfung; Substanz und Bildkennzeichnung verantwortet die Redaktion.

---

## Quellen für das Journalismus-Profil

### Schreibtradition / Plain-Style
- Correctiv (in eigener Sache, 13.05.2024): „Wie wir Wolf Schneider klonten“. https://correctiv.org/in-eigener-sache/2024/05/13/wie-wir-wolf-schneider-klonten/ – belegt die Wolf-Schneider-KI (WSKI): ~50 codierte Schneider-Regeln, 13 Genres, ~110.000 redigierte Texte; Regeln u.a. „Mit Silben geizen, Synonyme tilgen, Nominalkonstruktionen zerschlagen“, Passiv/Infinitiv vermeiden. (verifiziert)
- Reporterfabrik / Correctiv: Wolf-Schneider-KI (WSKI) Editor und Projektseite. https://wski.reporterfabrik.org/ – lebende Quelle für die Schneider-/Reporterfabrik-Regeln und die 13-Genre-Logik. (Konfidenz: likely; einzelne Unterseiten teils nicht erreichbar.)

### Genre-Lehre / Darstellungsformen
- Journalistikon (Hrsg. Horst Pöttker, Herbert von Halem Verlag), Einträge „Nachricht“ und „Lead“. https://journalistikon.de/nachricht/ – zitierfähig für umgekehrte Pyramide, Lead mit W-Fragen (Wer? Wann? Wo? Was? evtl. Wie?), „enthalten keine Wertungen“ (Trennung Nachricht/Meinung). (verifiziert)
- Wikipedia DE: „Prinzip der umgekehrten Pyramide“. https://de.wikipedia.org/wiki/Prinzip_der_umgekehrten_Pyramide – Pyramide gilt für Nachricht/Bericht, nicht für Reportage/Feature/Glosse (szenischer Einstieg); begründet, warum dieselbe Struktur je Genre A/B/C kippt. (verifiziert)
- Wikipedia DE: „Journalistische Darstellungsform“. (verifiziert)

### Single Biggest Tell (Redaktions-Objektion)
- Deutsch-Werkstatt: „KI-Texte: Was Redaktionen wirklich stört“. https://deutsch-werkstatt.de/ki-texte/ – verbatim verifiziert: „Texte ohne eigene Gedanken … ohne Haltung, ohne Erfahrung, ohne Substanz“ und „Das könnte von jedem sein. Meine Erfahrung kommt darin nicht vor.“ (verifiziert)

### Verständlichkeit (Satzlängen-Heuristik)
- Wortliga / Deutsch-Werkstatt: Hamburger Verständlichkeitsmodell (Langer/Schulz von Thun/Tausch). https://wortliga.de/glossar/hamburger-verstaendlichkeitsmodell/ – einfacher Satz ~9–13 Wörter, vier Dimensionen; im Profil nur weiche Orientierung, keine Zieltrimmung. (verifiziert)

### Ethik / Sorgfalt / KI
- Deutscher Presserat (Pressemitteilung, September 2024): „Redaktionen auch für KI-generierte Inhalte ethisch verantwortlich“. https://www.presserat.de/presse-nachrichten-details/redaktionen-auch-fuer-ki-generierte-inhalte-ethisch-verantwortlich.html – Pressekodex/Sorgfaltspflicht gelten auch für KI-Inhalte; keine Kennzeichnungspflicht für KI-Texte, aber KI-Bilder müssen als Symbolbild gekennzeichnet werden. (verifiziert)
- Pressekodex (Deutscher Presserat): Ziffer 1 (Wahrhaftigkeit/Sachgerechtigkeit), Ziffer 2 (Sorgfalt), Ziffer 13 (Unschuldsvermutung). https://www.presserat.de/pressekodex.html

### Skill-intern
- `references/profiles/_shared-safety.md` (importiert): Eiserne Regel 0/0b, Token-DIFF, Marker-Syntax ⚠[FROZEN: …].
- `references/profiles/academic.md`: Halluzinations-/vage-Quellen-Logik (wiederverwendet für JN8/JN2).
