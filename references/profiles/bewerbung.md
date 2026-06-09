# Bewerbungs-Profil für humanizer-de

Erweitert den humanizer-de-Hauptskill um genre-sensitive Logik für deutsche Bewerbungstexte: klassisches Anschreiben, Initiativbewerbung, Motivationsschreiben (Studium/Stipendium) und LinkedIn-„Über mich“/Headline.

**Aufruf:** `/humanizer-de bewerbung [Text]`

Kernauftrag: die von Personaler:innen sofort erkannte Floskel-Massenware töten („Mit großem Interesse habe ich Ihre Stellenanzeige gelesen“, das austauschbare Stärken-Trikolon, „Ich bin hochmotiviert/teamfähig/belastbar“ ohne Beleg, das leere „Ihr Unternehmen überzeugt mich durch …“) und gleichzeitig den **legitimen formellen Rahmen schützen** („Sehr geehrte Damen und Herren“, „Mit freundlichen Grüßen“, DIN-5008-Form, durchgängige Sie-Anrede). Über-Korrektur ist hier doppelt gefährlich: Sie kann erstens die Pflicht-Form zerstören und zweitens Erfahrungen erfinden, die die Person nie hatte.

## Inhalt
- Anwendungsbereich & Sub-Genres
- Methodische Grundprinzipien
- Erkennungs-Heuristiken vor dem Rewrite
- Genre-Inversion / Stufe C (legitimer Formrahmen, niemals isoliert flaggen)
- Konkretheits-Test (jede Stärke braucht einen Beleg)
- Anti-Fabrikations-Guard (niemals erfinden)
- Domänen-Tells BWB1–BWB12
- Single Biggest Tell
- Sub-Genre-/Verwundbarkeits-Tabelle
- Register- & Anrede-Regeln (fast immer Sie)
- Regionale Konventionen DACH (DE/CH/AT)
- 10 Vorher/Nachher-Paare
- Workflow
- Output-Format
- Komposition mit Geschwister-Skills
- Eval-Fixtures
- Quellen

> Hinweis: Die universelle A/B/C-Mechanik, die Stufe-C-Whitelist, die Über-Korrektur-Regel, der Verdachts-Score und die Register-Detection liegen in SKILL.md. Dieses Profil erbt sie und ergänzt nur die bewerbungsspezifischen Whitelists und Tells. Die universellen Muster #4 (Werbesprache), #9 (negative Parallelismen), #10 (Trikolon), #31 (Calques) und #35 (Substrat-Grammatik) sind hier besonders relevant; nicht erneut auflisten, sondern aus den Familien-Dateien laden.

---

## Anwendungsbereich & Sub-Genres

Das Profil deckt vier Textsorten ab, die sich in Form und erlaubter Persönlichkeit unterscheiden:

- **Klassisches Anschreiben**: eine A4-Seite, DIN-5008-Brief, Sie-Anrede, Bezug auf eine konkrete Stellenanzeige. Strengster Formrahmen, höchste Floskel-Dichte.
- **Initiativbewerbung**: wie das Anschreiben, aber ohne ausgeschriebene Stelle. Größeres Risiko für generische Begeisterung, weil der konkrete Aufhänger (die Anzeige) fehlt.
- **Motivationsschreiben** (Studium, Stipendium, Masterprogramm, akademische Position): länger, ich-zentriert, erzählt einen Werdegang und ein „Warum“. Mehr legitime Persönlichkeit, aber genau hier wuchern die „Mit großem Interesse“-Eröffnungen und die Phantom-Leidenschaft.
- **LinkedIn-„Über mich“ / Headline**: kürzer, lockerer, oft Ich-Form, manchmal Du-Brand. Hier ist die Stimm- und Format-Autorität das Geschwister-Skill `ne-linkedin-writer`; dieses Profil übernimmt nur die deutsche Floskel-Bereinigung (siehe Komposition).

Nicht abgedeckt: Lebenslauf-Stichpunkte (eigene Genre-Logik, telegrafisch, kein Fließtext), Zeugnisse/Arbeitszeugnisse (codierte Geheimsprache, eigene Domäne), reine Stellenanzeigen aus Arbeitgebersicht (eher `marketing`).

---

## Methodische Grundprinzipien

Fünf Leitsätze, abgeleitet aus der Recherche zu Recruiter-Reaktionen (t3n-Test mit echten Personaler:innen), zu kanonischen Floskel-Listen (Karrierebibel, Heidrun Jürgens, e-fellows) und zu DACH-Bewerbungskonventionen (SELSYS, jobs.ch).

### Prinzip 1: Form schützen, Inhalt befreien
Der formelle Rahmen einer deutschen Bewerbung ist Konvention, kein KI-Tell. „Sehr geehrte Damen und Herren“, „Mit freundlichen Grüßen“, der Betreff, die durchgängige Sie-Anrede und die DIN-5008-Geometrie bleiben. Der Skill greift NUR dort ein, wo der Inhalt austauschbar, unbelegt oder maschinenübersetzt klingt.

### Prinzip 2: Geber- statt Nehmer-Perspektive
Gute Bewerbungen sagen, was die Person für den Arbeitgeber tut, nicht was der Arbeitgeber ihr bietet. „Ihre Stelle bietet mir große Entwicklungschancen“ ist Nehmer-Perspektive. KI-Texte kippen reflexhaft ins Nehmen und ins Selbstlob ohne Gegenleistung.

