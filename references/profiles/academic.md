# Academic-Profil für humanizer-de

Dieses Profil erweitert den humanizer-de-Hauptskill um disziplin- und genre-sensitive Logik für deutsche akademische Texte (Hausarbeiten, BSc/MSc-Thesen, Dissertationen, Fachartikel, Konferenzbeiträge).

**Aufruf:** `/humanizer-de academic [Text]`

## Inhalt
- Methodische Grundprinzipien (Härte-Stufen, Disziplin-/Genre-Sensitivität, Über-Korrektur, Dichte)
- Erkennungs-Heuristiken (Disziplin, Genre, Härtegrad)
- Drei Härte-Stufen A/B/C mit Wortlisten
- Stufe C – AWS-Konventionen + Disziplin-Whitelists (Recht, Mathe, Psychologie, Geistes …)
- Akademische Tells E1–E20
- Disziplin-Verwundbarkeits-Tabelle
- Genre-Mapping (Pattern-Dichte je Abschnitt)
- Hedging-Skala
- Halluzinations-Erkennungs-Checkliste
- Stilratgeber-Konsens (10 Regeln)
- 14 Vorher/Nachher-Paare
- Quellen (~40)

> Hinweis: Die universelle Stufe-C-Whitelist und der A/B/C-Mechanismus liegen jetzt in SKILL.md. Dieses Profil erbt sie und ergänzt die disziplinspezifischen Whitelists (C1–C7) und Tells (E1–E20).

## Methodische Grundprinzipien

Das Profil arbeitet mit fünf Leitprinzipien, die aus der Recherche zur deutschen Wissenschaftssprachforschung, zu Uni-Leitfäden DACH, zu empirischen Korpus-Studien (Kobak, Liang, Yakura, Gray, Doru, Strzelecki, Walther, Schlögl) und zur deutschen Stilratgeber-Tradition (Schneider, Esselborn-Krumbiegel, Kruse, Karmasin) abgeleitet sind.

### Prinzip 1: Drei Härte-Stufen

KI-Tells in akademischen Texten lassen sich nach Sicherheit der Klassifikation in drei Stufen sortieren. Das Profil wendet entsprechend unterschiedliche Eingriffstiefe an.

| Stufe | Bedeutung | Eingriff |
|---|---|---|
| **A – Smoking Gun** | KI-Artefakte ohne legitime akademische Verwendung | Immer entfernen oder ersetzen |
| **B – Excess Pattern** | KI-überstrapazierte Phrasen, die einzeln vorkommen können | Markieren, kontext-abhängig ersetzen |
| **C – AWS-Konventionen** | Alltägliche Wissenschaftssprache, legitim in der Disziplin | Niemals als KI-Tell flaggen |

### Prinzip 2: Disziplin-sensitiv arbeiten

Die deutsche Wissenschaftssprache existiert nicht als einheitliches System. Was in einem Jura-Gutachten Pflicht ist (Konjunktiv im Obersatz, Nominalstil, "vgl.", "h.M."), wäre in einem Physik-Paper befremdlich. Was in der Mathematik Konvention ist (Wir-Form als inklusives Pronomen), gilt in der BWL als unprofessionell. Das Profil fragt vor jedem Eingriff die Disziplin ab oder erkennt sie aus dem Text.

### Prinzip 3: Genre-sensitiv arbeiten

KI-Tells konzentrieren sich nicht gleichmäßig im Text. Die höchste Pattern-Dichte liegt im Fazit, die niedrigste im Methodenteil. Das Profil gewichtet Eingriffe nach Textabschnitt.

### Prinzip 4: Über-Korrektur ist real

Doru et al. 2025 zeigen, dass selbst Expert:innen nur rund 70 Prozent Detection-Rate erreichen. Aggressives Ersetzen aller Hedges, Nominalisierungen oder Konnektoren würde legitime Wissenschaftssprache zerstören. Im Zweifel bleibt der Originaltext stehen.

### Prinzip 5: Phrasen-Dichte statt Einzelvorkommen

Einzelne Phrasen beweisen nichts (Wikipedia-Konsens, ContentConsultants, RUB-Pilotstudie 2025). Erst Cluster aus drei oder mehr Markern in einem Absatz, plus inhaltliche Oberflächlichkeit, plus strukturelle Symmetrie sind belastbar. Das Profil arbeitet Dichte-basiert, nicht Wort-basiert.

---

## Erkennungs-Heuristiken vor dem Rewrite

Bevor du den Text humanisierst, klassifiziere ihn nach diesen Dimensionen.

### Disziplin (fragen oder erkennen)

- Geistes (Germanistik, Geschichte, Philosophie, Theologie)
- Sozial (Soziologie, Politikwiss., Psychologie, Pädagogik)
- Wirtschaft (BWL, VWL, Wirtschaftsinformatik)
- Recht
- Medizin / Lebenswissenschaften
- Naturwissenschaft (Physik, Chemie, Biologie)
- Mathematik
- Informatik
- Ingenieurwissenschaften
- Cross-disziplinär (Sustainability, KI-Studies, Digitalisierung)

Wenn nicht klar, frag den User: "Welche Disziplin? Was schreibst du gerade (Hausarbeit, Thesis, Paper)?"

### Genre (aus Text erkennen)

- Einleitung
- Forschungsstand / Literature Review
- Methode
- Ergebnisse
- Diskussion
- Fazit
- Übergangsabsatz zwischen Kapiteln

### Härtegrad (aus Text-Sample erkennen)

Wenn drei oder mehr der folgenden Marker in einem Absatz zusammen auftreten, ist KI sehr wahrscheinlich:

- "wichtiger denn je" / "in der heutigen Zeit" / "in einer Welt, in der"
- "Es ist wichtig zu beachten" / "Es ist bemerkenswert"
- "Zusammenfassend lässt sich sagen" / "Abschließend"
- "darüber hinaus" / "zudem" (in mehreren Absätzen in Folge)
- "nicht nur ... sondern auch"
- "spielen eine ... Rolle"
- "eintauchen" / "tauchen wir ein"
- "ganzheitlich" / "umfassend" / "facettenreich" / "nuanciert"
- "lässt sich" plus Modalverb plus Infinitiv (mehrfach)

