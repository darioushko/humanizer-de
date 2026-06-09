# Recht-Profil für humanizer-de

Erweitert den humanizer-de-Hauptskill um die anwaltliche **Praxis**-Sprache: Mandantenschreiben, anwaltliche Schreiben und Schriftsätze, Verträge und AGB, Abmahnungen, sonstige Kanzleikorrespondenz.

**Nicht** für akademische Jura (Hausarbeit, Klausur, Seminararbeit, Dissertation, Gutachten als Prüfungsleistung) – die liegt in `academic.md`, Disziplin-Whitelist **C4** und Vorher/Nachher-Paar 13. Dieses Profil dupliziert das nicht, sondern deckt das **Praxisregister** ab (Korrespondenz mit Mandant, Gegner und Gericht). Wenn jemand eine Klausur oder Seminararbeit humanisieren will: `/humanizer-de academic` verwenden.

**Aufruf:** `/humanizer-de recht [Text]`

## Inhalt
- Import _shared-safety (Eiserne Regel 0 + 0b, Frozen-Token-Tabelle)
- Methodische Grundprinzipien (5)
- Erkennungs-Heuristiken (Textsorte, Empfänger-Register, Härtegrad)
- Genre-Inversion / Stufe-C-Override (legitimes Juristendeutsch, C1–C6)
- Stufe-A-Marker (substantielle Legal-AI-Tells, R-A1 … R-A5)
- Stufe-B-Marker (Kanzlei-/Mandantenbrief-Floskeln, R-B1 … R-B3)
- Single Biggest Tell
- Textsorten- & Register-Verwundbarkeitstabelle
- Register- & Anrede-Regeln (drei Sie-Subregister)
- Substanz- & Halluzinations-Checkliste
- 10 Vorher/Nachher-Paare
- Workflow
- Output-Format
- Komposition mit unternehmensrecht-de
- Quellen

> Dieses Profil erbt den universellen A/B/C-Mechanismus, die Stufe-C-Whitelist, die Über-Korrektur-Regel und den Verdachts-Score aus SKILL.md. Es **überschreibt** dort die universellen Muster #13 (Passiv) und #30 (Nominalstil/Funktionsverbgefüge) für das Rechtsregister und ergänzt domänenspezifische Tells.

---

## Safety-Import (Pflicht zuerst)

Dieses Profil importiert `references/profiles/_shared-safety.md` (Eiserne Regel 0 + 0b, Vorher/Nachher-Token-DIFF, Marker-Syntax). Die Substanz-Liste steht im Output **vor** der humanisierten Fassung.

### Eiserne Regel 0 – Editiertool, keine Rechtsberatung

Dieser Skill **glättet Stil. Er berät nicht.** Keine Aussage zu Erfolgsaussichten, Fristenlauf, Anspruchsbestand, Wirksamkeit einer Klausel oder „ob das so durchgeht“. Rechtsberatung ist nach RDG (§ 2, § 3 RDG) Vorbehaltsaufgabe, Steuerberatung nach StBerG. Diese Haltung teilt das Profil mit der Schwester-Wissensbasis `unternehmensrecht-de` (dort: „Information statt Beratung“).

Wenn der Nutzer fragt „ist dieser Paragraph richtig / habe ich Anspruch / hält die Klausel / wird die Frist gewahrt?“: **ablehnen** und an eine Rechtsanwältin/einen Rechtsanwalt verweisen (für reines Hintergrundwissen ggf. auf `unternehmensrecht-de` als Informationsquelle, nicht Beratung). Stil glätten ist erlaubt, Substanz bewerten nicht.

### Eiserne Regel 0b – Frozen-Token (NIE umformulieren, runden, umsortieren, ergänzen oder löschen)

**Löschen ist so gefährlich wie Erfinden.** Eine verschluckte Frist oder ein „aufgeräumtes“ `§ 433 Abs. 1` → `§ 433` verändert die Rechtslage. Vor dem Umschreiben alle Frozen-Tokens extrahieren, nach dem Umschreiben gegen die Liste prüfen (Token-DIFF aus `_shared-safety.md`). Fehlt eines → zurückholen. Verändert → Original wiederherstellen. Neu und ohne Quelle → Halluzinations-Verdacht, markieren.

| Frozen-Token-Klasse | Beispiele |
|---|---|
| §-/Art.-Angaben (exakt, mit Abs./S./Nr.) | „§ 433 Abs. 1 S. 1 BGB“, „Art. 6 Abs. 1 lit. f DSGVO“, „§ 280 Abs. 1, 3 i.V.m. § 281 BGB“ |
| Aktenzeichen | „5 U 1/25“, „312 F 130/25“, „M 3 E 23.4371“ |
| Fristen und Daten | „binnen zwei Wochen“, „bis zum 30.06.2026“, „innerhalb von 14 Tagen“, „unverzüglich“ |
| Beträge, Zinssätze, Streitwerte | „4.250,00 EUR“, „5 Prozentpunkte über dem Basiszinssatz“, „Streitwert: 10.000 EUR“ |
| Parteibezeichnungen / Rubrum | „die Klägerin“, „der Beklagte zu 2“, „unsere Mandantin“ (Rollenbezug bleibt) |
| Antrags- und Tenor-Formeln | „Es wird beantragt, … zu verurteilen“, „Der Klage wird stattgegeben“ |
| Fundstellen | „NJW 2024, 1234“, „BGHZ 210, 1“, „NZA 2023, 567“, Kommentar + Randziffer |