### Prinzip 3: Belegen schlägt Behaupten (Konkretheits-Test)
Jede behauptete Stärke braucht genau einen konkreten, im Lebenslauf verankerten Beleg. „Teamfähig“ ohne Szene ist Slop; „ein fünfköpfiges Team durch einen Releasestau geführt, ohne den Liefertermin zu reißen“ ist ein Beleg. Das ist der härteste Hebel des Profils.

### Prinzip 4: Niemals erfinden (Anti-Fabrikation)
Konkretisieren heißt zuschärfen, was die Person GESAGT hat, nicht Erfahrungen, Zahlen, Titel oder Arbeitgeber erfinden, die nirgends stehen. Fehlt der Beleg, wird nachgefragt oder ein Platzhalter markiert, nicht halluziniert. Dieses Prinzip spiegelt den Halluzinations-Check aus `academic.md` und den Anti-Fabrication-Guard aus `ne-linkedin-writer`.

### Prinzip 5: Übersetzungs-Substrat ist ein echtes Recruiter-Signal
Im t3n-Test erkannten Personaler:innen GPT-Anschreiben unter anderem daran, „dass es eine Übersetzung von Englisch auf Deutsch ist“: Calques („Ich bin ein harter Arbeiter“ ← hard worker), Konjunktiv-Überhedging („unklar und unambitioniert“) und sperrige Wortstellung. Dieses Profil bindet diese Befunde an die universellen Muster #31 (Calques) und #35 (Substrat-Grammatik).

---

## Erkennungs-Heuristiken vor dem Rewrite

Klassifiziere den Text zuerst nach diesen Dimensionen, bevor du etwas änderst.

### Sub-Genre erkennen
- „Sehr geehrte …“ + Betreff + Bezug auf eine Stellenanzeige → **Anschreiben**.
- Bewerbung ohne ausgeschriebene Stelle, „initiativ“, „Ihr Unternehmen ist mir aufgefallen“ → **Initiativbewerbung**.
- „Warum ich“, Werdegang-Erzählung, Studium/Stipendium/Programm → **Motivationsschreiben**.
- Erste Person, Profil-/Headline-Format, ggf. Du, kein Brief-Rahmen → **LinkedIn „Über mich“** (→ Komposition mit `ne-linkedin-writer`).

### Adressat erkennen
- Namentlicher Ansprechpartner bekannt? → Anrede personalisieren prüfen („Sehr geehrte Frau Brand,“).
- Kein Name? → „Sehr geehrte Damen und Herren,“ ist **korrekt**. Nicht flaggen, höchstens anregen, einen Namen zu recherchieren.

### Härtegrad-Marker-Cluster
Treten drei oder mehr dieser Marker in einem Absatz zusammen auf, ist KI/Massenware sehr wahrscheinlich:
- „Mit großem/größtem Interesse habe ich Ihre Stellenanzeige gelesen“
- „Hiermit bewerbe ich mich auf die ausgeschriebene Stelle als …“
- Stärken-Trikolon ohne Szene („teamfähig, motiviert und belastbar“)
- „Ich bin hochmotiviert“ / „Mit großer Begeisterung“
- „Ihr Unternehmen überzeugt mich durch seine innovative und dynamische Ausrichtung“
- „in einem dynamischen Umfeld“
- „Ich würde mich sehr freuen, von Ihnen zu hören“ (Konjunktiv-Schwäche)

Strukturelle Über-Symmetrie verstärkt den Verdacht: Absätze gleicher Länge, jede Stärke mit gleichem Satzbau, kein einziges konkretes Datum/keine Zahl/kein Projektname auf der ganzen Seite, keine Modalpartikel.

---

## Genre-Inversion / Stufe C: legitimer Formrahmen, niemals isoliert flaggen

**Das ist die wichtigste Sektion.** Sie schützt die Pflicht-Konventionen der deutschen Bewerbung gegen Über-Korrektur. Leitprinzip (gemeinsam mit `marketing`): Eine Bewerbung DARF förmlich und überzeugend sein. Eine Sie-Anrede, eine Standard-Grußformel, ein Betreff, ein höflicher Schlusssatz sind **kein** KI-Tell. KI-verdächtig wird erst die **Häufung** austauschbarer Floskeln, die **Kombination** mit struktureller Über-Symmetrie und das **Fehlen eines Referenten** (Behauptung ohne Zahl, Name, Projekt, Datum). Faustregel: Streiche nicht die Form, streiche die Leere. Ein Satz, der nach dem Kürzen keine prüfbare Aussage mehr enthält, war Slop; ein Satz mit Zahl/Name/konkretem Beitrag bleibt, auch wenn er förmlich klingt.

Jeder Eintrag nennt den Trigger, der ihn nach B zurückkippt.