Strukturelle Über-Symmetrie verstärkt den Verdacht:
- Absätze gleicher Länge (alle 3 bis 5 Sätze)
- Sätze mit auffällig geringer Längen-Varianz (niedriger Variationskoeffizient, unabhängig vom Mittelwert: nicht „alle 15 bis 25 Wörter“, sondern durchgehend ähnlich lang)
- Alle Listen mit exakt drei Punkten
- Fehlende Modalpartikel im gesamten Text
- Fehlerlosigkeit über mehrere Seiten

---

## Stufe A – Smoking-Gun-Marker (immer entfernen)

Diese Phrasen sind KI-Artefakte ohne legitime akademische Verwendung. Strzelecki 2025 hat 1.362 wissenschaftliche Artikel mit genau diesen Marker-Resten dokumentiert, davon 89 in peer-reviewed Q1-Journalen.

**Direkte LLM-Selbstreferenzen:**
- "Als KI-Sprachmodell ..."
- "Als ein KI-Sprachmodell ..."
- "Als großes Sprachmodell ..."
- "Ich bin nur ein KI-Modell ..."
- "Als ich zuletzt aktualisiert wurde ..."

**Knowledge-Cutoff-Disclaimer:**
- "Meinem letzten Wissens-Update zufolge ..."
- "Stand meines letzten Wissensupdates ..."
- "Bis zu meinem aktuellen Wissensstand ..."
- "Stand meiner Trainingsdaten ..."
- "Ich habe keinen Zugang zu diesen spezifischen [Daten/Informationen]"
- "Ich kann keine Echtzeitinformationen ..."

**UI-Artefakte:**
- "regenerate response"
- "Klicke hier, um ..."
- "Hier ist der geänderte Absatz ..."

**Chatbot-Höflichkeit:**
- "Gerne, hier ist ..."
- "Selbstverständlich, hier ist ..."
- "Klar, hier ist ..."
- "Ich hoffe, das hilft ..."
- "Lassen Sie mich wissen, wenn ..."

**Aktion:** Komplett streichen oder durch sachliche Aussage ersetzen.

---

## Stufe B – Excess Pattern (kontext-abhängig markieren)

Diese Phrasen sind in der Häufung KI-typisch, aber einzeln verwendet auch in echten Texten zu finden. Markieren und nur bei Dichte-Überschreitung ersetzen.

### B1 – Phrasen aus der kathrinlandsdorfer-21-Liste

- "In der heutigen Zeit" / "In der heutigen hektischen/schnelllebigen/digitalen Welt"
- "In einer Zeit, in der" / "In einer Welt, in der"
- "Tauchen wir ein in" / "Lassen Sie uns eintauchen in"
- "Lassen Sie uns ..."
- "Es ist wichtig zu beachten, dass"
- "Es ist jedoch wichtig zu beachten, dass"
- "Es ist erwähnenswert, dass"
- "Es ist bemerkenswert, dass"
- "Es lässt sich nicht leugnen, dass"
- "Es versteht sich von selbst, dass"
- "In Anbetracht dessen, dass"
- "Unter Berücksichtigung von"
- "Dies führt zu der Erkenntnis, dass"
- "Es muss bedacht werden, dass"
- "Zusammenfassend lässt sich sagen, dass"
- "Abschließend lässt sich sagen, dass"
- "Im Großen und Ganzen"
- "Insgesamt ist" / "Insgesamt zeigt sich, dass"
- "Letztendlich" / "Letztlich"

### B2 – Bedeutungs-Inflation

- "spielt eine entscheidende/zentrale/wichtige/bedeutende/wesentliche Rolle"
- "ist von zentraler/essenzieller/entscheidender Bedeutung"
- "unverzichtbar für"
- "spielt eine Schlüsselrolle"
- "stellt einen Wendepunkt dar"
- "markiert einen Schlüsselmoment"
- "tief verwurzelt" / "tiefes Erbe"

### B3 – Excess-Adjektive (Kobak/Liang-Calques für Deutsch)

- nuanciert, facettenreich, verschlungen, vielschichtig
- ganzheitlich, holistisch, umfassend
- präzise, sauber, sorgfältig, minutiös, akribisch
- entscheidend, wesentlich, essenziell, fundamental, signifikant, zentral, pivotal
- innovativ, revolutionär, bahnbrechend, transformativ, wegweisend
- robust, skalierbar, dynamisch, flexibel
- vielfältig, lobenswert, bemerkenswert
- nahtlos, tiefgreifend

### B4 – Excess-Verben (Calque-Cluster aus dem Englischen)

- eintauchen, sich vertiefen, ergründen, beleuchten
- unterstreichen, hervorheben, akzentuieren, pointieren, aufzeigen
- offenlegen, enthüllen, illustrieren
- navigieren, erschließen, freisetzen, vorantreiben, gestalten, meistern, abbilden

### B5 – Übergangs-Konnektoren (Pasch-Liste)

In normaler Wissenschaftsprosa diverse Variation. KI-typisch: ein bis zwei Wörter dominieren, in jedem Absatz dasselbe.

- darüber hinaus, zudem, ferner, weiterhin, des Weiteren, außerdem, überdies
- folglich, infolgedessen, demzufolge, daher, somit, mithin
- in diesem Zusammenhang, im Kontext von, vor diesem Hintergrund
- andererseits, demgegenüber, hingegen
- mit anderen Worten, vor diesem Hintergrund

**Heuristik:** Wenn dasselbe Konnektor in drei aufeinanderfolgenden Absätzen am Satzanfang steht, variieren.

### B6 – Promo-Wendungen

- "ein wahres Erlebnis"
- "nichts dem Zufall überlassen"
- "das volle Potenzial entfesseln"
- "ein Game-Changer"
- "auf das nächste Level heben"
- "wertvolle Einblicke"
- "eine breite Palette an" / "eine Vielzahl an"

### B7 – Empty Authority Tropes

- "Im Kern"
- "Im Grunde"
- "Im Wesentlichen"
- "Was wirklich zählt, ist"
- "Letztendlich geht es um"
- "Am Ende des Tages" (Calque)
- "Die wahre Kunst liegt darin"

