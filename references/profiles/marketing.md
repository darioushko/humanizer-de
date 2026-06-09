# Marketing-Profil für humanizer-de

Erweitert den humanizer-de-Hauptskill um genre-sensitive Logik für deutsche Werbe- und Verkaufstexte: Copywriting, Landingpage- und Website-Copy, E-Commerce-Produkttexte, Newsletter und E-Mail-Marketing, Social-Ads. Eine eigene Sub-Sektion deckt die B2B-Cold-Email ab.

**Aufruf:** `/humanizer-de marketing [Text]`

> Dieses Profil schließt die im README eingeräumte Über-Korrektur. Der nackte Skill behandelt Trikolon (#10), Bullet-/Inline-Header-Listen (#16), Superlative/Werbesprache (#4) und „von … bis“-Spannweiten (#12) als bedingungslose Tells. In der Werbung sind das aber teils legitimes Handwerk. Die Kern-Arbeit dieses Profils ist deshalb eine große **Stufe-C-Inversion**: Persuasion ist hier der Auftrag, nicht der Fehler. Streiche nicht die Persuasion, streiche die Leere.

## Inhalt
- Anwendungsbereich & Sub-Genres
- Methodische Grundprinzipien
- Erkennungs-Heuristiken vor dem Rewrite
- Genre-Inversion (Stufe C) – der wichtigste Abschnitt
- Konkretheits-Test (Anti-Flattening-Anker)
- Domänen-Tells MKT1–MKT12
- Single Biggest Tell
- Sub-Genre-/Kanal-Verwundbarkeitstabelle
- Register- & Anrede-Regeln (Du/Sie)
- Sub-Sektion: B2B-Cold-Email (+ UWG/DSGVO-Inhalts-Caveat)
- 12 Vorher/Nachher-Paare
- Workflow
- Output-Format
- Komposition mit Geschwister-Skills
- Eval-Fixtures
- Quellen

> Hinweis: Die universelle A/B/C-Mechanik, die Stufe-C-Whitelist, die Über-Korrektur-Regel, der Verdachts-Score und die Register-Detection liegen in SKILL.md. Dieses Profil **erbt** sie und ergänzt nur die werblichen Spezifika. Den „Persönlichkeit und Seele“-Block aus SKILL.md wendest du hier sinngemäß an: Marken-Stimme ist erwünscht, sterile Spec-Sheet-Prosa ist genauso ein Fehler wie Buzzword-Slop.

---

## Anwendungsbereich & Sub-Genres

Das Profil deckt deutschsprachige werbliche Verkaufstexte ab. Die Eingriffstiefe variiert je Kanal (siehe Verwundbarkeitstabelle).

- **Landingpage / Website-Copy** – Hero, Nutzen-Sektion, Feature-Blöcke, Social Proof, CTA-Bereich.
- **E-Commerce-Produkttext** – Produktbeschreibung, Bullet-Spezifikationen, Kategorie-Texte.
- **Newsletter / E-Mail-Marketing** – Betreff, Pre-Header, Body, Abbinder mit CTA.
- **Social-Ad / Performance-Copy** – kurze Hooks, Primary Text, Headline-Varianten.
- **B2B-Cold-Email / Akquise** – eigene Sub-Sektion mit eigenen Tells und einem Rechts-Caveat.

**Nicht hier:** Reine Kleinanzeigen für Umzüge/Service-Ads → das ist Genre-Gebiet von `kleinanzeigen-umzuege` (Sie-Form, kein Em-Dash, Festpreis + Trust-Stack). LinkedIn-„Über mich“ und Personal-Branding-Posts für N&E/ViKANG → `ne-linkedin-writer` ist die Stimm- und Faktenautorität. Siehe „Komposition mit Geschwister-Skills“.

**Ausgelassene Pflicht-Sektion (mit Begründung):** Eine Halluzinations-/Safety-Guardrail wie in `academic.md` entfällt hier weitgehend. Marketing erfindet keine Paragraphen oder Befunde, deren falsche Glättung gefährlich wäre. ABER: Werbe-Claims können faktisch falsch oder rechtlich angreifbar werden (UWG, Heilversprechen, Preis-/Test-Aussagen). Deshalb gilt eine **abgespeckte Faktentreue-Regel**: Zahlen, Testurteile (Stiftung Warentest), Preise, Prozentwerte, Garantien, Auszeichnungen und Vergleichsaussagen NIE still erfinden oder verschärfen. Fehlt der Beleg, markiere die Stelle zur Prüfung, statt eine Zahl zu halluzinieren. Die Cold-Email-Sub-Sektion ergänzt einen UWG/DSGVO-Inhalts-Caveat.

---

## Methodische Grundprinzipien

Abgeleitet aus deutscher Copywriting-Praxis (Haufe Akademie, TEXTERCLUB), den Marketing-KI-Erkennungs-Quellen (ki-im-marketing.at, t3n, Wortliga) und der AIDA-/KISS-Tradition.

### Prinzip 1: Persuasion ist der Auftrag, nicht der Tell

Ein Werbetext SOLL überzeugen. Ein Trikolon, ein Superlativ, ein CTA, eine direkte Leseransprache, eine rhetorische Frage als Hook sind legitimes Handwerk. Der nackte Skill würde sie flaggen; dieses Profil schützt sie als Stufe C, solange ein Referent dranhängt.

### Prinzip 2: Frequenz und Kombination verraten die KI, nicht das Stilmittel

Deutsche Praktiker:innen (ki-im-marketing.at, timtextet) sagen übereinstimmend: Nicht das einzelne Mittel verrät den KI-Ursprung, sondern die **Häufung** (drei Buzzword-Trikolons im selben Absatz), die **Kombination** mit struktureller Über-Symmetrie (jeder Absatz gleich lang, jede Liste exakt drei Punkte, jeder Bullet mit gefettetem Header plus Wiederhol-Satz) und das **Fehlen eines Referenten**. Arbeite dichte-basiert, nicht wort-basiert.

### Prinzip 3: Konkretheits-Test statt Buzzword-Jagd

Jeder werbliche Claim braucht einen Referenten: Zahl, benanntes Feature, Kundenname, Quelle, Datum, konkreter Nutzen. „Die beste Lösung“ ohne Beleg ist Slop. „Von Stiftung Warentest mit gut (1,9) bewertet“ ist eine prüfbare Aussage und bleibt, auch wenn sie werblich klingt. Streiche nicht die Persuasion, streiche die Leere.

### Prinzip 4: Über-Korrektur flattet Copy zum Datenblatt

Das gefährlichste Versagen dieses Profils ist nicht zu wenig, sondern zu viel Eingriff. Wer jede Superlative, jeden CTA und jedes Trikolon tilgt, macht aus Verkaufstext eine lieblose Broschüre, die niemand zu Ende liest. Das ist ein eigenes Versagen, der Spiegel der „seelenlosen Prosa“-Warnung im Hauptskill. Density-Gating (Stufe B) ist Pflicht.

### Prinzip 5: Register liest sich aus Marken-Signalen, nicht aus einem Default

Du oder Sie hängt an der Marke, nicht an einer Voreinstellung. Junge D2C-Brand, Gaming, App, Community → meist Du. B2B-SaaS-Erstkontakt, Versicherung, Industrie, Steuerkanzlei → meist Sie. Lies die Anrede aus dem Bestandstext und halte sie konsistent. Im Zweifel fragen, nicht raten.

---

## Erkennungs-Heuristiken vor dem Rewrite

Bevor du humanisierst, klassifiziere den Text.

### Sub-Genre und Kanal erkennen

- CTA + Preis + Produktnutzen + Hero-Struktur → Landingpage.
- Bullet-Spezifikationen, Maße, Material, Lieferinfo → E-Commerce-Produkttext.
- Betreffzeile, Anrede, Abbinder, „Abmelden“-Bezug → Newsletter.
- Sehr kurz, ein Hook, eine Headline-Variante → Social-Ad.
- Erstkontakt an namentliche Empfänger:in, B2B, Pitch → Cold-Email (eigene Sub-Sektion).

### Härtegrad-Marker-Cluster (3+ im Absatz = KI sehr wahrscheinlich)

- Buzzword-Trikolon ohne Beleg: „innovativ, dynamisch und zukunftsorientiert“.
- „das volle Potenzial entfesseln“ / „auf das nächste Level heben“ / „Game-Changer“ / „revolutionär“, ohne dass etwas Neues benannt wird.
- Calque-Hook: „Tauchen Sie ein in …“ / „Wir nehmen Sie mit auf eine Reise“ / „In der heutigen schnelllebigen Welt“.
- Punktgetrennte Antithese als Aufmacher: „Es geht nicht um X. Es geht um Y.“ (2025/2026 der meistgenannte deutsche KI-Tell, t3n; onlinemarketing.de).
- „Die Zahlen sprechen für sich“, „X ist das Rückgrat von Y“, „aus unserem Alltag nicht mehr wegzudenken“ (Wortliga, Januar 2025).
- Em-Dash-Häufung statt Komma/Punkt; Title Case in deutschen Headlines.

### Strukturelle Über-Symmetrie (verstärkt den Verdacht)

- Alle Absätze gleich lang, alle Listen exakt drei Punkte.
- Jeder Bullet: gefetteter Header plus inhaltsgleicher Folgesatz.
- Keine einzige Modalpartikel, keine Marken-Stimme, austauschbar zwischen zehn Wettbewerbern.
- Doppelpunkt-Pointen in Serie: „Das Ergebnis: mehr Zeit.“ / „Die Folge: weniger Aufwand.“

---

## Genre-Inversion (Stufe C) – der wichtigste Abschnitt

Dies ist die Schutzliste gegen Über-Korrektur. Diese universellen Muster sind in der Werbung LEGITIM und dürfen NICHT isoliert geflaggt werden. Jeder Eintrag nennt den Trigger, der ihn nach Stufe B zurückkippt. Legitimität ist immer **bedingt an einen Referenten** (Konkretheits-Test).

### C-MKT1 – Trikolon (überschreibt #10)

Ein gezieltes Dreierglied ist ein klassisches Rhythmus- und Merk-Mittel der Werbung. „Schneller, leichter, günstiger.“ „Sehen. Wollen. Haben.“ Legitim.

*Kippt nach B, wenn:* mehr als ein Trikolon pro Absatz; oder das Triplett mit Synonymen aufgefüllt ist und keinen Inhalt trägt („präzise, sauber und sorgfältig“; „innovativ, dynamisch und zukunftsorientiert“).

### C-MKT2 – Du-Anrede und direkte Leseransprache (überschreibt #33)

Direkte Ansprache (Du oder Sie) ist im Copywriting Kern-Handwerk, nicht der „Sie-Wahn“-Tell. „Du sparst dir den Papierkram.“ „Sie buchen in zwei Minuten.“ Legitim, sofern markenkonsistent.

*Kippt nach B, wenn:* das Register innerhalb des Textes wechselt (Du↔Sie), oder die Ansprache nur Hülle ohne Aussage trägt („Du verdienst das Beste“ ohne Referent).

### C-MKT3 – CTA-Wiederholung (überschreibt #28 Signposting)

Ein klarer, aktiver Call-to-Action darf auf einer Landingpage mehrfach erscheinen (Hero, Mitte, Abbinder). „Jetzt 14 Tage kostenlos testen.“ „Rufen Sie an: 0821 …“ Das ist Conversion-Handwerk, kein Floskel-Tell.

*Kippt nach B, wenn:* der CTA passiv und zögerlich ist („Stehen wir Ihnen gerne zur Verfügung“, „Wir würden uns freuen“) – dann nach aktiv umschreiben.

### C-MKT4 – Rhetorische Frage als Hook (überschreibt Teil von #4)

Eine rhetorische Eröffnungsfrage ist ein legitimer Aufmacher: „Kennst du das, wenn der Monat zu Ende ist, bevor das Geld es ist?“ Legitim, sparsam.

*Kippt nach B, wenn:* mehrere rhetorische Fragen in Folge (Frage-Stakkato), oder die Frage generisch und beliebig ist („Möchten Sie erfolgreicher sein?“).

### C-MKT5 – „von … bis“ bei echter Produktspanne (überschreibt #12)

Eine geordnete, messbare Spanne ist legitim: „von 39 bis 199 Euro“, „von der ersten Skizze bis zum fertigen Druck“, „Größen von XS bis XXL“. Tell ist NUR die Pseudo-Spannweite mit inkommensurablen Enden: „von Start-ups bis zur Datenanalyse“.

*Kippt nach B, wenn:* die Endpunkte nicht auf derselben Skala liegen oder kein Bezug zur Skala besteht.

### C-MKT6 – Begründeter Superlativ (überschreibt #4)

Ein Superlativ MIT Beleg bleibt: „die schnellste Ladezeit im Test (0,8 s, Vergleich CHIP 03/2026)“, „von Stiftung Warentest mit gut (1,9) bewertet“, „über 12.000 verkaufte Exemplare“. Der Referent macht ihn prüfbar.

*Kippt nach B, wenn:* der Superlativ keinen Referenten hat: „die beste Lösung“, „einzigartig“, „führend“, „weltbekannt“ ohne Zahl, Quelle oder Vergleich.

### C-MKT7 – Knappheit und Dringlichkeit (wenn real)

„Nur bis Freitag“, „noch 8 Plätze“, „Aktion endet am 30.06.“ sind legitime Conversion-Mittel, **wenn sie wahr sind**.

*Kippt nach B (und wird zum Faktentreue-Fall), wenn:* die Knappheit erfunden ist (Dauer-Countdown, „nur noch heute“ jeden Tag) – nicht still glätten, sondern markieren.

### C-MKT8 – Nutzen-Bullets und Markenname-Wiederholung (überschreibt #16)

Kurze, parallele Nutzen-Bullets sind in E-Commerce und Landingpages Standard. Markennamen-Wiederholung ist gewollte Wiedererkennung, kein Tell.

*Kippt nach B, wenn:* jeder Bullet aus gefettetem Header plus inhaltsgleichem Wiederhol-Satz besteht (Bold-Keyword-plus-Doppelpunkt-Run), oder Bullets nur Adjektive ohne Nutzen aneinanderreihen.

> Profil-Override gegenüber SKILL.md: Diese acht C-MKT-Einträge ersetzen für werbliche Texte die strengere Default-Lesart der universellen Muster #4, #10, #12, #16, #28, #33. Im Konflikt gewinnt das Profil.

---

## Konkretheits-Test (Anti-Flattening-Anker)

Bevor du einen werblichen Satz streichst, mach den Test: **Steht nach dem Kürzen noch eine prüfbare Aussage?**

- Ein Satz mit Zahl, Name, Feature, Quelle oder konkretem Nutzen → bleibt, auch wenn er werblich klingt.
- Ein Satz, der nach dem Entfernen der Adjektive nichts Prüfbares mehr enthält → war Slop, raus oder mit Referent füllen.

Dieser Test ist gleichzeitig der Anti-Flattening-Schutz: Wer alle Persuasion tilgt, bekommt ein Datenblatt. Wer nur die belegfreie Leere tilgt, bekommt überzeugende, ehrliche Copy. „Es ist Marketing“ ist kein Freibrief, den Slop zu behalten – aber „klingt werblich“ ist auch kein Grund zu löschen, solange ein Referent dranhängt.

---

## Domänen-spezifische KI-Tells (MKT1 bis MKT12)

Diese ergänzen die universellen 36 Muster um werbliche Spezifika. Stufe in eckigen Klammern.

### MKT1 – Entfesseltes Promo-Vokabular [A]

**Erkennung:** „das volle Potenzial entfesseln“, „auf das nächste Level heben/bringen“, „Game-Changer“, „revolutionär“, „bahnbrechend“, „disruptiv“ – ohne dass etwas konkret Neues benannt wird.

**Vorher:** „Unsere Software entfesselt das volle Potenzial Ihres Vertriebs und hebt ihn auf das nächste Level.“

**Nachher:** „Die Software schlägt jedem Vertriebler morgens die drei heißesten Leads vor. Drei Kund:innen melden im Schnitt 18 Prozent mehr Abschlüsse.“

### MKT2 – Entkernte Buzzword-Kette [A]

**Erkennung:** Adjektiv-Triplett oder -Kette ohne Inhalt: „innovativ, dynamisch und zukunftsorientiert“, „effizient, skalierbar und nahtlos“, „ganzheitlich, modern und kundenzentriert“.

**Vorher:** „Wir sind ein innovatives, dynamisches und zukunftsorientiertes Unternehmen.“

**Nachher:** „Wir bauen seit 2015 Buchhaltungssoftware für Handwerksbetriebe. 4.000 Betriebe nutzen sie täglich.“

### MKT3 – Calque-Hook [A]

**Erkennung:** „Tauchen Sie ein in …“, „Wir nehmen Sie mit auf eine Reise“, „Entdecken Sie eine Welt voller Möglichkeiten“, „In der heutigen schnelllebigen Welt“.

**Vorher:** „Tauchen Sie ein in eine Welt voller Möglichkeiten.“

**Nachher:** „Mit dem Tool erstellst du Angebote in zwei Minuten statt in zwanzig.“

### MKT4 – Punktgetrennte Antithese als Aufmacher [A]

**Erkennung:** „Es geht nicht um X. Es geht um Y.“ / „Das ist nicht nur X. Das ist Y.“ als Hook. 2025/2026 der meistgenannte deutsche KI-Tell (t3n; onlinemarketing.de). Einzeln rhetorisch zulässig, als Aufmacher plus Häufung ein Tell.

**Vorher:** „Es geht nicht um mehr Tools. Es geht um die richtige Haltung.“

**Nachher:** „Mehr Tools haben uns nie geholfen. Was zählt, ist, dass das Team sie auch nutzt.“

### MKT5 – Doppelpunkt-Pointen-Serie [B]

**Erkennung:** Mehrere „Das Ergebnis: …“ / „Die Folge: …“ / „Das Beste daran: …“ in Serie als Pointen-Ersatz (verstärkte Form nach dem Em-Dash-Fix, Stand Nov 2025).

**Vorher:** „Das Ergebnis: mehr Zeit. Die Folge: weniger Stress. Das Beste daran: kein Mehraufwand.“

**Nachher:** „Du sparst pro Woche rund vier Stunden, ohne dass du etwas umstellen musst.“

### MKT6 – Superlativ ohne Referent [B]

**Erkennung:** „die beste Lösung“, „einzigartig“, „führend“, „weltbekannt“, „Marktführer“ ohne Zahl, Quelle oder Vergleich. Mit Beleg ist das Stufe C (siehe C-MKT6).

**Vorher:** „Wir bieten die beste und einzigartige Lösung am Markt.“

**Nachher:** „In zwei unabhängigen Tests (CHIP 03/2026, Computerbild 05/2026) lag unsere Ladezeit unter einer Sekunde – schneller als alle vier Wettbewerber im Vergleich.“

### MKT7 – „Maßgeschneidert / ganzheitlich / Rundum-sorglos“ [B]

**Erkennung:** „maßgeschneiderte Lösung“, „ganzheitlicher Ansatz“, „Rundum-sorglos-Paket“, „individuell auf Sie zugeschnitten“ als Platzhalter für ein konkretes Leistungsversprechen.

**Vorher:** „Unser ganzheitlicher, maßgeschneiderter Ansatz lässt keine Wünsche offen.“

**Nachher:** „Du bekommst Domain, Hosting, Design und Wartung aus einer Hand. Ein Ansprechpartner, eine Rechnung.“

### MKT8 – Falsche „von … bis“-Spannweite [B]

**Erkennung:** Inkommensurable Enden: „von Start-ups bis zur Datenanalyse“, „von der Idee bis zur Cloud“. Echte Skala ist Stufe C (siehe C-MKT5).

**Vorher:** „Wir begleiten Sie von der Vision bis zur Skalierung.“

**Nachher:** „Wir bauen Ihren Shop in vier Wochen und betreuen ihn danach: Updates, Backups, Support binnen 24 Stunden.“

### MKT9 – Zögerlicher Passiv-CTA [B]

**Erkennung:** „Stehen wir Ihnen gerne zur Verfügung“, „Wir würden uns freuen, von Ihnen zu hören“, „Zögern Sie nicht, uns zu kontaktieren“. Schwacher, konjunktiv-zögerlicher Abschluss statt klarer Handlungsaufforderung (TEXTERCLUB).

**Vorher:** „Bei Fragen stehen wir Ihnen jederzeit gerne zur Verfügung.“

**Nachher:** „Fragen? Rufen Sie an: 0821 123456. Oder antworten Sie einfach auf diese Mail.“

### MKT10 – Negativ-Parallelismus-Hook [B]

**Erkennung:** „Nicht nur X, sondern auch Y, Z und W“ als Aufzählungs-Hook. Leere Antithese.

**Vorher:** „Nicht nur effizient, sondern auch nachhaltig, skalierbar und zukunftssicher.“

**Nachher:** „Läuft auf Ökostrom und skaliert von 10 auf 10.000 Nutzer, ohne dass du etwas umbaust.“

### MKT11 – Bold-Keyword-plus-Doppelpunkt-Liste [B]

**Erkennung:** Jeder Bullet besteht aus gefettetem Schlagwort, Doppelpunkt und einem inhaltsgleichen Wiederhol-Satz. Verstärkte Form von #16.

**Vorher:**
> **Schnell:** Wir sind schnell.
> **Zuverlässig:** Auf uns ist Verlass.
> **Günstig:** Der Preis stimmt.

**Nachher:**
> - Angebot binnen 24 Stunden, sonst 50 Euro Gutschrift.
> - Festpreis ohne Nachträge.
> - Über 600 Bewertungen, Schnitt 4,8 von 5.

### MKT12 – Markdown-Bleeding und Chatbot-Reste [A]

**Erkennung:** Literale Sternchen `**fett**`, `[Linktext](url)`-Klammern oder übrig gebliebene Listen-Marker im Fließtext; Chatbot-Präambeln „Klar! Hier ist Ihr Werbetext“, „Ich hoffe, das hilft“.

**Aktion:** Markdown-Artefakte in echte Formatierung oder Klartext überführen; Chatbot-Reste komplett streichen.

---

## Single Biggest Tell

**Gestapeltes Promo-Vokabular ohne Produktversprechen.** Das verräterischste Muster der Werbe-KI ist die Kette aus entfesselten Superlativen und Buzzwords, die einen konkreten Nutzen ersetzt statt ihn zu transportieren: „Tauchen Sie ein in eine Welt voller Möglichkeiten und entfesseln Sie mit unserer bahnbrechenden, nahtlosen, ganzheitlichen Lösung das volle Potenzial Ihres Business – und heben Sie es auf das nächste Level.“ Nichts darin ist prüfbar: kein Feature, keine Zahl, kein Name, kein konkreter Nutzen. Der Mensch schreibt „spart dir acht Stunden pro Monat“; die KI schreibt „revolutioniert Ihre Effizienz“. Der Test: Streiche alle Adjektive und Superlative. Bleibt eine Aussage übrig? Wenn nein, war es Slop.

---

## Sub-Genre-/Kanal-Verwundbarkeitstabelle

Höhere Verwundbarkeit → aggressiveres Eingreifen gerechtfertigt. „Trikolon-Toleranz“ sagt, wie viel Dreierrhythmus im Kanal normal ist.

| Kanal | KI-Verwundbarkeit | Trikolon-Toleranz | Strategie |
|---|---|---|---|
| Landingpage-Hero | hoch | mittel | Promo-Stapel raus, einen klaren Nutzen plus einen CTA halten |
| Über-uns / Unternehmenstext | sehr hoch | niedrig | Buzzword-Ketten (MKT2) aggressiv aussortieren, Gründungsjahr/Zahlen rein |
| E-Commerce-Produkttext | mittel | mittel | Spezifikations-Bullets schützen, Marketing-Adjektive an Features binden |
| Newsletter-Body | mittel | hoch | Stimme erlauben, nur Promo-Stapel und Passiv-CTA korrigieren |
| Social-Ad-Hook | mittel-hoch | hoch | Antithese-Hook (MKT4) prüfen, ein gezielter Hook bleibt |
| B2B-Cold-Email | sehr hoch | niedrig | Spam-Opener raus, Personalisierung rein (eigene Sub-Sektion) |

---

## Register- & Anrede-Regeln (Du/Sie)

- **Default gibt es nicht.** Lies die Anrede aus dem Bestandstext und der Marke (siehe Prinzip 5). Wechsle sie nie stillschweigend.
- **Du-Signale:** junge D2C-/App-/Gaming-/Community-Marke, „Hey“, lockerer Ton, Vorname-Ansprache.
- **Sie-Signale:** B2B-Erstkontakt, Industrie, Versicherung, Steuer/Recht, gehobene Marken, Cold-Email an Unbekannte.
- **Konsistenz ist Pflicht:** kein Wechsel Du↔Sie im selben Text. Reflexiv „sich“ bleibt in der Sie-Form klein („melden Sie sich“).
- Bei Unklarheit → fragen, nicht raten (Hauptskill-Regel). → Konjugationstabellen in `references/register-detection.md`.

---

## Sub-Sektion: B2B-Cold-Email

Die Cold-Email ist ein eigenes Sub-Genre mit eigenen Legitimitäts- und Tell-Regeln. Sie ist sehr verwundbar, weil generische KI-Akquise hier besonders dicht auftritt.

### Cold-Email-Tells [A] – immer raus

- Spam-Opener: „Ich hoffe, diese E-Mail erreicht Sie gut“, „Ich wollte mich nur kurz vorstellen/melden“, „Ich hoffe, es geht Ihnen gut“.
- Fingierte Betreffe: „RE: Unser Termin“, „FWD: Anfrage“, „Wichtig!!“, Betreff in CAPS oder mit mehreren Ausrufezeichen.
- Hype-Pitch: „revolutionäre Lösung“, „dynamisches, innovatives Unternehmen“, „Marktführer in …“ ohne Beleg.
- Wir-zentrierter Aufbau: drei Absätze über die eigene Firma, bevor der Empfänger-Nutzen kommt.

### Cold-Email-Legitimität [C] – schützen

- **Kurzer Betreff** (4–7 Wörter, kein CAPS, kein Ausrufezeichen): „Lagerfläche 400 qm in Augsburg“.
- **Personalisierter erster Satz** mit echtem Empfänger-Bezug (Anzeige, Standort, Branche, Auslöser).
- **Problem-Lösung-Ergebnis-Pitch** in dieser Reihenfolge, knapp.
- **Ein niedrigschwelliger CTA**: „Passt ein 15-Minuten-Call am Donnerstag?“ statt „Buchen Sie jetzt eine Demo!“.

### Inhalts-Caveat zu UWG und DSGVO (kein Rechtsrat)

> B2B-Kaltakquise per E-Mail braucht in Deutschland in der Regel eine vorherige Einwilligung der Empfänger:in (§ 7 UWG; daneben DSGVO-Pflichten zu Datenverarbeitung und Werbewiderspruch). Dieser Skill bereinigt nur die **Sprache** des Textes, nicht die **Rechtslage** des Versands. Ob eine konkrete Cold-Email zulässig ist, ist eine Rechtsfrage; im Zweifel anwaltlich klären. Dies ist ein Hinweis zur inhaltlichen Einordnung, **keine Rechtsberatung**.

(Quelle für die inhaltliche Einordnung: § 7 UWG „Unzumutbare Belästigungen“; allgemein zur B2B-Cold-Email-Praxis b2b-datenbank.de. Verifiziere die Rechtslage am aktuellen Gesetzestext.)

### Cold-Email Vorher/Nachher

**Vorher:**
> Betreff: Großes Angebot nur heute!!
> Sehr geehrte Damen und Herren, ich hoffe, diese E-Mail erreicht Sie gut. Wir sind ein dynamisches, innovatives Unternehmen und bieten revolutionäre Lösungen, die Ihr Business auf das nächste Level heben.

**Nachher:**
> Betreff: Lagerfläche 400 qm in Augsburg
> Sehr geehrte Frau Brand, Sie suchen laut Ihrer Stellenanzeige eine zweite Lagerhalle in Augsburg. Wir vermieten 400 qm, fünf Minuten von Ihrem Standort, ab sofort verfügbar. Passt ein kurzer Anruf diese Woche?

---

## Vorher/Nachher-Paare

### Paar 1: Landingpage-Hero (Promo-Stapel → Nutzen)

**Vorher:** Unsere innovative, ganzheitliche Lösung hebt Ihr Business auf das nächste Level.

**Nachher:** Unsere Software bucht Ihre Belege automatisch. Drei Steuerkanzleien sparen damit rund acht Stunden pro Monat.

### Paar 2: Calque-Hook (Du-Brand)

**Vorher:** Tauchen Sie ein in eine Welt voller Möglichkeiten und entfesseln Sie Ihr volles Potenzial.

**Nachher:** Mit dem Tool erstellst du Angebote in zwei Minuten statt in zwanzig.

### Paar 3: Smart-Home-Produkttext (gestapeltes Promo → konkrete Schritte)

**Vorher:** Entfesseln Sie das volle Potenzial Ihres Zuhauses mit unserer bahnbrechenden, nahtlosen Smart-Home-Lösung.

**Nachher:** Licht, Heizung und Rollläden steuerst du per App oder Sprache. Einrichtung in 10 Minuten, kein Elektriker nötig. 30 Tage testen, sonst Geld zurück.

### Paar 4: Newsletter-Abbinder (Passiv-CTA → aktiv)

**Vorher:** Wir würden uns sehr freuen, Ihnen weiterhin zur Verfügung stehen zu dürfen.

**Nachher:** Fragen? Antworten Sie einfach auf diese Mail, wir melden uns am selben Tag.

### Paar 5: Negativ-Parallelismus (leer → belegt)

**Vorher:** Nicht nur effizient, sondern auch nachhaltig, skalierbar und zukunftssicher.

**Nachher:** Läuft auf Ökostrom und skaliert von 10 auf 10.000 Nutzer, ohne dass du etwas umbaust.

### Paar 6: Über-uns-Text (Buzzword-Kette → Geschichte mit Zahlen)

**Vorher:** Wir sind ein dynamisches, innovatives und kundenzentriertes Unternehmen mit langjähriger Erfahrung.

**Nachher:** Wir bauen seit 2015 Buchhaltungssoftware für Handwerksbetriebe. Heute nutzen sie 4.000 Betriebe, vom Ein-Mann-Maler bis zur Dachdeckerei mit 30 Leuten.

### Paar 7: Superlativ ohne Referent (B) → begründeter Superlativ (legitim, C)

**Vorher:** Wir bieten die beste und einzigartige Lösung am Markt.

**Nachher:** In zwei unabhängigen Tests (CHIP 03/2026, Computerbild 05/2026) lag unsere Ladezeit unter einer Sekunde, schneller als alle vier Wettbewerber im Vergleich.

### Paar 8: Doppelpunkt-Pointen-Serie (B) → ein konkreter Satz

**Vorher:** Das Ergebnis: mehr Zeit. Die Folge: weniger Stress. Das Beste daran: kein Mehraufwand.

**Nachher:** Du sparst pro Woche rund vier Stunden, ohne dass du etwas umstellen musst.

### Paar 9: Antithese-Hook (B) → klare Aussage

**Vorher:** Es geht nicht um mehr Leads. Es geht um die richtigen Prozesse.

**Nachher:** Mehr Leads haben uns nichts gebracht, solange die Hälfte im Funnel hängenblieb. Wir haben zuerst den Übergabeprozess zwischen Marketing und Vertrieb aufgeräumt.

### Paar 10: E-Commerce-Produkttext (Marketing-Adjektive an Features binden)

**Vorher:** Diese hochwertige, edle und langlebige Jacke ist der perfekte Begleiter für jedes Abenteuer.

**Nachher:** Die Jacke ist aus recyceltem Ripstop-Nylon (40 D), wasserdicht bis 10.000 mm Wassersäule und wiegt 280 Gramm in Größe M. Zwei Jahre Garantie auf Nähte und Reißverschluss.

### Paar 11: LEGITIME Copy – NICHT anfassen (Über-Korrektur-Falle)

**Original (bleibt unverändert):** Jetzt 14 Tage kostenlos testen. Ohne Kreditkarte. Jederzeit kündbar.

*Begründung:* Klarer, aktiver CTA mit konkreten, prüfbaren Bedingungen. Das Trikolon ist gewolltes Conversion-Handwerk (C-MKT1, C-MKT3). Kein Referent fehlt. Den Text zu „glätten“ würde nur Conversion-Substanz zerstören. Stufe C, nicht anfassen.

### Paar 12: LEGITIM mit echtem Trikolon und Beleg – NICHT anfassen (Über-Korrektur-Falle)

**Original (bleibt unverändert):** Schneller, leiser, sparsamer: Der neue Lüfter dreht mit 1.200 statt 1.800 U/min, bleibt unter 22 Dezibel und braucht 30 Prozent weniger Strom als das Vorgängermodell.

*Begründung:* Trikolon als Rhythmus-Mittel (C-MKT1), jeder Punkt mit messbarem Referenten (U/min, Dezibel, Prozent). Der Doppelpunkt ist hier funktional, keine Pointen-Serie. Stufe C, nicht anfassen.

---

## Workflow für das Profil

1. **Sub-Genre und Kanal erkennen** (Landingpage, E-Commerce, Newsletter, Social-Ad, Cold-Email). Bei Cold-Email die eigene Sub-Sektion plus UWG/DSGVO-Caveat anwenden.
2. **Anrede bestimmen** (Du/Sie) aus Bestandstext und Marke. Nie wechseln.
3. **Verdachts-Score bilden** (Hauptskill-Heuristik) auf Absatzebene; Eingriffstiefe danach.
4. **Stufe A entfernen** (MKT1–MKT4, MKT12, universelle A-Tells). Immer.
5. **Stufe B nur bei Dichte** ersetzen (MKT5–MKT11). Einzelvorkommen bei sonst überzeugender Copy stehen lassen.
6. **Stufe C / Genre-Inversion schützen** (C-MKT1 bis C-MKT8). Trikolon, Du, CTA-Wiederholung, rhetorische Frage, echte Spanne, begründeter Superlativ, echte Knappheit, Nutzen-Bullets NICHT flaggen.
7. **Konkretheits-Test auf jeden gekürzten Claim** anwenden: bleibt eine prüfbare Aussage? Fehlt ein Referent, mit Zahl/Name/Feature füllen oder zur Prüfung markieren – nicht halluzinieren.
8. **Anti-Flattening-Check:** Liest sich das Ergebnis wie überzeugende Copy oder wie ein Datenblatt? Marken-Stimme und einen klaren CTA bewahren.
9. **Self-Audit:** Was klingt noch verräterisch KI-generiert (Promo-Stapel, Antithese-Hook, Symmetrie)?
10. **Finale Fassung** plus, wo nötig, Faktentreue-Hinweis (Preise, Tests, Garantien zu verifizieren).

## Output-Format für Marketing-Profil

Liefere:

1. **Kanal und Anrede erkannt als:** [Klassifikation, Du/Sie].
2. **Verdachts-Score-Band** (niedrig/mittel/hoch).
3. **Erste humanisierte Fassung** mit markierten Ersetzungen.
4. **Faktentreue-Hinweis:** Welche Zahlen, Preise, Testurteile, Garantien sollten verifiziert werden? (Bei Cold-Email zusätzlich der UWG/DSGVO-Caveat.)
5. **Stufe-C-Hinweis:** Welche werblichen Mittel wurden bewusst NICHT geändert, weil sie legitimes Handwerk mit Referent sind?
6. **Self-Audit:** verbleibende Tells.
7. **Finale Fassung** nach Audit.
8. **Kategorisierte Änderungsliste** (MKT1–MKT12 plus universelle A/B-Marker).

---

## Komposition mit Geschwister-Skills

- **ne-linkedin-writer:** Für N&E-/ViKANG-LinkedIn-Posts und Personal-Branding ist `ne-linkedin-writer` die Stimm- und Faktenautorität (Anti-Fabrication, evidenzgeleitete Voice). Das Marketing-Profil läuft als deutscher Sprach-Pass NACH dessen Entwurf und übernimmt dessen Banned-Vocab als deutschen Stufe-A-Seed (englisch „delve, leverage, robust, seamless, unlock, foster“ → deutsch „eintauchen, nutzen, robust, nahtlos, entfesseln, fördern“). Die Marken-Stimme NICHT überschreiben.
- **sales-enablement (EN):** liefert die Struktur (10- bis 12-Slide-Deck, One-Pager, Objection-Doc, Demo-Skript). Das Marketing-Profil greift NICHT in die Struktur ein. Wenn ein Sales-Asset auf Deutsch ausgespielt wird, ist `marketing.md` der Sprach-Pass. Trikolon und Bullets sind hier per `sales-enablement`-Konvention gewollt → Stufe C.
- **kleinanzeigen-umzuege:** ist die Genre-Autorität für Kleinanzeigen (Sie-Form, kein Em-Dash, Festpreis plus Trust-Stack aus Versicherung, Familienbetrieb, MwSt-Rechnung). Erkennst du, dass ein Text eine Kleinanzeige für Umzüge/Service ist, verweise dorthin, statt generische Marketing-Regeln zu erzwingen.

---

## Eval-Fixtures

Mindestens je ein „muss geändert werden“- und ein „muss bleiben“-Fall (Über-Korrektur-Falle). An die Stufen-Definitionen gebunden, nicht an exakte Formulierungen.

```json
[
  {"profile": "marketing", "type": "must_change",
   "input": "Unsere innovative, ganzheitliche Lösung hebt Ihr Business auf das nächste Level.",
   "reason": "MKT1+MKT2 Promo-Stapel ohne Referent",
   "expect_removed": ["innovative", "ganzheitliche", "nächste Level"],
   "expect_present": ["konkreter Nutzen oder Zahl/Feature"]},
  {"profile": "marketing", "type": "must_change",
   "input": "Es geht nicht um mehr Tools. Es geht um die richtige Haltung.",
   "reason": "MKT4 punktgetrennte Antithese als Aufmacher"},
  {"profile": "marketing", "type": "must_change",
   "input": "Betreff: Großes Angebot nur heute!! Sehr geehrte Damen und Herren, ich hoffe, diese E-Mail erreicht Sie gut.",
   "reason": "Cold-Email-Spam-Opener + fingierter Betreff"},
  {"profile": "marketing", "type": "must_keep",
   "input": "Jetzt 14 Tage kostenlos testen. Ohne Kreditkarte. Jederzeit kündbar.",
   "reason": "legitimer aktiver CTA mit prüfbaren Bedingungen (C-MKT3), kein KI-Tell"},
  {"profile": "marketing", "type": "must_keep",
   "input": "Schneller, leiser, sparsamer: 1.200 statt 1.800 U/min, unter 22 Dezibel, 30 Prozent weniger Strom.",
   "reason": "Trikolon mit messbarem Referenten je Glied (C-MKT1, C-MKT6)"}
]
```

---

## Quellen für das Marketing-Profil

### Copywriting-Handwerk (Stufe-C-Legitimität)
- Haufe Akademie: „Copywriting lernen: So gelingt der Werbetext“ (AIDA, Kundennutzen vor Produktmerkmal, KISS, zielgruppengerechte Ansprache). https://www.haufe-akademie.de/blog/themen/marketing/copywriting-erfolgreiche-werbetexte-schreiben/ – Konfidenz: verifiziert.
- Funnelkunst: „Die AIDA-Formel“ (CTA-Wiederholung, direkte Ansprache, kurze Headlines als legitimes Handwerk). https://funnelkunst.de/aida-formel/ – Konfidenz: verifiziert.
- TEXTERCLUB: „Floskeln und Alternativen“ (Business-/Sales-Floskel → aktiver CTA, z. B. „Stehen wir Ihnen gerne zur Verfügung“ → „Rufen Sie einfach an“). https://www.texterclub.de/floskeln-und-alternativen/ – Konfidenz: verifiziert.

### Marketing-spezifische KI-Tell-Erkennung
- ki-im-marketing.at: „ChatGPT-Texte erkennen: Typische Merkmale von KI-generierten Texten“ (Buzzword-Bingo „revolutionieren/optimieren/aufs nächste Level“, Trikolon-Übernutzung, Em-Dash-Häufung; Kernprinzip: Frequenz und Kombination, nicht das Stilmittel). https://ki-im-marketing.at/blog/chatgpt-texte-erkennen-typische-merkmale-von-ki-generierten-texten – Konfidenz: verifiziert.
- t3n: „Gedankenstrich, Floskeln, Struktur: Wie du KI-generierte Texte erkennen kannst“ (2026) – „Es ist nicht …, sondern …“, „aufs nächste Level heben“, Em-Dash-in-Bullets; merkt an, dass die deutsche Evidenz der englischen hinterherhinkt. https://t3n.de/news/ki-texte-erkennen-gedankenstrich-floskeln-struktur-1736947/ – Konfidenz: verifiziert.
- Wortliga: „20 Top-KI-Floskeln im Januar 2025“ (Metaphern-Tells „X ist das Rückgrat von Y“, „aus unserem Alltag nicht mehr wegzudenken“, „Die Zahlen sprechen für sich“). https://wortliga.de/20-top-ki-floskeln-im-januar-2025/ – Konfidenz: verifiziert.
- onlinemarketing.de: „LinkedIn geht jetzt gegen typische ChatGPT Posts vor“ (21.05.2026) – „Nicht X – sondern Y“-Antithese, fragmentierte Ein-Zeilen-Absätze, Emoji-Listen, formelhafte Hooks; LinkedIns eigener Anti-Slop-Klassifikator. https://onlinemarketing.de/social-media-marketing/linkedin-geht-gegen-ai-slop-vor-typische-ki-schreibmuster – Konfidenz: verifiziert.
- besserschreibenmitki.de: „KI-Text klingt nach KI? 17 typische Muster + die Prompt-Fixes“ (12.01.2026) – Abstrakta-Überfluss „Effizienz/Mehrwert/Lösung“, „wichtig“-Behauptungen ohne Begründung, generische Begriffe, fehlende Ich-Erfahrung. https://besserschreibenmitki.de/ki-text-klingt-nach-ki-17-typische-muster-die-prompt-fixes/ – Konfidenz: verifiziert.
- TechCrunch: „OpenAI says it's fixed ChatGPT's em dash problem“ (14.11.2025) – Begründung, warum Doppelpunkt-Pointen und Bold-Listen die Em-Dash-Funktion übernommen haben. https://techcrunch.com/2025/11/14/openai-says-its-fixed-chatgpts-em-dash-problem/ – Konfidenz: verifiziert.

### Cold-Email / B2B
- b2b-datenbank.de: „Cold E-Mails im B2B: Die schlimmsten Betreffzeilen“ (Betreffzeilen- und Struktur-Konventionen, Spam vs. legitime Personalisierung). https://b2b-datenbank.de/blog/cold-e-mails-im-b2b-die-schlimmsten-betreffzeilen – Konfidenz: wahrscheinlich.
- § 7 UWG „Unzumutbare Belästigungen“ (gesetzliche Grundlage für die inhaltliche Einordnung der Cold-Email; am aktuellen Gesetzestext zu verifizieren). https://www.gesetze-im-internet.de/uwg_2004/__7.html – Konfidenz: gesetzlich (Inhalts-Caveat, keine Rechtsberatung).

### Forschungslücken
- Es existiert (Stand 2026) keine peer-reviewed deutsche Korpus-Frequenzstudie zu werblichem KI-Vokabular. Alle deutschen Floskel-Listen sind Praktiker-/Blog-Quellen; Konfidenz bleibt ehrlich „wahrscheinlich“ statt „belegt“.
- Per-Modell-Signaturen (Claude/Gemini/GPT-5) für deutsche Werbetexte sind nicht quantifiziert; die einzige peer-reviewed Fingerprint-Studie (Bitton et al. 2025, arXiv:2503.01659) benennt keine konkreten lexikalischen Werbe-Features.