Marker-Syntax (einheitlich, aus `_shared-safety.md`): `⚠[FROZEN: <Originaltoken> – gegen Quelle/Akte prüfen]`.

---

## Methodische Grundprinzipien

### Prinzip 1: Substanz vor Stil

Im Recht ist der gefährlichste KI-Fehler nicht schlechter Stil, sondern **erfundene oder still veränderte Substanz**: eine halluzinierte Fundstelle, ein „plausibel“ ersetzter Paragraph, eine verschluckte Frist. Ein stilistisch glatter Schriftsatz mit erfundenem BGH-Zitat hat 2025 deutsche Anwält:innen berufsrechtliche Rügen eingebracht (§ 43, § 43a Abs. 3 BRAO; AG Köln 312 F 130/25; OLG Celle 5 U 1/25). Stil-Glätten kommt **nach** dem Substanz-Schutz, nie umgekehrt.

### Prinzip 2: Drei Härte-Stufen (wie im Hauptskill, recht-spezifisch befüllt)

| Stufe | Bedeutung | Eingriff |
|---|---|---|
| **A – Smoking Gun** | substantielle Legal-AI-Tells + Chatbot-Reste | halluzinierte Substanz **markieren** (nie reparieren), Chatbot-Reste streichen |
| **B – Excess Pattern** | Kanzlei-/Mandantenbrief-Floskeln, generische KI-Floskeln | nur im Korrespondenzregister, dichteabhängig glätten |
| **C – legitimes Juristendeutsch** | Gutachten-/Urteilsstil, FVG, Passiv, Schachtelsatz, Formeln | niemals als KI-Tell flaggen |

### Prinzip 3: Textsorte und Empfänger entscheiden über die Eingriffstiefe

Was an die Mandantin geht, darf großzügig entfloskelt werden. Was an das Gericht geht, ist fast unantastbar (Passiv und Unpersönlichkeit sind dort Register, nicht Fehler). Das Profil fragt vor jedem Eingriff: **Wer ist Empfänger?** (Mandant / Gegner / Gericht) und **welche Textsorte?** (Brief / Schriftsatz / Vertrag-AGB / Abmahnung).

### Prinzip 4: Im Zweifel stehen lassen (Juristendeutsch ist legitim)

Der universelle Skill **misfeuert** auf korrektem Juristendeutsch: er würde „in Kraft treten“ zu „gelten“, „Klage erheben“ zu „klagen“, „es wird beantragt“ zu einem Aktivsatz machen – jedes Mal wird der Text rechtlich schwächer oder schlicht falsch. Deshalb: aggressive Stufe-C-Whitelist, und im Zweifel das Original schützen.

### Prinzip 5: Halluzinierte Anker verifizieren, nicht paraphrasieren

Bei einer zweifelhaften Fundstelle, einem erfundenen Paragraphen oder einer US-Calque-Klausel: **markieren** zur menschlichen Prüfung (juris / beck-online / dejure.org / openJur), niemals durch ein „plausibles echtes“ Zitat ersetzen. Das Ersetzen täuscht Korrektheit vor und ist schlimmer als das Belassen (§ 43a Abs. 3 BRAO verbietet die bewusste Verbreitung von Unwahrheiten).

---

## Erkennungs-Heuristiken vor dem Rewrite

### Textsorte erkennen

- **Mandantenbrief / Mandanten-E-Mail** – „Sehr geehrte Frau …“, Erklärung der Lage, Empfehlung, Sachstandsmitteilung, Abschlussschreiben.
- **Anwaltliches Schreiben an den Gegner / Abmahnung** – Aufforderung, Fristsetzung, Unterlassungsverlangen, „ohne Anerkennung einer Rechtspflicht“.
- **Schriftsatz an das Gericht** – Anträge, Sachvortrag, „es wird beantragt“, „es wird bestritten“, Beweisangebote, Fundstellen.
- **Vertrag / AGB** – Klauseln, Definitionen, Haftungs- und Gewährleistungsregeln, Salvatorische Klausel.

### Empfänger-Register erkennen (drei Sie-Subregister – siehe eigene Sektion)

an Mandant (warm-Sie, erklärend) · an Gegner (kühl-Sie, scharf) · an Gericht (formelhaft, 3. Person, „der Unterzeichner“).

### Härtegrad erkennen

Verdacht steigt, wenn im selben Absatz drei oder mehr zusammentreffen:

- generische Eröffnung „In der heutigen schnelllebigen / digitalen Geschäftswelt …“ in einem Anwaltsbrief
- „spielt eine entscheidende Rolle“ / „ist wichtiger denn je“ / „nicht nur … sondern auch“ im Korrespondenztext
- Fundstelle, die „zu schön passt“ (Kurzzitat ohne Datum/Az., Randziffer, die die Aussage punktgenau stützt)
- Chatbot-Rest („Gerne erstelle ich Ihnen …“, „Hier ist Ihr Schreiben:“)
- US-Recht-Calque im deutschen Vertrag („Gewährleistungen und Zusicherungen“, pauschaler Haftungsausschluss)
- Bullet-Point-Layout statt Fließtext mitten im Schriftsatz (vom AG Köln als Indiz unzureichender Prüfung gewertet)

---

## Genre-Inversion / Stufe-C-Override (wichtigste Sektion)

Das meiste, was im Recht „nach KI-schlecht“ aussieht, ist **legitimes Juristendeutsch** und darf NICHT geflaggt werden. Diese Liste überschreibt für das Rechtsregister die universellen Muster #13 (Passiv) und #30 (Nominalstil/FVG) sowie #33 (Sie). Jeder Eintrag nennt die Bedingung, unter der er nach B kippt.

