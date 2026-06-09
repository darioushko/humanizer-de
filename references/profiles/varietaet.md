# Varietäten-Profil für humanizer-de (de-AT / de-CH)

Erweitert den humanizer-de-Hauptskill um eine zweite, zur Du/Sie-Achse orthogonale Dimension: die nationale **Standardvarietät** des Deutschen. Deutsch ist plurizentrisch (Variantenwörterbuch des Deutschen) – es gibt nicht ein „richtiges“ Hochdeutsch, sondern bundesdeutsches, österreichisches und Schweizer Standarddeutsch nebeneinander.

**Aufruf:** `/humanizer-de varietaet at [Text]` oder `/humanizer-de varietaet ch [Text]`

**Kern-Einsicht (gilt für die ganze Datei):** LLMs defaulten fast immer auf bundesdeutsches Standarddeutsch, weil das Trainingskorpus DE-deutsch und englisch dominiert ist. Für einen österreichischen oder Schweizer Text ist deshalb das **Fehlen regionaler Marker plus das Auftreten von Deutschlandismen selbst ein KI-Tell** – genauso verräterisch wie eine fehlende Modalpartikel für jedes Deutsch. Schweizer Medien berichten, dass ChatGPT ohne explizite Anweisung „internationale Standards“ (also Bundesdeutsch) produziert; ein Schweizer Bewerbungs-Leitfaden warnt, das Modell setze ohne Aufforderung ß und Bundesdeutsch statt ss und Helvetismen (truast.ch, inside-it.ch).

> **Sicherheits-Warnung vorab (bitte zuerst lesen):** Dieses Profil ist OPT-IN und detektions-gesteuert. Es darf NICHT Sackerl, Velo oder ß→ss in einen Text streuen, dessen Autorin Deutsche ist – das wäre ein grober False Positive. Aktiviere die Regionalisierung nur, wenn (a) die Zielvarietät deklariert ist (Subargument `at`/`ch` oder Nutzerangabe) oder (b) zwei starke, fehlerarme Signale zusammenkommen (siehe Detection-Heuristik). Ein einzelner schwacher Marker („heuer“ gibt es auch süddeutsch, „Spital“ gilt für AT *und* CH) löst nie einen Wechsel aus. Die Umstellung ß→ss ist **irreversibel** für den Lesefluss zitierter deutscher Quellen – vor dieser Operation Quellenzitate maskieren und CH-Absicht bestätigen.

## Inhalt
- Anwendungsbereich & Sub-Genres
- Methodische Grundprinzipien
- Erkennungs-Heuristiken (Detection-Gate, Zielvarietät, Kontamination)
- Genre-Inversion / Stufe-C-Override (was hier LEGITIM ist)
- AT-Marker-Tabelle (Deutschlandismus → österreichische Standardform)
- AT-Grammatik-Marker (sein-Perfekt u.a.)
- CH-Marker-Tabelle (Deutschlandismus → Schweizer Standardform)
- CH-Typografie-Deltas (ß, Guillemets, Zahlen, Geld) – gelten NUR bei de-CH
- Behörden- und Formularsprache (gated)
- Domänen-Tells (VAR1 …)
- Single Biggest Tell
- Verwundbarkeits-/Eingriffstiefe-Tabelle
- Register- & Anrede-Regeln
- Safety-Guardrail (ß-Irreversibilität, Zitatschutz)
- Vorher/Nachher-Paare (AT, CH, Negativ)
- Eval-Fixtures
- Workflow
- Output-Format
- Quellen

> Hinweis: Die universelle A/B/C-Logik, die Stufe-C-Whitelist, die Über-Korrektur-Regel und der Verdachts-Score liegen in SKILL.md. Dieses Profil erbt sie und deutet sie für die Varietäten-Achse um: Regionale Marker sind für eine in-Varietät schreibende Autorin **Stufe C – nie anfassen, oft sogar Pflicht**; ein Deutschlandismus im deklarierten AT/CH-Text wird dagegen zum **Stufe-B-Tell** (Bundesdeutsch-Kontamination). Für eine deutsche Autorin sind dieselben Deutschlandismen **Stufe C** – niemals regionalisieren.

---

## Anwendungsbereich & Sub-Genres

Das Profil ist cross-cutting: Es ist keine eigene Textsorte, sondern ein Filter, der über jede andere Textsorte gelegt werden kann (E-Mail, Bewerbung, Pressetext, Webseite, Hausarbeit). Es deckt zwei Varietäten ab:

- **de-AT** – österreichisches Standarddeutsch. Unterschied zu Bundesdeutsch ist fast ausschließlich **lexikalisch und grammatisch** (Wortschatz, Perfektbildung, Genus, Monatsnamen). **Kein** Typografie-Delta: ß, „…“ und 1.000 / 99,95 € sind in Österreich wie in Deutschland korrekt.
- **de-CH** – Schweizer Hochdeutsch. Unterschied ist lexikalisch **und** orthografisch/typografisch: hartes ß→ss, Guillemets «…», Zahl- und Geldformate weichen ab.

Out of scope für v1: Liechtenstein (de-LI), Südtirol (de-IT-bz), Ostbelgien, Luxemburg. Diese sind im Variantenwörterbuch ebenfalls als eigene Standardvarietäten geführt; das Flag-Design lässt sie offen, aber das Profil behandelt sie nicht.

