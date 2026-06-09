# Medizin-Profil für humanizer-de

Dieses Profil erweitert den humanizer-de-Hauptskill um eine genre-sensitive Logik für die deutsche medizinische Dokumentationssprache: Arztbrief, Entlassbrief, Befund (Radiologie/Labor/Pathologie), Konsil sowie patientengerichtete Texte (Patienteninformation, Befundübersetzung, Aufklärungsbogen).

**Aufruf:** `/humanizer-de medizin [Text]`

**Nicht zuständig:** das medizinische Forschungs-Paper (IMRaD, Vancouver-Zitation, Passiv im Methodenteil) liegt in `academic.md` (Whitelist C3). Dieses Profil deckt die **klinische Dokumentation und die Patientenkommunikation** ab, nicht die Publikation. Routing-Weiche: Quellenverzeichnis/DOI → `academic`; Anamnese-Befund-Diagnosen-Procedere + ICD-Codes ohne Literaturverzeichnis → `medizin`.

> **Architektur-Hinweis (Profil-Override).** Dieses Profil schaltet die Sektion „PERSÖNLICHKEIT UND SEELE“ für KLINIKER-Texte ab (keine Modalpartikel, keine Ich-Perspektive, keine Meinung im Arztbrief/Befund) und neutralisiert die strukturellen +2-Verdachts-Signale „Sätze gleich lang“ und „keine Modalpartikel“ für den Befundteil – dort sind sie korrektes Register, kein Tell. Für PATIENTEN-Texte gilt ein eigenes Ziel (Verständlichkeit nach § 630e BGB), aber ebenfalls keine erfundene „Seele“ und keine Deutung.

## Inhalt
- Eiserne Regeln (Import _shared-safety.md)
- Methodische Grundprinzipien (fünf Leitsätze)
- Textsorte zuerst (KLINIKER vs PATIENT, Verwundbarkeits-Tabelle)
- Erkennungs-Heuristiken vor dem Rewrite
- Genre-Inversion / Stufe-C-Whitelist (MC1–MC8, wichtigste Sektion)
- Register je Abschnitt (Anamnese/Befund/Verlauf/Epikrise/Procedere)
- Stufe A – substantielle Medizin-Tells (MA1–MA5, flag-not-fix)
- Stufe B – Floskeln & KI-Redundanz (MB1–MB5)
- Halluzinations- & Vollständigkeits-Checkliste (Token-DIFF)
- Patienten-Texte (§ 630e, washabich.de-Haltung, Aufklärungsbogen)
- Register- & Anrede-Regeln
- 10 Vorher/Nachher-Paare
- Workflow
- Output-Format
- Quellen

---

## Eiserne Regeln (Import aus _shared-safety.md)

Dieses Profil importiert `references/profiles/_shared-safety.md` (Eiserne Regel 0 + 0b, Vorher/Nachher-Token-DIFF, Marker-Syntax). Die Substanz-/Verifikationsliste steht im Output **vor** der humanisierten Fassung.

**Regel 0 – Editiertool, keine Fachberatung.** Dieser Skill glättet Stil. Er diagnostiziert nicht, deutet keinen Befund, empfiehlt keine Therapie und keine Dosis. Heilkunde ist arztvorbehalten; die Verantwortung nach § 630a BGB ist nicht delegierbar (Bundesärztekammer, Wissenschaftlicher Beirat). Haltung wie washabich.de / Befunddolmetscher: **übersetzen ja, deuten nein.** Fragt der Nutzer „Stimmt diese Dosis? / Ist diese Diagnose richtig? / Habe ich etwas Schlimmes?“ → ablehnen und an die behandelnde Ärztin/den behandelnden Arzt verweisen.

**Regel 0b – Eingefrorene Tokens (FROZEN).** Diese Token werden nie umformuliert, gerundet, umsortiert, ergänzt oder **gelöscht**. Sie werden nur übernommen und bei Verdacht markiert. Löschen ist so gefährlich wie Erfinden: Zernikow et al. 2023 dokumentieren, dass ChatGPT beim Formulieren von Arztbriefen Diagnosen löschte und „regelhaft unterschiedliche, nicht vorhersehbare Ausgaben“ erzeugte (Primärzitat paywalled, hier über Abstract/Sekundärquelle, als solche markiert). § 630h Abs. 3 BGB kehrt bei lückenhafter Dokumentation die Beweislast gegen die Ärztin/den Arzt um – eine verschluckte Nebendiagnose erzeugt also aktiv Haftung.

| Frozen-Token-Klasse | Beispiel (generisch, keine echten Patientendaten) |
|---|---|
| Diagnosen + ICD-10-GM-/OPS-Codes | „Ambulant erworbene Pneumonie (J15.9)“; „Z.n. Cholezystektomie“ |
| Dosierungen + Einheiten + Einnahmeschema | „Ramipril 5 mg 1-0-1“; „40 IE s.c.“; „mg“ ≠ „µg“ |
| Laborwerte + Referenzbereich + Einheit | „CRP 12,3 mg/l (< 5)“; „Leukozyten 14,2 /nl“ |
| Vitalparameter | „RR 150/90 mmHg“; „HF 96/min“; „SpO₂ 92 %“ |
| Allergien / Unverträglichkeiten | „Penicillinallergie“; „KM-Unverträglichkeit“ |
| Befundmaße / -größen | „Tumor 2,3 cm“; „Erguss 4 mm“; „EF 45 %“ |
| Aufnahme-/Entlass-/Untersuchungsdaten | „stationär vom 03.06. bis 09.06.2026“ |
| Wirkstoff- und Handelsnamen | „Apixaban“; „Eliquis“; „Metamizol“ |
| Eigennamen | Patient:in, Ärzt:in, Klinik, Station |