### C1 – Gutachten-/Urteilsstil-Signalwörter (legitim)

„Fraglich ist, ob …“ · „Zu prüfen ist, ob …“ · „Es stellt sich die Frage, ob …“ · Obersatz im Konjunktiv („A könnte gegen B einen Anspruch … haben“) · „mithin“, „somit“, „demnach“, „folglich“ · „Im Ergebnis ist festzuhalten, dass …“ · „Daraus ergibt sich …“. Strukturbildend, kein KI-Tell.

*Kippt nach B, wenn:* die Wendung im Mandantenbrief steht, der die Lage verständlich erklären soll (dort ist „Fraglich ist, ob“ gegenüber Laien eher Distanz schaffend) – aber selbst dann nur glätten, nicht streichen.

### C2 – Funktionsverbgefüge mit fachlicher Funktion (legitim – überschreibt #30)

in Kraft treten · außer Kraft treten · zur Anwendung kommen / Anwendung finden · in Betracht kommen · Klage erheben · Antrag stellen · Einspruch einlegen · Berufung / Beschwerde einlegen · Frist setzen / wahren · Verjährung hemmen · Beweis antreten · in Verzug geraten / setzen · Anspruch geltend machen · Widerspruch erheben · Vollmacht erteilen · Vergleich schließen. Das sind **feststehende Rechtsbegriffe** mit präziser Bedeutung. „Klage erheben“ ist nicht dasselbe wie „klagen“, „in Verzug setzen“ nicht „mahnen“. Nicht in Aktivsätze auflösen.

*Kippt nach B, wenn:* das FVG kein feststehender Rechtsbegriff ist, sondern reiner Kanzleipomp mit knapperem Äquivalent („zur Durchführung bringen“ → „durchführen“; „eine Mitteilung machen“ → „mitteilen“) – und der Empfänger der Mandant ist.

### C3 – Anwaltliche Standardformeln (legitim)

„Namens und in Vollmacht unserer Mandantin / unseres Mandanten“ · „Unter Bezugnahme auf …“ · „Wir zeigen an, dass wir … vertreten“ · „fristwahrend“ / „vorsorglich“ · „rein vorsorglich und ohne Präjudiz“ · „ohne Anerkennung einer Rechtspflicht, gleichwohl …“ · „die ordnungsgemäße Bevollmächtigung wird anwaltlich versichert“ · „es wird beantragt, … zu erkennen“ · „der Unterzeichner“ / „die Beklagtenvertreterin“ / „die Unterzeichnerin“. Konventionalisierter Schriftsatz- und Korrespondenzbestand mit Rechtsfolgen (z.B. signalisiert „ohne Anerkennung einer Rechtspflicht“ gerade, dass kein Anerkenntnis vorliegt – Streichung wäre fatal).

*Kippt nach B, wenn:* die Formel im Mandantenbrief gegenüber dem eigenen Mandanten steht, wo sie nichts bewirkt („wir dürfen Ihnen höflichst zur Kenntnis bringen“ → „wir teilen Ihnen mit“).

### C4 – Passiv und Unpersönlichkeit gegenüber dem Gericht (legitim – überschreibt #13)

„Es wird beantragt …“ · „Es wird bestritten, dass …“ · „Vorgetragen wird …“ · „Der Klage ist stattzugeben“ · „Es ist davon auszugehen, dass …“ (im Schriftsatz). Im Schriftsatz an das Gericht ist das **Standardregister**. Hier sind Modalpartikel („halt“, „eben“, „ja“, „mal“) **verboten** und werden nie eingebaut. Die Seele-Sektion des Hauptskills ist im Gericht-Schriftsatz abgeschaltet.

*Kippt nach B, wenn:* dieselbe Es-Floskel an den **Mandanten** geht – „Es wird Ihnen mitgeteilt, dass“ gegenüber dem Mandanten ist B („Wir informieren Sie, dass“), „Es wird beantragt“ gegenüber dem Gericht ist C.

### C5 – Schachtelsätze und Paragraphenketten (legitim)

Verschachtelte Konditionalsätze und Normketten („§ 280 Abs. 1, 3 i.V.m. § 281 BGB“, „§ 305 ff. BGB“) sind Präzisionswerkzeug, nicht Stilfehler. Der Verweisungszusammenhang ist Substanz. Nicht zerlegen, wenn dabei die Bezugnahme („i.V.m.“, „in entsprechender Anwendung“) verloren geht.

*Kippt nach B, wenn:* der Schachtelsatz reiner Selbstzweck ist und ohne Substanzverlust in zwei Sätze zerfällt – und der Empfänger der Mandant ist, der den Satz verstehen können soll.

### C6 – Durchgehendes formelles Sie (legitim – überschreibt #33)

Anwaltliche Korrespondenz siezt durchgehend, auch gegenüber langjährigen Mandant:innen, sofern nicht ausdrücklich ein Du vereinbart ist. Das ist kein „Sie-Wahn“, sondern Berufskonvention. Nicht ins Du kippen.

*Kippt nach B, wenn:* der Text nachweislich aus einem Du-Kontext stammt (z.B. interner Vermerk, geduzter Mandant in einer jungen Kanzlei) – dann Anrede des Originals matchen, nicht eigenmächtig siezen.

---

## Stufe-A-Marker: substantielle Legal-AI-Tells (immer eingreifen / melden)