**Aktion bei Stufe B:** Bei Dichte-Überschreitung (drei oder mehr Marker im selben Absatz, oder vier in einer halben Seite) ersetzen. Einzelvorkommen bei sonst sauberem Text stehen lassen.

---

## Stufe C – AWS-Konventionen (nie als KI-Tell flaggen)

Konrad Ehlich hat den Begriff "Alltägliche Wissenschaftssprache" (AWS) eingeführt, um genau jene konventionalisierten Mittel zu beschreiben, die wissenschaftliches Schreiben überhaupt erst funktionieren lassen. Diese sind LEGITIM und dürfen vom Profil NICHT entfernt werden.

### C1 – Legitime Diskurs-Konnektoren

- "einerseits ... andererseits"
- "nicht nur ... sondern auch" (in moderater Frequenz, ein- bis zweimal pro Seite)
- "zum einen ... zum anderen"
- "im Folgenden wird" (in der Einleitung einmal verwendet)
- "in diesem Zusammenhang" (einzeln, nicht in jedem Absatz)
- "in Bezug auf"
- "hinsichtlich"
- "vor dem Hintergrund" (mit Forschungsbezug)

### C2 – Legitime Hedges

Hedging ist in seriöser Wissenschaft Pflicht. Nicht hedgen wäre verdächtiger als hedgen.

- "möglicherweise" / "vermutlich" / "wahrscheinlich"
- "tendenziell" / "in der Tendenz"
- "es lässt sich vermuten, dass"
- "die Daten legen nahe, dass"
- "deutet darauf hin, dass"
- "spricht dafür, dass"
- "könnte darauf hindeuten"
- "scheint zu"
- "im untersuchten Korpus zeigt sich"
- "zumindest für die untersuchte Stichprobe gilt"
- "unter der Annahme, dass"
- "bei vorsichtiger Interpretation"

### C3 – Disziplin-Whitelist Naturwissenschaften / Medizin

- "Es wird gezeigt, dass"
- "In der vorliegenden Arbeit wird untersucht"
- Passivkonstruktionen im Methodenteil
- "Die Proben wurden gelagert"
- IMRaD-Floskeln
- "Wir messen" / "Wir beobachten" (Standardpronomen)

### C4 – Disziplin-Whitelist Recht

- Gutachtenstil-Konjunktiv: "A könnte einen Anspruch aus § 823 I BGB haben"
- "Hierfür müssten die Voraussetzungen ... vorliegen"
- "Eine Ansicht vertritt ... eine andere Ansicht vertritt"
- "Vorzugswürdig erscheint"
- "vgl.", "a.A.", "h.M.", "str." als Fußnoten-Abkürzungen
- Schachtelsätze (in Jura strukturbildend)
- Nominalstil (Funktionsverbgefüge teilweise legitim: "in Kraft treten", "zur Anwendung kommen")
- "Im Ergebnis ist daher festzuhalten, dass" (am Ende der Subsumtion)

### C5 – Disziplin-Whitelist Mathematik

- "Wir" als inklusives Standard-Pronomen für Autor + Leser ("Wir betrachten f: ℝ → ℝ")
- "Sei n ∈ ℕ beliebig"
- "Es genügt zu zeigen, dass"
- "Daraus folgt unmittelbar"
- "trivialerweise" / "offensichtlich" (sind in der Mathematik echte Aussagen, kein Floskel-Tell)

### C6 – Disziplin-Whitelist Psychologie

- "Wir erwarteten" (APA 7th explizit erlaubt und empfohlen)
- APA-Klammerzitate
- IMRaD plus Statistik-Konventionen
- "Ein t-Test ergab ..., t(122) = 2.34, p = .021, d = 0.42"

### C7 – Disziplin-Whitelist Geistes

- Längere Sätze, argumentative Mäander
- Konjunktiv-I für indirekte Rede: "Müller (2019) argumentiert, die Daten seien unzureichend"
- "Es lässt sich beobachten, dass" (in Textanalysen Standard)
- "Der Text legt nahe"
- "Vor dem Hintergrund der ..."
- "vgl." in Fußnoten
- Ich-Form in Reflexionsabschnitten

---

## Akademisch-spezifische KI-Tells (E1 bis E20)

Diese 20 Pattern sind im allgemeinen humanizer-de-Skill nicht oder nur am Rand abgedeckt. Sie ergänzen die universellen 36 Pattern um akademisch-spezifische Marker.

### E1 – Lehrbuch-Definitions-Eröffnung

**Erkennung:** "Unter X versteht man Y", "X bezeichnet ...", "Als X wird Y bezeichnet" am Kapitelanfang, ohne Quelle. Häufig mit Etymologie: "Der Begriff Demokratie stammt aus dem Altgriechischen ..."

**Warum verdächtig:** Mensch zitiert konkrete Definitionen aus Lehrbüchern; KI extrahiert Generic-Wissen ohne Quellenanker.

**Vorher:** "Unter Künstlicher Intelligenz versteht man die Fähigkeit von Maschinen, menschenähnliche kognitive Leistungen zu erbringen."

**Nachher:** "Russell und Norvig (2021, S. 12) definieren KI als 'the study of agents that perceive their environment and take actions'. Diese Arbeit folgt dieser handlungs- und perzeptionsbasierten Definition."

### E2 – Phantom-Forschungslücke

**Erkennung:** "Trotz umfangreicher Forschung besteht eine Lücke", "wurde unzureichend behandelt", "ein noch wenig beleuchtetes Forschungsdesiderat" – ohne konkrete Belege.

**Vorher:** "Trotz umfangreicher Forschung besteht weiterhin eine erhebliche Lücke im Verständnis der komplexen Wechselwirkungen zwischen X und Y."

**Nachher:** "Während Meier (2022) den Effekt im B2C-Segment zeigt, fehlt eine vergleichbare Untersuchung für B2B-Dienstleister. Genau diese Lücke schließt Kapitel 4."

### E3 – Generische Methodik-Passivkonstruktion