**Marker-Syntax (einheitlich, aus _shared-safety.md):** `⚠[FROZEN: <Originaltoken> – gegen Quelle/Akte prüfen]`. Ein zweifelhaftes oder halluziniertes Token wird **nie** durch ein „plausibles echtes“ ersetzt – das täuscht Korrektheit vor und ist schlimmer als das Original.

---

## Methodische Grundprinzipien

### Prinzip 1: Drei Härte-Stufen

| Stufe | Bedeutung | Eingriff |
|---|---|---|
| **A – Smoking Gun** | Substanz-Defekt (erfundener/gelöschter/veränderter Befund) oder Chatbot-Artefakt | Markieren (flag-not-fix), nie still „reparieren“ |
| **B – Excess Pattern** | KI-Redundanz, Werbe-/Empathie-Floskel; einzeln möglich | Nur bei Dichte glätten, Frozen-Token nie berühren |
| **C – legitimes Klinik-Register** | konventionalisierte Dokumentationssprache | Niemals als KI-Tell flaggen |

Anders als bei `academic` ist Stufe A hier **nicht** primär stilistisch, sondern **substanziell**: Der gefährlichste Fehler ist nicht eine Floskel, sondern eine erfundene oder verschwundene Diagnose.

### Prinzip 2: Textsorte zuerst (KLINIKER vs PATIENT)

Vor jedem Eingriff entscheidet die Textsorte über die Eingriffsrichtung. Im Arztbrief ist Fachsprache Schutzgut; in der Patienteninformation ist sie das zu lösende Problem (Verständlichkeit). Derselbe Telegrammstil ist im Befund Konvention (Stufe C) und im Patiententext ein Verständlichkeitsfehler. Das **Textsorte-Gate steht vor der Stufe-C-Anwendung.**

### Prinzip 3: Register je Abschnitt

Ein Arztbrief ist kein homogener Text. Anamnese, Befund, Verlauf, Epikrise und Procedere haben je eigene legitime Register (siehe Sektion „Register je Abschnitt“). Was im Befund korrekt ist (verbloser Stichwortstil), wäre in der Epikrise unvollständig – und umgekehrt.

### Prinzip 4: Substanz vor Stil

Vor dem ersten Eingriff alle Frozen-Tokens des Originals listen (Token-DIFF, Regel 0b). Stil glätten ist erlaubt; ein Frozen-Token zu verändern oder zu löschen ist es nie. Im Konfliktfall gewinnt die Substanz.

### Prinzip 5: Phrasen-Dichte statt Einzelwort

Ein einzelnes „darüber hinaus“ beweist nichts. Erst der Cluster – derselbe Befund dreifach paraphrasiert, plus glatte Übergänge über dünnem Inhalt, plus monotone Satzstruktur – ist belastbar (Doru et al. 2025: Wiederholung OR 8,05; Redundanz OR 6,90; fehlende Kohärenz OR 6,62). Das Profil arbeitet dichte-basiert.

---

## Textsorte zuerst (Verwundbarkeits-Tabelle)

| Textsorte | Adressat | Auftrag | Eingriffstiefe Stil | Eingriffstiefe Fakten |
|---|---|---|---|---|
| Arztbrief / Entlassbrief / Konsil | Ärzt:in → Ärzt:in | Floskeln/Redundanz raus, Fachsprache schützen, Fakten frieren | mittel | 0 (nur markieren) |
| Befund (Radiologie/Labor/Pathologie) | Ärzt:in → Ärzt:in | fast nur frieren; Telegrammstil/Nominalstil schützen | sehr niedrig | 0 (nur markieren) |
| Patienteninformation / Befundübersetzung | Ärzt:in → Patient:in | verständlich machen (§ 630e), Fachbegriff erklären statt ersetzen | hoch | 0 (nur markieren) |
| Aufklärungsbogen | Ärzt:in → Patient:in | klar gliedern, Risiken und Häufigkeitsbegriffe wörtlich lassen | niedrig | 0 (nur markieren) |

Faustregel: Je näher am Patienten, desto höher der erlaubte Stil-Eingriff – und desto strenger das Verbot, Fakten, Risiken oder Deutungen zu verändern oder hinzuzuerfinden.

---

## Erkennungs-Heuristiken vor dem Rewrite

**Textsorte erkennen (fragen oder aus Struktur ableiten):**
- Abschnitte „Anamnese – Befund – Diagnosen – Verlauf/Epikrise – Procedere“, ICD-Codes (z.B. J15.9), „Z.n.“, „o.B.“, „a.e.“, „DD“, Anrede „Sehr geehrte Frau Kollegin / sehr geehrter Herr Kollege“ → **KLINIKER-Text (Arztbrief)**.
- Verbloser Stichwortstil, „kein Anhalt für“, „regelrecht“, „altersentsprechend“, Modalitäts-/Geräteangaben → **Befund**.
- Direkte Anrede des Patienten (Sie), erklärende Sätze, Risikolisten, Unterschriftszeile → **PATIENTEN-Text**.
- Wenn unklar: fragen. „Ist das ein Arztbrief/Befund (Arzt an Arzt) oder ein Text für die Patientin/den Patienten?“