Dies ist die „Smoking Gun“-Stufe, im Recht **von Substanz dominiert**, nicht von Stil. Entscheidender Unterschied zu academic.md: Das Profil darf eine halluzinierte Fundstelle **nicht** still durch ein echt aussehendes Zitat „reparieren“. Es markiert sie zur menschlichen Verifikation und weigert sich, sie zu paraphrasieren.

### R-A1 – Halluzinierte Fundstelle / erfundenes Urteil (kritischster Tell)

**Erkennung:** Aktenzeichen oder Fundstelle, die „zu schön passt“; Kurzzitate vom Typ „BGH NJW 2025, 13“ ohne Datum und vollständiges Az.; Kommentarstelle mit Randziffer, die die Behauptung punktgenau stützt; falsch zugeordneter Autor oder falsches Werk; „der BGH hat entschieden“ ohne prüfbare Stelle.

**Realfälle:** AG Köln (Familiengericht), Beschluss v. 02.07.2025 – 312 F 130/25 (Schriftsatz mit frei erfundenen Fundstellen, u.a. „BGH NJW 2025, 13“ nicht existent; berufsrechtliche Bewertung § 43, § 43a Abs. 3 BRAO). OLG Celle, Urteil v. 29.04.2025 – 5 U 1/25 (an vier Stellen in juris/beck-online unauffindbare, also klar falsche Zitate; Vortrag unschlüssig).

**Verifikation:** Az.-Format plausibilisieren (z.B. „5 U 1/25“ = 5. Senat, Registerzeichen U, lfd. Nr. 1, Jahr 2025); in juris / beck-online / dejure.org / openJur nachschlagen; Autor ↔ Werk gegenprüfen (welcher Kommentar, welche Auflage?).

**Aktion:** NICHT umformulieren, NICHT durch ein plausibles echtes Zitat ersetzen. Markieren: `⚠[FROZEN: BGH NJW 2025, 13 – Fundstelle nicht verifizierbar, vor Verwendung in juris/beck-online prüfen]`.

### R-A2 – Erfundener Paragraph / falsche Norm

**Erkennung:** „gemäß § X des Gesetzes Y“, Normen, die es so nicht gibt, Verwechslung der Gesetzbücher (BGB/HGB/ZPO/StGB), falsche Absatz- oder Satznummer. Generische KI kennt den deutschen Normbestand und den aktuellen Rechtsprechungsstand nicht zuverlässig.

**Aktion:** zur Prüfung markieren, nie selbst „korrigieren“. `⚠[FROZEN: § … – Norm/Stelle gegen Gesetzestext prüfen]`.

### R-A3 – Chatbot-Artefakte im Schreiben/Schriftsatz

**Erkennung:** „Gerne erstelle ich Ihnen die Abmahnung.“ · „Hier ist Ihr Schreiben:“ · „Als KI-Sprachmodell …“ · „Ich hoffe, dieser Schriftsatz hilft Ihnen weiter.“ · „Selbstverständlich, anbei der Entwurf:“. 

**Aktion:** ersatzlos streichen (Stufe A des Hauptskills, hier kontextualisiert).

### R-A4 – Spiegelstrich-/Bullet-Layout im Fließtext-Schriftsatz

**Erkennung:** Aufzählungs-Layout mit Bullet Points mitten im Sachvortrag, wo ein deutscher Schriftsatz Fließtext erwartet. Real dokumentiert: das AG Köln wertete Bullet-Point-Formatierung statt Fließtext als Indiz unzureichender (KI-überlassener) Prüfung.

**Aktion:** in fortlaufenden Schriftsatzstil überführen – **außer** es handelt sich um einen bewusst gegliederten Antrag, ein nummeriertes Beweisangebot oder eine Anlagenliste (dort ist Gliederung Konvention, nicht anfassen).

### R-A5 – US-Recht-Calques im deutschen Vertrag/AGB

**Erkennung:** „angemessene Bemühungen“ (← reasonable efforts) · „Gewährleistungen und Zusicherungen“ als Block (← representations and warranties) · pauschaler „Haftungsausschluss für sämtliche Schäden“ (in DE nach §§ 305 ff., 309 Nr. 7 BGB regelmäßig unwirksam) · „nach billigem Ermessen der Gesellschaft, soweit gesetzlich zulässig“ als US-Boilerplate.

**Aktion:** als **substantiell riskant** markieren und an die Rechtsanwältin/den Rechtsanwalt verweisen – NICHT eigenmächtig „wirksam“ umformulieren (das wäre Rechtsberatung, RDG). `⚠ Klausel substantiell riskant (US-Calque / mögliche AGB-Unwirksamkeit) – bitte anwaltlich prüfen. Stil hier nicht geändert.`

---

## Stufe-B-Marker: Kanzlei-/Mandantenbrief-Floskeln (dichteabhängig glätten)

Anwenden **nur** im Mandanten- und Korrespondenzregister, **nicht** im Schriftsatz an das Gericht und nicht im Vertrag/AGB. Dichte-Regel: drei oder mehr Marker pro Absatz im Mandantenbrief = glätten. Einzelvorkommen bei sonst sauberem Text stehen lassen.

### R-B1 – „Flau“-Floskeln (Klartext-Anwalt) – Vorher → Nachher

- „Es wird mitgeteilt, dass“ → „Wir informieren Sie, dass“
- „Es ist davon auszugehen, dass“ (an Mandant) → „Wir gehen davon aus, dass“ / „Wir rechnen damit, dass“
- „In Anbetracht der gegebenen Umstände scheint ein Abwarten geboten zu sein“ → „Wir empfehlen, die Antwort der Gegenseite abzuwarten. Die Frist läuft am [Datum] ab.“
- „Es dürfte mit folgendem Ergebnis zu rechnen sein“ → „Wir rechnen mit Ausgang A, alternativ B.“