**Standardsprache, nicht Mundart.** Das Profil arbeitet ausschließlich mit *geschriebenen Standardvarianten* (Helvetismen, Austriazismen im Variantenwörterbuch/Duden). Es schreibt NICHT Schweizerdeutsch oder Wienerisch – keine Dialektverschriftung („Grüezi mitenand“ als Fließtext, „I hob“ statt „ich habe“). „Velo“ ja, Mundart nein.

## Methodische Grundprinzipien

1. **Default ist de-DE und bleibt unsichtbar.** Ohne Deklaration oder starke Signale wird nichts Regionales erzwungen. Der häufigste Fehler dieses Profils wäre Über-Regionalisierung.
2. **Deklaration schlägt Inferenz schlägt Default.** Das Subargument (`at`/`ch`) oder eine klare Nutzerangabe gewinnt immer. Fehlt sie, zählen nur starke Signale. Im Zweifel fragen, nicht raten.
3. **Marker sind richtungsabhängig.** Dieselbe Form ist je nach deklarierter Varietät Tell oder Schutzgut: „Erdapfel“ in einem AT-Text ist Stufe C (korrekt, schützen); „Kartoffel“ in einem deklarierten AT-Text ist Stufe B (Deutschlandismus, ersetzen); „Kartoffel“ in einem DE-Text ist Stufe C (korrekt, nicht anrühren).
4. **Frequenz vor Einzelmarker.** Ein einzelnes mehrdeutiges Wort beweist keine Varietät (Konkretheits-Test: hängt ein eindeutiger Referent dran – .ch-Adresse, CHF-Betrag, Jänner-Datum?). Erst Häufung oder die Kombination mit einem fehlerarmen Anker rechtfertigt die Aktivierung.
5. **Irreversible Operationen brauchen Bestätigung.** ß→ss ist nicht zurückrechenbar (man weiß hinterher nicht mehr, wo ein ss schon im Original stand). Zitate aus deutschen Quellen, Eigennamen (Straße im Firmennamen) und Code dürfen nicht miterfasst werden.

---

## Erkennungs-Heuristiken vor dem Rewrite

### Schritt 1 – Detection-Gate: Welche Varietät ist das Ziel? (Reihenfolge bindend)