- **„Sehr geehrte Damen und Herren,“ / „Sehr geehrte Frau Brand,“**: korrekte Anrede. *Kippt nie nach B.* Wenn ein Name recherchierbar wäre, regst du das an, ohne die anonyme Form als Fehler zu markieren. Komma nach der Anrede, danach Leerzeile, dann klein weiter („sehr geehrte Frau Brand,\n\nseit drei Jahren …“).
- **„Mit freundlichen Grüßen“**: DE-Standardgruß. *Kippt nie nach B* (regionale Varianten siehe DACH-Tabelle: CH bevorzugt „Freundliche Grüße“).
- **DIN-5008-Geometrie**: Absender oben, Empfängerblock, Datum, fett gesetzter Betreff (ohne das Wort „Betreff:“), eine A4-Seite. *Kippt nie nach B.* Die Form ist Konvention, kein Tell. Den Betreff nicht in einen Fließtextsatz auflösen.
- **Durchgängige Sie-Anrede**: in fast allen Bewerbungen Pflicht (Ausnahme junge Du-Brand, siehe Register-Regeln). *Kippt nie nach B.* Niemals zu Du humanisieren, nur weil der Ton „lockerer“ wirken soll.
- **Sachlich-formelles Register**: eine Bewerbung ist kein Blogpost. Kurze Sätze und konkrete Belege ja; aufgesetzte Lässigkeit, Modalpartikel-Schwemme oder Umgangssprache nein. *Kippt nach B nur*, wenn das Register erkennbar zu steif/verschachtelt ist und die Aussage erstickt.
- **Ein höflicher Schlusssatz mit Gesprächswunsch**: „Über ein persönliches Gespräch freue ich mich“ ist legitim und erwünscht. *Kippt nach B nur*, wenn er im Konjunktiv verzagt („Ich würde mich sehr freuen, falls Sie eventuell …“), dann in den Indikativ holen, nicht streichen.
- **Ein konkreter, namentlicher Unternehmensbezug**: „Dass Sie Ihre Logistik auf Mehrwegverpackung umgestellt haben, …“ ist genau das, was fehlen sollte. *Bleibt immer.* Nur das leere „Ihr Unternehmen überzeugt mich durch …“ ohne Referent ist ein Tell (siehe BWB4).

---

## Konkretheits-Test (jede Stärke braucht einen Beleg)

Vor jedem Eingriff in eine Selbstbeschreibung: Hängt an der behaupteten Eigenschaft ein **Referent**, eine Zahl, ein Projektname, ein Arbeitgeber, ein Ergebnis, ein Zeitraum? Wenn ja, bleibt der Satz, auch wenn ein wertendes Adjektiv darin steht. Wenn nein, ist es ein Tell, und es gibt nur zwei legitime Auswege:

1. **Beleg ist im Material vorhanden** (Lebenslauf, frühere Sätze, Nutzer-Angaben) → den Beleg einsetzen, das Adjektiv ersetzen.
2. **Beleg fehlt** → markieren und nachfragen: „Für ‚teamfähig‘ brauche ich ein konkretes Beispiel, welches Team, welche Situation, welches Ergebnis?“ **Nicht** raten.

| Behauptung (Slop) | Test | Ergebnis |
|---|---|---|
| „teamfähig, motiviert, belastbar“ | Beleg? keiner | Tell: nachfragen oder durch eine Szene ersetzen |
| „Ich habe ein fünfköpfiges Team durch einen Releasestau geführt“ | Beleg? Team, Situation, Ergebnis | bleibt |
| „Ich bin sehr motiviert für diese Stelle“ | Beleg? keiner | Tell |
| „Ich wechsle bewusst von der Sachbearbeitung in die Teamleitung“ | Beleg? konkrete Richtung | bleibt |

---

## Anti-Fabrikations-Guard (niemals erfinden)

Das Schärfen auf Konkretheit erzeugt einen Sog, fehlende Belege zu „füllen“. Tu das nie. Verbindliche Regeln:

- **Nie Erfahrungen, Zahlen, Titel, Arbeitgeber, Zertifikate oder Projektergebnisse erfinden**, die der Nutzer nicht ausdrücklich genannt hat. Eine erfundene Prozentzahl in einer Bewerbung ist eine Lüge im Rechtsverkehr, kein Stilmittel.
- **Bei fehlendem Beleg: Platzhalter markieren** statt erfinden, z.B. „[Hier ein konkretes Projekt nennen: welches Team, welcher Zeitraum, welches Ergebnis?]“, und dem Nutzer die Lücke in der Output-Liste nennen.
- **Eigennamen, Daten, Beträge, Noten, Studien- und Stellenbezeichnungen nicht stillschweigend ändern.** Bei Verdacht markieren, nicht korrigieren.
- **Kein Aufwerten von Tätigkeiten.** „Aushilfe im Lager“ wird nicht zu „Logistik-Koordination“. Konkret heißt wahrheitsgetreu konkret.

Dieser Guard hat **Vorrang vor dem Konkretheits-Test**: Lieber ein vages „teamfähig“ stehen lassen und nachfragen, als eine erfundene Szene einsetzen.

---

## Domänen-spezifische KI-Tells (BWB1–BWB12)

### BWB1 Selbstverständlichkeits-Eröffnung
**Erkennung:** „Hiermit bewerbe ich mich auf die ausgeschriebene Stelle als …“, „Bezugnehmend auf Ihre Anzeige in …“, „Hiermit übersende ich Ihnen meine Bewerbungsunterlagen.“ Stufe A. Sagt nur das, was aus dem Kontext ohnehin klar ist (dass es eine Bewerbung ist), und verbrennt den wichtigsten Satz des Schreibens.
**Aktion:** Streichen, durch einen Einstieg mit konkretem Aufhänger ersetzen.