**Erkennung:** "Im Folgenden wird qualitativ vorgegangen", "Es wird eine Inhaltsanalyse durchgeführt", "Im Rahmen dieser Arbeit wird untersucht" – ohne Sample, ohne Tools, ohne konkrete Schritte.

**Vorher:** "Im Folgenden wird qualitativ vorgegangen. Die Auswertung wurde nach Mayring durchgeführt. Diese Methode eignet sich hervorragend, um tiefergehende Einblicke zu gewinnen."

**Nachher:** "Es wurden 12 semi-strukturierte Interviews mit Logistik-Leiter:innen norddeutscher Mittelständler (März bis Mai 2025, Dauer 47 Minuten im Mittel) geführt. Transkription nach Dresing/Pehl in f4transkript, Codierung in MAXQDA 24. Die Auswertung folgte Mayring (2022, S. 97 ff.) in der inhaltlich strukturierenden Variante."

### E4 – Mayring-Reflex

**Erkennung:** "nach Mayring" oder "qualitative Inhaltsanalyse nach Mayring" ohne Variante, Auflage oder Seitenzahl. Mayring selbst hat 2025 in FQS dokumentiert, dass ChatGPT diese Methode reflexhaft erwähnt, aber falsch anwendet.

**Aktion:** Spezifizieren auf konkrete Mayring-Variante (zusammenfassend / explizierend / strukturierend) mit Auflage und Seitenzahl, oder die tatsächlich verwendete Methode benennen.

### E5 – Künstliche Forschungsfragen-Verschachtelung

**Erkennung:** Drei oder mehr Forschungsfragen, davon mehrere Meta-Fragen ("Welche Implikationen ergeben sich für zukünftige Forschung?")

**Aktion:** Reduzieren auf eine Hauptforschungsfrage plus maximal zwei Subfragen.

### E6 – Halluzinierte Quellen

**Erkennung:** Autor-Jahr-Journal-Kombi, die plausibel klingt, aber bei DOI-Resolver, Google Scholar oder CrossRef nicht auffindbar ist. Geisteswissenschaften: bis zu 89,4 Prozent DOI-Halluzinationsrate (Cross-Disciplinary Study). Schlögl 2024 dokumentiert bei vier ChatGPT-4-BWL-Artikeln 18 bis 100 Prozent erfundene Quellen pro Artikel.

**Heuristiken zur Erkennung:**
- DOI im Resolver prüfen (doi.org/<DOI>)
- ISBN-Checksum prüfen
- Google Scholar nach Titel in Anführungszeichen
- Autor und Werk gegeneinander prüfen (Sterbedatum, Forschungsgebiet, Verlag)
- Seitenangaben querprüfen
- "Aktuelle Studien zufolge" ohne konkrete Quelle ist Halluzinations-Verdacht

**Aktion:** Quelle verifizieren oder streichen. Nicht ungeprüft umformulieren.

### E7 – Übergangs-Floskeln zwischen Kapiteln

**Erkennung:** "Im vorherigen Kapitel wurden ... beleuchtet. Im Folgenden soll nun tiefer eingetaucht werden", "Nachdem ... behandelt wurde, widmet sich das folgende Kapitel ..."

**Vorher:** "Im vorherigen Kapitel wurden die theoretischen Grundlagen umfassend beleuchtet. Im Folgenden soll nun tiefer in die empirische Analyse eingetaucht werden, um ein ganzheitliches Verständnis des Forschungsgegenstands zu ermöglichen."

**Nachher:** (Übergang weglassen) Oder: "Kapitel 3 prüft die in 2.4 abgeleiteten Hypothesen empirisch."

### E8 – Kritisch-zu-hinterfragen-Ritual

**Erkennung:** "Die Ergebnisse sind kritisch zu hinterfragen", "Es bestehen verschiedene Limitationen", "Selbstkritisch muss angemerkt werden" – ohne konkrete Limitation.

**Vorher:** "Die Ergebnisse sind kritisch zu hinterfragen, da verschiedene Limitationen bestehen."

**Nachher:** "Drei Limitationen: (1) N=12 erlaubt keine statistische Generalisierung; (2) Single-Industry-Sample; (3) Selbstauskunft ohne Verhaltensdaten-Triangulation."

### E9 – Promo-Apologetik im Diskussionsteil

**Erkennung:** "leistet einen wertvollen/wichtigen Beitrag", "neuartige Perspektive", "trägt zur Schließung der Forschungslücke bei".

**Akademisches Anti-Pattern:** Gute deutsche Wissenschaft ist understatement-orientiert.

**Vorher:** "Die vorliegende Arbeit leistet einen wertvollen Beitrag zum Forschungsfeld und eröffnet neuartige Perspektiven."

**Nachher:** "Diese Studie zeigt erstmals X in Kontext Y mit Sample Z."

### E10 – Floskel-Fazit-Cluster

**Erkennung:** Drei oder mehr aus {Zusammenfassend lässt sich festhalten, Abschließend lässt sich sagen, Insgesamt zeigt sich, Letztlich lässt sich konstatieren, Es lässt sich festhalten} in einem Absatz.

**Aktion:** Ein einziger eingehender Fazit-Satz, der die Hauptbefund-RQ-Konnektion herstellt.

### E11 – Generisches "Weitere Forschung ist notwendig"-Outlook

**Vorher:** "Weitere Forschung ist notwendig, um die komplexen Zusammenhänge umfassend zu verstehen."

**Nachher:** "Eine quantitative Folgestudie mit N ≥ 200 könnte prüfen, ob Engpass-Typ A (IT-Architektur) wirklich häufiger zum Abbruch führt als Typ B (Schulungsdefizit), wie das vorliegende Sample nahelegt."

### E12 – "Es lässt sich nicht leugnen / verstehen sich von selbst"

**Erkennung:** rhetorische Versteifung statt Beleg.

**Akademisch besonders störend**, weil Wissenschaft niemals Selbstevidenz behauptet.

**Vorher:** "Es lässt sich nicht leugnen, dass digitale Transformation einen tiefgreifenden Einfluss auf Unternehmen hat."