### R-B2 – Aufgeblasene Höflichkeits-/Kanzlei-Floskeln (kürzen)

- „höflichst“ / „wir erlauben uns höflichst darauf hinzuweisen“ → „wir weisen darauf hin“
- „anbei übersenden wir Ihnen in der Anlage“ → „anbei“ / „in der Anlage“
- „wir stellen anheim“ / „es bleibt anheimgestellt“ → „Sie können …“
- „wir dürfen Ihnen höflichst zur Kenntnis bringen“ → „wir teilen Ihnen mit“

### R-B3 – Generische KI-Floskeln im Anwaltsbrief (universelle Tells, hier kontextualisiert)

- „In der heutigen schnelllebigen / digitalen (Geschäfts-)Welt …“ am Briefanfang
- „spielt eine entscheidende Rolle“ / „ist wichtiger denn je“
- „es ist wichtig zu beachten, dass“ / „es ist erwähnenswert, dass“
- „zusammenfassend lässt sich festhalten“
- Trikolon-Häufung als leere Werbung („rechtssicher, transparent und zukunftsfähig“)

Behandlung wie im Hauptskill (Stufen A/B der universellen Muster), nur dass der Schwellenwert im Schriftsatz/Vertrag bei null liegt: dort nichts „verschönern“.

---

## Single Biggest Tell

Die **halluzinierte Fundstelle** (R-A1). Sie ist der einzige Tell dieses Profils, der nicht nur peinlich, sondern berufsrechtlich gefährlich ist, und sie ist der stärkste denkbare Beleg für das Leitprinzip des ganzen Skills: **Humanisieren kann erfundene Substanz nicht retten.** Ein stilistisch perfekter Schriftsatz mit dem Zitat „BGH NJW 2025, 13“ bleibt falsch – glättet man den Stil, sieht die Erfindung nur noch glaubwürdiger aus. Deshalb wird sie markiert, nie repariert. Die 2025er Gerichtsentscheidungen (AG Köln 312 F 130/25; OLG Celle 5 U 1/25) zeigen genau das: Es half den Anwält:innen nicht, dass die Schriftsätze gut formuliert waren – die erfundenen Stellen führten zur Unschlüssigkeit des Vortrags und zur berufsrechtlichen Rüge.

---

## Textsorten- & Register-Verwundbarkeitstabelle (Eingriffstiefe)

| Textsorte / Empfänger | Eingriffstiefe | Was glätten | Was schützen / nur markieren |
|---|---|---|---|
| Mandantenbrief (an Mandant, Sie warm) | hoch | Es-Floskeln (R-B1), Kanzleipomp (R-B2), KI-Inflation (R-B3), leere Trikola | §§/Fristen/Beträge (Regel 0b), feststehende FVG (C2) |
| Erstberatungs-/Aufklärungsschreiben | mittel-hoch | Floskeln, aufgeblähte Höflichkeit | Haftungs- und Risikohinweise wörtlich, Belehrungstexte |
| Abmahnung / Aufforderung (an Gegner, Sie kühl) | mittel | Chatbot-Reste (R-A3), leere Adjektive | Forderung, Frist, Unterlassungstext, Formeln (C3) |
| Schriftsatz an das Gericht | niedrig | nur Chatbot-Reste (R-A3), Bullet-Layout (R-A4) | Passiv/Unpersönlich (C4), Gutachten-/Urteilsstil (C1), Anträge, Fundstellen, Schachtelsatz (C5) |
| Vertrag / AGB | sehr niedrig (nur Stil) | nichts Substantielles | ALLES Substantielle; US-Calques (R-A5) markieren + an RA |

**Faustregel:** Je näher am Gericht oder Vertrag, desto mehr **markieren statt umschreiben**. Modalpartikel („halt“, „eben“, „ja“, „mal“, „schon“) sind NUR im lockeren Mandantenkontakt zulässig, NIE im Schriftsatz, Vertrag oder in der Abmahnung.

---

## Register- & Anrede-Regeln (drei Sie-Subregister)

Die universelle Du/Sie-Erkennung ist für das Recht zu grob. Anwaltstexte siezen fast immer (C6), aber das **Wie** unterscheidet sich nach Empfänger:

| Subregister | Tonlage | Erlaubt | Verboten |
|---|---|---|---|
| **an Mandant** | warm, erklärend, „wir … Sie“ | Klartext statt Floskeln, gegliederte Empfehlung, knappe Sätze | falsches Kumpel-Du (außer ausdrücklich vereinbart), Verharmlosung von Risiken |
| **an Gegner / Gegenanwalt** | kühl, sachlich-scharf, distanziert | feststehende Formeln (C3), klare Fristsetzung | Beleidigung/Unsachlichkeit (§ 43a Abs. 3 BRAO Sachlichkeitsgebot), Modalpartikel, „Schwung“ |
| **an Gericht** | formelhaft, unpersönlich, 3. Person | „es wird beantragt“, „der Unterzeichner“, Passiv (C4) | Modalpartikel, Ich-Stimme, Werbeschwung, Bullet-Layout im Sachvortrag |