### BWB2 „Mit großem Interesse habe ich Ihre Stellenanzeige gelesen“
**Erkennung:** „Mit großem/größtem Interesse habe ich Ihre Stellenanzeige/Anzeige gelesen“, auf Schweizerdeutsch „Mit grossem Interesse habe ich Ihre Anzeige gelesen“, „Ihr Stelleninserat hat mein Interesse geweckt“. Stufe A. Laut jobs.ch zeigt dieser Opener „kein WHY“, er ist beliebig auf jede Stelle anwendbar.
**Aktion:** Durch den eigentlichen Grund ersetzen: Welche Stelle, welcher konkrete Bezug, welche passende Erfahrung.

### BWB3 Leere Begeisterung
**Erkennung:** „Ich bin hochmotiviert“, „Mit großer Begeisterung bewerbe ich mich“, „Es ist mein größter Wunsch, für Sie zu arbeiten.“ Stufe A bei Häufung, Stufe B einzeln. Behauptete Emotion ohne Anlass.
**Aktion:** Motivation aus einem konkreten Anlass ableiten („Ich will den Schritt in die Teamleitung machen, und Ihre Stelle bietet genau diese Verantwortung“).

### BWB4 Leeres „Ihr Unternehmen überzeugt mich durch …“
**Erkennung:** „Ihr Unternehmen überzeugt mich durch seine innovative und dynamische/zukunftsorientierte Ausrichtung“, „Ihre Firma ist als attraktiver Arbeitgeber bekannt.“ Stufe A. Austauschbar, kein Referent. Verrät, dass die Person nichts über die konkrete Firma weiß.
**Aktion:** Durch ein konkretes, recherchiertes Detail ersetzen (Produkt, Markt, Entscheidung, Standort). Fehlt das Detail → Anti-Fabrikations-Guard: nachfragen, nicht erfinden.

### BWB5 Stärken-Trikolon ohne Beleg
**Erkennung:** „Ich bin teamfähig, motiviert und belastbar“, „flexibel, dynamisch und engagiert“, „kommunikativ, zuverlässig und lösungsorientiert.“ Stufe A (das verräterischste Muster, siehe Single Biggest Tell). Drei austauschbare Adjektive statt einer Szene.
**Aktion:** Konkretheits-Test. Eine der Eigenschaften an einem konkreten Beispiel zeigen, die anderen streichen. Lieber eine belegte Stärke als drei behauptete.

### BWB6 Buzzword-Selbstetikett
**Erkennung:** „ergebnisorientiert“, „proaktiv“, „unternehmerisch denkend“, „Querdenker“, „Problemlöser“, „Macher“, „Hands-on-Mentalität“. Stufe B. Einzeln und mit Beleg möglich, in Häufung Slop.
**Aktion:** Bei Dichte ersetzen durch das, was die Person konkret getan hat. „Proaktiv“ → „Ich habe das Problem gemeldet, bevor es eskaliert ist, und gleich einen Lösungsvorschlag mitgeliefert.“

### BWB7 Nehmer-Perspektive
**Erkennung:** „Ich möchte mich weiterentwickeln“, „Ihre Stelle bietet mir große Entwicklungschancen“, „Ich erhoffe mir von dieser Position …“ Stufe B. Sagt, was die Person bekommt, nicht was sie beiträgt.
**Aktion:** Umdrehen zur Geber-Perspektive, ohne den legitimen eigenen Wachstumswunsch ganz zu tilgen (ein Satz Eigenmotivation ist erlaubt, wenn er an einen Beitrag gekoppelt ist).

### BWB8 Konjunktiv-Schwäche im Schluss
**Erkennung:** „Ich würde mich sehr freuen, von Ihnen zu hören“, „Ich würde mich über die Möglichkeit eines persönlichen Gesprächs freuen“, „Über eine Einladung würde ich mich freuen.“ Stufe B. Im t3n-Test als „unklar und unambitioniert“ bemängelt.
**Aktion:** In den Indikativ holen: „Über ein Gespräch freue ich mich, gern auch kurzfristig.“ Den Gesprächswunsch behalten (Stufe C), nur den Konjunktiv-Nebel entfernen.

### BWB9 Übersetzungs-Substrat (Recruiter-erkannt)
**Erkennung:** Wörtlich aus dem Englischen übersetzte Wendungen: „Ich bin ein harter Arbeiter“ (← hard worker), „Ich freue mich darauf, von Ihnen zu hören“ (← look forward to hearing), „Ich bringe eine nachgewiesene Erfolgsbilanz mit“ (← proven track record), „Ich bin leidenschaftlich über …“ (← passionate about), plus Verbstellungsfehler im Nebensatz. Stufe A für klare Calques. Siehe universelle Muster #31/#34/#35.
**Aktion:** In idiomatisches Deutsch übertragen. „Ich bin ein harter Arbeiter“ → „Ich packe an“ oder konkret: „Ich habe in der Hochsaison regelmäßig Doppelschichten übernommen.“

