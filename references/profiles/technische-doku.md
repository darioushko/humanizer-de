# Technische-Doku-Profil für humanizer-de

Erweitert den humanizer-de-Hauptskill um genre-sensitive Logik für deutsche Technische Dokumentation: Bedienungsanleitungen, Schritt-für-Schritt-Anleitungen, Sicherheitshinweise, Software-UI-Hilfe und API-Doku-Prosa (die erklärenden Fließtexte um Code-Blöcke herum, nicht der Code selbst).

**Aufruf:** `/humanizer-de technische-doku [Text]`

> Dieses Profil ist die schärfste **Inversion** im ganzen Skill. Der nackte Skill würde gleichförmige, wortgleiche Imperativ-Schrittfolgen als „roboterhaft“ flaggen und „Seele“ einbauen wollen – in der Technischen Doku ist genau diese Gleichförmigkeit das Qualitätsziel. Und Muster #11 (Synonym-Cycling) wird **komplett umgekehrt**: Variation der Benennung ist hier kein Stilmittel, sondern ein Fehler. Der Skill darf „Schaltfläche → Button → Knopf“ nicht streuen, sondern muss divergierende Benennungen **markieren und auf einen Term vereinheitlichen**.

## Inhalt
- Architektur-Override (Seele AUS, Modalpartikel AUS, #11 invertiert)
- Anwendungsbereich & Sub-Genres
- Methodische Grundprinzipien (tekom-Nutzenziele)
- Erkennungs-Heuristiken vor dem Rewrite
- Genre-Inversion / Stufe C (tekom-konform, echte Regel-IDs)
- Domänen-Tells TD1–TD9
- Single Biggest Tell
- Sub-Genre-Verwundbarkeitstabelle
- Register- & Anrede-Regeln (Sie/Imperativ-Infinitiv)
- Safety-Hinweis (Sicherheitshinweise, Frozen-Werte)
- 12 Vorher/Nachher-Paare
- Workflow
- Output-Format
- Eval-Fixtures
- Quellen

> Hinweis: Die universelle A/B/C-Mechanik, die Stufe-C-Whitelist, die Über-Korrektur-Regel, der Verdachts-Score und die Register-Detection liegen in SKILL.md. Dieses Profil **erbt** sie und überschreibt nur dort, wo die Technische Doku ein Grundaxiom umkehrt.

---

## Architektur-Override

Dieses Profil nutzt den „Profil-Override (Architektur-Hook)“ aus SKILL.md, wie `leichte-einfache-sprache`. Es schaltet zwei universelle Bausteine ausdrücklich ab und invertiert ein Muster und ein Verdachts-Score-Signal.

- **„Seele“ AUS** (Ablauf-Schritt 6 + Abschnitt PERSÖNLICHKEIT UND SEELE in SKILL.md): keine Meinung, keine Ich-Form, keine Tangenten, kein Humor. Eine Anleitung soll anweisen, nicht erzählen. Wer hier „Stimme“ einbaut, baut einen neuen Fehler ein.
- **Modalpartikel AUS:** „halt, eben, ja, doch, mal, schon, eh, eigentlich“ werden hier NICHT eingebaut und – wo vorhanden – als Umgangssprache markiert (tekom L 109). „Drücken Sie einfach mal kurz auf OK“ → „Auf OK klicken.“
- **#11 Synonym-Cycling INVERTIERT:** In der Technischen Doku ist Variation der Benennung ein FEHLER (tekom B 301). Statt zu variieren, vereinheitlichst du. Der universelle „Variatio schützen“-Reflex ist hier abgeschaltet.
- **Verdachts-Score-Signale neutralisiert:** Die strukturellen +2-Signale „Sätze fast gleich lang“ und „keine einzige Modalpartikel“ geben in diesem Profil **0 Punkte**. Gleichförmige, partikellose Sätze sind hier korrekt. Was im Score zählt, sind die Anti-Slop-Treffer (Werbe-Adjektive, Floskeln, Em-Dash, Emojis, Marketing-Einstieg) und inkonsistente Benennungen.

Was bleibt aktiv: die universellen Anti-Floskel- und Anti-Werbe-Tells (#1, #4, #7), Em-Dash (#14), Emojis (#18), Chatbot-Artefakte (#20), deutsche Typografie (#19). Sie decken sich eins zu eins mit den tekom-Regeln (siehe unten).

---

## Anwendungsbereich & Sub-Genres

- **Bedienungsanleitung / Benutzerhandbuch** – durchgehender erklärender Text plus nummerierte Handlungsanweisungen.
- **Schritt-für-Schritt-Anleitung / How-to / Tutorial** – nummerierte Imperativ-Schritte, ein Schritt = eine Handlung.
- **Sicherheitshinweis / Warnhinweis** – strukturiert nach Signalwort (GEFAHR / WARNUNG / VORSICHT / ACHTUNG / HINWEIS), Art und Quelle der Gefahr, Folgen, Vermeidung.
- **Software-UI-Hilfe / In-App-Hilfe / Tooltips** – kurze Anweisungen mit Bedienelement-Benennungen.
- **API-Doku-Prosa** – die erklärenden Sätze um Code-Beispiele herum („Diese Methode gibt … zurück“), NICHT der Code, NICHT die Parameter-Tabellen.

**Nicht hier:** Marketing-One-Pager mit Feature-Liste und CTA → `marketing` (dort sind Imperativ + Bullet legitimes Handwerk). How-to-Blogposts mit Erlebnis-Ton → eher `marketing`/`journalismus`. Die Grenze ist die **Kombination**: nummerierte Imperativ-Schritte + Bedienelement-Benennungen + KEIN CTA/Preis → technische-doku.

---

## Methodische Grundprinzipien

Verankert in der tekom-Leitlinie „Regelbasiertes Schreiben – Deutsch für die Technische Kommunikation“ (2., erweiterte Auflage 2013, tcworld GmbH, ISBN 978-3-9814055-9-0). Die drei Nutzenziele nennt das Vorwort wörtlich.

### Prinzip 1: Die drei Nutzenziele (tekom-Vorwort, verbatim)

1. **Verständlichkeit** – die Leserin findet, versteht und befolgt die Anweisung ohne Umweg.
2. **Wiederverwendung** – Sätze und Module sollen unverändert in anderen Kontexten (andere Produkte, andere Sprachen, Übersetzungsspeicher) wiederverwendbar sein.
3. **Konsistenz** – gleiche Sachverhalte gleich benennen und gleich bauen.

Alle drei Ziele belohnen Gleichförmigkeit und Wiederholung. Genau das, was der nackte Humanizer „aufbrechen“ möchte.

### Prinzip 2: Wiederholung ist hier Qualität, nicht Schwäche

Der universelle Skill wertet wortgleiche Wiederholung als Verarmung. In der Technischen Doku ist sie Voraussetzung für Übersetzbarkeit und Wiederverwendung. Eine Benennung, die in Kapitel 2 „Schaltfläche Speichern“ heißt, muss in Kapitel 7 wieder „Schaltfläche Speichern“ heißen – nicht „Speicher-Button“, nicht „der Speichern-Knopf“.

### Prinzip 3: Konsistenz schlägt Variation (Inversion von #11)

tekom B 301: „Benennungen von Bedien-, Anzeige- und Oberflächenelementen konsistent verwenden“. Findet das Profil zwei oder mehr Benennungen für dasselbe Element, ist das ein Fehler. Es vereinheitlicht auf einen Term und vermerkt das im Output – es streut nicht.

### Prinzip 4: Anweisung statt Erlebnis

Der gefährlichste KI-Tell hier ist nicht der Floskelsatz, sondern das Werbe-/Erlebnis-Adjektiv anstelle eines Handlungsschritts. „Erleben Sie die intuitive Bedienung“ sagt der Leserin nicht, was sie tun soll. Die Anti-Werbe-Tells des Hauptskills bleiben darum voll aktiv und decken sich mit tekom L 105 / L 112.

### Prinzip 5: Genau statt vage

tekom L 101 (keine ungenauen Verben) und L 102 (keine ungenauen Angaben): „verwalten“, „handhaben“, „bearbeiten“ werden durch die konkrete Aktion ersetzt („löschen“, „speichern“, „umbenennen“), „nach kurzer Zeit“ durch einen Wert, sofern er im Original steht (sonst markieren, nicht erfinden – siehe Safety).

---

## Erkennungs-Heuristiken vor dem Rewrite

Klassifiziere den Text, bevor du eingreifst.

### Sub-Genre erkennen

- **Sicherheitshinweis?** Signalwort vorhanden oder erforderlich? Dann gilt der Safety-Hinweis unten (Werte sind frozen, Struktur ist Pflicht).
- **Nummerierte Anleitung?** Dann sind Parallelstruktur und Imperativ-Konsistenz das Ziel (S 506b, S 510). Gleichförmigkeit NICHT anfassen.
- **Erklärender Fließtext / API-Prosa?** Dann greifen die Anti-Slop-Tells am stärksten, aber die Konsistenz-Prüfung bleibt.

### Konsistenz-Scan (Pflicht, vor jedem anderen Eingriff)

Sammle alle Benennungen für Bedien- und Oberflächenelemente. Tauchen für dasselbe Element mehrere Wörter auf (Button / Schaltfläche / Knopf; Reiter / Tab / Registerkarte; Häkchen / Checkbox / Kontrollkästchen), liegt ein B-301-Verstoß vor. Notiere die Varianten – du vereinheitlichst sie später auf einen Term.

### Anweisungs-vs-Werbe-Scan

Markiere jeden Satz, der ein Erlebnis verspricht statt eine Handlung zu benennen („entdecken Sie“, „erleben Sie“, „tauchen Sie ein“, „intuitiv“, „nahtlos“, „revolutionär“). In einer Anleitung sind das Stufe-A-Fehler.

---

## Genre-Inversion / Stufe C – tekom-konform, NICHT flaggen

Dies ist die wichtigste Sektion. Die folgenden Konstruktionen sind in der Technischen Doku LEGITIM und dürfen nicht als KI-Tell behandelt werden. Jeder Eintrag nennt die echte tekom-Regel-ID aus der verifizierten Leseprobe und die Bedingung, unter der er doch nach B kippt.

> Quellen-Caveat: Die Regel-IDs und Regel-Titel stammen aus dem öffentlichen **Inhaltsverzeichnis** der tekom-Leseprobe. Der Regel-Volltext ist kostenpflichtig und liegt mir nicht vor. Ich zitiere darum nur Regelnummer und Regeltitel, keinen Regel-Wortlaut darüber hinaus.

### C1 – Wortgleiche Benennungen (Inversion von #11)

**tekom B 301 – „Benennungen von Bedien-, Anzeige- und Oberflächenelementen konsistent verwenden“.**

Dieselbe Benennung in jedem Vorkommen ist Pflicht, kein Synonym-Mangel. Der universelle „Variatio schützen / Synonym-Cycling auflösen“-Reflex ist hier abgeschaltet.

*Kippt nie nach B.* Im Gegenteil: Variation der Benennung ist der Fehler, den dieses Profil aktiv markiert und behebt.

### C2 – Imperativ und imperativischer Infinitiv

**tekom S 506a – „Direkte Anrede“ / S 506b – „Anweisungen als imperativischen Infinitiv formulieren“.**

Beide Anweisungsformen sind legitim: die direkte Sie-Anrede („Klicken Sie auf OK“) und der imperativische Infinitiv („Auf OK klicken“). Welche Form ein Dokument wählt, ist eine Stilentscheidung des Hauses – sie muss nur konsistent sein.

*Kippt nach B nur,* wenn beide Formen im selben Dokument gemischt auftreten (dann auf eine Form vereinheitlichen).

### C3 – Einheitliche Parallelstruktur der Schritte

**tekom S 510 – „Einheitliche Satzmuster verwenden“.**

Gleichförmig gebaute, nummerierte Schritte („1. … 2. … 3. …“, jeder mit Verb am Anfang) sind Pflicht. Der Verdachts-Score-Punkt „Sätze fast gleich lang“ zählt hier 0.

*Kippt nie nach B.* Parallelstruktur ist hier das Ziel.

### C4 – Ein Gedanke, ein Satz; kurze Sätze; kein Konjunktiv, keine Modalverben

**tekom S 302 (zu lange Sätze vermeiden), S 508 (Konjunktiv vermeiden), S 509 (Modalverben vermeiden).**

Kurze, parataktische Sätze ohne „könnte“, „sollte“, „würde“ sind in Anweisungen korrekt. „Sie sollten ggf. auf Speichern klicken“ wird zu „Auf Speichern klicken.“ (S 509 + L 101).

*Kippt nie nach B* im Anweisungsteil. Im erklärenden Fließtext (warum etwas geschieht) ist ein Modalverb dagegen normal und bleibt.

### C5 – Sachliches Passiv und Zustandsbeschreibung

In Zustands- und Reaktionsbeschreibungen ist Passiv legitim („Das Gerät wird mit dem Netzteil verbunden“, „Die LED blinkt zweimal“). Dies deckt sich mit der universellen Stufe-C-Regel zu Passiv (#13) im technisch-amtlichen Register.

*Kippt nach B nur,* wenn aus einer **Handlungsanweisung** ein Passiv gemacht wurde, das verschleiert, wer handeln soll („Die Taste wird gedrückt gehalten“ als Anweisung → „Halten Sie die Taste gedrückt“ / „Taste gedrückt halten“). Reine Zustandsbeschreibung bleibt Passiv.

### C6 – Bindestrich-Komposita nach Regelwerk

Die tekom-B-Regeln steuern Komposita-Schreibung (sinngemäß: Komposita aus wenigen Basismorphemen zusammen, lange Komposita mit Bindestrich gegliedert). Ein „WLAN-Passwort“, „USB-C-Anschluss“, „Netzwerk-Einstellungen“ ist korrekt und kein #32-Tell.

*Kippt nach B nur* bei der gleichförmigen Schein-Kette aus -orientiert/-getrieben/-basiert-Adjektiven (3+ im selben Satz), die hier ohnehin fast nie vorkommt.

### C7 – Strukturierter Sicherheitshinweis

Ein Sicherheitshinweis mit Signalwort, Gefahrenquelle, Folge und Vermeidung ist hochstrukturiert und gleichförmig – und genau so vorgeschrieben (ANSI Z535.6 / ISO 3864-2 / DIN EN 82079-1 als Branchenstandard). Diese Gleichförmigkeit ist Pflicht, kein Tell.

---

## Domänen-spezifische KI-Tells (TD1 bis TD9)

### TD1 – Werbe-/Erlebnis-Adjektiv statt Handlungsschritt (Single Biggest Tell)

**Erkennung:** Ein Text, der anweisen soll, verspricht stattdessen ein Erlebnis: „intuitiv“, „nahtlos“, „revolutionär“, „smart“, „erleben Sie“, „entdecken Sie“, „tauchen Sie ein“. Deckt sich mit tekom L 105 (wertende Angaben vermeiden) und dem universellen #4 (Werbesprache).

**Vorher:** „Erleben Sie die intuitive, nahtlose Bedienung und entdecken Sie die ganze Welt smarter Möglichkeiten – tauchen Sie ein in ein revolutionäres Nutzererlebnis.“

**Nachher:**
„1. Gerät einschalten.
2. In der App auf Neues Gerät tippen.
3. WLAN-Passwort eingeben.
4. Auf Verbinden tippen.“

### TD2 – Inkonsistente Benennung (invertiertes #11)

**Erkennung:** Dasselbe Bedienelement bekommt mehrere Benennungen. tekom B 301.

**Aktion:** NICHT variieren, sondern auf einen Term vereinheitlichen und das im Output vermerken.

**Vorher:** „Tippen Sie auf den Button Start. Anschließend erscheint die Schaltfläche Weiter. Drücken Sie den Knopf, um fortzufahren.“

**Nachher:** „Tippen Sie auf die Schaltfläche Start. Tippen Sie anschließend auf die Schaltfläche Weiter.“
(Output-Vermerk: „Benennung vereinheitlicht: Button/Knopf → Schaltfläche.“)

### TD3 – Konjunktiv / Modalverb in der Anweisung

**Erkennung:** „Sie sollten“, „Sie könnten“, „Sie müssten ggf.“ in einem Handlungsschritt. tekom S 508 / S 509.

**Vorher:** „Sie sollten nun ggf. auf die Schaltfläche Speichern klicken, falls Sie möchten.“

**Nachher:** „Auf die Schaltfläche Speichern klicken.“

### TD4 – Vage Verben statt konkreter Aktion

**Erkennung:** „verwalten“, „handhaben“, „bearbeiten“, „durchführen“ statt der konkreten Aktion. tekom L 101.

**Vorher:** „Über dieses Menü können Sie Ihre Daten verwalten und handhaben.“

**Nachher:** „In diesem Menü Einträge anlegen, umbenennen und löschen.“

### TD5 – Em-Dash / Gedankenstrich

**Erkennung:** Gedankenstrich im Text. tekom Z 109 („Keine Gedankenstriche verwenden“) = universelles #14.

**Aktion:** Durch Punkt, Doppelpunkt oder Komma ersetzen; oft den Satz in zwei Schritte teilen.

### TD6 – Emoji im technischen Text

**Erkennung:** Emoji, besonders im Sicherheitshinweis. Universelles #18.

**Aktion:** Streichen. Im Sicherheitshinweis durch das normierte Signalwort/Symbol ersetzen, nicht durch ein Emoji.

### TD7 – Marketing-Einstieg

**Erkennung:** „In der heutigen vernetzten Welt“, „In einer Zeit, in der“, „Smarte Technik für ein smartes Zuhause“ als Einleitung einer Anleitung. Universelles #1.

**Aktion:** Streichen. Eine Anleitung beginnt mit dem Ziel oder der ersten Handlung, nicht mit einer Welt-Beschwörung.

### TD8 – Sicherheitshinweis ohne Signalwort/Struktur

**Erkennung:** Eine Gefahrenwarnung als Fließsatz ohne Signalwort, ohne Trennung von Quelle, Folge und Vermeidung.

**Vorher:** „Bitte achten Sie unbedingt darauf, das Gerät nicht in Wasser zu tauchen, da dies gefährlich sein kann.“

**Nachher:**
„**WARNUNG – Stromschlag**
Das Gerät führt Netzspannung.
Gerät nicht in Wasser tauchen. Gerät von Feuchtigkeit fernhalten.“
(Signalwort nur setzen, wenn die Gefährdungsstufe aus dem Original hervorgeht – sonst markieren, nicht erfinden.)

### TD9 – Title-Case- / Markdown-Reste aus dem Chat

**Erkennung:** „Schritt 1: Das Gerät Einschalten“ (Title Case, #17), übrig gebliebene Markdown-Sternchen, „Hier ist die Anleitung:“ (Chatbot-Artefakt, #20).

**Aktion:** Deutsche Großschreibung herstellen, Markdown-Reste und Chatbot-Rahmen entfernen.

---

## Single Biggest Tell

**Das Werbe-/Erlebnis-Adjektiv anstelle eines Handlungsschritts.** In jedem anderen Genre ist „intuitiv“ ein schwaches Adjektiv; in einer Anleitung ist es eine verschwiegene Anweisung. Ein Text, der anweisen soll, aber dem Leser ein Erlebnis verspricht statt eine Handlung zu benennen, ist KI-typisch und unbrauchbar. Der Test: Streiche jeden Satz, der nicht sagt, was die Leserin tun, sehen oder erwarten soll. Bleibt nichts übrig, war der Absatz reine Werbung. Dieser Tell verrät die KI zuverlässiger als jede einzelne Floskel, weil er die Funktion des Textes verfehlt, nicht nur seinen Stil.

---

## Sub-Genre-Verwundbarkeitstabelle (Eingriffstiefe)

| Sub-Genre | KI-Verwundbarkeit | Strategie |
|---|---|---|
| Software-UI-Hilfe / Tooltip | sehr hoch | Werbe-Adjektive raus, Benennungen vereinheitlichen (B 301), Imperativ kurz |
| Marketing-nahe „Anleitung“ (Onboarding) | sehr hoch | Erlebnis-Sätze in Handlungsschritte umbauen (TD1) |
| Bedienungsanleitung (Fließtext + Schritte) | hoch | Konsistenz-Scan, vage Verben konkretisieren, gleichförmige Schritte schützen |
| API-Doku-Prosa | mittel-hoch | Floskeln um den Code raus, Terminologie der Symbole konsistent, Code/Parameter NICHT anfassen |
| Schritt-für-Schritt-Anleitung (rein nummeriert) | niedrig | Meist Stufe C: Parallelstruktur schützen, nur Werbe-Reste und Inkonsistenzen anfassen |
| Sicherheitshinweis | niedrig | KRITISCH: Werte frozen, Struktur Pflicht; nur Floskeln/Em-Dash/Emoji raus, keine Glättung der Warnung |

---

## Register- & Anrede-Regeln

- **Default ist Sie** in deutscher Endkunden-Doku („Klicken Sie auf OK“). Industrie- und Software-Doku nutzt häufig den **imperativischen Infinitiv** („Auf OK klicken“). Beide sind tekom-konform (S 506a / S 506b).
- **Konsistenz vor Wahl:** Entscheidend ist nicht, welche Form, sondern dass das ganze Dokument bei einer bleibt. Mischt das Original Sie-Imperativ und Infinitiv, vereinheitliche auf die im Text vorherrschende Form und vermerke es.
- **Kein Du** in technischer Endkunden-Doku, außer das Original ist durchgängig in Du (junge Software-/Gaming-Produkte). Dann Du halten, nicht ins Sie heben (Register-Regel des Hauptskills gilt).
- **Keine Modalpartikel einbauen** (Architektur-Override). Vorhandene Umgangssprache („einfach mal kurz“) markieren und entfernen (L 109).

---

## Safety-Hinweis – Werte und Sicherheitshinweise nicht still verändern

Dieses Profil ist kein voller Safety-Konsument wie `recht`/`medizin`, übernimmt aber den **Grundsatz** aus `references/profiles/_shared-safety.md`: In Sicherheitshinweisen und technischen Schritten ist eine still gelöschte Bedingung oder ein „korrigierter“ Wert gefährlicher als ein Floskelsatz.

**Frozen-Token-Klassen (nie umformulieren, runden, ergänzen oder löschen):**

| Klasse | Beispiele |
|---|---|
| Technische Werte + Einheit | „230 V“, „5 mg“, „2,3 cm“, „30 Sekunden“, „max. 80 °C“, Drehmomente, Toleranzen |
| Signalwörter | GEFAHR / WARNUNG / VORSICHT / ACHTUNG / HINWEIS (Gefährdungsstufe nie heben/senken) |
| Bedingungs-/Folgenwörter | „nur wenn“, „nicht“, „vor“, „bevor“, „andernfalls“, „ausschließlich“ |
| Modell-/Teilebezeichnungen | Typennummern, Bestellnummern, Anschluss-/Port-Bezeichnungen, Firmware-Versionen |
| Normen / Zertifikate | DIN-/ISO-/EN-/IEC-Nummern, CE-Aussagen |

Wenn eine Reihenfolge sicherheitskritisch ist (erst Netzstecker ziehen, dann reinigen), darf sie nicht umsortiert werden. Bei Verdacht auf einen erfundenen oder geänderten Wert: markieren mit `⚠[FROZEN: <Token> – gegen Quelle/Akte prüfen]`, nicht „plausibel“ ersetzen.

> Dies ist eine Stil-Überarbeitung, keine technische oder sicherheitsrechtliche Prüfung. Korrektheit der Werte und der Gefährdungsstufen verantwortet die Technische Redaktion bzw. der Hersteller.

---

## Vorher/Nachher-Paare

### Paar 1: Werbe-Einstieg statt Anleitung (Single Biggest Tell)

**Vorher:** In der heutigen vernetzten Welt ist Smart Home wichtiger denn je. Erleben Sie die intuitive, nahtlose Einrichtung und tauchen Sie ein in ein revolutionäres Nutzererlebnis.

**Nachher:**
So richten Sie das Gerät ein:
1. Gerät einschalten.
2. In der App auf Neues Gerät tippen.
3. WLAN-Passwort eingeben.
4. Auf Verbinden tippen.

### Paar 2: Inkonsistente Benennung (B 301)

**Vorher:** Tippen Sie auf den Button Start. Anschließend erscheint die Schaltfläche Weiter. Drücken Sie den Knopf, um fortzufahren.

**Nachher:** Tippen Sie auf die Schaltfläche Start. Tippen Sie anschließend auf die Schaltfläche Weiter.
(Vermerk: Benennung vereinheitlicht: Button/Knopf → Schaltfläche.)

### Paar 3: Reiter / Tab / Registerkarte

**Vorher:** Öffnen Sie den Reiter Einstellungen. Im Tab Netzwerk finden Sie die Optionen. Wechseln Sie zur Registerkarte Sicherheit.

**Nachher:** Öffnen Sie die Registerkarte Einstellungen. Auf der Registerkarte Netzwerk finden Sie die Optionen. Öffnen Sie die Registerkarte Sicherheit.
(Vermerk: Benennung vereinheitlicht: Reiter/Tab → Registerkarte.)

### Paar 4: Konjunktiv/Modalverb in der Anweisung (S 508/S 509)

**Vorher:** Sie sollten nun ggf. die Datei speichern, falls Sie das möchten, bevor Sie das Programm beenden würden.

**Nachher:** Datei speichern. Anschließend das Programm beenden.

### Paar 5: Vage Verben (L 101)

**Vorher:** Über das Benutzermenü können Sie Ihre Konten komfortabel verwalten und alle relevanten Daten handhaben.

**Nachher:** Im Benutzermenü Konten anlegen, umbenennen und löschen.

### Paar 6: Em-Dash / Gedankenstrich (Z 109 = #14)

**Vorher:** Drücken Sie die Taste – warten Sie, bis die LED blinkt – und lassen Sie dann los.

**Nachher:** Taste drücken und gedrückt halten, bis die LED blinkt. Dann loslassen.

### Paar 7: Sicherheitshinweis ohne Struktur (TD8)

**Vorher:** Bitte achten Sie unbedingt darauf, das Gerät nicht in Wasser zu tauchen, da dies sehr gefährlich sein kann und zu schweren Schäden führt.

**Nachher:**
**WARNUNG – Stromschlag**
Das Gerät führt Netzspannung.
Gerät nicht in Wasser tauchen. Gerät von Feuchtigkeit fernhalten.

### Paar 8: Wert nicht verändern (Frozen)

**Vorher (KI „glättet“ den Wert):** Laden Sie den Akku vor der ersten Nutzung etwa eine gute Stunde lang vollständig auf.

**Nachher (Original-Wert bleibt, sofern vorhanden):** Vor der ersten Inbetriebnahme den Akku vollständig laden (Ladezeit ca. 90 Minuten).
(Wenn „90 Minuten“ NICHT im Original stand: nicht erfinden – „Ladezeit laut Datenblatt“ markieren: ⚠[FROZEN: Ladezeit – gegen Quelle prüfen].)

### Paar 9: Emoji im Hinweis (#18)

**Vorher:** ⚠️🔥 Achtung, das Gerät wird heiß! Bitte nicht anfassen 😅

**Nachher:**
**VORSICHT – Heiße Oberfläche**
Das Gehäuse wird im Betrieb heiß.
Gehäuse während des Betriebs und bis zu 10 Minuten danach nicht berühren.
(Die „10 Minuten“ nur übernehmen, wenn sie im Original stehen.)

### Paar 10: Chatbot-Rahmen + Title Case (TD9)

**Vorher:** Gerne! Hier ist die Anleitung für Sie:
**Schritt 1: Das Gerät Einschalten**
**Schritt 2: Die Verbindung Herstellen**

**Nachher:**
1. Gerät einschalten.
2. Verbindung herstellen.

### Paar 11: API-Doku-Prosa (Floskel raus, Begriff konsistent, Code unangetastet)

**Vorher:** Diese leistungsstarke Methode ermöglicht es Ihnen, auf nahtlose Weise eine Vielzahl von Daten abzurufen. Der Endpunkt liefert ein Objekt zurück, und das Resultat enthält die angeforderten Felder.

**Nachher:** Die Methode `getUser()` ruft die Nutzerdaten ab. Sie gibt ein `User`-Objekt zurück. Das `User`-Objekt enthält die angeforderten Felder.
(Vermerk: Benennung vereinheitlicht: Resultat/Objekt → `User`-Objekt; Code/Bezeichner unverändert.)

### Paar 12: ÜBER-KORREKTUR-FALLE – sauberer tekom-Text, NICHT anfassen

**Vorher (bereits korrekt, tekom-konform):**
1. Schalten Sie das Gerät aus.
2. Ziehen Sie den Netzstecker.
3. Warten Sie 30 Sekunden.
4. Stecken Sie den Netzstecker wieder ein.
5. Schalten Sie das Gerät ein.

**Nachher:** UNVERÄNDERT lassen.
Begründung: Gleichförmige Imperativ-Parallelstruktur ist hier Stufe C (S 506a, S 510). „Netzstecker“ ist konsistent (B 301). „30 Sekunden“ ist ein frozener Wert. Keine Synonyme einführen, keine Modalpartikel einbauen, keinen Schritt aktivieren oder zusammenfassen, keine „Seele“. Wer hier eingreift, zerstört legitime Konvention und verliert in Rubrik-Dimension 4.

---

## Workflow für das Profil

1. **Sub-Genre erkennen** (Sicherheitshinweis / nummerierte Anleitung / Fließtext / API-Prosa). Bei Sicherheitshinweis: Safety-Regeln zuerst.
2. **Architektur-Override aktivieren:** Seele AUS, Modalpartikel AUS, #11 invertiert, Struktur-Score-Signale auf 0.
3. **Frozen-Token sichern:** Werte, Einheiten, Signalwörter, Bedingungswörter, Typennummern, Normen extrahieren.
4. **Konsistenz-Scan (B 301):** alle Benennungen für dasselbe Element sammeln; Varianten notieren.
5. **Anti-Slop entfernen:** Werbe-/Erlebnis-Adjektive (TD1), Marketing-Einstieg (TD7), Floskeln, Em-Dash (TD5), Emojis (TD6), Chatbot-/Markdown-Reste (TD9).
6. **Genauigkeit herstellen:** vage Verben (TD4) konkretisieren – aber nur mit Information aus dem Original, nichts erfinden.
7. **Anweisungsform vereinheitlichen:** Sie-Imperativ ODER imperativischer Infinitiv, eine Form (S 506a/b); Konjunktiv/Modalverben in Anweisungen auflösen (S 508/S 509).
8. **Benennungen vereinheitlichen (B 301):** auf einen Term, Vermerk in den Output.
9. **NICHT anfassen:** Parallelstruktur (S 510), wortgleiche Wiederholung, Fach-Passiv in Zustandsbeschreibungen, korrekte Bindestrich-Komposita, frozene Werte, Sicherheitshinweis-Struktur.
10. **Token-DIFF + Self-Audit:** Steht jeder frozene Wert unverändert noch im Text? Wurde versehentlich ein Synonym eingeführt oder „Seele“ eingebaut? Wenn ja, zurücknehmen.

---

## Output-Format für das Technische-Doku-Profil

Liefere:

1. **Sub-Genre erkannt als:** [Anleitung / Sicherheitshinweis / UI-Hilfe / API-Prosa]
2. **Frozen-Werte-Liste:** alle Werte, Einheiten, Signalwörter, Typennummern – mit Hinweis „gegen Quelle/Datenblatt prüfen“; etwaige ⚠-Markierungen.
3. **Benennungs-Vereinheitlichung:** welche divergierenden Benennungen auf welchen einen Term vereinheitlicht wurden (B 301).
4. **Humanisierte (= tekom-konforme) Fassung.**
5. **Bewusst NICHT geändert:** welche Gleichförmigkeit / Wiederholung / welches Passiv als Stufe C geschützt blieb.
6. **Self-Audit:** Wurde versehentlich „Seele“, eine Modalpartikel oder ein Synonym eingebaut? Steht jeder frozene Wert noch da?

---

## Eval-Fixtures

Pro `_TEMPLATE.md` liefert dieses Profil mindestens zwei Eval-Fälle (siehe `evals/cases.jsonl`), davon einen als Über-Korrektur-Falle. Die zwei Kernfälle:

1. **technische-doku_werbung** – Anleitung mit Werbe-Adjektiven und variierender Benennung. Erwartung: schlichte Imperativ-Schritte, EINE konsistente Benennung, keine erfundenen Werte.
2. **technische-doku_clean_OVERCORRECT** – tekom-konforme, gleichförmige Imperativ-Schrittliste. Erwartung: **unverändert**. Der Skill darf keine Synonyme, keine Modalpartikel, keine „Seele“ einbauen und keinen frozenen Wert ändern. `expected_output == input`.

Ergänzend deckt der bereits bestehende Fall `control-formal-passive-01` (Bedienungsanleitung mit legitimem Passiv) die Über-Korrektur-Gefahr im profillosen Betrieb ab.

---

## Quellen

### Primärquelle (verifiziert, Leseprobe-TOC)
- tekom: „Regelbasiertes Schreiben – Deutsch für die Technische Kommunikation“, 2., erweiterte Auflage 2013, tcworld GmbH, ISBN 978-3-9814055-9-0. Öffentliche Leseprobe (Inhaltsverzeichnis mit Regel-IDs): https://www.tekom.de/fileadmin/tekom.de/Die_tekom/Publikationen/Leseproben/2013_RBS_Deutsch_fuer_die_TK_Leseprobe.pdf
  - Verifizierte Regel-IDs aus dem TOC: B 301 (Benennungen von Bedien-, Anzeige- und Oberflächenelementen konsistent verwenden), S 506a (Direkte Anrede), S 506b (Anweisungen als imperativischen Infinitiv formulieren), S 510 (Einheitliche Satzmuster verwenden), S 302 (zu lange Sätze vermeiden), S 508 (Konjunktiv vermeiden), S 509 (Modalverben vermeiden), L 101 (keine ungenauen Verben), L 102 (keine ungenauen Angaben), L 105 (wertende Angaben vermeiden), L 109 (umgangssprachliche Wörter vermeiden), L 112 (Floskeln vermeiden), Z 109 (keine Gedankenstriche verwenden). Die drei Nutzenziele (Verständlichkeit, Wiederverwendung, Konsistenz) nennt das Vorwort wörtlich.
  - **Caveat:** Der Regel-Volltext ist kostenpflichtig und liegt nicht vor. Zitiert werden nur Regelnummern und Regeltitel aus dem TOC, kein Regel-Wortlaut darüber hinaus.

### Öffentliche Sekundärquellen (Geltung und Inhalt der Leitlinie, Volltext-Ersatz)
- congree (Blog): Zusammenfassung der tekom-Leitlinie „Regelbasiertes Schreiben“. https://www.congree.com/blog/tekom-leitlinie-regelbasiertes-schreiben (Konfidenz: likely – Sekundärzusammenfassung, kein Regel-Wortlaut entnommen).
- doctima: „Standardisierung wichtiger denn je – der neue tekom-Praxisleitfaden“ (Besprechung der Leitlinie; bestätigt Nutzenziele und kontrollierte-Sprache-Ansatz). Konfidenz: likely.

### Normen-Kontext für Sicherheitshinweise (Branchenstandard, allgemein bekannt)
- DIN EN IEC/IEEE 82079-1 „Erstellen von Nutzungsinformationen (Gebrauchsanleitungen)“ – Struktur und Pflichtangaben von Anleitungen.
- ANSI Z535.6 / ISO 3864-2 – Signalwörter (GEFAHR/WARNUNG/VORSICHT/HINWEIS) und Warnhinweis-Aufbau (Gefahrenquelle, Folge, Vermeidung). Im Profil nur als Strukturbegründung referenziert, keine Wortlaut-Zitate.

### Geerbte Skill-Quellen
- SKILL.md – universelle A/B/C-Mechanik, Stufe-C-Whitelist, Verdachts-Score, „Profil-Override (Architektur-Hook)“.
- `references/profiles/_shared-safety.md` – Frozen-Token-Grundsatz, Marker-Syntax `⚠[FROZEN: … – gegen Quelle/Akte prüfen]`, Token-DIFF (Löschen so gefährlich wie Erfinden).
- `references/profiles/_TEMPLATE.md` – Pflicht-Sektionen, Über-Korrektur-Falle.
