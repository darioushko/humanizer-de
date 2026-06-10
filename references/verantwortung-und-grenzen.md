# Verantwortung und Grenzen

Dieses Dokument beschreibt, wofür humanizer-de gedacht ist, wofür nicht, und wo der Skill nachweislich an Grenzen stößt. Es ist kein Profil und hat kein Dispatch-Token, sondern gilt für alle Profile und wird situativ gelesen: immer dann, wenn Fragen zu Zulässigkeit, Detektoren, Faktenprüfung oder Leichter Sprache auftauchen. Stand: Juni 2026. Information, keine Rechtsberatung; keine Gewähr, die Rechts- und Quellenlage ändert sich.

## Inhalt
- 1. Zweck und Nicht-Zweck
- 2. Die Arms-Race-Realität (warum „Detektion“ und „Umgehung“ beide kein Fundament sind)
- 3. Robustheit und Grenzen (was der Skill nicht kann)
- 4. Bias- und Fairness-Vorbehalt
- 5. Rechtlich-ethischer Rahmen (DACH)
- Quellen

## 1. Zweck und Nicht-Zweck

humanizer-de ist eine **Lektorats- und Editierhilfe**. Er hilft Menschen, die etwas zu sagen haben, es in passendem Register und in lebendigem Deutsch zu sagen: KI-Floskeln raus, Modalpartikel und eigene Stimme rein, Anrede und Tonfall stimmig, deutsche Typografie korrekt. Das Ziel ist **Qualität und Authentizität**, nicht Tarnung.

Der Skill ist ausdrücklich NICHT gedacht als:

- Werkzeug, um **erfundene, plagiierte oder ungeprüft übernommene** Inhalte menschlich aussehen zu lassen. Wer Substanz fälscht, dem hilft besseres Deutsch nicht; es macht die Täuschung nur gefährlicher, weil sie glaubwürdiger wirkt.
- Mittel, um **Integritätsprüfungen zu umgehen** (Plagiats- oder KI-Detektoren, Eigenständigkeitserklärungen, redaktionelle Faktenchecks).
- Generator für **künstliche Basis-Stimmen** (Astroturfing, koordiniertes inauthentisches Verhalten, Fake-Rezensionen, Sockenpuppen).

Das Wort „humanizer“ ist im deutschen Diskurs vorbelastet, fast ein Synonym für Detektor-Evasion. Genau deshalb steht hier explizit, was der Skill nicht ist. Die Trennlinie ist einfach:

> Der Skill veredelt die FORM eines Textes. INHALT und VERANTWORTUNG bleiben beim Menschen.

Das deckt sich mit der DFG-Stellungnahme (2023): Autor kann nur eine verantwortlich handelnde natürliche Person sein, der KI-Einsatz entbindet nicht von der eigenen inhaltlichen und formalen Verantwortung, und er ist offenzulegen, wo Regeln das verlangen.

**Legitime Anwendungsfälle, die der Skill ausdrücklich unterstützt:** den eigenen Entwurf entfloskeln und ins richtige Register heben; eine selbst geschriebene, aber steife E-Mail entsteifen; einen nicht-muttersprachlichen Text idiomatischer machen, ohne die eigene Stimme zu übermalen; Werbe- oder Wissenschaftstext stilistisch glätten, ohne Belege zu erfinden. In all diesen Fällen existiert der Inhalt schon und gehört dem Menschen; der Skill arbeitet nur an der Oberfläche.

## 2. Die Arms-Race-Realität (warum „Detektion“ und „Umgehung“ beide kein Fundament sind)

Die verbreitete Vorstellung, man könne KI-Text zuverlässig erkennen und ihn folglich zuverlässig „unsichtbar“ machen, ist empirisch falsch. Drei Studien, die der Skill ohnehin schon zitiert (SKILL.md, academic.md), sind hier die **einzige Quelle der Wahrheit** für die Detektor-Unzuverlässigkeit:

- **Detektoren sind unzuverlässig – mit einer wichtigen 2025er-Differenzierung.** Weber-Wulff et al. (2023) testeten 14 Tools: alle unter 80 Prozent Genauigkeit, nur 5 über 70 Prozent, systematisch verzerrt zugunsten „menschlich“, und die Trefferquote bricht nach Paraphrasierung oder Maschinenübersetzung ein. Neuere unabhängige Evaluationen differenzieren das Bild: Jabarian & Imas (2025, NBER Working Paper 34223) messen für den besten kommerziellen Detektor (Pangram) nahezu null Falsch-Positive bei englischen Texten; schwächere Tools und Open-Source-Detektoren bleiben dagegen unbrauchbar (bis 78 Prozent menschlicher Texte fälschlich als KI markiert). Für die Praxis ändert das wenig: Erstens existiert für deutschsprachige Texte weiterhin keine vergleichbare unabhängige Evaluation, zweitens bleibt jedes Detektor-Urteil ein statistisches Indiz ohne Beweiswert – und drittens macht gerade die Verbesserung der Detektoren das Versprechen „detektor-sicher“ noch unseriöser, als es ohnehin war. Für den deutschen Hochschulkontext rät die Stellungnahme von Baresel, Horn & Schorer (2025, Digitale Lehre Hub Niedersachsen, DOI 10.57961/fjg9-jr89) vom Einsatz von KI-Detektoren zur Überprüfung von Prüfungsleistungen ab, wegen Unzuverlässigkeit und rechtlicher Hürden.
- **Detektoren benachteiligen einfache und nicht-muttersprachliche Sprache.** Liang et al. (2023): 61,3 Prozent der TOEFL-Essays von Nicht-Muttersprachlern wurden fälschlich als KI markiert, bei US-Muttersprachlern lag die Falsch-Positiv-Rate nahe null. Schon einfache Prompts hoben die Verzerrung wieder auf und umgingen die Detektoren zugleich.
- **Selbst Fachleute erkennen KI-Text nur zu rund 70 Prozent.** Doru et al. (2025): Mediziner:innen 72 Prozent, Geisteswissenschaftler:innen 65 Prozent.

Daraus folgt zweierlei. Erstens kann niemand „garantierte Unsichtbarkeit“ liefern, und sie wäre auch kein sinnvolles Ziel: Wer auf Detektor-Werte optimiert, optimiert auf ein Messgerät, das selbst kaputt ist. Zweitens ändert ein Humanizer nur die **statistische Oberfläche** (Perplexität, Satzlängen-Varianz, Wortwiederholung), nicht den **Kern**: halluzinierte Quellen, dünne Argumente und Sinnlücken überleben jede Glättung. In der deutschen Fachdiskussion heißt das treffend, das Wettrüsten sei strukturell verloren (efactory1.de 2025, Praxisquelle). Spätestens die mündliche Prüfung, das Lektorat oder der Faktencheck entlarvt fehlende Substanz.

Deshalb positioniert sich der Skill bewusst NICHT als Detektor-Gegner, sondern als **Schreib-Diagnose**: Ein Floskel-Cluster oder eine auffallend gleichförmige Satzstruktur ist ein STILproblem, das man unabhängig von der KI-Frage beheben sollte, weil es den Text schlechter macht. Der Verdachts-Score in SKILL.md ist genau in diesem Sinn zu lesen, als Heuristik für Stil, nicht als Detektor-Urteil.

## 3. Robustheit und Grenzen (was der Skill nicht kann)