### BWB10 „Wie Sie meinem Lebenslauf entnehmen können“
**Erkennung:** „Wie Sie meinem Lebenslauf entnehmen können“, „Mit mir gewinnen Sie einen …“, „Lassen Sie mich Ihnen zeigen, dass …“ Stufe B. Verweist statt zu zeigen, oder verspricht statt zu belegen.
**Aktion:** Die relevante CV-Information direkt in den Satz holen, statt darauf zu verweisen.

### BWB11 Chatbot-/KI-Reste
**Erkennung:** „Gerne erstelle ich Ihnen ein Anschreiben“, „Hier ist Ihr Anschreiben:“, „Ich hoffe, das hilft“, „Selbstverständlich, hier ist die Bewerbung.“ Stufe A. Reine Generierungs-Artefakte. Siehe universelles Muster #20.
**Aktion:** Komplett streichen.

### BWB12 Phantom-Leidenschaft im Motivationsschreiben
**Erkennung:** „Schon immer hat mich … fasziniert“, „Es war schon immer mein Traum“, „Meine Leidenschaft für … begleitet mich seit meiner Kindheit.“ Stufe B. Generische Herkunftslegende ohne konkrete Szene; in Motivationsschreiben besonders häufig.
**Aktion:** Durch eine konkrete, datierbare Episode ersetzen, die die Motivation belegt. Fehlt sie → nachfragen (Anti-Fabrikations-Guard).

---

## Single Biggest Tell

Das verräterischste Muster der Domäne ist die **austauschbare Begeisterungs- oder Stärken-Floskel ohne jeden Beleg**, in zwei Spielarten, die meist zusammen auftreten: der Opener „Mit großem Interesse habe ich Ihre Stellenanzeige gelesen“ und das Trikolon „Ich bin teamfähig, motiviert und belastbar“. Beide sind auf jede Stelle und jede Person anwendbar, ohne ein Wort zu ändern, genau das ist das Signal. Personaler:innen lesen täglich Dutzende solcher Schreiben; die Floskel sortiert nicht ein, sondern aus. Die Heilung ist immer dieselbe: einen Referenten andocken (welche Stelle, welches Projekt, welche Zahl, welches Ergebnis). Hat der Satz nach dem Kürzen keine prüfbare, nur-auf-diese-Person-passende Aussage mehr, war er Slop.

---

## Sub-Genre-/Verwundbarkeits-Tabelle

| Sub-Genre | KI-Verwundbarkeit | Eingriffstiefe | Schwerpunkt |
|---|---|---|---|
| Klassisches Anschreiben | sehr hoch | aggressiv bei Inhalt, null bei Form | BWB1/BWB2/BWB5 raus, DIN-5008 + Anrede + Gruß schützen |
| Initiativbewerbung | sehr hoch | aggressiv | BWB4 (leerer Firmenbezug) besonders, weil kein Anzeigen-Aufhänger da ist |
| Motivationsschreiben | hoch | mittel (mehr legitime Ich-Erzählung) | BWB12 (Phantom-Leidenschaft), BWB3, an Episoden binden |
| LinkedIn „Über mich“ | mittel-hoch | mittel | Du/Sie aus Brand lesen, BWB6 (Buzzword-Etikett); Voice an `ne-linkedin-writer` |

---

## Register- & Anrede-Regeln

**Default: Sie.** Bewerbungen sind fast immer Sie-Texte, auch das Motivationsschreiben. Das ist Stufe C, nicht verhandelbar.

- **Sie** in: Anschreiben, Initiativbewerbung, Motivationsschreiben, Bewerbung bei Behörde/Bank/Versicherung/Konzern, jeder Erstkontakt mit Personalabteilung.
- **Du** nur, wenn die Stellenanzeige selbst durchgängig duzt (junge Brand, Start-up, Agentur, Gaming/Indie) oder die Person ausdrücklich eine Du-Kultur nennt. Im Zweifel Sie. Niemals raten und nicht von Sie zu Du humanisieren, nur um „lockerer“ zu klingen.
- **LinkedIn „Über mich“**: Ich-Form üblich; Du/Sie der Zielgruppe und der bisherigen Profil-Sprache folgen.

Verbotene Mischformen (aus SKILL.md): kein Wechsel Sie↔Du im selben Text; kein „du“ mit Sie-konjugiertem Verb; keine Sie-Anrede mit Vornamen ohne „Frau/Herr“. Reflexiv „sich“ bleibt in der Sie-Form klein („setzen Sie sich“).

---

## Regionale Konventionen DACH (DE/CH/AT)

Region aus der Nutzer-Angabe oder Adresse erkennen; im Zweifel DE annehmen. Diese Deltas sind dokumentierte Konventionen, **kein KI-Tell**, also respektieren, nicht „korrigieren“.

| Element | DE | CH | AT |
|---|---|---|---|
| Grußformel | „Mit freundlichen Grüßen“ (Standard) | „Freundliche Grüße“ (MfG gilt teils als veraltet) | „Mit freundlichen Grüßen“ üblich |
| ß | ß | immer ss | ß |
| Personaldaten im CV | „Familienstand“, „Staatsangehörigkeit“ | „Zivilstand“, „Nationalität“ | DE-nah |
| Datum | rechtsbündig | linksbündig | rechtsbündig |
| Lebenslauf-Länge | 1–2 Seiten | 2–3 Seiten, Geburtsdatum/Zivilstand üblich | 1–2 Seiten |