Default für anwaltliche Korrespondenz: **Sie**. Bei einer Antwort (Reply auf gegnerisches Schreiben, Mandanten-Mail) immer zuerst die Anrede des Originals prüfen und matchen. Die „Seele“-Einbauten des Hauptskills sind im Gericht- und Gegner-Register **abgeschaltet**; im warmen Mandantenregister ist mäßige Persönlichkeit erlaubt, aber keine inszenierte Lässigkeit.

---

## Substanz- & Halluzinations-Checkliste (vor jedem Eingriff)

1. Alle §-/Art.-Angaben, Aktenzeichen, Fristen, Daten, Beträge, Zinssätze, Streitwerte, Parteibezeichnungen, Antrags-/Tenor-Formeln markieren = eingefroren (Regel 0b). Token-DIFF vor/nach dem Umschreiben.
2. Jede Gerichts- oder Kommentar-Fundstelle als verifikationsbedürftig kennzeichnen, wenn nicht offensichtlich Standard; Az.-Format plausibilisieren; Empfehlung „in juris/beck-online/dejure.org/openJur prüfen“.
3. Erfundene Norm („§ X des Gesetzes Y“) oder falsches Gesetzbuch markieren, nie selbst korrigieren (R-A2).
4. US-Calque-Klauseln im Vertrag/AGB als substantiell riskant markieren, an RA verweisen (R-A5).
5. Kein „du solltest“, kein „ich empfehle rechtlich“, keine Aussage zu Erfolgsaussichten – Editiertool, keine Beratung (Regel 0).

---

## Vorher/Nachher-Paare

### Paar 1 – Mandantenbrief, Es-Floskel → klar (R-B1)

**Vorher:** Es wird Ihnen hiermit mitgeteilt, dass in Anbetracht der gegebenen Umstände ein Abwarten geboten erscheint.

**Nachher:** Wir empfehlen Ihnen, zunächst die Antwort der Gegenseite abzuwarten. Die Frist dafür läuft am 30.06.2026 ab.

### Paar 2 – Chatbot-Rest im Abmahnschreiben → streichen (R-A3, C3 bleibt)

**Vorher:** Gerne erstelle ich Ihnen die Abmahnung. Hier ist Ihr Schreiben: Sehr geehrte Damen und Herren, …

**Nachher:** Sehr geehrte Damen und Herren, namens und in Vollmacht unserer Mandantin fordern wir Sie auf, …

### Paar 3 – Halluzinierte Fundstelle → markieren, NICHT ersetzen (R-A1, Substanz-Integrität)

**Vorher:** Wie der BGH bereits entschieden hat (BGH NJW 2025, 13), besteht der Anspruch zweifelsfrei.

**Nachher:** Wie der BGH entschieden hat ⚠[FROZEN: BGH NJW 2025, 13 – Fundstelle nicht verifizierbar, vor Verwendung in juris/beck-online prüfen; ggf. korrektes Az. ergänzen], besteht der Anspruch.

(Die Fundstelle wird NICHT durch ein echt aussehendes Zitat ersetzt. „zweifelsfrei“ als leere Versteifung darf weg, der Anspruchsinhalt bleibt.)

### Paar 4 – KI-Bedeutungsinflation im Mandantenbrief → nüchtern (R-B3)

**Vorher:** In der heutigen schnelllebigen Geschäftswelt spielt ein rechtssicherer Vertrag eine absolut entscheidende Rolle und ist wichtiger denn je.

**Nachher:** Ein klar formulierter Vertrag senkt Ihr Streitrisiko. Die drei kritischen Punkte haben wir unten markiert.

### Paar 5 – US-AGB-Calque → markieren, nicht eigenmächtig „reparieren“ (R-A5)

**Vorher:** Der Anbieter schließt jegliche Haftung für sämtliche Schäden vollständig aus.

**Nachher:** ⚠ Klausel substantiell riskant: pauschaler Haftungsausschluss ist nach §§ 305 ff., 309 Nr. 7 BGB regelmäßig unwirksam – bitte anwaltlich prüfen lassen. (Stil hier nicht geändert, da Substanzfrage.)

### Paar 6 – Gutachten-/Urteilsstil → NICHT anfassen (C1)

**Korrekt und geschützt:** Fraglich ist, ob A gegen B einen Anspruch aus § 433 Abs. 1 S. 1 BGB hat. Voraussetzung ist ein wirksamer Kaufvertrag. … Mithin besteht der Anspruch.

Konjunktiv, „Fraglich ist“, „mithin“ und „§ 433 Abs. 1 S. 1 BGB“ bleiben unverändert.

### Paar 7 – Funktionsverbgefüge → NICHT auflösen (C2)

**Falsche „Humanisierung“ (so NICHT):** „Der Vertrag tritt in Kraft“ → „Der Vertrag gilt jetzt“; „Klage erheben“ → „klagen“ im Antrag; „in Verzug setzen“ → „mahnen“.

**Richtig:** „tritt in Kraft“, „Klage erheben“, „in Verzug setzen“ bleiben – feststehende Rechtsbegriffe (C2).

### Paar 8 – Schriftsatz an das Gericht → Passiv, Unpersönlichkeit und Betrag bleiben (C4, Regel 0b)

**Korrekt und geschützt:** Es wird beantragt, die Beklagte zu verurteilen, an die Klägerin 4.250,00 EUR nebst Zinsen in Höhe von 5 Prozentpunkten über dem Basiszinssatz seit dem 01.03.2026 zu zahlen.

Passiv, Betrag, Zinssatz und Datum sind eingefroren; keine Modalpartikel, kein „Schwung“.

### Paar 9 – Frist im Mandantenbrief → Substanz-Integrität (Regel 0b)