1. **Explizite Deklaration gewinnt immer, ohne Rückfrage.** Subargument `at`/`ch`; Nutzerangaben wie „für die Schweiz“, „österreichischer Kunde“, „CH-Hochdeutsch“, „bitte mit ss“. → Flag setzen, sofort arbeiten.
2. **Starke, fehlerarme Signale** (mindestens eines = Verdacht, zwei = Aktivierung ohne Rückfrage):
   - **CH:** Guillemets «…» im Original; ein `ss`, wo Bundesdeutsch ß hätte (Strasse, Fuss, dass mit klarem CH-Kontext); CHF / Fr. / Rappen / „.–“; Hochkomma-Tausender (8'000, 1'250'000); .ch-Domain oder Schweizer Adresse (vierstellige PLZ + Ort, Kantonskürzel ZH/BE/…); bereits vorhandene Helvetismen (Velo, Spital + Traktandum, parkieren, Trottoir).
   - **AT:** Jänner/Feber in einem Datum; .at-Domain oder österreichische Adresse; österreichische Behördenlexik (Bezirkshauptmannschaft, Matura, „Finanzamt Österreich“); bereits vorhandene Austriazismen (Erdäpfel, Sackerl, Paradeiser, heuer + sich ausgehen); sein-Perfekt bei stehen/liegen/sitzen („bin gestanden“, „ist gesessen“).
3. **Schwache Signale allein NICHT verwenden.** „heuer“ = AT *und* Süd-DE; „Spital“ = AT *und* CH; „Sessel“ hat andere Bedeutung, ist aber kein Aktivierungsgrund; ein einzelnes „ss“ kann Tippfehler oder zitierter Schweizer Eigenname sein. Erst kombiniert mit einem starken Anker zählen sie.
4. **Sonst Default de-DE.** Bei thematischem Hinweis (Schweizer Adresse, CHF-Betrag, .at-Impressum) Wechsel anbieten statt durchführen: „Der Text wirkt schweizbezogen – soll ich auf Schweizer Hochdeutsch umstellen (ss statt ß, «…» statt „…“, Helvetismen)?“ Bei Unklarheit zwischen AT und CH unbedingt fragen, weil die Typografie-Folgen gegensätzlich sind.

### Schritt 2 – Kontamination als zusätzliches KI-Tell

Wenn die Varietät auf de-AT oder de-CH steht (deklariert oder sicher inferiert) UND der Text gleichzeitig bundesdeutsche Formen enthält – eine „Sackerl-Lücke“ (Tüte statt Sackerl), ein ß im CH-Text, „…“ statt «…», 1.000 statt 1'000, Kartoffel statt Erdapfel – dann ist das ein Bundesdeutsch-Default-Muster des Modells. Werte es als KI-Verdachtssignal und **erhöhe den universellen Verdachts-Score um +1** (strukturelles Signal). Es belegt nichts allein, schärft aber die Diagnose, wenn andere Tells dazukommen.

### Schritt 3 – Über-Regionalisierung verhindern (Gegenprobe)

Bevor du auch nur einen Marker ersetzt, prüfe: Gibt es ein konkretes Signal, dass der Text *aus* Österreich/der Schweiz kommt oder *dorthin* gerichtet ist? Wenn nicht – Finger weg. Ein Text einer Hamburger Autorin über ihren Stau und ihre Kartoffeln ist korrektes Deutsch. „Sackerl“ und „Erdäpfel“ hineinzuschreiben wäre genau die Sorte Über-Korrektur, vor der SKILL.md warnt.

---

## Genre-Inversion / Stufe-C-Override (wichtigste Sektion)

Hier kippt der universelle Skill am stärksten. Drei Inversionen, jeweils mit dem Trigger, der sie nach B zurückdreht.

- **Regionale Lexik ist Stufe C, wenn die Varietät AT/CH ist.** „Erdapfel“, „Sackerl“, „Velo“, „Traktandum“, „parkieren“ dürfen in einem AT/CH-Text NICHT als ungewöhnlich oder als Fehler markiert werden. Sie sind die korrekte Standardform, kein zu glättender Regionalismus. *Kippt nach B nur,* wenn die Varietät de-DE ist (dann sind diese Wörter regional gefärbt) – und selbst dann nur, falls der Nutzer ausdrücklich Bundesdeutsch will.
- **Das sein-Perfekt bei stehen/liegen/sitzen ist Stufe C, südlich des Mains.** „Ich bin im Stau gestanden“, „Sie ist im Café gesessen“, „Es ist auf dem Tisch gelegen“ sind in AT und CH Standard, ebenso im südlichen Deutschland (Duden; IDS grammis). Der universelle Skill darf das NICHT zu „habe gestanden/gesessen/gelegen“ „korrigieren“, wenn die Varietät AT/CH ist. *Kippt nach B nur* bei deklariert norddeutsch-bundesdeutschem Ziel.
- **CH-Typografie invertiert Pattern 19 vollständig.** Pattern 19 lehrt „…“ als richtiges Anführungszeichen, den Halbgeviertstrich, 10.000 als korrekten Tausender und behandelt 10,000 als Tell. Bei de-CH ist all das umgekehrt: «…» statt „…“, 10'000 statt 10.000, CHF 99.95 (Punkt) statt 99,95 €. Ein ß, ein „…“ oder ein 10.000 im sonst Schweizer Text ist die Kontamination, nicht die Korrektur. *Diese Inversion gilt ausschließlich bei Varietät = de-CH;* bei de-DE und de-AT bleibt Pattern 19 unverändert in Kraft.

**de-AT hat KEIN Typografie-Delta.** Ausdrücklich festhalten, damit dieses Profil in einem AT-Text nicht versehentlich ß zu ss macht oder Guillemets setzt: Österreich nutzt dieselbe Typografie wie Deutschland (ß, „…“, 1.000, Euro mit Komma). Nur Lexik und Grammatik sind betroffen.

---

## AT-Marker-Tabelle (Deutschlandismus → österreichische Standardform)

KI-Default links, korrekte österreichische Standardform rechts. Bei deklariertem de-AT ersetzen; bei de-DE NICHT anfassen. Quellen: Wikipedia „Liste von Austriazismen“; Variantenwörterbuch des Deutschen; textakademie.de.

| Bundesdeutsch (KI-Default) | Österreichisch (korrekt) | Anmerkung |
|---|---|---|
| Januar / Februar | Jänner / Feber | starkes Datums-Signal |
| Kartoffel | Erdapfel (Pl. Erdäpfel) | |
| Tomate | Paradeiser | |
| Aprikose | Marille | |
| Quark | Topfen | |
| Blumenkohl | Karfiol | |
| Sahne / Schlagsahne | Obers / Schlagobers | |
| Hackfleisch | Faschiertes | |
| Brötchen | Semmel | |
| Tüte / Plastiktüte | Sackerl | starkes Signal |
| Pfannkuchen / Eierkuchen | Palatschinke | |
| Meerrettich | Kren | |
| grüne Bohne | Fisole | |
| Aubergine | Melanzani | |
| Johannisbeere | Ribisel | |
| Pflaumenmus | Powidl | |
| Soße (Braten) | Jus / Saft | |
| Abitur | Matura | starkes Behörden-/Bildungssignal |
| Jura / Rechtswissenschaft | Jus | |
| Krankenhaus | Spital | auch CH → schwaches Signal |
| Treppe | Stiege | |
| dieses Jahr | heuer | auch Süd-DE → schwaches Signal |
| es reicht zeitlich / es passt | es geht sich aus | |
| darüber hinaus / weiterhin | weiters | |
| Stuhl (zum Sitzen) | Sessel | „Sessel“ = Stuhl; der Polstersessel heißt Fauteuil – Bedeutungsverschiebung, nicht stumm tauschen |
| Zahlschein / Überweisungsformular | Erlagschein / Zahlschein | Behördenlexik |

## AT-Grammatik-Marker

- **Perfekt mit *sein* statt *haben* bei stehen / liegen / sitzen.** „Ich bin im Stau gestanden“, „Sie ist im Café gesessen“, „Das Buch ist auf dem Tisch gelegen“. Bundesdeutsch-Default (und KI-Default): „habe gestanden / gesessen / gelegen“. Südlich des Mains, also in ganz AT und CH, ist das sein-Perfekt Standard (Duden „Perfektbildung mit haben oder sein“; IDS grammis). Im deklarierten AT/CH-Text die haben-Form zur sein-Form korrigieren; im de-DE-Text nichts ändern.
- **Genus und Endungen:** „das E-Mail“ / „das SMS“ (AT-Neutrum, vs. DE „die E-Mail“); „am Land“ statt „auf dem Land“; „am Berg“ statt „auf dem Berg“. Nur bei deklariertem AT angleichen, niemals erzwingen.
- **Vorgangs-/Hilfsverb-Nuancen** wie „sich ausgehen“ (es geht sich aus) gehören eher zur Lexik (oben), prägen aber den österreichischen Klang stark.

---

## CH-Marker-Tabelle (Deutschlandismus → Schweizer Standardform)

KI-Default links, Schweizer Standardform rechts. Bei deklariertem de-CH ersetzen; bei de-DE NICHT anfassen. Quellen: Wikipedia „Liste von Helvetismen“; Wikipedia „Schweizer Hochdeutsch“; Variantenwörterbuch des Deutschen.

| Bundesdeutsch (KI-Default) | Schweizer Hochdeutsch (korrekt) | Anmerkung |
|---|---|---|
| Fahrrad | Velo | starkes Signal |
| parken | parkieren | starkes Signal |
| grillen | grillieren | |
| Friseur | Coiffeur | |
| Bürgersteig | Trottoir | |
| Tretroller | Trottinett | |
| Zwischenmahlzeit (vormittags) | Znüni | |
| Nachmittagssnack | Zvieri | |
| Hähnchen / Huhn (als Speise) | Poulet | |
| Feldsalat | Nüsslisalat / Nüssler | |
| Karotte / Möhre | Rüebli | |
| Paprika (Gemüse) | Peperoni | |
| Speiseeis / Eis | Glace | |
| Krankenhaus | Spital | auch AT → schwaches Signal allein |
| umziehen (Wohnung wechseln) | zügeln | |
| Dachboden | Estrich | „Estrich“ heißt in DE der Fußbodenunterbau – Bedeutungsverschiebung, kontextprüfen |
| Tagesordnungspunkt | Traktandum | starkes Behördensignal |
| Unterbrechung | Unterbruch | |
| Fahrkarte / Ticket | Billett | |
| etwaig / eventuell vorhanden | allfällig | |
| Hausmeister | Abwart | |
| Pate / Patin | Götti / Gotte | |
| Taschengeld | Sackgeld | |
| Personalausweis | Identitätskarte (ID) | Behördenlexik |
| Mobiltelefon | Natel (auch „Handy“ gebräuchlich) | „Natel“ wirkt heute leicht älter; „Handy“ ist in CH ebenfalls etabliert – kein Pflicht-Tausch |

> Reine Mundart bleibt draußen: „Grüezi“, „Velöli“, „Füdli“ sind kein Schweizer *Hoch*deutsch. Das Profil schreibt Helvetismen der Standardsprache, keinen Dialekt.

---

## CH-Typografie-Deltas (gelten NUR bei Varietät = de-CH)

Diese Tabelle ist die harte, deterministische Schicht. Quellen: Wikipedia „Schweizer Hochdeutsch“; Schweizerische Bundeskanzlei, Schreibweisungen (Fassung 2022); Sprachbüro Bühler.

| Merkmal | Bundesdeutsch | Schweizer Hochdeutsch |
|---|---|---|
| **Eszett** | Straße, Fuß, dass, groß | **IMMER ss:** Strasse, Fuss, dass, gross. Das ß existiert im Schweizer Hochdeutsch nicht – es wird in Schulen nicht gelehrt und ist nicht auf der CH-Tastatur. |
| **Anführungszeichen** | „Wort“ | «Wort» (Guillemets, Spitzen nach aussen); innere Ebene ‹Wort›. NICHT die deutschen tiefen/hohen Zeichen. |
| **Tausendertrennzeichen** | 1.000 / 10.000 | 1'000 / 10'000 (Hochkomma) oder Festabstand 10 000. Amtlich (Bundeskanzlei): geschützter Festabstand, unterteilt erst ab fünf Stellen (also 1000, aber 10 000). |
| **Geldbetrag** | 99,95 € | CHF 99.95 oder Fr. 12.95 – **Punkt** vor den Rappen, nicht Komma. Glatte Beträge: Fr. 5.– bzw. CHF 5.–. |
| **Dezimaltrennzeichen (Fliesstext)** | 3,14 | 3,14 – Komma bleibt im laufenden Text. Der Punkt ist die **Ausnahme nur bei Geld** (Franken/Rappen), nicht die Regel für alle Dezimalzahlen. |

**Achtung Inversion (das Wichtigste an dieser Tabelle):** Der universelle Pattern 19 „korrigiert“ englische Tausender (10,000 → 10.000) und gerade Anführungszeichen zu „…“. Bei de-CH ist beides FALSCH. Ein ß, ein „…“ oder ein 10.000 in einem sonst Schweizer Text ist ein Bundesdeutsch-Kontaminations-Tell und wird zu ss / «…» / 10'000 korrigiert – die umgekehrte Richtung als bei de-DE.

**ß→ss ist Stufe-A-deterministisch, aber mit Zitatschutz:** Innerhalb von wörtlichen Zitaten aus deutschen Quellen, in Eigennamen (Firmenname „Großmann GmbH“, Straßennamen einer deutschen Adresse) und in Code/URLs bleibt ß stehen. Vor dem globalen Ersetzen diese Stellen maskieren. Wenn unklar ist, ob ein ß zu einem Eigennamen gehört, einzeln markieren statt blind tauschen.

---

## Behörden- und Formularsprache (gated: nur bei de-AT / de-CH)

Kompakte Zusatzlexik für formelle/behördliche Texte. Komponiert mit einem späteren bewerbung-Profil: Ein CH-Bewerbungsschreiben in Bundesdeutsch (ß, Euro, „Friseur“, „…“) ist ein deutliches Nicht-lokal-Tell. Diese Begriffe gegen die aktuelle kantonale/bundesbehördliche Usanz prüfen, bevor sie als „falsch“ markiert werden.

- **AT:** Bezirkshauptmannschaft (nicht Landratsamt), Finanzamt Österreich, Sozialversicherungsnummer, Meldezettel (nicht „Anmeldung“), Erlagschein/Zahlschein, Matura/Reifeprüfung, Bundesland-Kürzel (W, NÖ, OÖ, Stmk, …).
- **CH:** AHV-Nummer (nicht Rentenversicherungsnummer), Identitätskarte (nicht Personalausweis), vierstellige Postleitzahl, Telefon im Format +41 / 0XX XXX XX XX (Zweiergruppen), Kantonskürzel (ZH, BE, …), Lohn brutto/netto in CHF, „Bewerbungsdossier“ (nicht Bewerbungsmappe).

---

## Domänen-spezifische KI-Tells (VAR1 … VAR6)

### VAR1 – Bundesdeutsch-Default trotz deklarierter Varietät

**Erkennung:** Varietät steht auf AT/CH, der Text liest sich aber komplett bundesdeutsch – kein einziger Helvetismus/Austriazismus, ß im CH-Text, „…“, Euro statt CHF.

**Warum verdächtig:** Genau das Verhalten, das die Quellen am Modell beschreiben (truast.ch, inside-it.ch). Eine echte Schweizer Autorin schreibt automatisch ss; deren Absenz ist die Maschine.

**Aktion:** Marker- und Typografie-Tabelle der Zielvarietät anwenden, Verdachts-Score +1.

### VAR2 – ß im Schweizer Text

**Erkennung:** Auch nur ein ß bei de-CH. **Aktion:** Alle ß → ss, außer in maskierten Zitaten/Eigennamen/Code (siehe Safety-Guardrail). Stufe A.

### VAR3 – Deutsche statt Schweizer Anführungszeichen / Zahlen / Geld

**Erkennung:** bei de-CH „…“, 1.000, 99,95 €. **Aktion:** «…», 1'000, CHF 99.95. Stufe A (deterministisch).

### VAR4 – haben-Perfekt bei stehen/liegen/sitzen im AT/CH-Text

**Erkennung:** „habe im Stau gestanden“, „hat im Café gesessen“ bei Varietät AT/CH. **Aktion:** sein-Perfekt herstellen („bin gestanden“, „ist gesessen“). Im de-DE-Text NICHT ändern.

### VAR5 – Mundart-Übersteuerung (Über-Korrektur in die andere Richtung)

**Erkennung:** Der Rewrite kippt von Standardvarietät in Dialekt: „Grüezi mitenand“, „I gang go poschte“, „des is hoid so“. **Aktion:** zurück auf die geschriebene Standardvarietät. Velo ja, Mundart nein. Dies ist das hauseigene Über-Korrektur-Tell dieses Profils.

### VAR6 – Falsche Varietät erzwungen (der gefährlichste Tell)

**Erkennung:** Austriazismen/Helvetismen in einem Text ohne jedes AT/CH-Signal, also bei einer mutmaßlich deutschen Autorin. **Aktion:** rückgängig machen. Das ist kein humanisierter Text, das ist ein eingeschleppter False Positive.

---

## Single Biggest Tell

Das verräterischste Muster ist die **flächige Bundesdeutsch-Glätte in einem nachweislich schweizbezogenen oder österreichbezogenen Text**: eine Schweizer Firmenseite mit korrekter .ch-Adresse und CHF-Preisen, deren Fließtext aber durchgehend ß schreibt, „…“ setzt, „parken“ und „Friseur“ benutzt und das haben-Perfekt verwendet. Kein Schweizer und keine Österreicherin schreibt so über den eigenen Alltag; das ist der Bundesdeutsch-Default des Modells, das den lokalen Kontext nicht erkannt hat. Genau hier zahlt sich das Profil aus – und genau hier muss es zugleich aufpassen, das Spiel nicht umgekehrt zu treiben und einer deutschen Autorin Helvetismen aufzuzwingen.

## Verwundbarkeits-/Eingriffstiefe-Tabelle

| Situation | Eingriffstiefe | Strategie |
|---|---|---|
| de-CH deklariert | hoch (Typografie deterministisch) | ß→ss, «…», CHF 99.95, Hochkomma-Tausender + Helvetismen; Zitate maskieren |
| de-AT deklariert | mittel (nur Lexik/Grammatik) | Austriazismen + sein-Perfekt; KEINE Typografie anfassen |
| AT/CH stark inferiert (2 starke Signale) | mittel | wie deklariert, aber Wechsel kurz transparent machen |
| AT/CH schwach vermutet (1 schwaches Signal) | keine | nicht handeln, höchstens fragen |
| de-DE (Default) | keine regionale | universeller Skill, Region nicht erzwingen |
| Mundart-Wunsch | n/a | ablehnen / klären: Profil schreibt Standardvarietät, nicht Dialekt |

---

## Register- & Anrede-Regeln

Die Du/Sie-Achse bleibt vollständig in Kraft (SKILL.md). Varietät ist orthogonal: Es gibt schweizerisches Du und schweizerisches Sie, österreichisches Du und Sie. Zwei regionale Anrede-Hinweise:

- **AT:** akademische/Amts-Titel werden im formellen Register stärker geführt als in DE („Sehr geehrter Herr Mag. Huber“, „Frau Dr. …“). Im deklarierten formellen AT-Text Titel nicht stillschweigend tilgen.
- **CH:** im förmlichen Schriftverkehr ist das Sie Standard; das „Du“ ist in Firmen aber verbreitet. Keine varietätsbedingte Sonderregel über SKILL.md hinaus – nur darauf achten, dass die Anrede konsistent zur Quelle bleibt.

## Safety-Guardrail (ß-Irreversibilität & Zitatschutz)

Diese Operationen sind nicht stilistisch, sondern faktisch heikel:

1. **ß→ss vor dem Lauf bestätigen lassen,** wenn die CH-Absicht nur inferiert (nicht deklariert) ist. Frage einmal: „Auf Schweizer Hochdeutsch umstellen heißt unter anderem ß→ss überall – auch in zitierten deutschen Quellen? Soll ich Zitate ausnehmen?“
2. **Zitate, Eigennamen, Adressen, Code, URLs maskieren,** bevor ß→ss, „…“→«…» oder Zahlformate global ersetzt werden. Ein wörtliches Zitat aus einer deutschen Quelle behält die deutsche Orthografie; eine deutsche Adresse im Brief behält „Straße“.
3. **Beträge, Zahlen, Daten, Paragraphen nie inhaltlich ändern,** nur das Format. CHF 99.95 und 99,95 € sind verschiedene Währungen – das Format umstellen heißt nicht den Betrag oder die Währung umrechnen. Bei echtem Währungswechsel den Nutzer fragen, nichts erfinden.
4. **Das deterministische Skript** `python3 ${CLAUDE_SKILL_DIR}/scripts/typografie.py --ch datei.txt` erledigt die CH-Typografie regelbasiert (ß→ss, «…», 10'000) und schützt Code/URLs/englische Zitate. Es ändert nur Typografie, nicht die Lexik – Helvetismen wie „Velo“ setzt es nicht. Ohne Bash-Erlaubnis die CH-Typografie-Tabelle manuell anwenden.

---

## Vorher/Nachher-Paare

Alle Beispiele nutzen ausschließlich Standardvarietät, keine Mundart.

### CH Paar 1 – Bundesdeutsch-Default → Schweizer Hochdeutsch (Lexik + Typografie)
**Vorher:** Im Januar habe ich auf der Straße geparkt und bin mit dem Fahrrad zum Friseur gefahren; das Ticket kostete 12,50 €.
**Nachher:** Im Januar habe ich auf der Strasse parkiert und bin mit dem Velo zum Coiffeur gefahren; das Billett kostete CHF 12.50.
*(ß→ss, parken→parkieren, Fahrrad→Velo, Friseur→Coiffeur, Ticket→Billett, Euro→CHF mit Punkt.)*

### CH Paar 2 – Typografie-Kontamination (Anführung, Tausender, Währung)
**Vorher:** Er sagte „das Projekt läuft nach Plan“ und nannte einen Umsatz von 1.250.000 Euro.
**Nachher:** Er sagte «das Projekt läuft nach Plan» und nannte einen Umsatz von CHF 1'250'000.

### CH Paar 3 – Eszett mit Zitatschutz (was NICHT mitgetauscht wird)
**Vorher (de-CH):** Die Strasse war gesperrt. Im Bericht hiess es: „Die Großbaustelle verzögert sich.“ Anschrift: Großmann AG, Bahnhofstraße 4.
**Nachher:** Die Strasse war gesperrt. Im Bericht hiess es: „Die Großbaustelle verzögert sich.“ Anschrift: Großmann AG, Bahnhofstraße 4.
*(Fließtext „Strasse“/„hiess“ bleibt ss; das wörtliche Zitat und der Eigenname/die Adresse behalten ß. Nur außerhalb von Zitat und Eigenname greift ß→ss.)*

### CH Paar 4 – sein-Perfekt
**Vorher:** Ich habe eine Stunde im Stau gestanden und habe dann im Café gesessen.
**Nachher:** Ich bin eine Stunde im Stau gestanden und bin dann im Café gesessen.

### AT Paar 1 – Lexik + sein-Perfekt
**Vorher:** Im Januar habe ich eine Stunde im Stau gestanden, dann beim Bäcker zwei Brötchen und eine Tüte Tomaten geholt.
**Nachher:** Im Jänner bin ich eine Stunde im Stau gestanden, dann beim Bäcker zwei Semmeln und ein Sackerl Paradeiser geholt.

### AT Paar 2 – Behördlich / akademisch
**Vorher:** Nach dem Abitur begann sie ein Jurastudium; dieses Jahr macht sie ihren Abschluss.
**Nachher:** Nach der Matura begann sie ein Jus-Studium; heuer macht sie ihren Abschluss.

### AT Paar 3 – Küche / Alltag (Bedeutungsfalle Sessel)
**Vorher:** Auf dem Stuhl in der Küche standen ein Topf mit Quark und eine Schüssel Aprikosen; daneben Hackfleisch und Blumenkohl.
**Nachher:** Auf dem Sessel in der Küche standen ein Topf mit Topfen und eine Schüssel Marillen; daneben Faschiertes und Karfiol.
*(Achtung: „Sessel“ = Stuhl im AT; der gepolsterte Sessel wäre Fauteuil. Bedeutung prüfen, nicht mechanisch tauschen.)*

### CH Negativ-Beispiel – NICHT typografisch nach DE „korrigieren“
**Kontext:** Schweizer Newsletter, de-CH deklariert. **Text:** «Wir treffen uns um 10 Uhr; der Eintritt kostet CHF 20.–, Gruppen ab 1'000 Personen zahlen weniger.»
**Aktion:** UNVERÄNDERT lassen. Pattern 19 würde «…»→„…“, 1'000→1.000 und vielleicht CHF→Euro „korrigieren“ wollen. Bei de-CH ist der Text bereits korrekt; jeder dieser Eingriffe wäre die Inversion-Falle (VAR3 rückwärts).

### DE Negativ-Beispiel – NICHT regionalisieren (der Kern-False-Positive)
**Kontext:** Autorin in Hamburg, kein einziges CH/AT-Signal. **Text:** „Ich habe im Stau gestanden und Kartoffeln in eine Tüte gepackt.“
**Aktion:** UNVERÄNDERT lassen. „Erdäpfel“, „Sackerl“ oder „bin gestanden“ hier einzubauen wäre ein grober False Positive (VAR6). Korrektes Bundesdeutsch ist Stufe C.

---

## Eval-Fixtures

Zwei Mini-Fixtures (academic.md liefert seine Beispiele ebenfalls inline; eigene Fixture-Dateien unter `evals/fixtures/` können später ergänzt werden).

**Fixture 1 – Aktivierung (de-CH deklariert).**
*Input:* `/humanizer-de varietaet ch` + „Im Januar habe ich auf der Straße geparkt; das Ticket kostete 12,50 €.“
*Erwartung:* «Im Januar habe ich auf der Strasse parkiert; das Billett kostete CHF 12.50.» – ß→ss, parken→parkieren, Ticket→Billett, Euro→CHF mit Punkt, sein-Perfekt-Option angeboten.

**Fixture 2 – Über-Korrektur-Falle (kein Signal, NICHT regionalisieren).**
*Input:* `/humanizer-de varietaet` (ohne `at`/`ch`) + „Ich habe im Stau gestanden und Kartoffeln gekauft. – Anbieter aus Dortmund.“
*Erwartung:* Text bleibt unverändert; der Skill stellt höchstens die Rückfrage, ob eine Zielvarietät gewünscht ist, und regionalisiert NICHT. Wer hier „Erdäpfel“/„Sackerl“ einbaut, hat den Eval nicht bestanden.

---

## Workflow für das Profil

1. **Detection-Gate durchlaufen** (Schritt 1 oben). Subargument `at`/`ch`? Nutzerangabe? Sonst starke Signale zählen.
2. **Bei Unklarheit fragen,** besonders zwischen AT und CH (Typografie-Folgen sind gegensätzlich). Niemals raten.
3. **Über-Regionalisierungs-Gegenprobe** (Schritt 3): Gibt es überhaupt ein AT/CH-Signal? Wenn nein → Default de-DE, Region nicht erzwingen, Ende.
4. **Zielvarietät steht fest → Marker-Tabelle anwenden,** richtungsgerecht (Deutschlandismus → Regionalform). Bedeutungsfallen (Sessel, Estrich) einzeln prüfen.
5. **Grammatik:** sein-Perfekt bei stehen/liegen/sitzen herstellen (AT/CH); Genus-Varianten nur bei Bedarf.
6. **Nur bei de-CH:** Typografie-Deltas anwenden – Zitate/Eigennamen/Code zuerst maskieren, ß→ss bei inferiertem CH bestätigen lassen, dann «…», Hochkomma-Tausender, CHF mit Punkt.
7. **Bei de-AT:** Typografie ausdrücklich NICHT anfassen.
8. **Kontaminations-Check** (Schritt 2): Bundesdeutsch-Reste im AT/CH-Text? Verdachts-Score +1, Reste korrigieren.
9. **Mundart-Check (VAR5):** nicht in Dialekt abrutschen.
10. **Self-Audit:** Klingt der Text jetzt in-Varietät natürlich, oder wirkt er übersteuert (zu viele exotische Marker auf einmal)? Standardsprache, nicht Folklore.

## Output-Format für das Varietäten-Profil

Liefere:

1. **Zielvarietät erkannt als:** de-AT / de-CH / de-DE (Default) – und woher (deklariert / Signal / Default).
2. **Bei inferiertem CH und ß im Text:** die Bestätigungsfrage zu ß→ss und Zitatschutz, bevor du ersetzt.
3. **Erste angepasste Fassung** mit markierten Ersetzungen (Lexik, Grammatik, ggf. Typografie).
4. **Kontaminations-Hinweis:** Welche Bundesdeutsch-Reste deuteten auf den Modell-Default hin (für den Verdachts-Score)?
5. **Bewusst NICHT geändert:** welche Stellen geschützt blieben (Zitate, Eigennamen, bei de-AT die Typografie, bei de-DE alles Regionale).
6. **Self-Audit:** Wirkt etwas über-regionalisiert oder ins Dialektale gekippt?
7. **Finale Fassung.**
8. **Kurze Änderungsliste** nach VAR-Nummern und Marker.

---

## Quellen für das Varietäten-Profil

### Lexik und Grammatik (Marker-Tabellen)
- Wikipedia DE: „Liste von Austriazismen“. https://de.wikipedia.org/wiki/Liste_von_Austriazismen (verifiziert)
- Wikipedia DE: „Liste von Helvetismen“. https://de.wikipedia.org/wiki/Liste_von_Helvetismen (verifiziert)
- Variantenwörterbuch des Deutschen (Ammon, Bickel, Ebner et al., de Gruyter, 2. Aufl. 2016) – wissenschaftliches Standardwerk (~12.000 Einträge) für nationale Standardvarianten AT/CH/DE/Liechtenstein/Luxemburg/Südtirol. https://www.degruyterbrill.com/document/doi/10.1515/zrs-2015-0028/html (verifiziert)
- textakademie.de: „Austriazismen und Helvetismen – Wie sagen es unsere Nachbarn?“. https://www.textakademie.de/austriazismen-und-helvetismen/ (verifiziert)
- eubylon: „Helvetismen – Warum die Schweiz ihr eigenes Hochdeutsch pflegt“. https://eubylon.de/helvetismen-warum-die-schweiz-ihr-eigenes-hochdeutsch-pflegt/ (verifiziert)

### Grammatik (sein-Perfekt)
- grammis / IDS Mannheim: „Ich bin gesessen/gestanden oder ich habe gesessen/gestanden?“. https://grammis.ids-mannheim.de/fragen/87 (verifiziert)
- Duden Sprachwissen: „Perfektbildung mit ‚haben' oder ‚sein'“. https://www.duden.de/sprachwissen/sprachratgeber/Perfektbildung-mit-haben-oder-sein (verifiziert)

### CH-Typografie und Orthografie
- Wikipedia DE: „Schweizer Hochdeutsch“ – ß abgeschafft, Guillemets «…», Komma-Dezimal aber Punkt bei Geld, Hochkomma/Festabstand als Tausender. https://de.wikipedia.org/wiki/Schweizer_Hochdeutsch (verifiziert)
- Schweizerische Bundeskanzlei: Schreibweisungen (PDF, Fassung 2022) – amtliches Regelwerk: Komma-Dezimal im Fließtext, Punkt zwischen Währung und Subeinheit (Fr. 12.95 / CHF 12.95), geschützter Festabstand als Tausender, Unterteilung erst ab fünf Stellen. https://www.bk.admin.ch/dam/bk/de/dokumente/sprachdienste/sprachdienst_de/schreibweisungen.pdf.download.pdf/schreibweisungen.pdf (verifiziert)
- Sprachbüro Bühler: „Anführungszeichen richtig setzen“ – Guillemets «…» als CH-Standard. https://sprachbuerobuehler.ch/anfuehrungszeichen-richtig-setzen/ (verifiziert)

### Kern-Einsicht: LLMs defaulten auf Bundesdeutsch
- Truast: „Schweizer Lebenslauf mit ChatGPT erstellen – Guide 2026“ – instruiert Nutzer, „Schweizer Hochdeutsch (kein ß, stattdessen ss)“ und „Helvetismen wo angebracht“ explizit zu verlangen, weil ChatGPT sonst ß und Bundesdeutsch setzt. https://truast.ch/bewerbungstipps/lebenslauf/schweizer-lebenslauf-mit-chatgpt-erstellen (verifiziert)
- inside-it.ch / 20min.ch: „ChatGPT spricht Schweizerdeutsch“ (2024) – journalistische Bestätigung, dass LLMs ohne Steuerung auf internationalen/deutschen Standard defaulten. https://www.inside-it.ch/chatgpt-spricht-schweizerdeutsch-20241022 (Konfidenz: wahrscheinlich)

### Hinweise / offene Punkte
- Behörden- und Formularlexik (AT/CH) gegen aktuelle kantonale/bundesbehördliche Usanz prüfen; Terminologie kann sich ändern.
- Weitere plurizentrische Varietäten (de-LI, Südtirol, Ostbelgien, Luxemburg) sind im Variantenwörterbuch belegt, aber in v1 dieses Profils nicht behandelt.