**Nachher:** "Drei großangelegte Studien (Bitkom 2023; IW 2024; McKinsey 2024) berichten konsistent eine Produktivitätssteigerung von 8 bis 14 Prozent durch Digitalisierungsmaßnahmen in deutschen KMU."

### E13 – Pseudo-Fachterminologie (Frontiers-Ratten-Pattern)

**Erkennung:** Zusammengesetzte Substantive, die fachlich plausibel klingen, aber im Standardjargon nicht existieren ("Mitochondrialreduktion", "Phosphoaktivierung der Zellmembrankommunikation").

**Aktion:** Mit Standardterminologie aus dem Lehrbuch des Fachs ersetzen, Definition mit Quelle.

### E14 – "lassen sich"-Inflation

**Erkennung:** "lässt sich" plus Modalverb plus Infinitiv ("lässt sich vermuten, ableiten, beobachten, feststellen, sagen") mehr als einmal pro Absatz.

**Linguistischer Hintergrund:** Passiv-Paraphrase mit modaler Komponente. In Wissenschaftsprosa hochfrequent, in KI-Output ÜBERFREQUENT. Robustester deutscher KI-Tell laut Linguistik-Recherche.

**Aktion:** Variation zu "ist X" (Indikativ), "X zeigt sich" (medio-aktiv), "wir können X" (Aktiv mit Subjekt).

### E15 – Würde-Periphrase statt Konjunktiv-I

**Erkennung:** "Müller würde argumentieren, dass ..." statt "Müller argumentiert, dass ... sei".

**Vorher:** "Bourdieu würde sagen, dass das soziale Feld durch Kapitalformen strukturiert sei."

**Nachher:** "Bourdieu argumentiert, das soziale Feld sei durch Kapitalformen strukturiert."

### E16 – Konnektor-Monokultur

**Erkennung:** Drei oder mehr Absätze in Folge beginnen mit demselben oder ähnlichen Konnektor ("Darüber hinaus", "Zudem", "Ferner").

**Aktion:** Variation aus dem Pasch-Repertoire einbauen, oder Konnektor weglassen wenn der inhaltliche Anschluss klar ist.

### E17 – Modalpartikel-Absenz

**Erkennung:** Längerer deutscher Text ohne ein einziges "halt, eben, ja, doch, mal, schon, eh, eigentlich, zwar, denn, wohl".

**Linguistischer Hintergrund:** Modalpartikel sind im englischen Trainingskorpus nicht repräsentiert, daher KI-arm. Stärkstes deutsch-spezifisches Tell (Foren-Konsens).

**Aktion:** Wo das Register es erlaubt (Reflexion, Diskussion, Geistes/Sozial), gezielt einbauen. In formellen Bereichen (Methodenteil Naturwiss., Jura-Gutachten) NICHT einbauen.

### E18 – Symmetrische Hyperstruktur

**Erkennung:** Drei Argumente mit jeweils drei Belegen, vier Forschungsfragen, fünf Theoriebausteine alle gleich tief ausgearbeitet.

**Aktion:** Asymmetrie zulassen, Schwerpunkte deutlich.

### E19 – Title Case in deutschen Überschriften

**Erkennung:** "Einleitung Und Forschungsfrage" statt "Einleitung und Forschungsfrage".

**Aktion:** Deutsche Großschreibungsregel anwenden: nur das erste Wort und Substantive groß.

### E20 – Bold-Inflation im Fließtext

**Erkennung:** Mehrere fett gesetzte Schlüsselbegriffe pro Absatz, oft mit Klammer-Akronym "**Digitale Transformation (DT)**".

**Akademisches Anti-Pattern:** Deutsche Wissenschaftstexte fetten Begriffe im Fließtext kaum, manchmal kursiv beim Ersteinsatz.

**Aktion:** Bold streichen, beim Ersteinsatz höchstens kursiv.

---

## Disziplin-Verwundbarkeit (für Eingriffstiefe)

Aus Agent-3-Recherche, validiert über Strzelecki-Disziplin-Verteilung und Doru-Studie. Höhere Verwundbarkeit → aggressiveres Eingreifen rechtfertigt.

| Disziplin | KI-Verwundbarkeit | Strategie |
|---|---|---|
| BWL | sehr hoch | Trikolon und "agil/nachhaltig"-Phrasen aggressiv aussortieren |
| Pädagogik | sehr hoch | Bildungs-Plattitüden ("Lernende abholen", "ganzheitlich") markieren |
| Sozialwissenschaften | hoch | "Dynamiken/Spannungsfelder" auf Substanz prüfen |
| Cross-disziplinär (Sustainability, KI, Digitalisierung) | hoch | Buzzword-Häufung erkennen |
| Politikwissenschaft | mittel-hoch | Theoriearmer Newston flaggen |
| Germanistik / Literaturwiss. | mittel | Konjunktiv NICHT flaggen, Adjektivballast schon |
| Geschichte | mittel | Quellenbezug nicht ersetzen, Stil glätten |
| Theologie | mittel | Exegetisch-präzise Wendungen schützen |
| Philosophie | mittel | "dialektisch/Aufhebung" auf Substanz prüfen |
| Psychologie | mittel | APA-Wir-Form NICHT korrigieren, Operationalisierung verlangen |
| Ingenieurwiss. | mittel | "Smart/vernetzt"-Hülsen prüfen, technische Sprache schützen |
| Medizin | niedrig-mittel | Vancouver-Zitation respektieren, IMRaD nicht verändern. Halluzinations-Check primär |
| Chemie / Biologie / Physik | niedrig | Passiv NICHT als Tell werten, SI-Einheiten schützen |
| Informatik (empirisch) | mittel | Code-Halluzinationen prüfen, nicht Stil |
| VWL | niedrig-mittel | Klammerzitate nicht in Fußnoten umwandeln |
| Recht | niedrig | KRITISCH: Konjunktiv-Obersatz, "h.M.", "vgl.", Schachtelsätze, Nominalstil NICHT als KI-Tells flaggen |
| Mathematik | sehr niedrig | "Wir" als Inklusiv-Pronomen schützen, "trivial/offensichtlich" nicht als Floskel werten |

---

## Genre-Mapping (Pattern-Dichte je Textabschnitt)