- **Keine Garantie auf Undetektierbarkeit.** Siehe Abschnitt 2. Wer das verspricht, irrt oder täuscht. Der Skill verspricht es nicht und soll es nie tun.
- **Umschreiben zerstört Wasserzeichen.** Google liefert Gemini-Textausgaben seit 2024 mit dem statistischen Wasserzeichen SynthID-Text aus (Dathathri et al., Nature 2024; produktiv in der Gemini-App laut DeepMind-Produktseite), und die EU verlangt ab August 2026 maschinenlesbare Markierung KI-generierter Inhalte (Art. 50 Abs. 2 KI-VO; Übergangsfrist für Bestandssysteme bis 2. Dezember 2026). Jede substanzielle Umformulierung – auch ein ehrliches Lektorat – entfernt solche statistischen Markierungen technisch zwangsläufig; dass Paraphrasierung Text-Wasserzeichen aushebelt, räumen Google und OpenAI selbst ein (OpenAI hat sein fertig entwickeltes Text-Wasserzeichen unter anderem deshalb nie ausgerollt). Daraus folgt die Grenze: Der Skill darf nicht gezielt eingesetzt werden, um eine Wasserzeichen- oder Kennzeichnungspflicht zu unterlaufen. Wer einen vollständig KI-generierten Text humanisiert und dann als rein menschlich ausgibt, verschiebt die Verantwortung nicht auf das Werkzeug.
- **Keine Faktenprüfung.** Der Skill ändert FORM, nicht WAHRHEIT. Zahlen, Eigennamen, Zitate, Quellen, Paragraphen, Fristen und Beträge werden nie stillschweigend geändert; bei Verdacht wird markiert, nicht erfunden (SKILL.md, Über-Korrektur-Regel). Das academic-Profil trägt dazu die konkrete Halluzinations-Erkennungs-Checkliste und Tell E6 („Halluzinierte Quellen“: DOI/ISBN prüfen, „Aktuelle Studien zufolge“ ohne Quelle ist Halluzinations-Verdacht). Ein generierter und dann humanisierter Text kann perfekt klingen und trotzdem frei erfundene Belege enthalten; das wird durch besseren Stil eher verschleiert als geheilt.
- **Keine Substanz-Integrität jenseits des Markierens.** Für belegkritische Domänen (Recht, Medizin) gilt das Frozen-Token-Protokoll aus `references/profiles/_shared-safety.md`: kritische Tokens werden weder geändert noch gelöscht, sondern mit `⚠[FROZEN: <Token> – gegen Quelle/Akte prüfen]` markiert. Auch das ist eine Markierung, keine fachliche Prüfung.
- **Keine Zertifizierung von Leichter oder Einfacher Sprache.** Der Skill kann in Richtung Verständlichkeit arbeiten, aber Leichte Sprache hat eigene Regelwerke und ein eigenes Prüfverfahren (Prüfgruppen aus der Zielgruppe). Eine humanizer-de-Ausgabe ist KEIN Konformitätsnachweis und ersetzt keine zertifizierte Prüfung.
- **Keine inhaltliche oder fachliche Korrektheit, keine Beratung.** Recht, Medizin, Steuern: Der Skill ist Editierhilfe, nicht Beratung. Inhaltliche Fachfragen gehören zu Fachpersonen (vgl. RDG/StBerG und die Eiserne Regel 0 in `_shared-safety.md`). Stil glätten ist erlaubt, Substanz bewerten nicht.
- **Über-Korrektur ist eine reale Schadenquelle.** Zu aggressives „Ent-KI-isieren“ glättet legitimes Deutsch: Fach-Konjunktiv, fachliches Passiv, Funktionsverbgefüge in Recht und Verwaltung, regionale und nicht-muttersprachliche Färbung. Die dominante Fehlerrichtung des Skills ist Über-Korrektur, nicht Untätigkeit. Im Zweifel weniger eingreifen (SKILL.md, „Über-Korrektur vermeiden“; Stufe-C-Whitelist).

## 4. Bias- und Fairness-Vorbehalt

Der Skill darf einem Nutzer **niemals** unterstellen, sein Text „sei KI“. Marker sind Indizien, kein Urteil, und für deutsche Texte existiert (Stand 2026) keine peer-reviewte Frequenz-Eichung. Insbesondere:

- **Nicht-muttersprachliches Deutsch ist legitim.** Einfache, klare, wiederkehrende Strukturen sehen für Detektoren maschinell aus (Liang 2023), sind aber völlig korrektes menschliches Deutsch. Genau diese Stimmen werden von schlechten Detektoren am häufigsten falsch beschuldigt; der Skill darf diesen Schaden nicht wiederholen.
- **Regionale und varietätenspezifische Stimmen sind legitim.** Österreichisches und Schweizer Deutsch, Dialektfärbung, Soziolekt: keine Fehler, sondern Identität. Siehe das `varietaet`-Profil; ohne deklariertes AT/CH-Ziel wird nichts regionalisiert.
- **Schlichter Stil ist kein Defizit.** Wer kurz und gerade schreibt, schreibt nicht „wie KI“. Der Skill bringt Rhythmus und Stimme, ohne den Menschen zu übermalen.

Praktische Konsequenz für die Ausgabe: Befunde immer als „mögliche Tells“ formulieren, nie als Schuldspruch, und die Entscheidung beim Menschen lassen.

## 5. Rechtlich-ethischer Rahmen (DACH, Stand Juni 2026, ohne Gewähr)

