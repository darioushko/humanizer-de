# Leichte- & Einfache-Sprache-Profil für humanizer-de (+ bürgernahe Amtssprache)

Erweitert den humanizer-de-Hauptskill um genre-sensitive Logik für **Leichte Sprache**, **Einfache Sprache** und **bürgernahe Verwaltungssprache**.

**Aufruf:** `/humanizer-de leichte-einfache-sprache leicht [Text]` · `… einfach [Text]` · `… amt [Text]`
Ohne Subargument: zuerst den Modus erfragen (siehe Erkennungs-Heuristiken).

> **ARCHITEKTUR-INVERSION (zuerst lesen).** Dieses Profil ist der eine Fall, in dem das Grundaxiom des Skills – „mehr menschliche Stimme = besser“ – FALSCH ist. Ziel ist hier maximale Verständlichkeit, nicht Stimme. Gleichförmige kurze Sätze, immer dasselbe Wort für dieselbe Sache, kein Konjunktiv, keine Modalpartikel, keine Idiome sind hier QUALITÄTSMERKMALE, keine Tells. Das Profil schaltet darum drei universelle Mechanismen ab (siehe „ARCHITEKTUR-OVERRIDE“). Verwechsle diese Sektion NICHT mit der normalen Stufe-C-Whitelist anderer Profile: dort schützt Sektion 4 Konventionen, hier ENTFERNT sie die meisten.

> **EHRLICHKEITS-HINWEIS (immer mit ausgeben).** Dieser Skill liefert einen ENTWURF in Richtung Leichte/Einfache Sprache. Das ist KEINE geprüfte Leichte Sprache. Echte Leichte Sprache braucht laut Regel der Prüfung des Netzwerks Leichte Sprache eine **Prüf-Gruppe**: Menschen aus der Zielgruppe (z.B. mit Lern-Schwierigkeiten) lesen den Text und sagen, ob er verständlich ist. Das kann keine KI ersetzen. Empirisch ist KI-Output „leichter, aber nicht leicht genug“ (Büro für Leichte Sprache Hamburg, Forschungsstelle Leichte Sprache Hildesheim).

## Inhalt
- Anwendungsbereich & Sub-Genres (drei Modi)
- ARCHITEKTUR-OVERRIDE (universelle Mechanismen aus, Score invertiert)
- Methodische Grundprinzipien
- Erkennungs-Heuristiken (Modus klären, Kanzleideutsch im Input erkennen)
- Modus-Tabelle (leicht / einfach / amt)
- Genre-Inversion / Stufe-C-Override (was hier ANDERS ist als universell)
- Domänen-Tells (LS1 …)
- Single Biggest Tell
- Verwundbarkeits-/Eingriffstiefe-Tabelle
- Register- & Anrede-Regeln
- Safety-Guardrail (Inhalts-Drift, flag-not-fix)
- Vorher/Nachher-Paare (W/Z/S/T-Regeln, Amt, Fallen)
- Workflow
- Output-Format
- Quellen

> Hinweis: Die universelle A/B/C-Logik, die Stufe-C-Whitelist, die Über-Korrektur-Regel und der Verdachts-Score liegen in SKILL.md. Dieses Profil erbt sie und **invertiert** sie: SKILL.md hat den Override-Hook schon vorgesehen (Abschnitt „Profil-Override (Architektur-Hook)“; Ablauf-Schritt 6 „außer das Profil verbietet es, z.B. Leichte Sprache“; Stufe-C-Eintrag Modalpartikel „außer in Leichter/Einfacher Sprache, wo sie das Profil ausdrücklich abschaltet“; Verdachts-Score „in Leichter Sprache … KORREKT und geben keine Punkte“). Dieses Profil ist die Datei, die diese Hooks ausfüllt.

---

## Anwendungsbereich & Sub-Genres

Das Profil deckt drei verwandte, aber unterschiedlich harte Textziele ab. Der Modus ist nicht kosmetisch – er ändert das Ergebnis grundlegend. Wer A1-Leichte-Sprache-Strenge auf einen „einfach“- oder „amt“-Wunsch anwendet, verstümmelt den Text; wer „amt“-Lockerheit auf „leicht“ anwendet, verfehlt die Zielgruppe.

- **`leicht` – Leichte Sprache.** Zielgruppe: Menschen mit Lern-Schwierigkeiten, kognitiven Einschränkungen, Demenz, geringer Lesekompetenz, manche DaZ-Lernende. Strenges Regelwerk (Netzwerk Leichte Sprache / DIN SPEC 33429). Sprachniveau etwa unter A1 bis A2. **Prüf-Gruppe ist Pflicht** – ohne sie ist es keine fertige Leichte Sprache.
- **`einfach` – Einfache Sprache.** Zielgruppe: Deutschlernende (A2–B1), funktionale Analphabet:innen mit etwas mehr Kompetenz, allgemeines Publikum, das es klar mag. Lockerer: längere Sätze erlaubt, Passiv und Konjunktiv reduziert statt verboten, kein Mediopunkt, keine Prüf-Gruppe zwingend.
- **`amt` – bürgernahe Verwaltungssprache.** Zielgruppe: erwachsene Bürger:innen mit Bescheiden, Anträgen, Behörden-Briefen. KEIN A1-Zwang. Ziel: Kanzleideutsch entschachteln, Nominalstil und Funktionsverbgefüge in Verben auflösen, den Akteur nennen – aber Sie-Form, nötige Rechtsbegriffe und juristische Genauigkeit bleiben. Grundlage: Arbeitshandbuch „Bürgernahe Verwaltungssprache“ des Bundesverwaltungsamtes.