| Abschnitt | Pattern-Dichte | Typische Tells | Fokus für humanizer |
|---|---|---|---|
| Einleitung | hoch | "In der heutigen Zeit", Bedeutungsinflation, Mehrfach-RQ | KI-Floskeln raus, konkrete Zahlen rein |
| Forschungsstand | hoch | Generische Lückenbehauptung, halluzinierte Quellen | Verifizieren, konkretisieren |
| Methode | niedrig | Mayring-Reflex, generische Passivformeln | Sample, Tools, Schritte konkret |
| Ergebnisse | niedrig | Wenig KI-Floskeln in echten Daten | Meist OK lassen, nur Adjektive prüfen |
| Diskussion | mittel-hoch | Hedge-Stapelung, Phrasenrahmen | Hedges an Empirie binden |
| Fazit | sehr hoch | Floskel-Cluster, generischer Outlook | Aggressiv kürzen, konkretisieren |
| Limitations | hoch | "Kritisch zu hinterfragen"-Ritual | Konkret benennen |
| Übergangsabsätze | sehr hoch | "Nachdem ... wurde, soll nun ..." | Meist komplett streichen |

---

## Hedging-Skala (Anwendungsraster)

| Sicherheitsgrad | Beispielformulierung | Wann angemessen |
|---|---|---|
| Faktisch sicher | "ist", "gilt", "zeigt" | Replizierte Befunde, etablierte Definitionen |
| Hohe Sicherheit | "belegt", "zeigt sich", "lässt sich nachweisen" | Eigene Empirie mit klarer Methode |
| Mittlere Sicherheit | "deutet darauf hin", "spricht für", "legt nahe" | Plausible Interpretation eigener Daten |
| Geringere Sicherheit | "scheint", "lässt vermuten", "könnte" | Erste Befunde, kleine Stichprobe, vorläufige Lesart |
| Spekulation | "wäre denkbar, dass", "möglicherweise" | Diskussion, Ausblick |

**Zu wenig hedgen** (KI-typisch in selbstbewussten Outputs): Aussagen stehen als Fakt, obwohl Datenbasis dünn ist.

**Zu viel hedgen** (Konjunktivitis): Jeder Satz mit "möglicherweise könnte eventuell" gedämpft, Text verliert Aussagekraft.

**Faustregel:** Hedging ist proportional zur Empirie.

---

## Halluzinations-Erkennungs-Checkliste

Bevor du eine zweifelhafte Quelle umformulierst, verifizieren:

1. Stichprobe von drei DOIs im Resolver prüfen (doi.org/<DOI>)
2. ISBN-Checksum prüfen (Schindler-Methode)
3. Titel in Google Scholar mit Anführungszeichen
4. Autor und Werk gegeneinander prüfen
5. Seitenangabe querprüfen
6. Quellenverzeichnis-Vollständigkeit (Schlögl-Methode: Fließtext-Zitate gegen Verzeichnis)
7. "Aktuelle Studien zufolge" ohne Quelle als Halluzinations-Indikator

**Wenn halluziniert:** Quelle streichen oder durch real existierende Literatur ersetzen, die der ursprünglichen Aussage am nächsten kommt. Nicht ungeprüft umformulieren.

---

## Stilratgeber-Konsens (10 Regeln nach Schneider, Esselborn-Krumbiegel, Kruse, Karmasin)

1. Verben treiben, Substantive blockieren
2. Aktiv vor Passiv, wo die handelnde Instanz nennbar ist
3. Kurze Sätze, 12 bis 18 Wörter im Schnitt
4. Konkret statt abstrakt
5. Adjektive zurückhalten, zwei von drei streichen
6. Füllwörter eliminieren
7. Wertungsfreiheit
8. Belegen statt behaupten (Esselborn-Krumbiegel Waage-Modell)
9. Indirekte Rede mit Konjunktiv I markiert fremde Stimmen
10. Roter Faden: jede Aussage muss zur Forschungsfrage beitragen

---

## Standard-Vorher/Nachher-Korrekturen

### Paar 1: Einleitung BWL-Hausarbeit

**Vorher:** In der heutigen schnelllebigen Geschäftswelt ist es wichtiger denn je, sich mit den Chancen und Risiken der Digitalisierung auseinanderzusetzen. Diese Arbeit taucht tief in die facettenreiche Thematik ein.

**Nachher:** Laut Bitkom (2024) haben 78 Prozent der deutschen KMU mindestens ein Digitalisierungsprojekt in den letzten zwei Jahren begonnen, 41 Prozent davon erfolglos abgebrochen. Diese Arbeit untersucht, welche organisatorischen Faktoren den Abbruch erklären.

### Paar 2: Forschungslücke

**Vorher:** Trotz umfangreicher Forschung besteht weiterhin eine erhebliche Lücke im Verständnis der komplexen Wechselwirkungen.

**Nachher:** Während Meier (2022) den Effekt im B2C-Segment zeigt, fehlt eine vergleichbare Untersuchung für B2B-Dienstleister. Genau diese Lücke schließt Kapitel 4.

### Paar 3: Methodik-Eröffnung

**Vorher:** Im Folgenden wird qualitativ vorgegangen, um ein tiefergehendes Verständnis zu ermöglichen.

**Nachher:** Erhebung: 12 semi-strukturierte Interviews (März bis Mai 2025) mit Logistik-Leiter:innen aus norddeutschen Mittelständlern. Sampling: theoretisches Sampling nach Glaser/Strauss. Auswertung: zusammenfassende Inhaltsanalyse (Mayring 2022).

### Paar 4: Ergebnis-Einleitung

**Vorher:** Die Ergebnisse zeigen vielfältige und vielschichtige Erkenntnisse, die umfassend beleuchtet werden müssen.

**Nachher:** Drei Befunde stechen heraus: (a) 9 von 12 Befragten nennen IT-Architektur als zentralen Engpass; (b) keine erwähnt Mitarbeiterwiderstand spontan; (c) drei Fälle zeigen das Gegenmuster zu Hypothese H2.

### Paar 5: Diskussion

**Vorher:** Die Befunde unterstreichen die Bedeutung von X und stehen im Einklang mit der bestehenden Literatur.