**Vorher (KI-Entwurf, zu glatt, Frist verschluckt):** Wir bitten Sie, sich zeitnah zurückzumelden, damit wir alles Weitere veranlassen können.

**Nachher (Frist aus der Akte zurückgeholt, nicht erfunden):** Bitte melden Sie sich bis zum 14.07.2026 ⚠[FROZEN: 14.07.2026 – gegen Akte/Fristnotierung prüfen] zurück, damit wir die Berufungsbegründung fristwahrend einreichen können.

(Wenn das Original eine konkrete Frist enthielt, darf das Umschreiben sie nicht zu „zeitnah“ verwischen. Steht keine Frist in der Quelle, wird auch keine erfunden – dann bleibt „zeitnah“ stehen und wird zur Konkretisierung **angefragt**, nicht ausgefüllt.)

### Paar 10 – Abmahnung an den Gegner → kühl, Formel und Forderung geschützt (R-B2 glätten, C3 schützen)

**Vorher:** Wir erlauben uns höflichst, Sie darauf hinzuweisen, dass Sie es gefälligst unverzüglich zu unterlassen haben, und stellen anheim, bis zum 21.07.2026 die beigefügte Unterlassungserklärung abzugeben.

**Nachher:** Wir fordern Sie auf, die im Folgenden bezeichnete Handlung unverzüglich zu unterlassen. Geben Sie bis zum 21.07.2026 die beigefügte Unterlassungserklärung ab.

(„höflichst“, „gefälligst“, „stellen anheim“ raus; Forderung, „unverzüglich“ und Frist 21.07.2026 bleiben.)

---

## Workflow

1. **Textsorte und Empfänger-Register erkennen** (Mandant / Gegner / Gericht; Brief / Schriftsatz / Vertrag-AGB / Abmahnung). Ohne diese Info keine zuverlässige Eingriffstiefe.
2. **Substanz extrahieren und einfrieren** (Regel 0b): §§, Az., Fristen, Daten, Beträge, Parteibezeichnungen, Formeln, Fundstellen als Liste festhalten.
3. **Stufe A:** halluzinierte Fundstellen (R-A1), erfundene Normen (R-A2), US-Calques (R-A5) **markieren, nicht reparieren**; Chatbot-Reste (R-A3) und Bullet-Layout im Sachvortrag (R-A4) bereinigen.
4. **Stufe C niemals anfassen:** Gutachten-/Urteilsstil, FVG, Passiv ans Gericht, Schachtelsatz, Paragraphenketten, Formeln, durchgehendes Sie.
5. **Stufe B nur im Korrespondenzregister, dichteabhängig:** Es-Floskeln, Kanzleipomp, KI-Inflation glätten. Im Schriftsatz/Vertrag null.
6. **Token-DIFF** nach dem Umschreiben: steht jede eingefrorene Substanz unverändert noch im Text? Fehlt/verändert → wiederherstellen und markieren.
7. **Self-Audit:** Was klingt noch nach KI? Wurde versehentlich Substanz paraphrasiert? Wurde eine Frist verwischt?
8. **Output** in der vorgeschriebenen Reihenfolge (Substanzliste zuerst).

---

## Output-Format Recht-Profil

1. **Textsorte und Register erkannt als:** [Mandantenbrief / Schriftsatz / Vertrag-AGB / Abmahnung; Empfänger]
2. **⚠ Substanz- & Verifikationsliste (zuerst):** alle §§, Az., Fristen, Daten, Beträge, Fundstellen – unverändert, mit dem Hinweis „gegen Akte/Quelle prüfen“. Plus etwaige ⚠-Markierungen (nicht verifizierbar / US-Calque / verändert).
3. **Erste stil-humanisierte Fassung** (Substanz unverändert).
4. **Whitelist-Hinweis:** welche Stellen bewusst NICHT geändert wurden (Gutachten-/Urteilsstil, FVG, Passiv ans Gericht, Formeln, Schachtelsatz).
5. **Self-Audit:** was klingt noch nach KI?
6. **Finale Fassung.**
7. **RDG/StBerG-Hinweis:** „Dies ist eine Stilbearbeitung, keine Rechtsprüfung. Inhaltliche Richtigkeit, Fristen und Fundstellen bitte anwaltlich verifizieren.“

> Bei sehr kurzen Texten (kurze Mandanten-Mail) das Format auf die Punkte 2 (falls Substanz vorhanden), 3 und 7 reduzieren, damit es nicht überfrachtet wirkt.

---

## Komposition mit unternehmensrecht-de

Klare Arbeitsteilung:

- **`unternehmensrecht-de` = WISSEN:** erklärt Mechanik (§ 8b KStG, Betriebsaufspaltung, Wegzugsbesteuerung), liefert Quellen, sagt, was zu klären ist. Erzeugt Inhalt.
- **`humanizer-de recht` = STIL:** glättet bereits vorhandenen Text, ändert NIE Substanz, prüft NIE Recht.

**Reihenfolge:** erst Inhalt/Quellen erzeugen (ggf. mit `unternehmensrecht-de`), dann Stil glätten (`humanizer-de recht`). Niemals umgekehrt Substanz „humanisieren“.

**Gemeinsame Haltung:** beide folgen RDG/StBerG – Information bzw. Edit statt Beratung. Dieses Profil übernimmt den Disclaimer-Geist aus `unternehmensrecht-de` (Verweis statt Kopie). Stellt der Nutzer im Humanizer eine inhaltliche Rechtsfrage, wird an `unternehmensrecht-de` (Information) oder an eine Rechtsanwältin/einen Rechtsanwalt (Beratung) verwiesen, nicht selbst beantwortet.