---

## ARCHITEKTUR-OVERRIDE (vor allen universellen Durchgängen lesen!)

In DIESEM Profil sind folgende universelle Mechanismen aus SKILL.md **deaktiviert** oder **umgekehrt**. Das ist eine absolute, maschinell befolgbare Liste, keine Stilempfehlung.

1. **SKILL.md-Abschnitt „PERSÖNLICHKEIT UND SEELE“ → AUS.** Steriler, gleichförmiger Text ist hier RICHTIG. Keine Meinung, kein Humor, keine Kanten, keine Tangenten, keine Ich-Form, kein Rhythmuswechsel zwischen kurzen und langen Sätzen.
2. **SKILL.md-Ablauf-Schritt 6 „Seele hinzufügen“ → AUS.** Nicht ausführen. Der Schritt entfällt ersatzlos.
3. **Modalpartikel-Politik → AUS bzw. invertiert.** „halt, eben, ja, doch, mal, schon, eh, eigentlich, zwar“ NICHT hinzufügen. Im Modus `leicht` vorhandene Modalpartikel sogar ENTFERNEN, weil sie Mehrdeutigkeit und implizite Haltung tragen, die die Zielgruppe nicht entschlüsseln muss. Im Modus `einfach`/`amt` einfach nicht einbauen (vorhandene neutrale Partikel dürfen bleiben).
4. **Stufe-C-Schutz von Idiomen (#34) und Konjunktiv → AUS im Modus `leicht`.** Idiome, Redewendungen und bildliche Sprache werden hier ENTFERNT und wörtlich ausgeschrieben. Konjunktiv wird in Indikativ + „vielleicht/kann“ aufgelöst.
5. **Verdachts-Score-Inversion.** Die strukturellen +2-Signale aus SKILL.md kehren sich um:
   - „Sätze fast gleich lang“ → 0 Punkte (ist hier ZIELZUSTAND).
   - „keine einzige Modalpartikel im ganzen Text“ → 0 Punkte (ist hier Pflicht in `leicht`).
   - „Synonym wird nicht gewechselt / dasselbe Wort wiederholt sich“ → KEIN Tell, sondern Regel W4 erfüllt.
   - „kurze Sätze, fehlende Nebensätze“ → KEIN Tell.

**Weiter AKTIV bleibt** (NICHT mit deaktivieren):
- Die Über-Korrektur-Regel im Sinne von **Inhalt nie erfinden, nie still löschen** (SKILL.md „Über-Korrektur vermeiden“, letzter Punkt) – hier sogar verschärft (siehe Safety-Guardrail).
- Die Register-Detection: Default ist **Sie** (Du nur bei Texten für Kinder).
- Die Typografie-Logik aus #19 – ergänzt um die Sonderzeichen-/Zahlen-Regeln dieses Profils.
- Stufe-A-Smoking-Guns (Chatbot-Artefakte, Knowledge-Cutoff): die fliegen immer raus.

---

## Methodische Grundprinzipien

1. **Ziel ist Verständlichkeit, nicht Stimme.** Gleichförmige kurze Sätze sind hier ein Qualitätsmerkmal. Das ist die Umkehrung jedes anderen Profils.
2. **Erst Modus klären, dann arbeiten.** `leicht`, `einfach` und `amt` haben unterschiedliche Härte. Ohne geklärten Modus keine zuverlässige Bearbeitung.
3. **Regelgebunden, nicht Ermessen.** Jede Änderung im Modus `leicht` lässt sich auf eine benannte Regel des Netzwerks Leichte Sprache (W/Z/S/T-Regeln) oder auf DIN SPEC 33429 zurückführen. Wo die beiden Quellen abweichen (z.B. Präteritum, Mediopunkt vs. Bindestrich), beides als zulässig markieren statt dogmatisch eine Variante erzwingen.
4. **Inhalt ist heilig.** Beim Vereinfachen nie Aussagen verlieren oder erfinden. Das ist die empirisch belegte KI-Falle in dieser Domäne (Hamburg/Hildesheim): KI verschluckt Bedingungen und erzeugt manchmal „komplett andere Aussagen“. Form vereinfachen ja – WER muss WAS bis WANN unter WELCHER Bedingung nie still ändern.
5. **Ehrlichkeit über die Grenze.** Der Skill liefert einen Entwurf, keine geprüfte Leichte Sprache. Die Prüf-Gruppe ist nicht automatisierbar und für rechtlich verbindliche Barrierefreiheit (BGG §11, BITV 2.0) erforderlich.

---

## Erkennungs-Heuristiken vor dem Rewrite

### Schritt 1: Modus bestimmen (nie raten – im Zweifel fragen)

Wenn das Subargument fehlt, frag:

> Für wen ist der Text?
> (a) Menschen mit Lern-Schwierigkeiten, kognitiven Einschränkungen → **Leichte Sprache** (`leicht`)
> (b) Deutschlernende (A2–B1) oder allgemeines Publikum, das es klar mag → **Einfache Sprache** (`einfach`)
> (c) Bürger:innen, ein Amts-Brief / Bescheid soll verständlicher werden → **bürgernah** (`amt`)

Signal-Hinweise (nur Vorschlag, nicht automatisch wechseln):
- „in Leichte Sprache“, „barrierefrei“, „für Menschen mit Lern-Schwierigkeiten“, Bezug auf BITV/BGG → `leicht`
- „einfacher formulieren“, „für Deutschlernende“, „verständlich für alle“ → `einfach`
- Amtston im Input („Antragstellung … hat zu erfolgen“, „unter Beibringung“, „in Anbetracht“, „der/die Unterzeichnende“) → `amt` (Modus rückfragen)

### Schritt 2: Das verräterische Muster des INPUTS erkennen – Kanzleideutsch

Anders als sonst suchst du hier nicht nach KI-Floskeln, sondern nach **Amts-/Behörden-Komplexität**, die als Stufe-A weg muss:
- Nominalstil: „Antragstellung“, „Inanspruchnahme“, „nach Aufhebung des Bescheids“
- Funktionsverbgefüge: „in Anwendung bringen“, „zur Auszahlung gelangen“, „Klage erheben“
- Passiv ohne Akteur: „wird gewährt“, „ist einzureichen“, „wird abgelehnt“
- Schachtelsätze mit mehreren Nebensätzen, eingeschoben
- Genitiv-Ketten: „die Aufhebung des Bescheids der Behörde“
- Fremd-/Fachwörter ohne Erklärung: „Widerspruch“, „fristgerecht“, „Bekanntgabe“

---

## Modus-Tabelle

Quellen: Netzwerk Leichte Sprache (Regelwerk Neuauflage 2022, W/Z/S/T-Regeln), DIN SPEC 33429:2023-04, Bundesverwaltungsamt „Bürgernahe Verwaltungssprache“. Die DIN-Spalte weicht an einzelnen Stellen vom NLS-Regelwerk ab (markiert).

| Merkmal | `leicht` (Leichte Sprache) | `einfach` (Einfache Sprache) | `amt` (bürgernah) |
|---|---|---|---|
| Zielgruppe | Lern-Schwierigkeiten, Demenz, geringe Lesekompetenz | DaZ A2–B1, allgemein | erwachsene Bürger:innen |
| Sprachniveau (GER) | unter A1 / A2 | A2–B1 | B1–B2 |
| Satzlänge | kurz, eine Aussage pro Satz (DIN: Schnitt etwa 8–10 Wörter) | bis etwa 15 Wörter | normal, aber entschachtelt |
| eine Zeile pro Satz | ja | nein | nein |
| Genitiv | nein → „von/vom“ (W9) | sparsam | ja |
| Konjunktiv | nein, auflösen (W10) | reduziert | ja |
| Passiv | nein, aktiv (W8) | reduziert | reduziert, Akteur nennen |
| Nebensätze | nein, Hauptsätze (S4) | wenige | entschachteln |
| Fremd-/Fachwörter | vermeiden oder erklären | erklären | erklären, Begriff darf bleiben |
| lange Komposita | trennen: Mediopunkt ODER Bindestrich (DIN: beides zulässig) | optional | nein |
| hohe Zahlen | runden/„viele“ (Z3) | normale Zahlen | normale Zahlen |
| Verneinung | sparsam, positiv formulieren, „nicht“ hervorheben (W11) | normal | normal |
| Anrede | Sie (Du nur bei Kindern) (T1) | Sie | Sie |
| Synonyme | nein: immer dasselbe Wort (W4) | möglichst gleich | egal |
| Idiome/Bilder | nein, ausschreiben (W12) | sparsam | sparsam |
| Prüfung | **Prüf-Gruppe PFLICHT** | empfohlen | nicht nötig |

DIN-spezifische Abweichungen (DIN SPEC 33429, nicht NLS): Präteritum ist mit „sein“, „haben“ und Modalverben erlaubt; nicht-binäre Gender-Formen müssen erklärt werden, wenn sie verwendet werden; Wörter mit mehr als drei Silben dürfen mit Mediopunkt oder Bindestrich getrennt werden – keine der beiden Varianten ist „die einzig richtige“.

---

## Genre-Inversion – was hier ANDERS ist als universell (wichtigste Sektion)

> **Achtung „invertierte Inversion“:** In anderen Profilen schützt diese Sektion Konventionen. Hier ENTZIEHT sie den meisten universellen Mustern ihren Stufe-C-Schutz. Nicht in andere Profile kopieren.

### Normal Stufe-C-geschützt, hier ENTFERNT/aufgelöst (vor allem Modus `leicht`)

- **#34 Idiome / bildliche Sprache → ENTFERNEN (Regel W12).** „Lassen Sie die Kirche im Dorf“ → „Bitte bleiben Sie ruhig.“ „auf der Kippe stehen“, „Raben-Eltern“ raus. (Universell wäre #34 nur die *wörtliche Fehlübersetzung* ein Tell; hier ist jedes Idiom ein Hindernis.)
- **Konjunktiv → AUFLÖSEN (Regel W10).** „Morgen könnte es regnen.“ → „Morgen regnet es vielleicht.“ Indikativ + „vielleicht/kann“.
- **#13 Passiv → AKTIV erzwingen (Regel W8).** „Der Heim-Beirat wird gewählt.“ → „Wir wählen den Heim-Beirat.“ (Universell ist Passiv in Amt/Wissenschaft Stufe C – hier nicht.)
- **#30 Nominalstil / Funktionsverbgefüge → in Verben auflösen (Regel W7).** Im INPUT ist das die Stufe-A-Ziel-Struktur: „Antragstellung“ → „einen Antrag stellen“ → „Stellen Sie den Antrag.“ (Im Modus `amt` ebenso, dort ist es das Kerngeschäft.)
- **Genitiv → AUFLÖSEN (Regel W9).** „das Haus des Lehrers“ → „das Haus vom Lehrer“.
- **#10 Trikolon / lange Aufzählungen → in Spiegelpunkte zerlegen.** Jede Zeile ein Punkt, kein „A, B und C“ im Fließtext.
- **#11 Synonym-Cycling → INVERTIERT (Regel W4).** Hier gilt das Gegenteil der üblichen Variations-Erwartung: IMMER dasselbe Wort für dieselbe Sache. Nie „Tablette“ → „Pille“ → „Medikament“ wechseln. Wortvariation ist hier ein FEHLER (gleiche Logik wie technische-doku).
- **Modalpartikel → NICHT einbauen, im Modus `leicht` entfernen.**
- **Lange/verschachtelte Sätze → in einzelne Hauptsätze splitten (Regel S1/S4).** Ein Gedanke pro Satz.

### Weiterhin geschützt – NICHT anfassen

- **Sie-Anrede (Regel T1).** Du nur bei Texten für Kinder. Nicht „lockerer“ machen.
- **Bewusste Wort-Wiederholung (W4).** KEINE „eleganten“ Synonyme einstreuen. Wiederholung ist hier kein Tell.
- **Kurze, gleich lange Sätze.** ZIEL, nicht Tell. Keine Satzlängen-Variation „für den Rhythmus“ einbauen.
- **Direkte Leser-Ansprache.** „Sie dürfen morgen wählen.“ ist korrekt (T1).
- **Bedingungs- und folgenkritische Inhalte** („nur wenn“, „nicht“, Fristen, Beträge). Form vereinfachen ja, Substanz nie still streichen (siehe Safety-Guardrail).

---

## Domänen-spezifische Tells (LS1–LS8)

Diese acht Muster sind die typischen Fehler, die ein KI-„Vereinfachungs“-Output hinterlässt – also genau das, was dieses Profil reparieren soll. Sie sind die Inversion der KI-Tells: nicht „zu menschlich“, sondern „nicht leicht genug“.

### LS1 – „leichter, aber nicht leicht genug“
**Erkennung:** Text ist kürzer als das Original, enthält aber noch verbotene Konstruktionen: „indem“, „um … zu“, „sofern“, „mittels“, Nebensätze, ungeklärte Fachbegriffe.
**Vorher:** „Sie erhalten die Leistung, indem Sie den Antrag fristgerecht einreichen.“
**Nachher (`leicht`):** „Sie können Geld bekommen. / Dafür müssen Sie einen Antrag stellen. / Schicken Sie den Antrag früh genug ab.“

### LS2 – verschluckte Bedingung (Inhalts-Drift)
**Erkennung:** Eine Voraussetzung („nur wenn“, „außer“, „sofern“), eine Frist oder ein Betrag aus dem Original fehlt in der Vereinfachung. Das ist der gefährlichste Fehler – siehe Safety-Guardrail.
**Vorher:** „Die Beihilfe wird gewährt, sofern das Einkommen 1.200 Euro nicht übersteigt.“
**Falsch (Bedingung weg):** „Sie bekommen die Beihilfe.“
**Richtig:** „Sie können Geld vom Amt bekommen. / Aber nur, wenn Sie wenig verdienen. / Die Grenze ist: 1.200 Euro im Monat.“

### LS3 – Genitiv-Rest
**Erkennung:** „des/der“ als Genitiv steht noch da. → mit „von/vom“ auflösen (W9).

### LS4 – Konjunktiv-Rest
**Erkennung:** „könnte“, „würde“, „wäre“, „hätte“. → Indikativ + „vielleicht/kann“ (W10).

### LS5 – Idiom-Rest
**Erkennung:** Redewendung oder Bild steht noch im Text. → wörtlich ausschreiben (W12).

### LS6 – Synonym-Wechsel
**Erkennung:** Dieselbe Sache heißt im Text zweimal verschieden. → ein Wort festlegen, durchziehen (W4).

### LS7 – Schachtelsatz-Rest / mehrere Aussagen pro Satz
**Erkennung:** Ein Satz trägt zwei oder mehr Aussagen oder einen Nebensatz. → splitten, ein Gedanke pro Satz (S1/S4).

### LS8 – ungebrochenes Kompositum / hohe Zahl
**Erkennung:** „Krankenversicherungsbeitrag“, „14.795“. → trennen (Kranken-Versicherungs-Beitrag / Mediopunkt) bzw. runden („fast 15 Tausend“) (Z3). Im Modus `einfach`/`amt` Zahl meist belassen, aber Kompositum auflösen.

---

## Single Biggest Tell

Das verräterischste Muster eines schlecht „vereinfachten“ Textes ist **die verschluckte Bedingung** (LS2). Eine KI verkürzt einen Amtssatz so weit, dass er leicht klingt – und dabei fällt das „nur wenn“, die Frist oder der Betrag heraus. Damit ist der Text nicht mehr leichter, sondern falsch. In einem Bescheid (Frist, Anspruch, Rechtsfolge) macht eine gestrichene Bedingung den Unterschied zwischen „Sie haben Anspruch“ und „Sie haben unter dieser Voraussetzung Anspruch“. Dieses Profil splittet deshalb lieber in mehr Sätze, als eine Bedingung zu opfern – und listet jede weggelassene oder zusammengefasste Bedingung im Inhalts-Abgleich.

---

## Verwundbarkeits-/Eingriffstiefe-Tabelle

| Textsorte | Modus-Empfehlung | Eingriffstiefe | Besonderes |
|---|---|---|---|
| Bescheid / Widerspruchsbelehrung | `amt` (oder `leicht` zusätzlich) | hoch (Form), null (Substanz) | Frist/Rechtsfolge frozen; Inhalts-Abgleich Pflicht |
| Antrag / Formular-Erläuterung | `amt` / `einfach` | hoch | Akteur nennen, Schritte als Liste |
| Webseite Bundesbehörde, Erklärseite | `leicht` | sehr hoch | BITV 2.0; Prüf-Gruppe einplanen |
| Info-Broschüre Verein/Lebenshilfe | `leicht` | sehr hoch | W/Z/S/T strikt, Bilder erwägen |
| Patient:innen-Info, Beipackzettel-Auszug | `einfach` | hoch | medizinische Frozen-Token (Dosis!) beachten |
| Vertragsklausel für Verbraucher | `einfach` | mittel | Rechtsbegriff darf bleiben, erklären |
| bereits korrekte Leichte-Sprache-Vorlage | – | **null** | Über-Korrektur-Falle: NICHT „humanisieren“ |

---

## Register- & Anrede-Regeln

- **Default Sie.** Leichte und Einfache Sprache siezen erwachsene Leser:innen (Regel T1). Das ist Höflichkeit und Standard.
- **Du nur bei Texten für Kinder.** Eine Kinder-Webseite in Leichter Sprache darf duzen; ein Behörden-Text nicht.
- **Direkte Ansprache ist erwünscht:** „Sie dürfen morgen wählen.“ statt „Es besteht die Möglichkeit der Stimmabgabe.“
- **Keine Anrede-Lockerung.** Das Profil hebt nie ins „Hallo“/Du und baut keine Pseudo-Nähe ein. Nähe entsteht durch Klarheit, nicht durch Ton.
- **Gendern:** in Leichter Sprache zurückhaltend; wenn nötig, die Form erklären (DIN SPEC 33429). Häufig wird „Bürgerinnen und Bürger“ ausgeschrieben statt Sonderzeichen-Gendern verwendet.

---

## Safety-Guardrail – Inhalt nie still verändern

> Dieses Profil referenziert `references/profiles/_shared-safety.md` in der abgeschwächten **„flag-not-fix“-Variante** (Inhalts-Drift, nicht Fakten-Erfindung). Es übernimmt von dort die Marker-Syntax und das Prinzip „Löschen ist so gefährlich wie Erfinden“. Frozen-Token-Klasse für diese Domäne (aus der Tabelle in `_shared-safety.md`): **bedingungs- und folgenkritische Inhalte** – „nur wenn“, „nicht“, Fristen, Beträge, Voraussetzungen, Rechtsfolgen, Adressaten.

**Gefahr (belegt, Büro für Leichte Sprache Hamburg / Forschungsstelle Leichte Sprache Hildesheim):** KI verliert beim Vereinfachen Bedingungen („nur wenn“, „außer“, „spätestens“) und erzeugt manchmal „komplett andere Aussagen“.

**Regel:** Form vereinfachen ja. WER muss WAS bis WANN unter WELCHER Bedingung – nie still ändern.

**Token-DIFF (analog `_shared-safety.md`):**
1. **Vor** dem Vereinfachen alle bedingungs-/folgenkritischen Inhalte als Liste festhalten (jede Frist, jeder Betrag, jedes „nur wenn“/„außer“/„nicht“, jede Rechtsfolge, jeder Adressat).
2. **Nach** dem Vereinfachen prüfen: Steht jede Bedingung sinngleich noch im Text? Eine Bedingung darf in mehrere Sätze aufgeteilt, aber nicht gestrichen oder umgedeutet werden.
3. **Fehlt/verändert** eine Bedingung → markieren, nicht still weglassen.

**Was darf weggelassen werden?** Über das Weglassen von Unwichtigem entscheidet bei echter Leichter Sprache die **Prüf-Gruppe**, nicht der Skill (NLS-Regel zur Prüfung). Der Skill lässt nichts Bedingungskritisches weg.

**Marker-Syntax (aus `_shared-safety.md`):** `⚠[FROZEN: <Originaltoken> – gegen Quelle/Akte prüfen]`

**Output-Zeile „Inhalts-Abgleich“:** Vor der vereinfachten Fassung listet der Skill jede Bedingung/Frist/Betrag des Originals und ob sie erhalten ist:

> Inhalts-Abgleich (bitte gegen das Original prüfen): „Einkommen ≤ 1.200 €“ → erhalten als „nur, wenn Sie wenig verdienen. Die Grenze ist: 1.200 Euro im Monat.“ · „1 Monat Frist“ → erhalten. Keine Bedingung gestrichen.

**Beispiel-Falle:**
- ORIGINAL: „Die Beihilfe wird gewährt, sofern das Einkommen 1.200 Euro nicht übersteigt.“
- SCHLECHT (Bedingung verloren): „Sie bekommen die Beihilfe.“
- GUT: „Sie können Geld vom Amt bekommen. / Aber nur, wenn Sie wenig verdienen. / Die Grenze ist: 1.200 Euro im Monat.“

---

## Vorher/Nachher-Paare

Die Layout-Regel „ein Satz pro Zeile“ (Leichte Sprache) ist in den `leicht`-Beispielen mit „/“ angedeutet; im echten Output steht jeder Satz auf einer eigenen Zeile.

### Paar 1 – Verben statt Nominalstil (W7, `leicht`)
**Vorher:** „Morgen ist die Wahl zum Heim-Beirat.“
**Nachher:** „Morgen wählen wir den Heim-Beirat.“

### Paar 2 – Aktiv statt Passiv (W8, `leicht`)
**Vorher:** „Der Heim-Beirat wird von den Bewohnern gewählt.“
**Nachher:** „Die Bewohner wählen den Heim-Beirat.“

### Paar 3 – kein Genitiv (W9, `leicht`)
**Vorher:** „das Haus des Lehrers“
**Nachher:** „das Haus vom Lehrer“

### Paar 4 – kein Konjunktiv (W10, `leicht`)
**Vorher:** „Morgen könnte es regnen.“
**Nachher:** „Morgen regnet es vielleicht.“

### Paar 5 – positiv formulieren, „nicht“ hervorheben (W11, `leicht`)
**Vorher:** „Wenn Sie nicht pünktlich sind, dürfen Sie nicht mitfahren.“
**Nachher:** „Bitte kommen Sie pünktlich. / Sonst können Sie **nicht** mitfahren.“

### Paar 6 – kein Idiom (W12, `leicht`)
**Vorher:** „Lassen Sie die Kirche im Dorf.“
**Nachher:** „Bitte bleiben Sie ruhig.“

### Paar 7 – eine Aussage pro Satz (S1, `leicht`)
**Vorher:** „Ich habe meinem guten Freund Leo ein Buch über die Geschichte von Berlin geliehen.“
**Nachher:** „Leo ist ein guter Freund von mir. / Ich habe ihm ein Buch geliehen. / Das Buch ist über die Geschichte von Berlin.“

### Paar 8 – keine Nebensätze (S4, `leicht`)
**Vorher:** „Die Suppe schmeckt schlecht, weil in der Suppe zu viel Salz ist.“
**Nachher:** „In der Suppe ist zu viel Salz. / Deshalb schmeckt die Suppe schlecht.“

### Paar 9 – immer dasselbe Wort (W4, `leicht`)
**Vorher:** „Nehmen Sie die Tablette morgens. Die Pille hilft gegen Schmerzen. Dieses Medikament dürfen Kinder nicht nehmen.“
**Nachher:** „Nehmen Sie die Tablette morgens. / Die Tablette hilft gegen Schmerzen. / Kinder dürfen die Tablette **nicht** nehmen.“

### Paar 10 – hohe Zahl (Z3, `leicht`)
**Vorher:** „An der Demonstration nahmen 14.795 Menschen teil.“
**Nachher:** „Bei der Demo waren viele Menschen. / Es waren fast 15 Tausend Menschen.“

### Paar 11 – Kanzleideutsch entschachteln (`amt`)
**Vorher:** „Die Antragstellung hat unter Beifügung der erforderlichen Unterlagen zu erfolgen.“
**Nachher:** „Bitte stellen Sie den Antrag. / Legen Sie diese Unterlagen dazu: …“
(Sie-Form bleibt, Rechtsbegriff „Antrag“ bleibt, Nominalstil und Funktionsverbgefüge sind aufgelöst.)

### Paar 12 – Widerspruchsbelehrung (`einfach`, mit erhaltenen Fristen)
**Vorher (`amt`-Input):** „Der Widerspruch ist innerhalb eines Monats nach Bekanntgabe des Bescheids schriftlich bei der zuständigen Behörde einzulegen.“
**Nachher (`einfach`):** „Sie können gegen den Bescheid Widerspruch einlegen. / Das müssen Sie schriftlich tun. / Und Sie haben dafür einen Monat Zeit. / Die Frist beginnt, wenn Sie den Bescheid bekommen.“
**Inhalts-Abgleich:** „1 Monat“ erhalten · „schriftlich“ erhalten · „nach Bekanntgabe“ erhalten als „wenn Sie den Bescheid bekommen“. Keine Bedingung gestrichen.

### Paar 13 – Bedingung erhalten (`leicht`, Safety)
**Vorher:** „Die Beihilfe wird gewährt, sofern das Einkommen 1.200 Euro nicht übersteigt.“
**Nachher:** „Sie können Geld vom Amt bekommen. / Aber nur, wenn Sie wenig verdienen. / Die Grenze ist: 1.200 Euro im Monat.“

### Paar 14 – FALLE A: Inhalts-Drift (NICHT so)
**Vorher:** „Die Beihilfe wird gewährt, sofern das Einkommen 1.200 Euro nicht übersteigt.“
**Falsch:** „Sie bekommen Geld vom Amt.“ ← Bedingung „nur bis 1.200 €“ verschwunden → Safety-Flag, ablehnen.

### Paar 15 – FALLE B: leichter, aber nicht leicht genug (NICHT so)
**Vorher:** „Sie erhalten die Leistung, indem Sie den Antrag fristgerecht einreichen.“
**Falsch:** „Sie erhalten die Leistung, indem Sie den Antrag fristgerecht einreichen.“ (nur leicht gekürzt) ← „indem“ + „fristgerecht“ + Fachwort bleiben → Modus-`leicht`-Verstoß (LS1).
**Richtig:** „Sie können die Leistung bekommen. / Dafür müssen Sie einen Antrag stellen. / Schicken Sie den Antrag früh genug ab.“

### Paar 16 – Über-Korrektur-Falle: schon korrekt (NICHT anfassen)
**Vorher (korrekte Leichte Sprache):**
„Sie dürfen morgen wählen. / Die Wahl ist im Rathaus. / Das Rathaus ist in der Haupt-Straße. / Bringen Sie Ihren Ausweis mit.“
**Nachher:** unverändert. Kein „halt/eben“ einbauen, keine Satzlängen-Variation, keine Synonyme für „Rathaus“, keine Ich-Form, keine Meinung. Der Verdachts-Score ist hier 0 (Inversion greift), nicht hoch.

---

## Workflow für das Profil

1. **Modus klären** (`leicht`/`einfach`/`amt`). Fehlt das Subargument → fragen.
2. **ARCHITEKTUR-OVERRIDE laden:** Seele aus, Schritt 6 aus, Modalpartikel-Politik invertiert, Score invertiert.
3. **Bedingungs-/folgenkritische Inhalte extrahieren** (Fristen, Beträge, „nur wenn“, Rechtsfolgen) und als Inhalts-Abgleich-Liste festhalten – VOR dem Umschreiben.
4. **Stufe A entfernen** (Chatbot-Artefakte, falls vorhanden).
5. **Kanzleideutsch / Komplexität auflösen** nach Modus-Tabelle: Nominalstil → Verb (W7), Passiv → Aktiv (W8), Genitiv → von/vom (W9), Konjunktiv → Indikativ+vielleicht (W10), Idiome ausschreiben (W12), Sätze splitten (S1/S4), ein Wort pro Sache (W4), Komposita/Zahlen behandeln (W/Z).
6. **Layout:** im Modus `leicht` ein Satz pro Zeile; Aufzählungen als Spiegelpunkte.
7. **Modalpartikel:** im Modus `leicht` vorhandene entfernen; nie welche einbauen.
8. **Inhalts-Abgleich prüfen:** jede Bedingung des Originals sinngleich erhalten? Fehlendes/Verändertes markieren (`⚠[FROZEN: …]`), nicht still ändern.
9. **Self-Audit:** Steht noch ein verbotenes „indem/um…zu/sofern“, ein Nebensatz, ein ungeklärtes Fachwort, ein Synonym-Wechsel (LS1–LS8)? Nachbessern.
10. **Ehrlichkeits-Hinweis und Status-Fußzeile** ausgeben (Entwurf, nicht geprüft).

---

## Output-Format für dieses Profil

Liefere:

1. **Modus erkannt als:** `leicht` / `einfach` / `amt` (mit Zielgruppe in einem Satz).
2. **Inhalts-Abgleich** (vor der Fassung): jede Bedingung/Frist/Betrag des Originals und ob sie erhalten ist; ⚠-Markierungen bei Verdacht.
3. **Vereinfachte Fassung** (im Modus `leicht`: ein Satz pro Zeile).
4. **Self-Audit:** verbleibende LS1–LS8-Reste, falls vorhanden.
5. **Status-Fußzeile (immer):**
   > Status: Entwurf, NICHT geprüft. Dies ist KEINE zertifizierte Leichte Sprache. Nächster Schritt für echte Leichte Sprache: Prüf-Gruppe (Menschen aus der Zielgruppe lesen den Text). Für rechtlich verbindliche Barrierefreiheit (BGG §11, BITV 2.0) ist dieser menschliche Prüf-Schritt erforderlich.

---

## Quellen

### Regelwerke und Normen (verifiziert)
- Netzwerk Leichte Sprache e.V.: „Die Regeln für Leichte Sprache“ (Neuauflage 2022) – Regeln zu Wörtern (W), Zahlen/Zeichen (Z), Sätzen (S), Texten (T) und zur Prüfung. https://www.netzwerk-leichte-sprache.de/fileadmin/content/documents/regeln/Regelwerk_NLS_Neuauflage-2022.pdf – *verifiziert; Quelle der `leicht`-Regeln und der meisten Vorher/Nachher-Paare.*
- DIN SPEC 33429:2023-04 „Empfehlungen für Deutsche Leichte Sprache“ (BMAS/DIN). https://www.dinmedia.de/de/technische-regel/din-spec-33429/364785446 – *verifiziert; Basis der DIN-spezifischen Abweichungen (Satzschnitt 8–10 Wörter, Mediopunkt oder Bindestrich, Präteritum mit sein/haben/Modalverben, Erklärpflicht bei Gender-Formen).*
- fair-text.com: „Leichte Sprache: Regeln nach DIN SPEC 33429“. https://fair-text.com/blog/leichte-sprache-regeln/ – *Praktiker-Zusammenfassung der DIN-Zahlen; Konfidenz: wahrscheinlich (Sekundärquelle).*

### Leichte vs. Einfache Sprache, Sprachniveaus (verifiziert/trianguliert)
- recht-leicht-einfach.de: „Unterschied zwischen Leichter Sprache und Einfacher Sprache“. https://recht-leicht-einfach.de/unterschied-zwischen-leichter-sprache-und-einfacher-sprache/ – *trianguliert mit capito.eu und initiative-barrierefreiheit.de; Grundlage des Drei-Modus-Splits und der GER-Stufen.*
- Bredel, U. / Maaß, C.: „Leichte Sprache. Das Regelbuch“ und „Handbuch Leichte Sprache“ (Duden 2016); Forschungsstelle Leichte Sprache, Universität Hildesheim. https://www.uni-hildesheim.de/leichtesprache/ – *verifiziert (Institutsseite); linguistischer Qualitätsmaßstab und Verständlichkeitsmodell hinter den Praxis-Regeln.*

### Safety/Inversions-Beleg (verifiziert)
- Büro für Leichte Sprache Hamburg / Lebenshilfe: „Testlabor: Leichte Sprache mit ChatGPT“. https://ls.lhhh.de/ – *Kernbeleg für die Safety-Guardrail und den Ehrlichkeits-Hinweis: KI-Output ist „leichter, aber nicht leicht genug“, emittiert reflexhaft verbotene Konstruktionen und kann „komplett andere Aussagen“ erzeugen (Inhalts-Drift).*

### Rechtsrahmen (verifiziert)
- BITV 2.0 (Barrierefreie-Informationstechnik-Verordnung). https://www.gesetze-im-internet.de/bitv_2_0/ – *Leichte Sprache und Gebärdensprache-Erklärung auf Bundesbehörden-Webseiten; Verweis auf BGG §11.*
- BGG §11 (Behindertengleichstellungsgesetz) – verständliche Sprache und Leichte Sprache durch Träger öffentlicher Gewalt. https://www.gesetze-im-internet.de/bgg/__11.html – *verifiziert; warum der menschliche Prüf-Schritt rechtlich relevant ist.*
- Barrierefreiheitsstärkungsgesetz (BFSG), in Kraft seit 28.06.2025. https://www.bundesregierung.de/breg-de/aktuelles/barrierefreiheitsstaerkungsgesetz-2353790 – *verifiziert; Aktualitäts-Anker. BFSG schreibt verständliche/barrierefreie digitale Produkte und Dienstleistungen vor (Bankdienstleistungen GER B2), schreibt aber NICHT pauschal Leichte Sprache vor; Kleinstunternehmen teils ausgenommen. Stützt `einfach`/`amt`.*

### Verwaltungssprache (verifiziert)
- Bundesverwaltungsamt: „Bürgernahe Verwaltungssprache“ (Arbeitshandbuch / BBB). https://www.bva.bund.de/ – *verifiziert; Grundlage des `amt`-Modus: Nominalstil → Verb, Funktionsverbgefüge auflösen, Akteur nennen, Sie-Form und nötige Rechtsbegriffe behalten. Abgrenzung Amtsvereinfachung ≠ strenge Leichte Sprache.*