**Nachher:** Befund (a) stützt Schulz (2023), widerspricht aber Müller (2021). Eine Erklärung liefert der Unterschied im Sample: Schulz und unsere Studie befragen Geschäftsführungs-Ebene, Müller Sachbearbeitung.

### Paar 6: Limitations

**Vorher:** Die Ergebnisse sind kritisch zu hinterfragen, da verschiedene Limitationen bestehen.

**Nachher:** Drei Limitationen: (1) N=12, keine statistische Generalisierung; (2) Single-Industry-Sample; (3) Selbstauskunft ohne Verhaltensdaten-Triangulation.

### Paar 7: Fazit-Eröffnung

**Vorher:** Zusammenfassend lässt sich festhalten, dass die Thematik äußerst komplex und vielschichtig ist.

**Nachher:** Die Forschungsfrage "Welche IT-Engpässe erklären Digitalisierungsabbrüche?" lässt sich mit den vorliegenden Daten teilweise beantworten: drei Engpass-Typen ließen sich identifizieren.

### Paar 8: Outlook

**Vorher:** Weitere Forschung ist notwendig, um die komplexen Zusammenhänge umfassend zu verstehen.

**Nachher:** Eine quantitative Folgestudie mit N ≥ 200 könnte prüfen, ob Engpass-Typ A häufiger zum Abbruch führt als Typ B, wie das vorliegende Sample nahelegt.

### Paar 9: Definition

**Vorher:** Unter Künstlicher Intelligenz versteht man die Fähigkeit von Maschinen, menschliche Intelligenz zu imitieren.

**Nachher:** Russell und Norvig (2021, S. 12) definieren KI als 'the study of agents that perceive their environment and take actions'. Diese Arbeit folgt dieser handlungs- und perzeptionsbasierten Definition (nicht der engeren 'Imitation menschlicher Kognition').

### Paar 10: Indirekte Rede

**Vorher:** Bourdieu würde sagen, dass das soziale Feld durch Kapitalformen strukturiert sei.

**Nachher:** Bourdieu argumentiert, das soziale Feld sei durch Kapitalformen strukturiert.

### Paar 11: Kapitel-Übergang

**Vorher:** Im vorherigen Kapitel wurden die theoretischen Grundlagen umfassend beleuchtet. Im Folgenden soll nun tiefer in die empirische Analyse eingetaucht werden.

**Nachher:** (Übergang weglassen) Oder: "Kapitel 3 prüft die in 2.4 abgeleiteten Hypothesen empirisch."

### Paar 12: Promo-Apologetik

**Vorher:** Die vorliegende Arbeit leistet einen wertvollen Beitrag zum Forschungsfeld und eröffnet neuartige Perspektiven.

**Nachher:** Diese Studie zeigt erstmals X in Kontext Y mit Sample Z.

### Paar 13: Jura-Gutachtenstil (NICHT korrigieren)

**Vorher (KI-typisch fehlerhaft):** A hat aufgrund der Tatsache, dass B fahrlässig gehandelt hat, definitiv einen Schadensersatzanspruch gegen B.

**Nachher (korrekt im Gutachtenstil):** A könnte gegen B einen Anspruch auf Schadensersatz aus § 823 Abs. 1 BGB haben. Voraussetzung ist die Verletzung eines absoluten Rechts. Hier hat B durch das Überfahren des Hundes das Eigentum des A verletzt. Diese Eigentumsverletzung müsste rechtswidrig erfolgt sein. Rechtswidrigkeit ist durch die Tatbestandsverwirklichung indiziert; Rechtfertigungsgründe sind nicht ersichtlich. Folglich liegt eine rechtswidrige Eigentumsverletzung vor.

Wichtig: Im Gutachtenstil ist Konjunktiv im Obersatz Pflicht. Der Skill darf das NICHT als KI-Tell flaggen.

### Paar 14: Mathe-Beweis (Wir-Form NICHT entfernen)

**Korrekt:** "Wir betrachten die Funktion f: ℝ → ℝ. Sei n ∈ ℕ beliebig. Es genügt zu zeigen, dass die Folge konvergiert."

Hier ist "wir" inklusives Pronomen für Autor + Leser, kein majestätisches Wir. Nicht durch "Ich" oder Passiv ersetzen.

---

## Workflow für das Profil

1. **Disziplin und Genre erkennen oder erfragen.** Ohne diese Info keine zuverlässige Bewertung.
2. **Text-Sample auf Härtegrad scannen.** Drei oder mehr Marker im Absatz = KI sehr wahrscheinlich.
3. **Stufe A entfernen** (Smoking Gun). Immer.
4. **Stufe B kontext-abhängig** ersetzen, nur bei Dichte-Überschreitung.
5. **Stufe C niemals anfassen.**
6. **Disziplin-Whitelist anwenden:** legitime Phrasen der Disziplin schützen.
7. **Genre-Gewichtung:** Im Fazit aggressiver, im Methodenteil zurückhaltender.
8. **Halluzinations-Verdacht:** Quellen verifizieren, nicht umformulieren.
9. **Hedging an Empirie binden:** zu zuversichtliche und zu vorsichtige Stellen identifizieren.
10. **Modalpartikel einbauen**, wo das Register es erlaubt (Reflexion, Diskussion, Geistes/Sozial). In formellen Bereichen (Methode Naturwiss., Jura) nicht.

## Output-Format für Academic-Profil

Liefere:

1. **Disziplin und Genre erkannt als:** [Klassifikation]
2. **Härtegrad-Einschätzung:** niedrig / mittel / hoch
3. **Erste humanisierte Fassung** mit markierten Ersetzungen
4. **Halluzinations-Verdachts-Liste:** Welche Quellen sollten verifiziert werden?
5. **Disziplin-Whitelist-Hinweis:** Welche Stellen wurden bewusst NICHT geändert, weil sie legitime Konventionen sind?
6. **Self-Audit:** Was klingt noch verdächtig KI-generiert?
7. **Finale Fassung** nach Audit
8. **Kategorisierte Änderungsliste** (E1-E20 plus A/B-Marker)

---

## Quellen für das Academic-Profil