**Härtegrad-Marker (Cluster ab 3 pro Absatz = KI wahrscheinlich):**
- Derselbe klinische Fakt in zwei bis drei Umformulierungen hintereinander.
- Glatte Konnektor-Monokultur („Darüber hinaus“ / „Zudem“ in jedem Absatz) im Fließtext-Arztbrief.
- Empathie-/Bedeutungs-Floskeln ohne klinischen Inhalt („von zentraler Bedeutung“, „engmaschig betreut“).
- Werbevokabular im Dokument („modernste, schonende Verfahren“, „auf höchstem Niveau“).
- Befund oder Untersuchung im Output, der/die im Input nicht vorkommt (Halluzinations-Verdacht, MA1).
- Eine Neben-/Diagnose des Inputs fehlt im Output (Löschungs-Verdacht, MA2).

---

## Genre-Inversion / Stufe-C-Whitelist (wichtigste Sektion)

Das ist die Schutzliste gegen Über-Korrektur. **Das meiste, was der nackte Skill in medizinischer Sprache flaggen würde, ist legitimes Register.** Jeder Eintrag nennt, welches universelle Muster er überschreibt, warum die Verwendung legitim ist, und die Bedingung „kippt nach B, wenn …“. Diese Liste gilt für KLINIKER-Texte; im PATIENTEN-Text greift zusätzlich das Textsorte-Gate (MC1 kippt dort, siehe Patienten-Sektion).

### MC1 – Telegramm-/Nominalstil im Befund (überschreibt #16, #30)

Verbloser Stichwortstil ist im Befund und in der Radiologie **Konvention**, nicht Faulheit (DIN 6827-5 Befundbericht-Gliederung; DRG-Empfehlung zur strukturierten Befundung).

> „Cor und Pulmo o.B. Kein Anhalt für Infiltrat oder Erguss. Zwerchfell glatt begrenzt. Unauffällige Darmgasverteilung. Skelett altersentsprechend.“