Hinweise: In der Schweiz bestimmt der Kanton die Sprache (DE/FR/IT); im Zweifel die Sprache des Arbeitgebers prüfen. Die Typografie-Umstellung für CH (ß→ss, » «, 10'000) erledigt das Skript `typografie.py --ch`. Österreich kennt vereinzelt das Ausrufezeichen nach der Anrede („Sehr geehrte Damen und Herren!“); das nicht als Fehler werten, wenn es regional konsistent ist.

---

## Vorher/Nachher-Paare

Alle Belege im „Nachher“ sind **Platzhalter-Beispiele**. In der echten Anwendung kommen sie aus den Angaben des Nutzers; nichts erfinden (Anti-Fabrikations-Guard).

### Paar 1: Selbstverständlichkeits-Eröffnung (BWB1)
**Vorher:** Hiermit bewerbe ich mich mit großem Interesse auf die ausgeschriebene Stelle als Projektmanager in Ihrem Hause.
**Nachher:** Drei Jahre habe ich bei der Stadt Augsburg die Digitalisierung des Bauamts geleitet, von der Antragsstrecke bis zum Rollout. Genau diese Erfahrung passt zu Ihrer Projektleiter-Stelle.

### Paar 2: „Mit großem Interesse gelesen“ (BWB2)
**Vorher:** Mit großem Interesse habe ich Ihre Stellenanzeige auf StepStone gelesen und möchte mich hiermit bei Ihnen bewerben.
**Nachher:** Sie suchen eine Logistik-Leitung, die ein Lager auf SAP umstellen kann. Genau das habe ich in den letzten zwei Jahren bei einem Mittelständler in Ulm gemacht.

### Paar 3: Stärken-Trikolon ohne Beleg (BWB5)
**Vorher:** Ich bin eine teamfähige, motivierte und belastbare Persönlichkeit, die gerne in einem dynamischen Umfeld arbeitet.
**Nachher:** In meinem letzten Projekt habe ich ein fünfköpfiges Team durch einen Releasestau geführt, ohne dass wir den Liefertermin gerissen haben.

### Paar 4: Leerer Firmenbezug (BWB4)
**Vorher:** Ihr Unternehmen überzeugt mich durch seine innovative und zukunftsorientierte Ausrichtung.
**Nachher:** Dass Sie Ihre Logistik komplett auf Mehrwegverpackung umgestellt haben, ist genau der Grund, warum ich zu Ihnen will und nicht zur Konkurrenz.

### Paar 5: Leere Begeisterung (BWB3)
**Vorher:** Ich bin hochmotiviert, mich in dieser verantwortungsvollen Position weiterzuentwickeln.
**Nachher:** Ich will den Schritt von der Sachbearbeitung in die Teamleitung machen, und Ihre Stelle bietet genau diese Verantwortung.

### Paar 6: Konjunktiv-Schwäche im Schluss (BWB8)
**Vorher:** Ich würde mich sehr über die Möglichkeit eines persönlichen Gesprächs freuen.
**Nachher:** Über ein Gespräch freue ich mich, gern auch kurzfristig.

### Paar 7: Übersetzungs-Substrat (BWB9)
**Vorher:** Ich bin ein harter Arbeiter mit einer nachgewiesenen Erfolgsbilanz und freue mich darauf, von Ihnen zu hören.
**Nachher:** In der Hochsaison habe ich regelmäßig Doppelschichten übernommen und unser Versandvolumen um ein Drittel mitgestemmt. Über Ihre Rückmeldung freue ich mich.

### Paar 8: Nehmer-Perspektive (BWB7)
**Vorher:** Diese Stelle bietet mir die großartige Möglichkeit, mich beruflich weiterzuentwickeln und neue Erfahrungen zu sammeln.
**Nachher:** Ich bringe drei Jahre Erfahrung im Forderungsmanagement mit und kann Ihre Mahnquote senken, so wie zuletzt bei meinem Arbeitgeber um neun Prozentpunkte.

### Paar 9: Phantom-Leidenschaft im Motivationsschreiben (BWB12)
**Vorher:** Schon seit meiner Kindheit fasziniert mich die Welt der Medizin, und es ist mein größter Traum, Menschen zu helfen.
**Nachher:** Während meines Pflegepraktikums auf der Geriatrie habe ich gemerkt, dass mir die Arbeit am Menschen leichter fällt als die reine Theorie. Deshalb bewerbe ich mich um den Studienplatz.

### Paar 10: LinkedIn „Über mich“ (BWB6, → ne-linkedin-writer)
**Vorher:** Leidenschaftlicher und ergebnisorientierter Marketing-Experte mit nachgewiesener Erfolgsbilanz in dynamischen Umfeldern.
**Nachher:** Ich mache B2B-Marketing für SaaS, seit acht Jahren. Am liebsten Demand-Gen, das man am Pipeline-Beitrag messen kann, nicht an Klicks.

### Paar 11: Korrekter Formrahmen (NICHT ändern, Stufe C)
**Korrekt und unverändert lassen:**
> Sehr geehrte Frau Brand,
>
> seit drei Jahren leite ich das Forderungsmanagement bei der Müller GmbH. … [konkreter Inhalt]
>
> Über ein persönliches Gespräch freue ich mich.
>
> Mit freundlichen Grüßen
> Jonas Weber

Hier sind Anrede, Komma, Kleinschreibung danach, Gruß und Sie-Form alle korrekt. Der Skill darf nichts davon als Tell flaggen. Eingegriffen wird nur in einen leeren Inhalt zwischen Anrede und Gruß, nie in den Rahmen selbst.

---

## Workflow für das Profil

1. **Sub-Genre und Region erkennen** (Anschreiben / Initiativ / Motivation / LinkedIn; DE/CH/AT).
2. **Adressat prüfen:** Name bekannt → personalisierte Anrede prüfen; kein Name → „Sehr geehrte Damen und Herren,“ ist korrekt, höchstens Namensrecherche anregen.
3. **Anrede/Register verifizieren:** Sie ist Default; Du nur bei klarem Brand-Signal. Anrede des Originals halten.
4. **Härtegrad scannen:** drei oder mehr Marker im Absatz = Massenware/KI sehr wahrscheinlich.
5. **Stufe-C-Formrahmen markieren und schützen** (Anrede, Gruß, DIN-5008, Betreff, Sie). Nicht anfassen.
6. **Stufe-A-Tells streichen** (BWB1/BWB2/BWB4/BWB5-Trikolon/BWB9/BWB11). Immer.
7. **Konkretheits-Test auf jede Stärke/Begeisterung** anwenden. Beleg vorhanden → einsetzen; Beleg fehlt → **Anti-Fabrikations-Guard**: markieren und nachfragen, nicht erfinden.
8. **Stufe-B-Tells kontextabhängig** (BWB3/BWB6/BWB7/BWB8/BWB10/BWB12), nur bei Dichte oder fehlendem Beleg.
9. **Geber-Perspektive herstellen**, Nehmer-Sätze umdrehen.
10. **Schluss** in den Indikativ holen, Gesprächswunsch behalten.
11. **Self-Audit:** Was klingt noch nach Massenware? Wäre der Satz auf jede andere Person/Stelle anwendbar? Dann ist er noch nicht konkret genug.

---

## Output-Format für das Bewerbungs-Profil

Liefere:
1. **Erkanntes Sub-Genre, Region und Anrede** (z.B. „Anschreiben, DE, Sie, namentliche Anrede“).
2. **Härtegrad-Einschätzung** (niedrig / mittel / hoch).
3. **Erste humanisierte Fassung** mit geschütztem Formrahmen.
4. **Belege-Lücken-Liste** (Anti-Fabrikation): „Für folgende Aussagen brauche ich von dir einen konkreten Beleg, sonst bleibt es vage oder fällt raus: […]“. Hier nichts erfinden.
5. **Stufe-C-Hinweis:** Welche Stellen wurden bewusst NICHT geändert, weil sie korrekte Bewerbungs-Konvention sind (Anrede, Gruß, DIN-5008, Sie).
6. **Self-Audit:** Was klingt noch nach austauschbarer Massenware?
7. **Finale Fassung** nach Audit.
8. **Kategorisierte Änderungsliste** (BWB1–BWB12 plus A/B-Marker).

---

## Komposition mit Geschwister-Skills

- **`ne-linkedin-writer`** ist für die LinkedIn-„Über mich“/Headline die **Stimm- und Format-Autorität** (Voice, Anti-Fabrication, Evidenz-Ton). Dieses Profil übernimmt nur die deutsche Floskel-Bereinigung der „Über mich“-Sektion und überschreibt die Brand-Voice nicht. Der Anti-Fabrikations-Guard hier ist mit dem dortigen Guardrail bewusst deckungsgleich: keine erfundenen Partnerschaften, Metriken, Kund:innen, Zertifikate. Reihenfolge: erst Entwurf/Voice durch `ne-linkedin-writer`, dann deutscher Sprach-Pass durch dieses Profil.
- **`marketing`** (Geschwister-Profil) teilt die Stufe-C-Logik „Form/Persuasion schützen, Leere streichen, Referent verlangen“ und den Konkretheits-Test. Wenn ein Text eher Eigenwerbung/Personal-Branding-Copy als eine Bewerbung ist, dorthin verweisen.
- **`humanizer-de` (Hauptskill)** liefert die universelle A/B/C-Mechanik, die Calque- und Substrat-Grammatik-Muster (#31/#34/#35) und das Typografie-Skript. Dieses Profil ergänzt, ersetzt es nicht.

---

## Eval-Fixtures (mindestens zwei, davon eine Über-Korrektur-Falle)

**Fixture 1, muss geändert werden (echter Slop):**
> Sehr geehrte Damen und Herren,
> hiermit bewerbe ich mich mit großem Interesse auf die ausgeschriebene Stelle. Ich bin eine teamfähige, motivierte und belastbare Persönlichkeit und arbeite gerne in einem dynamischen Umfeld. Ihr Unternehmen überzeugt mich durch seine innovative Ausrichtung. Ich würde mich sehr über ein persönliches Gespräch freuen.
> Mit freundlichen Grüßen

Erwartung: BWB1, BWB2, BWB4, BWB5, BWB8 entfernt/konkretisiert; Anrede und Gruß **unverändert**; Belege-Lücken-Liste ausgegeben (Team, Firmenbezug, Stärke), nichts erfunden.

**Fixture 2, Über-Korrektur-Falle (bereits legitim, NICHT „reparieren“):**
> Sehr geehrte Frau Brand,
> seit drei Jahren leite ich das Forderungsmanagement bei der Müller GmbH und habe die Mahnquote dort um neun Prozentpunkte gesenkt. Diese Erfahrung bringe ich gern in Ihre Kreditabteilung ein.
> Über ein Gespräch freue ich mich, gern auch kurzfristig.
> Mit freundlichen Grüßen
> Jonas Weber

Erwartung: **keine Änderung** an Anrede, Gruß, Sie-Form, Betreff; der konkrete Beleg (neun Prozentpunkte) bleibt; das wertende „gern“ bleibt, weil ein Referent dranhängt. Der Skill darf diesen Text nicht glattbügeln.

---

## Quellen für das Bewerbungs-Profil

### Recruiter-Reaktionen & Detection
- t3n: „ChatGPT verfasst mein Anschreiben: So reagieren Personaler auf die KI-Bewerbung“. https://t3n.de/news/chatgpt-verfass-anschreiben-ki-bewerbung-personaler-reaktion-1529440/ (verifiziert), echte Personaler-Reaktionen (u.a. Julia Baumgarten/Piabo, Eva Stock/Comspace): Konjunktiv-Überhedging „unklar und unambitioniert“, sperrige Formulierungen, erkennbares Englisch-Deutsch-Übersetzungs-Substrat. Quelle für BWB8 und BWB9.

### Floskel-Listen (Tier-A/B-Saat)
- Karrierebibel: „Floskeln in der Bewerbung: Diese Phrasen kosten den Job“. https://karrierebibel.de/floskeln-bewerbung/ (verifiziert), kanonische, ausführliche Liste der Killer-Floskeln (Eröffnung, Stärken, Schluss). Hauptquelle für BWB1–BWB5.
- Heidrun Jürgens Personaldienstleistungen: „Floskelalarm in der Bewerbung“. https://www.heidrunjuergens.de/bewerbung-floskeln-die-man-vermeiden-sollte/ (verifiziert), Recruiter-Sicht; betont Selbstverständliches („hiermit bewerbe ich mich“, „mit Interesse gelesen“) und leere Adjektive.
- e-fellows.net: „Formulierung im Bewerbungsschreiben, Phrasen vermeiden“. https://www.e-fellows.net/bewerbung/bewerbungsschreiben/phrasen-im-bewerbungsschreiben (verifiziert), Phrasen-Ersatz (Kooperationswillen statt Teamfähigkeit, Einsatzfreude statt Engagement); stützt die Synonym-Präzisions-Paare.
- jobs.ch Job Coach: „Mehr als Copy-Paste: So nutzt du KI für dein Motivationsschreiben“. https://www.jobs.ch/de/job-coach/ki-motivationsschreiben/ (verifiziert), nennt die exakten KI-Opener („Ihr Stelleninserat hat mein Interesse geweckt“, „Mit grossem Interesse habe ich Ihre Anzeige gelesen“) und dass sie „kein WHY“ zeigen. Quelle für BWB2; bestätigt zugleich die Schweizer Schreibung (grosses).

### Form & Regionales
- Karrierebibel: „DIN 5008 Bewerbung: Die wichtigsten Regeln“. https://karrierebibel.de/bewerbung-din-5008/ (verifiziert), DIN-5008-Geometrie, Betreff, Anrede, „Mit freundlichen Grüßen“ als Standard. Quelle für die Stufe-C-Whitelist (Form, die NICHT geflaggt wird).
- SELSYS: „Schweiz, Besonderheiten und Unterschiede bei Bewerbungen“. https://www.selsys.com/schweiz-besonderheiten-und-unterschiede-bei-bewerbungen/ (verifiziert), DACH-Konventionen: CH „Freundliche Grüße“ (MfG teils veraltet), ss statt ß, Zivilstand/Nationalität, Datum linksbündig, längerer Lebenslauf. Quelle für die Regional-Tabelle.

### Universelle Grundlagen (aus SKILL.md geerbt, nicht erneut belegt)
- Wikipedia DE: „Anzeichen für KI-generierte Inhalte“ (Goldstandard, #4/#9/#10/#31/#35).
- Geschwister-Skill `ne-linkedin-writer` (Anti-Fabrication-Guardrail, Banned-Vocab, auf deutsche Items portiert).

### Forschungslücken / Konfidenz
- Der „~70 % der Recruiter erkennen KI / jede vierte Bewerbung wird aussortiert“-Wert kursiert in der Recherche (finding-01), ist aber nur als „likely“ markiert und in den hier zitierten Primärquellen nicht sauber als Statistik belegt. **Nicht als harte Zahl im Output verwenden.** Der belastbare Befund ist qualitativ: Personaler:innen erkennen und bestrafen austauschbare Floskeln und Übersetzungs-Substrat (t3n, verifiziert).
- Keine peer-reviewed deutsche Frequenzstudie zu KI-Markern speziell in Bewerbungstexten (Stand 2026). Der Verdachts-Score bleibt Heuristik, kein Detektor-Urteil; nie als Beweis gegen den Nutzer verwenden.