### Quantitative empirische Studien
- Kobak, D. et al. (2024): "Delving into LLM-assisted writing in biomedical publications through excess vocabulary". Science Advances. https://www.science.org/doi/10.1126/sciadv.adt3813
- Liang, W. et al. (2024): "Monitoring AI-Modified Content at Scale". ICML. https://arxiv.org/abs/2403.07183
- Gray, A. (2024): "ChatGPT 'contamination' in scholarly literature". arXiv:2403.16887
- Yakura, H. / Brinkmann, L. / Lopez-Lopez, E. (2024): "Empirical evidence of LLM's influence on human spoken communication". Max-Planck-Institut für Bildungsforschung.
- Strzelecki, A. (2025): "As of my last knowledge update". Learned Publishing 38, e1650. https://onlinelibrary.wiley.com/doi/10.1002/leap.1650
- Doru, B. et al. (2025): KI- vs. menschlich verfasste deutsche Medizin-Studierenden-Essays. JMIR Medical Education 11:e62779. https://pmc.ncbi.nlm.nih.gov/articles/PMC11914838/ (selbe PMC-ID; in der ersten Skill-Fassung versehentlich als „Wuthrich 2024“ geführt)
- Walther, M. (TU Dresden, 2025): Frequenzanalyse 41.000 Finance-Papers. Bericht in Forschung & Lehre.
- Schlögl, C. (2024): "ChatGPT und halluzinierte Referenzen in BWL-Artikeln". Information, Wissenschaft & Praxis 75(4).
- RUB-Pilotstudie (Januar 2025): "Wie gut Lehrende KI-generierte Texte erkennen". https://news.rub.de/wissenschaft/2025-01-22-studie-wie-gut-lehrende-ki-generierte-texte-erkennen
- Weber-Wulff, D. et al. (2023): "Testing of detection tools for AI-generated text". International Journal for Educational Integrity 19(1). DOI: 10.1007/s40979-023-00146-z

### Institutionelle Leitlinien
- DFG-Leitlinien zu KI in Wissenschaft (September 2023). Pressemitteilung Nr. 39.
- VG München, Beschluss vom 28.11.2023, Az. M 3 E 23.4371 (TUM-Fall). Juristisch validierte Marker-Liste.
- RWTH Aachen Handreichung KI in Prüfungen (Fassung 1.0, Juli 2024). Kanonische 5-Punkte-Verdachtsliste.
- TUM Technikdidaktik Leitfaden KI-Deklaration.
- Uni Basel Leitfaden "Aus KI zitieren" v3.0 (August 2025).
- Uni Hohenheim Fakultät W (Beschluss Fakultätsrat 22.04.2024). Erste fakultätsweite Promotions-Richtlinie.
- LMU Medizinische Fakultät: KI-Affidavit für Dissertationen.
- Hochschulforum Digitalisierung: Diskussionspapier "Wissenschaftliches Schreiben im Zeitalter von KI" (Berendes et al.)
- VK:KIWA – Virtuelles Kompetenzzentrum KI-Schreiben. https://www.vkkiwa.de/

### Deutsche Wissenschaftssprachforschung
- Ehlich, K. (1999): "Alltägliche Wissenschaftssprache". In: Info DaF 26.
- Graefen, G. (1997): "Der Wissenschaftliche Artikel. Textart und Textorganisation". Peter Lang.
- Steinhoff, T. (2007): "Wissenschaftliche Textkompetenz". Niemeyer.
- Kretzenbacher, H.L. / Weinrich, H. (Hrsg.) (1995): "Linguistik der Wissenschaftssprache". de Gruyter.
- Pasch, R. et al. (2003): "Handbuch der deutschen Konnektoren". de Gruyter.
- Diewald, G. (1999): "Die Modalverben im Deutschen". Niemeyer.
- Eisenberg, P. (2013): "Grundriss der deutschen Grammatik". Metzler.

### Stilratgeber
- Schneider, W. (2010): "Deutsch für junge Profis". Rowohlt.
- Esselborn-Krumbiegel, H. (2017): "Richtig wissenschaftlich schreiben". Schöningh (UTB).
- Kruse, O. (2007): "Keine Angst vor dem leeren Blatt". Campus.
- Karmasin, M. / Ribing, R.: "Die Gestaltung wissenschaftlicher Arbeiten". UTB.
- Reporterfabrik / Correctiv (2024): Wolf-Schneider-KI. https://correctiv.org/in-eigener-sache/2024/05/13/wie-wir-wolf-schneider-klonten/

### Methodologische Diskussion (Mayring-Reflex)
- Mayring, P. / Frenzl, T. (2025): "Qualitative Inhaltsanalyse mit ChatGPT. Fallstricke, grobe Annäherungen und grobe Fehler". Forum Qualitative Sozialforschung.

### Disziplin-Spezifika (Auswahl)
- jurahilfe.de zu Gutachtenstil
- Uni Marburg Mathematik-Schreiben (Bauer)
- TUM Informatik Scientific Writing (Finis)
- Uni Hamburg WiSo Blog zu Turnitin
- LMU München Soziologie qualitative Methodik
- Uni Trier Geschichts-Leitfaden
- Hochschule Osnabrück Heckenausdrücke-Toolbox

### Branchenanalysen und Phrasensammlungen
- Wikipedia DE: "Anzeichen für KI-generierte Inhalte" (Goldstandard)
- Kathrin Landsdorfer: 21 typische ChatGPT-Phrasen
- ContentConsultants (Udo Raaf): KI-Texte erkennen
- The Decoder DE: Reddit-Community-Sammlung
- Wortliga: KI-Texte umschreiben (Top-Floskel-Listen)
- scinexx: KI-generierte Fachartikel entlarvt
- t3n: Gedankenstrich, Floskeln, Struktur

### Forschungslücken
- Keine deutsche Pendant-Studie zu Kobak (DWDS-/DeReKo-Frequenzanalyse) für deutsche Fachartikel
- Hedge-Verteilungsstudien für deutsche Wissenschaftsprosa über Disziplinen hinweg fehlen
- Disziplinspezifische KI-Tell-Quantifizierung steht aus