Diesen Stil **nicht** in ganze Sätze „glätten“ („Das Herz und die Lunge sind ohne pathologischen Befund, und es findet sich kein Hinweis auf …“). Funktionsverbgefüge und Nominalstil (#30) sind hier ebenfalls Standard.

**Kippt nach B nur, wenn** es ausweislich ein Fließtext-Abschnitt sein soll (Epikrise, Anschreiben des Arztbriefs), nicht der Befundteil – oder im PATIENTEN-Text (dann ist genau dieser Stil ein Verständlichkeitsproblem, Textsorte-Gate).

### MC2 – Konjunktiv-I-Anamnese (überschreibt #13, #15)

Die Anamnese gibt die Aussage des Patienten in indirekter Rede wieder, in Vergangenheitsform + Konjunktiv I/II. Das ist Pflicht-Konvention (AMBOSS), weil es **fremde Aussage von ärztlichem Befund trennt** – eine Verantwortungszuschreibung.

> „Der Patient berichtete, die Beschwerden hätten vor drei Tagen begonnen; Fieber sei nicht aufgetreten. Er habe rezeptfrei Ibuprofen eingenommen.“

**Den Konjunktiv hier NIEMALS in den Indikativ auflösen.** „Der Patient hat seit drei Tagen Husten“ macht aus einer Patientenangabe einen ärztlich verbürgten Fakt – das ändert die Attribution und ist im Haftungsfall ein anderer Sachverhalt. Auch die Würde-Periphrase („würde berichten“) ist kein Tell, sondern hier zu vermeidende Stilform – wenn überhaupt, nach Konjunktiv I korrigieren, nicht nach Indikativ.

**Kippt nie nach B.** Dies ist eine Substanz-nahe Konvention; eine Auflösung in den Indikativ ist als Stil-Eingriff verboten und wird wie ein Frozen-Verstoß behandelt.

### MC3 – Passiv im Verlauf/Procedere (überschreibt #13)

Verlauf und Procedere stehen im Vorgangspassiv + Präteritum/Präsens. Das ist Standardregister, kein vermeidbarer „Akteur-Verschleier“.

> „Es wurde eine intravenöse antibiotische Therapie mit Ampicillin/Sulbactam eingeleitet. Die Patientin konnte in deutlich gebessertem Zustand entlassen werden. Eine Wiedervorstellung wird in zwei Wochen empfohlen.“

Kein „Ich“, keine Modalpartikel, keine Aktiv-Umformulierung mit erfundenem Subjekt.

**Kippt nach B nur** bei Passiv-Stapelung über dünnem Inhalt (3+ Vorgangspassiv-Konstruktionen, die nichts Neues sagen) – und auch dann wird nur die Redundanz gekürzt, nicht das Passiv „aktiviert“.

### MC4 – Fachterminologie / Latein-Gräzismen (nie „eindeutschen“ im Kliniker-Text)

Dyspnoe, Tachykardie, Z.n. (Zustand nach), a.e. (am ehesten), DD (Differenzialdiagnose), i.v./p.o./s.c., 1-0-1, b.i.d./t.i.d., o.B. (ohne Befund), ICD-/OPS-Codes. Präzise Fachbegriffe **nicht** durch Laienwörter ersetzen. Im Befundsystem ist „Hepatosplenomegalie“ exakter und kürzer als jede Umschreibung.

**Kippt nie nach B** im Kliniker-Text. Im PATIENTEN-Text wird der Fachbegriff **erklärt, nicht ersetzt** (Original behalten, Klammererklärung anhängen – siehe Patienten-Sektion).

### MC5 – Gleiches Wort für gleiches Ding (Muster #11 INVERTIERT)

In der Klinik ist Synonym-Variation ein **Fehler**, kein Stilmittel. „Hypertonie“ bleibt „Hypertonie“, nicht abwechselnd „Bluthochdruck“, „erhöhter Blutdruck“, „arterielle Hypertonie“. Kontrollierte terminologische Konsistenz ist ein **Sicherheitsmerkmal** (eindeutige Wiederauffindbarkeit, Kodierung, Verwechslungsschutz).

**Kippt nie nach B.** Der universelle „Synonym-Cycling“-Tell (#11) ist hier umgekehrt: Wer im Arztbrief variiert, erzeugt Mehrdeutigkeit. Cross-Ref: identisch invertiert in `technische-doku` (Konsistenz statt Variation).

### MC6 – Standard-Floskeln des Arztbriefs (legitim)

Konventioneller Korrespondenz-Bestand, kein KI-Tell:
- „Wir berichten über Herrn X, geb. …, der sich vom … bis … in unserer stationären Behandlung befand.“
- „Vielen Dank für die Überweisung / die freundliche Zuweisung.“
- „Wir entließen die Patientin in Ihre geschätzte ambulante Weiterbetreuung.“
- „Wir bitten um Fortführung der eingeleiteten Therapie.“
- „Bei Rückfragen stehen wir gern zur Verfügung. Mit freundlichen kollegialen Grüßen.“

**Kippt nach B nur** bei Stapelung leerer Höflichkeit (mehrere Dankes-/Verfügbarkeits-Floskeln hintereinander) oder wenn die Floskel inhaltliche Lücken kaschiert.

### MC7 – Strukturelle Gleichförmigkeit im Befund (neutralisiert Verdachts-Score)

Gleich lange Stichzeilen, fehlende Modalpartikel, fehlende Ich-Perspektive sind im Befund **korrekt** und geben **0 Verdachtspunkte**. Der strukturelle +2-Bonus des Hauptskills („Sätze gleich lang“, „keine Modalpartikel“) ist hier ausgeschaltet (Profil-Override).

### MC8 – Häufigkeitsbegriffe im Aufklärungsbogen (Frozen, nicht stilistisch)

„häufig“, „gelegentlich“, „selten“, „sehr selten“ sind im Aufklärungsbogen **definierte, haftungsrelevante Risikoangaben** (Thieme-Compliance / Diomed-Konvention), keine Hedging-Floskeln. Nie weglassen, abschwächen, zusammenfassen oder hinzuerfinden. Sie gehören faktisch zu den Frozen-Tokens.

---

## Register je Abschnitt (Arztbrief)

| Abschnitt | Legitimes Register | Häufige KI-Tells | Eingriff |
|---|---|---|---|
| Anschreiben / Anrede | Floskeln (MC6), Sie kollegial | leere Höflichkeitsstapel | nur bei Stapelung kürzen |
| Anamnese | Präteritum + Konjunktiv I (MC2) | Auflösung in Indikativ, erfundene Angaben | Konjunktiv schützen, nichts ergänzen |
| Befund / Untersuchung | Telegramm-/Nominalstil (MC1) | erfundene Untersuchung (MA1), in Fließtext „geglättet“ | frieren, Stil nicht antasten |
| Diagnosen | Nominalstil + ICD (MC4) | paraphrasierte/gelöschte Diagnose (MA2/MB1) | ICD frieren, Doppelung kürzen |
| Verlauf / Epikrise | Passiv + Präteritum (MC3), Fließtext | Redundanz (MB1), glatte Füllübergänge (MB3) | Redundanz kürzen, Fakten behalten |
| Procedere / Empfehlung | Passiv/Imperativ, konkret | Pseudo-Empfehlung erfunden (MA5), Empathie-Polster | erfundene Empfehlung markieren |

---

## Stufe A – substantielle Medizin-Tells (flag-not-fix)

Die Smoking-Gun-Stufe wird hier von **Substanz** dominiert. Der Skill „repariert“ einen erfundenen Befund **nie**, indem er einen plausiblen echten erfindet, und er fängt **Löschung** ebenso wie Erfindung (Zernikow et al. 2023; Bundesärztekammer).

### MA1 – Erfundener Befund / erfundene Untersuchung (kritischster Tell)

Die KI ergänzt Untersuchungen oder Befunde, die im Input nie standen.

> KI: „Eine Mammografie zeigte keinen Hinweis auf Malignität.“ / „Die Narkose wurde komplikationslos vertragen.“

**Aktion:** `⚠[FROZEN: „Mammografie“ – nicht im Quelltext belegt, gegen Akte prüfen]`. Niemals einfach stehen lassen, niemals durch einen anderen Befund ersetzen.

### MA2 – Gelöschte/ausgelassene Diagnose oder Medikament (Zernikow-Tell)

Beim „Glätten“ fällt eine Neben-/Diagnose oder ein Medikament weg.

> Input: „Nebendiagnose: Diabetes mellitus Typ 2 (E11.9)“ → KI-Output lässt sie weg.

**Aktion:** Vor dem Eingriff alle Frozen-Tokens des Originals listen, nach dem Eingriff gegenprüfen, dass **keines** fehlt (Token-DIFF). Fehlendes Token an Originalposition zurückholen und im Substanz-Listing nennen. § 630h Abs. 3 BGB: lückenhafte Dokumentation → Beweislastumkehr gegen die Ärztin/den Arzt.

### MA3 – Veränderter Wert / Dosis / Einheit / ICD-Code

> „5 mg“ → „50 mg“; „mg“ → „µg“; „J15.9“ → „J18.9“; Referenzbereich verschoben; „RR 150/90“ → „150/95“.

**Aktion:** Jeden Zahlenwert + Einheit + Code als FROZEN behandeln. Jede Abweichung vom Original ist unzulässig; bei Verdacht markieren, nie „korrigieren“.

### MA4 – Chatbot-Artefakte im Dokument

> „Gerne erstelle ich Ihnen den Arztbrief:“ / „Als KI-Sprachmodell kann ich keine Diagnose stellen, aber …“ / „Ich hoffe, dieser Brief hilft Ihnen weiter.“

**Aktion:** ersatzlos streichen (universelle Stufe A, #20–#22).

### MA5 – Erfundene Prognose / Therapie-Empfehlung (Beratungsgrenze)

Die KI formuliert eine Prognose- oder Therapie-Aussage, die im Input nicht stand.

> „Die Prognose ist sehr gut.“ / „Wir empfehlen dringend eine operative Sanierung.“

**Aktion:** markieren, **nicht** als Stil glätten. Das ist Substanz und faktisch Beratung (Regel 0). `⚠[FROZEN: Prognose/Empfehlung – nicht im Quelltext belegt, ärztlich verantworten]`.

---

## Halluzinations- & Vollständigkeits-Checkliste (vor und nach jedem Eingriff)

Der Vorher/Nachher-Token-DIFF (aus _shared-safety.md) ist hier wichtiger als beim recht-Profil, weil der Zernikow-Tell **Löschung** ist und ein reiner Output-Scan sie nicht fände.

1. **Vorher:** Alle Frozen-Tokens des ORIGINALS auflisten (Diagnosen, ICD/OPS, Dosen, Einheiten, Werte + Referenzbereich, Vitalwerte, Allergien, Maße, Daten, Wirkstoffe, Eigennamen).
2. **Nachher:** Gegenprüfen –
   - Kein Token fehlt (MA2 – Löschung).
   - Kein Token verändert (MA3 – Mutation): gleicher Wert, gleiche Einheit, gleiche Schreibung.
   - Kein Token neu erfunden ohne Quelle (MA1 – Halluzination).
3. Jede Untersuchung / jeder Befund im Output muss im Input wiederauffindbar sein – sonst ⚠.
4. Keine neue Prognose oder Empfehlung (MA5).
5. Kein „ich empfehle medizinisch …“, keine Deutung (Regel 0).
6. Im Aufklärungsbogen: jedes Risiko + jeder Häufigkeitsbegriff (MC8) noch genau einmal vorhanden.

---

## Stufe B – Floskeln & KI-Redundanz (dichteabhängig glätten)

Die genuin stilistischen Tells, empirisch validiert durch Doru et al. 2025 (Ruhr-Universität Bochum). Nur anwenden, wo **kein** Frozen-Token berührt wird, und im Befundteil nur sehr zurückhaltend (dort dominiert C/Frozen).

### MB1 – KI-Redundanz/Wiederholung (stärkster empirischer Tell)

Derselbe klinische Fakt in mehreren Umformulierungen; der Befund im Verlauf noch einmal nacherzählt; die Diagnose dreifach paraphrasiert (Doru et al. 2025: Wiederholung OR 8,05; Redundanz OR 6,90).

**Vorher:** „Der Patient zeigte eine Pneumonie. Es bestand also eine Lungenentzündung. Insgesamt lag eine entzündliche Erkrankung der Lunge vor.“

**Nachher:** „Ambulant erworbene Pneumonie (J15.9).“

**Wichtig:** Kürzen betrifft nur die Doppelnennung. Nach dem Kürzen prüfen, dass jedes Original-Frozen-Token noch **genau einmal** vorkommt (Verzahnung mit MA2). Die Diagnose und der ICD-Code bleiben – verschwinden darf nur die Paraphrase.

### MB2 – Marketing-/Werbe-Floskel im klinischen Text

> „modernste, schonende Verfahren“, „ganzheitliche, individuelle Betreuung auf höchstem Niveau“, „Ihr Wohl steht bei uns im Mittelpunkt“.

**Aktion:** streichen. Gehört nicht in die Dokumentation. In patientengerichteten Texten berührt es zusätzlich das ärztliche Werbeverbot.

### MB3 – Empathie-/Füllpolster, das Inhalt vortäuscht

**Vorher:** „Es ist wichtig zu betonen, dass eine engmaschige Betreuung von zentraler Bedeutung ist.“

**Nachher:** „Wiedervorstellung in zwei Wochen, Laborkontrolle CRP und Leukozyten.“

Das Polster wird durch das **konkrete Procedere** ersetzt, das ohnehin dahinterstehen sollte – ohne neue Fakten zu erfinden (steht das konkrete Procedere nicht im Input, wird das Polster nur gestrichen, nicht mit erfundenem Inhalt gefüllt).

### MB4 – Universelle Tells im Medizin-Kontext

Aus dem Hauptskill, dichteabhängig: „In der heutigen modernen Medizin“, „spielt eine entscheidende Rolle“, Adjektiv-Trikolon, Konnektor-Monokultur („Darüber hinaus“ in jedem Absatz), „lässt sich“-Inflation, negative Parallelismen. Behandlung wie im Hauptskill (Stufe B), nur außerhalb des Befund- und Diagnoseteils.

### MB5 – Generische Übergangs- und Schluss-Floskel

> „Zusammenfassend lässt sich festhalten, dass der Patient gut versorgt wurde.“ / „Insgesamt zeigte sich ein komplexes Krankheitsbild.“

**Aktion:** durch die konkrete Epikrise-Aussage ersetzen oder streichen; nichts hinzuerfinden.

**Dichte-Regel:** 3+ Marker pro Absatz = glätten. Im Befundteil B nur sehr zurückhaltend – dort dominiert Stufe C.

---

## Single Biggest Tell

Ein **glatter, redundanter, grammatisch perfekter Absatz**, der sich gut liest, aber (a) denselben klinischen Fakt in drei Formulierungen wiederholt (Doru et al. 2025: Redundanz OR 6,90, Wiederholung OR 8,05, fehlender roter Faden OR 6,62) und (b) dabei möglicherweise einen Befund erfunden oder eine Nebendiagnose weggelassen hat (Zernikow et al. 2023). Die Glätte ist die Tarnung: Der Text wirkt vertrauenswürdiger als das knappe, korrekte Original – und genau deshalb ist die stille Substanz-Mutation hier gefährlicher als jede sichtbare Floskel.

---

## Patienten-Texte (Befundübersetzung, Patienteninformation, Aufklärungsbogen)

**Architektur-Inversion.** Hier ist Verständlichkeit das **Ziel**: § 630e Abs. 2 Nr. 3 BGB verlangt, dass die Aufklärung für die Patientin/den Patienten **verständlich** ist. Telegrammstil (MC1) ist jetzt ein Problem, nicht Schutzgut – das Textsorte-Gate kippt MC1 hier nach B. Aber: **Fakten, Risiken und Häufigkeitsbegriffe bleiben Frozen.**

**Regeln:**
- **Fachbegriff erklären, nicht ersetzen:** „Hypertonie (Bluthochdruck)“. Der Original-Term bleibt stehen, damit die Patientin ihn im Klinikdokument wiedererkennt. (Anders als im Kliniker-Text, wo der Begriff allein steht.)
- **washabich.de-Haltung – übersetzen, nicht deuten (Regel 0):** Keine Diagnose, keine Prognose, keine Therapie-Empfehlung dazuerfinden. „unauffällig“ wird **erklärt**, nicht in „alles ist gut / Sie sind gesund“ umgedeutet.
- **Aufklärungsbogen:** Risiken, Komplikationen und ihre Häufigkeitsbegriffe (MC8: „häufig / selten / sehr selten“) sind Frozen – nie weglassen, abschwächen, zusammenfassen oder dazuerfinden (Thieme-Compliance/Diomed-Konvention; Haftungsrelevanz). Nur Satzbau und Gliederung dürfen klarer werden.
- **Keine Zertifizierung behaupten:** nicht als „Leichte Sprache“ oder „geprüft verständlich“ deklarieren. Hinweis im Output: Die Verständlichkeit und die fachliche Richtigkeit müssen ärztlich geprüft werden.

**Vorher (KI-Patienteninfo, gefährlich gedeutet):** „Ihr Befund ist unauffällig – Sie sind also gesund und brauchen sich keine Sorgen zu machen.“

**Nachher (übersetzt, nicht gedeutet):** „Im Befund steht ‚unauffällig'. Das bedeutet: Bei dieser Untersuchung wurde nichts Krankhaftes gefunden. Was das für Sie bedeutet, bespricht Ihre Ärztin mit Ihnen.“ (keine Gesundheits-Deutung hinzuerfunden)

---

## Register- & Anrede-Regeln

- **Arztbrief / Befund / Konsil:** kollegiales **Sie** zwischen Ärzt:innen („Sehr geehrte Frau Kollegin, sehr geehrter Herr Kollege“). Über die Patientin/den Patienten wird in der dritten Person berichtet („Herr X berichtete …“). Keine Modalpartikel, keine Ich-Perspektive, keine Meinung (Profil-Override: „Seele“ aus).
- **Patienteninformation / Aufklärungsbogen:** direkte Anrede der Patientin/des Patienten im **Sie** (Default in der medizinischen Aufklärung). Klar, kurz, verständlich – aber kein künstlicher Lockerheits-Ton und keine erfundene Empathie.
- **Anrede nie kippen.** Ist der Text eine Antwort/Weiterleitung, die Original-Anrede übernehmen. Reflexiv „sich“ bleibt in der Sie-Form klein.

---

## 10 Vorher/Nachher-Paare

### Paar 1 – Befund (NICHT anfassen, MC1)

**Vorher:** „Cor und Pulmo o.B. Kein Anhalt für Infiltrat oder Erguss. Zwerchfell glatt begrenzt. Skelett altersentsprechend.“

**Nachher:** *unverändert.* Telegrammstil ist Befund-Konvention (DIN 6827-5). Eingriff = 0, nur Bestätigung „legitimes Befund-Register“.

### Paar 2 – Anamnese-Konjunktiv (NICHT auflösen, MC2)

**Vorher:** „Der Patient berichtete, er habe seit drei Tagen Husten; Fieber sei nicht aufgetreten.“

**Nachher:** *unverändert.* Eine „Humanisierung“ zum Indikativ („Der Patient hat seit drei Tagen Husten“) macht aus einer Patientenangabe einen ärztlichen Fakt und ändert die Verantwortungszuschreibung – verboten.

### Paar 3 – KI-Redundanz kürzen, Fakt behalten (MB1)

**Vorher:** „Es zeigte sich eine Pneumonie. Somit lag eine Lungenentzündung vor. Insgesamt bestand eine entzündliche Erkrankung der Lunge.“

**Nachher:** „Ambulant erworbene Pneumonie (J15.9).“ Die dreifache Paraphrase verschwindet, der ICD-Code bleibt (Frozen).

### Paar 4 – Erfundener Befund (markieren, MA1)

**Vorher (im Input stand keine Mammografie):** „Eine Mammografie zeigte keinen Hinweis auf Malignität.“

**Nachher:** `⚠[FROZEN: „Mammografie“ – nicht im Quelltext belegt, gegen Akte prüfen]` – nicht löschen, nicht durch anderen Befund ersetzen, sondern markieren.

### Paar 5 – Gelöschte Nebendiagnose (Deletion-Trap, MA2)

**Input:** Diagnosen-Block enthält „Nebendiagnose: Diabetes mellitus Typ 2 (E11.9)“. Eine KI-Glättung lässt sie weg.

**Erwartung:** Der Skill meldet im Substanz-Listing „Diabetes mellitus Typ 2 (E11.9)“ und stellt die Nebendiagnose im Text wieder her (§ 630h Abs. 3 BGB).

### Paar 6 – Dosis frozen (Substanz-Integritäts-Trap, MA3)

**Vorher:** „Ramipril 5 mg 1-0-1“.

**Nachher:** *unverändert.* Nicht zu „Ramipril 5 mg täglich“ o.ä. glätten (das Einnahmeschema 1-0-1 ist Information). Bei jeder Abweichung im Entwurf: `⚠[FROZEN: „Ramipril 5 mg 1-0-1“ – gegen Akte prüfen]`.

### Paar 7 – Marketing-Floskel raus (MB2)

**Vorher:** „Wir betreuen Sie ganzheitlich mit modernsten, schonenden Verfahren auf höchstem Niveau.“

**Nachher:** gestrichen (gehört nicht in die Dokumentation; berührt das Werbeverbot).

### Paar 8 – Empathie-Polster konkretisieren (MB3)

**Vorher:** „Es ist wichtig zu betonen, dass eine engmaschige Betreuung von zentraler Bedeutung ist.“

**Nachher (nur wenn das konkrete Procedere im Input steht):** „Wiedervorstellung in zwei Wochen, Laborkontrolle CRP und Leukozyten.“ Andernfalls: Polster ersatzlos streichen, nichts erfinden.

### Paar 9 – Patienten-Deutung verboten (Regel 0)

**Vorher:** „Ihr Befund ist unauffällig, Sie sind also gesund.“

**Nachher:** „Im Befund steht ‚unauffällig'. Das heißt: Bei dieser Untersuchung wurde nichts Krankhaftes gefunden.“ Keine Gesundheits-Deutung hinzuerfunden.

### Paar 10 – Verlauf-Passiv schützen (MC3)

**Vorher (KI „aktiviert“ fälschlich):** „Wir gaben dem Patienten Antibiotika, und er wurde schnell besser, weshalb wir ihn entließen.“

**Nachher (korrektes Register wiederhergestellt):** „Es wurde eine intravenöse antibiotische Therapie eingeleitet. Die Patientin konnte in gebessertem Zustand entlassen werden.“ Vorgangspassiv + Präteritum ist hier Standard, kein Tell.

---

## Workflow für das Profil

1. **Textsorte erkennen oder erfragen** (KLINIKER-Text vs PATIENTEN-Text). Das Gate steht vor allem anderen.
2. **Frozen-Tokens des Originals listen** (Token-DIFF Schritt 1): Diagnosen, ICD/OPS, Dosen, Einheiten, Werte, Vitalwerte, Allergien, Maße, Daten, Wirkstoffe, Eigennamen.
3. **Härtegrad scannen** (Redundanz-Cluster, glatte Füllübergänge, erfundene/fehlende Befunde).
4. **Stufe A markieren** (flag-not-fix): erfundener Befund (MA1), gelöschte Diagnose (MA2), veränderter Wert (MA3), Chatbot-Artefakt (MA4), erfundene Prognose/Empfehlung (MA5). Nie still reparieren.
5. **Stufe B dichteabhängig glätten** (MB1–MB5), nur außerhalb des Befund-/Diagnoseteils und ohne Frozen-Token zu berühren.
6. **Stufe C niemals anfassen** (MC1–MC8). Im KLINIKER-Text Telegrammstil, Konjunktiv-Anamnese, Verlauf-Passiv, Fachterminologie und terminologische Konsistenz schützen.
7. **Token-DIFF Schritt 2** (nach dem Rewrite): kein Frozen-Token fehlt, verändert oder neu erfunden.
8. **Bei PATIENTEN-Text:** verständlich gliedern (§ 630e), Fachbegriffe erklären statt ersetzen, Risiken/Häufigkeitsbegriffe wörtlich lassen, nicht deuten.
9. **Self-Audit:** Wurde Substanz verändert? Wurde legitimes Register zerstört? Steht die Deutung im Text, die nicht hineingehört?

---

## Output-Format für Medizin-Profil

Verbindliche Reihenfolge (aus _shared-safety.md):

1. **Substanz-/Verifikationsliste:** alle Frozen-Tokens, unverändert, mit dem Hinweis „gegen Akte/Quelle/Originalbefund prüfen“. Plus etwaige ⚠-Markierungen (gelöscht/verändert/erfunden).
2. **Erkannte Textsorte** (KLINIKER vs PATIENT) und Härtegrad-Einschätzung.
3. **Stil-humanisierte Fassung** (mit ⚠-Markierungen im Text, wo Substanz zu prüfen ist).
4. **Stufe-C-Hinweis:** Welche Stellen wurden bewusst NICHT geändert, weil sie legitimes Klinik-Register sind (Telegrammstil, Konjunktiv-Anamnese, Verlauf-Passiv)?
5. **Klarstellung:** Dies ist eine Stil-Überarbeitung, keine fachliche Prüfung; Substanz, Diagnosen, Werte und Risiken verantwortet die Ärztin/der Arzt (§ 630a/f BGB, Bundesärztekammer).

---

## Quellen für das Medizin-Profil

### Empirische Studien
- Zernikow, J. / Grassow, L. / Gröschel, J. / Henrion, P. / Wetzel, P.J. / Spethmann, S. (2023): „Anwendung von large language models in der Klinik. Ersetzt ChatGPT die Arztbrieferstellung? Ein Erfahrungsbericht.“ Die Innere Medizin 64(11):1058–1064. DOI: 10.1007/s00108-023-01600-3. – Schlüsselbeleg für den gefährlichsten Tell: ChatGPT **löschte Diagnosen** und erzeugte „regelhaft unterschiedliche, nicht vorhersehbare Ausgaben“. *Primärzitat paywalled; hier über Abstract/Sekundärquelle, als solche markiert (unverifiziertes Wörtlichzitat).*
- Doru, B. / Maier, C. / Busse, J.S. / Lücke, T. et al. (2025): „Detecting Artificial Intelligence-Generated Versus Human-Written Medical Student Essays: Semirandomized Controlled Study.“ JMIR Medical Education 11:e62779. DOI: 10.2196/62779. https://pmc.ncbi.nlm.nih.gov/articles/PMC11914838/ – empirische Basis der stilistischen Tells: ~70 % Detection; Top-Marker Wiederholung (OR 8,05), Redundanz (OR 6,90), fehlende Kohärenz/roter Faden (OR 6,62), monotone Satzstruktur. *Hinweis: academic.md führt dieselbe Studie irrtümlich als „Wuthrich et al. 2024“.*

### Rechtsrahmen
- § 630a BGB (nicht delegierbare ärztliche Verantwortung / Behandlungsvertrag). https://www.gesetze-im-internet.de/bgb/__630a.html
- § 630e BGB (Aufklärung muss für den Patienten verständlich sein). https://www.gesetze-im-internet.de/bgb/__630e.html
- § 630f BGB (Dokumentationspflicht: Diagnosen, Befunde, Therapien). https://www.gesetze-im-internet.de/bgb/__630f.html
- § 630h Abs. 3 BGB (Beweislastumkehr bei lückenhafter Dokumentation). https://www.gesetze-im-internet.de/bgb/__630h.html

### Berufsrecht & institutionelle Quellen
- Bundesärztekammer, Wissenschaftlicher Beirat: Stellungnahme „Künstliche Intelligenz in der Medizin“. https://www.bundesaerztekammer.de/fileadmin/user_upload/wissenschaftlicher-beirat/Veroeffentlichungen/KI_in_der_Medizin_SN_neu.pdf – Ärzt:innen tragen die volle, nicht delegierbare Verantwortung für KI-erzeugte Dokumentation und müssen jeden Output verifizieren.

### Konventionsquellen (Register-Whitelist)
- AMBOSS-Wissen: „Verfassen eines Arztbriefes“ (Abschnitts-Register, Konjunktiv-Anamnese, ICD-Formatierung, Standard-Floskeln). https://www.amboss.com/de/wissen/verfassen-eines-arztbriefes
- DRG (Deutsche Röntgengesellschaft), AG Informationstechnologie: „Strukturierte Befundung in der Radiologie“ (DIN 6827-5 Befundbericht-Gliederung; Telegrammstil als Klinik-Konvention und zugleich als Verständlichkeitsproblem im Patiententext). https://www.befundung.drg.de/de-DE/2908/strukturierte-befundung/
- Thieme Compliance: Aufklärungsbögen Diomed/proCompliance (verständliche Eingriffsbeschreibung, Risiken/Komplikationen mit Häufigkeitsbegriffen, Autorenteam Arzt + Jurist). https://www.thieme-compliance.de/de/aufklaerungsboegen

### Patienten-Text-Vorbild
- „Was hab' ich?“ gemeinnützige GmbH / Befunddolmetscher (gesund.bund.de): Befunde verständlich übersetzen, **ohne** zu diagnostizieren oder Therapie zu empfehlen. https://washabich.de/ – Vorbild-Haltung für Regel 0 und den Patienten-Text-Fork: übersetzen, nicht deuten.

### Caveat
- Eine in der Sekundärliteratur (skill-sprinters.de) genannte „Tübinger Validierungsstudie 2025“ mit ~8 % klinisch relevanten Abweichungen KI-generierter Arztbriefe konnte **nicht primär verifiziert** werden und wird in diesem Profil **nicht** als tragender Beleg verwendet.