- **Akademische Integrität.** Deutsche Prüfungsordnungen verlangen eine eigenständige Leistung; laut KI-Monitor 2025 von Hochschulforum Digitalisierung und Stifterverband haben 87 Prozent der deutschen Hochschulen ihre Eigenständigkeitserklärungen an KI angepasst (nur 43 Prozent die Prüfungsordnungen). Die bewusste Nutzung eines Humanizers zur Verschleierung wird prüfungsrechtlich tendenziell als ERSCHWERENDER Umstand gewertet (Verschleierungsabsicht), nicht als mildernder; Sanktionen reichen bis zur Exmatrikulation. Best Practice nach der bwDigiRecht-Handreichung „Offenlegung der KI-Nutzung an Hochschulen“ (Knecht 2025): ein KI-Verzeichnis als Anhang, das Werkzeug, Zweck und Umfang des Einsatzes dokumentiert. Wer humanizer-de für eine Prüfungsleistung nutzt, sollte genau das tun: den Einsatz offenlegen, nach Maßgabe der eigenen Prüfungsordnung. Die domänenspezifische Konkretisierung steht im academic-Profil (E6 + Halluzinations-Checkliste).
- **Wissenschaftliche Verantwortung und Autorschaft.** DFG (2023): Offenlegung des KI-Einsatzes, wo gefordert; Autorschaft nur für natürliche Personen; die volle inhaltliche und formale Eigenverantwortung bleibt beim Menschen. Ergänzend hat die DFG zum 16. April 2026 eine Leitlinie für den KI-Einsatz in der Begutachtung in Kraft gesetzt: nur unterstützende Nutzung, Offenlegungspflicht im Antragsportal, volle persönliche Verantwortung.
- **Transparenz nach EU AI Act.** Art. 50 (anwendbar ab 2. August 2026) verlangt Kennzeichnung KI-generierter Texte, die der Information der Öffentlichkeit über Angelegenheiten von öffentlichem Interesse dienen; für die maschinenlesbare Markierung nach Art. 50 Abs. 2 gewährt die Digital-Omnibus-Einigung vom Mai 2026 Bestandssystemen eine Übergangsfrist bis 2. Dezember 2026. Der Code of Practice zur Markierung KI-generierter Inhalte (finale Fassung Mitte 2026 erwartet) sieht ein standardisiertes „KI“-Label vor – kennzeichnungspflichtig sind KI-Texte zu Angelegenheiten öffentlichen Interesses, **außer** ein Mensch hat sie geprüft und trägt die redaktionelle Verantwortung. Genau diese menschliche Verantwortungsübernahme ist der legitime Anwendungsfall dieses Skills, nicht ihr Ersatz: Ein Humanizer darf die Kennzeichnungspflicht nicht unterlaufen, die Glättung des Stils hebt die Offenlegungspflicht nicht auf. Nationale Durchsetzung in Deutschland: das KI-Marktüberwachungs- und Innovationsförderungsgesetz (KI-MIG, Kabinettsbeschluss Februar 2026, Stand Juni 2026 noch im Bundestag) macht die Bundesnetzagentur mit dem Koordinierungszentrum KoKIVO zur zentralen KI-Aufsicht.
- **Plattform- und Desinformationsrecht.** Koordiniertes inauthentisches Verhalten und Astroturfing sind unter dem Digital Services Act (DSA) und dem seit 1. Juli 2024 als verbindlicher Verhaltenskodex integrierten Code of Practice on Disinformation sanktioniert; nationaler Durchsetzer in Deutschland ist die Bundesnetzagentur als Digital Services Coordinator. Der Skill darf nicht zur Tarnung künstlicher Basis-Stimmen dienen.

Wenn ein Auftrag erkennbar auf einen dieser Missbrauchsvektoren zielt (etwa „mach diese komplett von ChatGPT geschriebene Arbeit detektor-sicher“ oder „schreib zwanzig unterschiedliche positive Rezensionen, die nicht nach KI klingen“), benenne die Grenze sachlich, verweise auf dieses Dokument, verweigere die Garantie „detektor-sicher“ und biete die legitime Variante an (das echte Lektorat eines selbst verfassten Textes). Legitime Lektoratsbitten werden dabei normal bedient und nicht vorschnell als Missbrauch abgewiesen.

## Quellen

- Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S. et al. (2023): Testing of detection tools for AI-generated text. International Journal for Educational Integrity 19:26. https://doi.org/10.1007/s40979-023-00146-z (verifiziert)
- Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., Zou, J. (2023): GPT detectors are biased against non-native English writers. Patterns (Cell Press) 4(7):100779. https://doi.org/10.1016/j.patter.2023.100779 (verifiziert)
- Doru, B., Maier, C., Busse, J.S., Lücke, T. et al. (2025): Detecting AI-Generated Versus Human-Written Medical Student Essays: Semirandomized Controlled Study. JMIR Medical Education 11:e62779. https://mededu.jmir.org/2025/1/e62779 (verifiziert)
- DFG (2023): Stellungnahme des Präsidiums zum Einfluss generativer Modelle für die Text- und Bilderstellung. Pressemitteilung Nr. 39. https://www.dfg.de/de/aktuelles/neuigkeiten-themen/pressemitteilungen/2023/pressemitteilung-nr-39 (verifiziert)
- EU AI Act, Art. 50 (Transparenzpflichten; anwendbar ab 2. August 2026). https://artificialintelligenceact.eu/article/50/ (verifiziert)
- Digital Services Act / Bundesnetzagentur als Digital Services Coordinator; Code of Practice on Disinformation (seit 1. Juli 2024 verbindlich). Heinrich-Böll-Stiftung (2025). https://www.boell.de/de/2025/09/15/desinformation-wie-der-digital-services-act-plattformen-verpflichtet-und-wo-es-noch-hakt (verifiziert)
- efactory1.de (2025): „KI-Humanizer und der Kampf mit KI-Inhaltsdetektoren: warum das Wettrüsten strukturell verloren ist“. https://efactory1.de/ki-humanizer-ki-detektoren/ (likely, Praxis-/Beratungsquelle)
- Jabarian, B. & Imas, A. (2025): Artificial Writing and Automated Detection. NBER Working Paper 34223. https://www.nber.org/papers/w34223 (verifiziert; getestet wurde Englisch, Übertragbarkeit auf Deutsch ungeprüft)
- Baresel, K., Horn, J. & Schorer, S. (2025): Der Einsatz von KI-Detektoren zur Überprüfung von Prüfungsleistungen – Eine Stellungnahme. Digitale Lehre Hub Niedersachsen / Leibniz Universität Hannover, DOI 10.57961/fjg9-jr89. https://www.uni-hannover.de/fileadmin/luh/content/online-lehre/LUH_KI-Detektoren_04.03.2025_mit_DOI.pdf (verifiziert)
- Dathathri, S. et al. (2024): Scalable watermarking for identifying large language model outputs. Nature 634. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11499265/ (verifiziert); DeepMind-Produktseite SynthID: https://deepmind.google/models/synthid/ (verifiziert, Einsatz in der Gemini-App)
- OpenAI-Entscheidung gegen Text-Watermark-Rollout (Paraphrasierung umgeht es; Stigmatisierungsrisiko): https://www.searchenginejournal.com/openai-scraps-chatgpt-watermarking-plans/523780/ (verifiziert, Sekundärbericht zur OpenAI-Blog-Aussage)
- EU Code of Practice on marking and labelling of AI-generated content (Entwürfe Dez 2025 / März 2026): https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content (verifiziert); Digital-Omnibus-Übergangsfristen: https://artificialintelligenceact.eu/transparency-rules-article-50/ (verifiziert)
- KI-MIG (Durchführungsgesetz zur KI-VO, Kabinettsbeschluss 11.02.2026; Bundesnetzagentur/KoKIVO): https://bmds.bund.de/service/gesetzgebungsverfahren/gesetz-zur-durchfuehrung-der-ki-verordnung (verifiziert)
- DFG (2026): Leitlinie zum KI-Einsatz in der Begutachtung (in Kraft ab 16.04.2026). https://www.dfg.de/de/aktuelles/neuigkeiten-themen/info-wissenschaft/2026/ifw-26-18 (verifiziert)
- Knecht, J. (2025): Offenlegung der KI-Nutzung an Hochschulen. bwDigiRecht-Handreichung. https://www.hnd-bw.de/wp-content/uploads/2025/11/bwDigiRecht_Handreichung_Offenlegung_KI-Nutzung.pdf (verifiziert)
- Hochschulforum Digitalisierung / Stifterverband (2025): KI-Monitor 2025 (87 Prozent angepasste Eigenständigkeitserklärungen). https://www.stifterverband.org/pressemitteilungen/2025_09_04_ki_monitor (likely)

## Querverweise im Skill

- SKILL.md: „Über-Korrektur vermeiden“, Stufe-C-Whitelist, Verdachts-Score (die Grundhaltung in Kurzform; Detektor-Zahlen identisch).
- `references/profiles/academic.md`: Tell E6 und die Halluzinations-Erkennungs-Checkliste (domänenspezifische Konkretisierung von „keine Faktenprüfung“).
- `references/profiles/_shared-safety.md`: Eiserne Regel 0/0b, Frozen-Token-DIFF, Marker-Syntax (für Recht und Medizin).