**SKILL.md-Registrierungszeile (Vorschlag für die Profil-Liste):**
> `recht` – Anwaltliche Praxis-Sprache (Mandantenschreiben, Schriftsätze, Verträge/AGB, Abmahnungen). Schützt legitimes Juristendeutsch (Gutachten-/Urteilsstil, Nominalstil/FVG, Passiv ans Gericht, formelles Sie, Paragraphenketten) auf Stufe C; markiert halluzinierte Fundstellen/§§ (Stufe A) zur Verifikation. Editiert Stil, ändert nie Substanz; keine Rechtsberatung (RDG). Akademische Jura → `academic` (C4).

---

## Quellen

### Berufsrechtliche Realfälle 2025 (halluzinierte Fundstellen)
- AG Köln (Familiengericht), Beschluss v. 02.07.2025 – 312 F 130/25 (Schriftsatz mit frei erfundenen Fundstellen, u.a. „BGH NJW 2025, 13“ nicht existent; § 43, § 43a Abs. 3 BRAO Sachlichkeits-/Wahrheitspflicht; Bullet-Layout als Indiz unzureichender Prüfung). Berichtet via LTO/jura.cc. https://www.lto.de/recht/juristen/b/ag-koeln-familiengericht-312f130-25-schriftsatz-ki-anwalt-berufspflichten – *verified*
- OLG Celle, Urteil v. 29.04.2025 – 5 U 1/25 (an vier Stellen in juris/beck-online unauffindbare, klar falsche Zitate; Vortrag unschlüssig). https://dejure.org/dienste/vernetzung/rechtsprechung?Gericht=OLG+Celle&Datum=29.04.2025&Aktenzeichen=5+U+1%2F25 – *verified*
- Anwaltsblatt (DAV): „Halluzinationen in Schriftsätzen“ (nennt AG Köln, OLG Celle, LG Hildesheim, VGH Mannheim; § 43 BRAO gewissenhafte Berufsausübung; „unkontrollierte Delegation KI-erstellter Dokumente ist ein No-Go“). https://anwaltsblatt.anwaltverein.de/de/themen/kanzlei-praxis/halluzinationen-in-schriftsaetzen – *verified*

### Anwaltlicher Stil (Stufe-B-Floskeln vs. Stufe-C-Notwendiges)
- Eva Engelken (Klartext-Anwalt): „Kein flauer Stil – Sprachtipps für Juristen“ (Vorher/Nachher gegen Es-Floskeln). https://www.klartext-anwalt.de/2013/04/kein-flauer-stil-sprachtipps-fur-juristen/ – *verified*
- jurahilfe.de: „Gutachtenstil, Feststellungsstil und Urteilsstil“ / „Die besten Formulierungen im Gutachtenstil“ (Signalwörter „fraglich ist“, „zu prüfen ist“, „mithin“, „im Ergebnis“; Obersatz im Konjunktiv). https://www.jurahilfe.de/blog/gutachtenstil-feststellungsstil-und-urteilsstil – *verified*
- Haufe Deutsches Anwalt Office: Muster „Erstes Mandantenschreiben“, „Abmahnung“, „Abschlussschreiben an den Mandanten“ (Standard-Anreden, Fristsetzungsstruktur, Standardformeln). https://www.haufe.de/recht/deutsches-anwalt-office-premium/5-muster-c-muster-abmahnung_idesk_PI17574_HI15189267.html – *likely (Paywall/Fachportal)*

### Verträge/AGB und KI-Risiken (substantielle Tells)
- clience.legal: „Warum Verträge nicht mit KI-Tools wie ChatGPT erstellt werden sollten“ (generische KI kennt BGH-Stand und deutsches AGB-Recht nicht, US-typische zu weitreichende Haftungsausschlüsse, halluziniert „§ X des Gesetzes Y“). https://www.clience.legal/warum-vertraege-nicht-mit-ki-tools-wie-chatgpt-erstellt-werden-sollten/ – *verified*
- e-recht24.de: „ChatGPT: Recht & Datenschutz“ (DSGVO Art. 13/14 Transparenz, AV-Vertrag, Haftung beim Verwender, KI kennt deutsche Pflichttexte nicht). https://www.e-recht24.de/ki/13133-chatgpt-und-ki-systeme.html – *verified*

### Rechtlicher Rahmen (Posture)
- RDG (Rechtsdienstleistungsgesetz), § 2, § 3: Rechtsdienstleistung als erlaubnispflichtige/vorbehaltene Tätigkeit. https://www.gesetze-im-internet.de/rdg/
- BRAO § 43, § 43a Abs. 3 (gewissenhafte Berufsausübung, Sachlichkeitsgebot/Wahrheitspflicht). https://www.gesetze-im-internet.de/brao/
- StBerG (Steuerberatungsgesetz): Steuerberatung als Vorbehaltsaufgabe (analoge Posture für steuerliche Schreiben). https://www.gesetze-im-internet.de/stberg/

### Geerbt / verwandt im Repo
- `references/profiles/_shared-safety.md` (Eiserne Regel 0 + 0b, Token-DIFF, Marker-Syntax) – importiert.
- `references/profiles/academic.md` C4 (akademische Jura, Gutachtenstil als Prüfungsleistung) – abgegrenzt, nicht dupliziert.
- Schwester-Skill `unternehmensrecht-de` (Wissen + „Information statt Beratung“-Disclaimer) – Komposition.
