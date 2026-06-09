# Social-/LinkedIn-Profil für humanizer-de

Erweitert den humanizer-de-Hauptskill um kanal-sensitive Logik für Social-Media-Texte: LinkedIn-Posts und -Profile, Instagram-Captions, X-/Twitter-Posts, TikTok-/Reels-Captions, Facebook-Posts.

**Aufruf:** `/humanizer-de social-linkedin [Text]`

> **Höchstes Über-Korrektur-Risiko im ganzen Repo.** Die legitime Plattform-Ästhetik (Whitespace, kurze Zeilen, ein Emoji, Du-Anrede, Hashtags, eine rhetorische Frage) überschneidet sich fast vollständig mit dem KI-Tell-Set. Wer hier einen einzelnen Zeilenumbruch, ein einzelnes Emoji oder eine einzelne Antithese flaggt, zerstört echte menschliche Posts und macht den Text auf dem Handy zur Bleiwüste. Darum ist dieses Profil **gate-zentriert**: Es flaggt einen Post nur als KI-Slop, wenn **≥3 Signale zusammen** auftreten (Kombinations-Gate, s.u.). Ein bis zwei Signale allein = wahrscheinlich menschlicher Plattform-Stil, stehen lassen.

## Inhalt
- Anwendungsbereich & Sub-Genres
- Methodische Grundprinzipien
- Profil-Override (Seele umdefiniert, Score kanal-relativ)
- Erkennungs-Heuristiken vor dem Rewrite
- Genre-Inversion (Stufe C – Plattform-Konventionen schützen)
- Das Kombinations-Gate (Pflicht gegen Über-Korrektur)
- Plattform-Kanal-Tabelle (LinkedIn vs IG vs X vs TikTok vs Facebook)
- Domänen-Tells SOC1–SOC8
- Single Biggest Tell
- Sub-Genre-/Verwundbarkeits-Tabelle
- Register- & Anrede-Regeln
- Safety-light: Faux-Authentizität als Flag-not-fix-Meta-Tell
- Komposition mit ne-linkedin-writer
- Vorher/Nachher-Paare (12)
- Workflow
- Output-Format
- Quellen

> Cross-Ref: Die **universellen** frischen Muster (punktgetrennte Antithese = Gruppe A, Faux-Casual/Social-Hooks = Gruppe C, Engagement-Bait) stehen einmal in `references/patterns/emerging-2025-2026.md`. Dieses Profil wiederholt sie nicht, sondern besitzt die **kanal-spezifische** Vertiefung: die Kanal-Tabelle, das Kombinations-Gate, den Faux-Authentizitäts-Guard und die Eval-Fallen.

---

## Anwendungsbereich & Sub-Genres

| Sub-Genre | Beispiel |
|---|---|
| **LinkedIn-Post** | Business-Beitrag, Founder-Post, Branchen-Take |
| **LinkedIn-Headline / „Über mich“** | Rollen-/Profil-Beschreibung |
| **Instagram-Caption** | Bild-/Reel-Text mit Hashtag-Block |
| **X-/Twitter-Post** | Einzel-Tweet oder Thread-Glied |
| **TikTok-/Reels-Caption** | sehr kurzer Caption-Text unter dem Video |
| **Facebook-Post** | persönlichere, längere Erzählung an Bekanntenkreis |

Kern-Job: die **Plattform-KI-Slop-Signatur** entfernen (Antithese-Hook, Broetry-Fragmentierung, Emoji-Bullet-Listen, Hook-Schablonen, Engagement-Bait, gespielte Authentizität) UND gleichzeitig die echten Plattform-Konventionen schützen, die `academic.md` hier fälschlich flaggen würde (kurze Absätze, Du-Anrede, EIN Emoji, ein paar Hashtags, eine echte rhetorische Frage, ein bewusster One-Liner).

---

## Methodische Grundprinzipien

1. **Kombination schlägt Einzelsignal – härter als anderswo.** Auf Social Media ist jedes Einzelmerkmal (Zeilenumbruch, Emoji, Hashtag, kurze Zeile, Antithese, Frage) für sich genommen Plattform-Norm. Erst das Bündel verrät die KI. Das Profil arbeitet darum mit einem **harten Gate** (≥3 ko-okkurrierende Signale), nicht mit Einzelwort-Treffern.
2. **Score immer kanal-relativ.** Dieselbe Eigenschaft ist je Kanal Stufe C oder Stufe B. 11–20 Hashtags sind Slop auf LinkedIn, aber normal auf Instagram. Hohe Emoji-Dichte ist ein Tell auf LinkedIn, aber Konvention in TikTok-Captions. Nie absolut werten, immer gegen die Kanal-Tabelle.
3. **Distribution statt Kosmetik.** Seit 2026 ist De-Slopping hier reichweitenkritisch: LinkedIn fährt einen eigenen Anti-Slop-Klassifikator (behauptete 94 % Genauigkeit, mit dem Editorial Team trainiert; onlinemarketing.de / basicthinking.de / the-decoder.de, Mai 2026) und drosselt Engagement-Bait per LLM-Ranking-Update (onlinemarketing.de, März 2026). Generischer KI-Content wird nicht gelöscht, aber in der Reichweite herabgestuft.
4. **Stimme = konkretes Detail, nicht inszenierte Schludrigkeit.** Das ist der wichtigste Override (s. nächste Sektion). Gespielte Lässigkeit – absichtliche Tippfehler, „ups 😅“, erzwungenes Kleinschreiben – ist 2025–2026 selbst ein KI-Marker, kein Echtheitsbeleg.
5. **Flag-not-fix für das, was du nicht sicher fixen kannst.** Faux-Authentizität wird markiert, nicht „menschlicher gefaket“. Beim Umschreiben werden keine Zahlen/Kunden/Partner/Awards erfunden.

---

## Profil-Override (Architektur-Hook)

Dieses Profil nutzt den **Profil-Override aus SKILL.md** – nicht abschaltend, sondern **umdefinierend**.

- **„Seele“ umdefiniert (Ablauf-Schritt 6 + Abschnitt PERSÖNLICHKEIT UND SEELE):** Statt „echte Persönlichkeit / Modalpartikel / Tangenten einbauen“ gilt hier: **Seele = ein konkretes, überprüfbares Detail** (Name, Zahl, Ort, Datum, echter Moment). Der Grund ist hart: Naiv angewandt würde Schritt 6 genau die Pseudo-Lässigkeit ERZEUGEN (Tippfehler, gespielte Spontaneität), die LinkedIns Klassifikator gerade als KI wertet. Wer „mehr Seele“ hinzufügt, indem er Schludrigkeit inszeniert, verstärkt das Tell. Echte Stimme entsteht aus Substanz, nicht aus inszenierter Schludrigkeit.
  - **Verboten in diesem Profil:** absichtliche Tippfehler einbauen, gespielte Spontaneität („ehrlich? ich hab das auch erst spät gerafft 🙈“), erzwungenes Kleinschreiben, „ups, da fehlt ein Komma 😅“-Einschübe.
  - **Erlaubt:** ein konkretes Detail ergänzen, WENN es aus dem Originaltext belegt ist – nie erfunden.
- **Modalpartikel:** Standard („zulassen“) bleibt, aber sparsam und nur dort, wo es eine echte gesprochene Stimme trägt – nicht als Lockerheits-Deko. Eine Modalpartikel ist kein Authentizitäts-Pflaster.
- **Verdachts-Score kanal-relativ (neutralisierte Signale):** Die strukturellen +2-Signale aus SKILL.md werden hier kanalabhängig neutralisiert:
  - „Absätze fast gleich lang / sehr kurz“ gibt auf Social **0 Punkte** (kurze Absätze sind mobiler Lesefluss, kein Tell).
  - „Ein einzelnes Emoji / ein paar Hashtags“ gibt **0 Punkte**.
  - Stattdessen zählen die SOC-Struktursignale unten (Broetry-Cluster, Emoji-Bullet-Liste, Antithese-Häufung) je +2 – aber **nur im Gate-Verbund**, nie einzeln.

---

## Erkennungs-Heuristiken vor dem Rewrite

Vor dem Humanisieren klassifizieren:

1. **Kanal bestimmen.** LinkedIn / Instagram / X / TikTok / Facebook? Wenn unklar, aus Hashtag-Dichte, Emoji-Dichte und Länge schätzen oder fragen. Der Kanal entscheidet, ob ein Merkmal Stufe C oder B ist.
2. **Sub-Genre bestimmen.** Post vs Headline/„Über mich“ vs Caption.
3. **Register bestimmen.** Du ist Default auf IG/TikTok/X; auf LinkedIn marken- und kontextabhängig (B2B-Erstkontakt eher Sie). NIE ungefragt Du↔Sie wechseln.
4. **Gate-Signale zählen** (s. Kombinations-Gate). Erst dann über die Eingriffstiefe entscheiden.

**Konkretheits-Test (gemeinsamer Anker):** Hängt an einer Aussage ein Referent (Zahl, Name, Ort, Datum, konkreter Moment)? Dann ist sie menschlich und geschützt – auch wenn sie kurz, zugespitzt oder mit einem Emoji garniert ist. Fehlt der Referent UND häufen sich die Slop-Strukturen, ist es KI.

---

## Genre-Inversion: Stufe C – Plattform-Konventionen (NIE isoliert flaggen)

Das ist die wichtigste Sektion. Diese Merkmale sind auf Social Media **legitime Konvention** und dürfen einzeln **niemals** als KI-Tell behandelt werden. Jeder Eintrag nennt seinen „kippt nach B, wenn …“-Trigger.

- **Kurze Absätze und Zeilenumbrüche für mobilen Lesefluss.** Ein Gedanke pro Zeile ist hier normal, kein KI-Tell. *Kippt nach B nur,* wenn zusätzlich Antithese-Hook + Emoji-Bullet-Liste + inhaltliche Leere zusammenkommen (= Broetry, s. SOC2). **Niemals zu einer Bleiwüste zusammenziehen.**
- **EIN Emoji als Akzent.** Ein 🎉 oder 🚀 am Satzende ist Plattform-Norm. *Kippt nach B erst* bei Emoji-Bullet-LISTE (✅🚀👇 als Aufzählungsersatz) oder ~einem Emoji pro Zeile.
- **Du-Anrede** (IG/TikTok/X-Default; LinkedIn markenabhängig). *Niemals* in Sie umschreiben ohne explizites Markensignal. Auf LinkedIn im Zweifel das Register des Originals halten.
- **3–5 Hashtags am Ende** (LinkedIn). Auf Instagram **11–20 Hashtags am Ende sind normal und KEIN Tell**. *Kippt nach B* auf LinkedIn erst bei Hashtag-Wall (≥15) oder bei Hashtags mitten im Fließtext; auf IG erst bei Hashtags im Fließtext.
- **EINE rhetorische Frage / EIN bewusster One-Liner als Pointe.** „Wie kurz ist euer Daily?“ ist eine echte Frage, kein Engagement-Bait. *Kippt nach B* bei Häufung oder wenn sie zur Bait-Formel wird („Kommentiere mit JA, wenn …“).
- **EINE Antithese mit konkretem Referent.** „Die besten Gespräche kamen nicht am Stand, sondern in der Kaffeeschlange“ ist legitim, weil ein konkreter Ort dranhängt. *Kippt nach B* bei 2+ punktgetrennten Antithesen pro Absatz ohne Referent (vgl. Gruppe A).
- **EINE echte persönliche Anekdote mit konkretem Detail.** Das ist das **Gegen-Signal** zur KI. Schützen, nie flaggen. „Letzten Dienstag stand ich um 6:40 mit dem falschen Vertrag beim Notar in Augsburg“ ist menschlich; „Als jemand, der schon viel erlebt hat …“ ist Hook-Slop.
- **Knappheit / Fragment-Stil auf X und TikTok.** Auf X ist Fragment-Syntax und Thread-Nummerierung (1/ 2/) Konvention; auf TikTok ist Caption-Knappheit Pflicht. Kürze hier NICHT als Tell werten.

Profile dürfen diese Liste pro Kanal überschreiben – die Kanal-Tabelle unten tut das.

---

## Das Kombinations-Gate (Pflicht gegen Über-Korrektur)

Flagge einen Post nur dann als KI-Slop und greife durch, wenn **≥3 der folgenden Signale ZUSAMMEN** auftreten:

1. **Antithese-Hook**, punkt- oder strichgetrennt („Es geht nicht um Reichweite. Es geht um Relevanz.“ / „… – sondern …“).
2. **Broetry-Fragmentierung**: ≥4 Ein-Zeilen-Absätze, viele Ein-Wort-Zeilen zum Strecken der Dwell-Time.
3. **Emoji-Bullet-Liste** (✅🚀👇) als Aufzählungsersatz.
4. **Hook-Schablone** („3 Dinge, die ich gelernt habe“, „Was dir niemand über X erzählt“, „Diese eine Sache hat alles verändert“, „Unpopuläre Meinung:“, „Hot take:“, „Lass das sacken.“).
5. **Engagement-Bait** („Kommentiere mit JA“, „Markier jemanden, der …“, „Repost, wenn du zustimmst“).
6. **Inhaltliche Leere**: keine einzige konkrete Zahl, kein Name, kein Ort, kein Datum, keine echte Anekdote im ganzen Post.
7. **Faux-Authentizität** (gespielte Tippfehler/Lässigkeit – zählt als EINES der Signale, nie als Einzelbeweis, und wird ge-FLAGGT, nicht gefixt).

**Auswertung:**
- **0–2 Signale:** wahrscheinlich menschlicher Plattform-Stil. **Stehen lassen**, höchstens Mikro-Glättung. Greif NICHT ein, nur weil der Post kurze Zeilen, ein Emoji und Hashtags hat.
- **3–4 Signale:** gezielt die Slop-Strukturen auflösen (Antithese-Hook → eine konkrete Beobachtung; Emoji-Bullets → Fließtext oder echte Liste; Engagement-Bait raus; Faux-Authentizität flaggen). Plattform-Konventionen (Zeilenumbrüche, 1 Emoji, Hashtags, Du) **bleiben**.
- **5+ Signale:** Vollbild-Slop. Durchgreifend humanisieren, EIN konkretes Detail aus dem Original tragend machen, danach Anti-KI-Audit.

**Eiserne Begleitregel:** Auch beim Durchgreifen den Post NICHT zu einem Absatzblock zusammenziehen (mobiler Lesefluss bleibt), das eine Emoji nicht entfernen, die moderaten Hashtags nicht streichen, Du nicht in Sie wechseln.

---

## Plattform-Kanal-Tabelle (Stand 06/2026, Heuristik)

Kernregel: Dieselbe Eigenschaft (Emoji, Hashtag, Zeilenumbruch, Frage) ist je Kanal Stufe C oder B. Den Score IMMER kanal-relativ bilden.

| Kanal | Register-Default | LEGITIM (Stufe C, NICHT flaggen) | Kanal-Tells (A/B) | Eingriffstiefe |
|---|---|---|---|---|
| **LinkedIn-Post** | Du oder Sie (markenabhängig; B2B-Erstkontakt eher Sie) | kurze Absätze, Whitespace, 3–5 Hashtags am Ende, EIN Emoji, eine echte Anekdote | Antithese-Hook, Broetry, Emoji-Bullets ✅🚀👇, Hook-Schablonen, Engagement-Bait, Faux-Authentizität, Em-Dash-Häufung | hoch im Cluster, sonst niedrig |
| **LinkedIn-Headline / „Über mich“** | Ich-Form ok | Rollen-Trikolon mit echtem Beleg („CFO \| Ex-Siemens \| 12 Jahre Bilanz“) | Buzzword-Salat ohne Beleg („Visionär \| Game-Changer \| Thought Leader“), Emoji-Kette als Trenner | mittel |
| **Instagram-Caption** | Du | **11–20 Hashtags am Ende sind normal, KEIN Tell**, reichlich Emojis, Zeilenumbrüche, Story-Hook, „Speicher dir das“ wenn echt nützlich | identischer Antithese-Hook, leere „Reise“-Calques, Hashtag-Wall AUS dem Fließtext, ~ein Emoji pro Wort | mittel – Hashtag-/Emoji-Dichte NICHT als Tell werten |
| **X / Twitter-Post** | Du, knapp | Fragment-Stil, Thread-Nummerierung (1/ 2/), eine Pointe, Slang | „Hot take:“, „Unpopuläre Meinung:“, „Lass das sacken“, „This!“, mechanische Thread-Hooks („Ein Thread 🧵“), Antithese | mittel – Kürze/Fragment NICHT als Tell werten |
| **TikTok / Reels-Caption** | Du, sehr knapp | Emojis konventionell, Hook-Frage, CTA „Folg für mehr“ wenn echt | KI-glatter Vollsatz statt Caption-Knappheit, Antithese, generischer „Reise“-Sound | niedrig – Knappheit ist Pflicht |
| **Facebook-Post** | Du / ihr | längere persönliche Erzählung, Fragen an den Bekanntenkreis | importierte LinkedIn-Slop-Strukturen, die auf FB deplatziert wirken | niedrig–mittel |

---

## Domänen-spezifische KI-Tells (SOC1–SOC8)

### SOC1 – Antithese-Hook als Aufmacher (Stufe B, gegated)
**Erkennung:** Punkt- oder strichgetrennte Antithese in den ersten Zeilen, gefolgt von Vagheit. „Es geht nicht um Produktivität. Es geht um Klarheit. 🎯“ Vgl. Gruppe A in `emerging-2025-2026.md` – hier in der LinkedIn-Hook-Variante.
**Kippt nach B:** im Cluster (Gate ≥3) oder bei 2+ Antithesen pro Absatz ohne Referent.
**Vorher:** „Es geht nicht um mehr Tools. Es geht um die richtige Haltung.“
**Nachher:** „Wir hatten fünf Tools und trotzdem Chaos. Geholfen hat erst eine Regel: ein Board, kein zweites.“

### SOC2 – Broetry-Fragmentierung (Stufe B-Struktur, +2 im Gate)
**Erkennung:** Jede Zeile ein eigener Absatz, viele Ein-Wort-/Ein-Satz-Zeilen, riesige Leerräume, um einen 50-Wörter-Gedanken zu einem vertikalen Gedicht zu strecken und Dwell-Time aufzublähen (Broetry, txsling.com 01/2026; onlinemarketing.de: „absichtlich zerstückelte Absatzstrukturen mit nur wenigen Wörtern pro Zeile“).
**Wichtig:** NICHT jeder Zeilenumbruch ist Broetry. **Mobiler Lesefluss (Stufe C) ≠ Broetry (Tell).** Tell ist die mechanische Extrem-Zerstückelung im Verbund mit anderen Signalen.
**Aktion:** Verwandte Gedanken zu lesbaren Sinneinheiten zusammenfassen – aber NICHT zu einem einzigen Block. Zwei bis vier kurze Absätze sind das Ziel, nicht null und nicht zwölf.

### SOC3 – Emoji-Bullet-Listen (Stufe A, auch einzeln auffällig)
**Erkennung:** ✅🚀👇📈 als Aufzählungszeichen-Ersatz, Zeile für Zeile.
**Aktion:** In Fließtext auflösen oder, wenn eine echte Liste sinnvoll ist, in eine schlichte Liste ohne Emoji-Bullets. (Im Gate zählt es als ein Signal; als Format-Artefakt darf es auch außerhalb des Gates geglättet werden – aber das einzelne dekorative Emoji bleibt.)

### SOC4 – Hook-Schablonen (Stufe B, gegated)
**Erkennung:** „3 Dinge, die ich gelernt habe“, „Was dir niemand über Leadership erzählt“, „Diese eine Sache hat alles verändert“, „Stell dir vor, du könntest …“, „Unpopuläre Meinung:“, „Hot take:“, „Plot twist:“, „Lass das sacken.“, „Als jemand, der …“, „Über den Tellerrand hinausschauen“, „Gamechanger“, „Der Elefant im Raum“ (clickomania.ch 10/2025).
**Aktion:** Durch eine konkrete Eröffnung ersetzen, die sofort Substanz liefert.

### SOC5 – Engagement-Bait (Stufe A, reichweiten-gedrosselt)
**Erkennung:** „Kommentiere mit JA, wenn du zustimmst“, „Comment YES if you agree“, „Markier jemanden, der das sehen muss“, „Tag a friend who needs this“, „Speicher dir das für später“, „Repost, wenn du zustimmst“.
**Warum hart:** LinkedIn drosselt diese seit dem LLM-Ranking-Update (onlinemarketing.de 03/2026) aktiv in der Reichweite; schnelle Reaktionen erzeugen nicht mehr automatisch Reach.
**Abgrenzung zur echten Frage:** „Wie kurz ist euer Daily?“ ist eine echte Frage (Stufe C). „Kommentiere mit JA“ ist Bait (Stufe A). Der Unterschied: Bait verlangt eine mechanische Reaktion, die echte Frage lädt zu einer inhaltlichen Antwort ein.
**Aktion:** Bait streichen; wenn ein CTA gewollt ist, durch EINE echte Frage ersetzen.

### SOC6 – Faux-Authentizität (Meta-Tell, FLAG-NOT-FIX – s. Safety-Sektion)
**Erkennung:** absichtliche Tippfehler, erzwungenes Kleinschreiben, gespielte Spontaneität, Fake-Verletzlichkeits-Opener („ok das wird jetzt ein bisschen persönlich… sorry für die tippfehler, schreib vom handy“).
**Aktion:** markieren, NICHT umschreiben, NICHT „echter faken“. Details unten.

### SOC7 – Buzzword-Salat in Headline/„Über mich“ (Stufe B)
**Erkennung:** „Visionär \| Game-Changer \| Thought Leader \| Disruptor“ – Rollen-Trikolon ohne Beleg, Emoji-Ketten als Trenner.
**Aktion:** Durch belegte Rolle ersetzen („CFO \| Ex-Siemens \| 12 Jahre Konzernbilanz“). Konkretheits-Test: hängt eine Firma, eine Zahl, ein Jahr dran?

### SOC8 – Aufwärts-Schluss + generische Community-Frage (Stufe B, gegated)
**Erkennung:** motivierender Schlusssatz plus floskelhafte Frage mit Pfeil-Emoji: „Was denkt ihr? 👇“ / „Lass es mich in den Kommentaren wissen! 👇“
**Aktion:** Wenn der Post eine echte Frage trägt, eine konkrete daraus machen; sonst weglassen. Das Pfeil-Emoji entfällt mit dem Bait, nicht als Selbstzweck.

---

## Single Biggest Tell

Die **punkt- oder strichgetrennte Antithese als Hook plus inhaltliche Leere, im Broetry-Layout gestreckt.**

> Es geht nicht um Reichweite.
>
> Es geht um Relevanz.
>
> 3 Dinge, die ich diese Woche gelernt habe: 🚀

Klingt tief, sagt nichts, jede Zeile ein eigener Absatz, eine Hook-Schablone obendrauf. Wenn dieses Bündel auftaucht UND nirgends im Post eine konkrete Zahl, ein Name oder eine echte Anekdote steht, ist der Verdacht maximal. Genau dieses Bündel zielt LinkedIns Klassifikator an.

---

## Sub-Genre-/Verwundbarkeits-Tabelle

| Sub-Genre | KI-Verwundbarkeit | Strategie |
|---|---|---|
| LinkedIn-Post (Thought-Leadership) | sehr hoch | Gate streng anwenden; Antithese-Hook + Broetry + Emoji-Bullets aggressiv im Cluster |
| LinkedIn-Post (Announcement) | hoch | „Stolz, ankündigen zu dürfen“-Opener raus, konkretes Detail rein |
| LinkedIn-Headline / „Über mich“ | mittel | Buzzword-Salat → belegte Rolle |
| Instagram-Caption | mittel | Hashtag-/Emoji-Dichte NICHT werten; Antithese + leere Calques schon |
| X-/Twitter-Post | mittel | Kürze/Fragment NICHT werten; Hook-Floskeln schon |
| TikTok-/Reels-Caption | niedrig | Knappheit ist Pflicht; nur generischen Werbe-Vollsatz glätten |
| Facebook-Post | niedrig–mittel | importierte LinkedIn-Slop-Strukturen glätten, persönliche Erzählung schützen |

---

## Register- & Anrede-Regeln

- **Du-Default** auf Instagram, TikTok, X. **Du oder Sie** auf LinkedIn, abhängig von Marke und Anlass (B2B-Erstkontakt eher Sie; Founder-Post oft Du). **Du/ihr** auf Facebook.
- **Regel Nummer eins (aus SKILL.md):** Wenn der Post eine Antwort/ein Reply ist, Anrede des Originals matchen. Anrede zu wechseln ist eine soziale Grenzverletzung.
- **Nie ungefragt Du↔Sie wechseln.** Im Zweifel das Register des Eingangstextes halten oder fragen.
- **Ich-Form** in Headline/„Über mich“ und Founder-Posts legitim und erwünscht – nicht reflexhaft entpersonalisieren.

---

## Safety-light: Faux-Authentizität als Flag-not-fix-Meta-Tell

Dieses Profil nutzt `references/profiles/_shared-safety.md` in der **leichten „flag-not-fix“-Variante** (keine vollen Frozen-Token-Klassen wie bei Recht/Medizin, aber dieselbe Grundhaltung: zweifelhafte/aufgesetzte Substanz markieren, nicht still „reparieren“). Es importiert daraus die einheitliche Marker-Syntax.

### Meta-Tell Faux-Authentizität (LinkedIn-Klassifikator, onlinemarketing.de 05/2026)
> „Künstlich eingebaute Authentizität – absichtliche Tippfehler, lockere Umgangssprache oder scheinbar spontane Formulierungen.“

**Warum für DIESEN Skill gefährlich:** SKILL.md-Schritt 6 („Seele hinzufügen / Modalpartikel einbauen“) würde, naiv angewandt, GENAU diese Pseudo-Lässigkeit ERZEUGEN und das Tell verstärken. Darum der Override oben: Seele = konkretes Detail, nicht inszenierte Schludrigkeit.

**Aktion = FLAG-NOT-FIX, nicht auto-rewrite.** Erkannte Faux-Authentizität markieren, mit der einheitlichen Marker-Syntax aus `_shared-safety.md`:

> ⚠[FROZEN: „sorry für die tippfehler, schreib vom handy“ – wirkt aufgesetzt-spontan (Pseudo-Tippfehler/gespielte Lässigkeit), laut LinkedIn ein KI-Marker. Durch eine echte, konkrete Anekdote ersetzen oder streichen – vom Autor entscheiden lassen.]

- Den Post **nicht** „menschlicher faken“. Keine Tippfehler einbauen, keine gespielte Spontaneität, kein erzwungenes Kleinschreiben, keine „ups 😅“-Einschübe.
- Faux-Authentizität zählt als **eines** der ≥3 Kombinations-Signale, nie als Einzelbeweis.
- Beim Umschreiben **nie** Kennzahlen, Kunden, Partnerschaften, Zertifikate, Awards oder Zitate erfinden oder schärfen (Grundregel SKILL.md + Anti-Fabrication-Erbe, s. Komposition).

**Beispiele Faux-Authentizität (flaggen, nicht fixen):**
- „ok das wird jetzt ein bisschen persönlich… (sorry für die tippfehler, schreib vom handy)“
- „Ehrlich? Ich hab das auch erst viel zu spät gerafft. 🙈“
- „Kleiner Reminder an mich selbst (und vielleicht an dich):“

**Echte Anekdote (schützen, NICHT flaggen):**
- „Letzten Dienstag stand ich um 6:40 mit dem falschen Vertrag beim Notar in Augsburg.“

---

## Komposition mit ne-linkedin-writer

`ne-linkedin-writer` (Schwester-Skill) erzeugt LinkedIn-Posts für N&E Innovations / ViKANG und ruft für deutsche Fassungen ausdrücklich `humanizer-de` als Humanisierungs-Pass auf (dessen SKILL.md, „Humanizer rules“, Punkt 3: „German posts: run the draft through the humanizer-de skill“). Rollenverteilung:

- **ne-linkedin-writer** = Generator + Strategie + Anti-Fabrication-Guardrail (erfindet nie Kennzahlen/Kunden/Partner/Zertifikate/Awards; markiert Lücken als „to confirm“; bannt Em-/En-Dashes; Hook in den ersten ~140 Zeichen; Link in den ersten Kommentar; EIN CTA; 3–5 Hashtags).
- **humanizer-de social-linkedin** = der DE-De-Slop-/Stil-Pass, an den delegiert wird.

**Regeln für diesen Pass:**
1. **Anti-Fabrication erben:** beim Umschreiben NIE Zahlen, Kunden, Partnerschaften, Zertifikate, Awards, Zitate erfinden oder schärfen. Im Zweifel markieren, nicht erfinden.
2. **Strukturentscheidungen des Generators respektieren:** Hook in den ersten ~140 Zeichen, EIN CTA, Link in den ersten Kommentar (nicht in den Body), 3–5 Hashtags. Diese NICHT als Tells behandeln.
3. **Nicht doppelt humanisieren:** einen bereits menschlich klingenden ne-linkedin-writer-Entwurf nicht ein zweites Mal glattbügeln (Über-Humanisierung hat ein eigenes Tell).
4. **Keine Faux-Authentizität hinzufügen** (s. Meta-Tell-Sektion): Stimme = konkretes Detail, nicht inszenierte Schludrigkeit.

**Umgekehrter Trigger (generisch, N&E nur als Beispiel):** Wird `/humanizer-de social-linkedin` aufgerufen und der Text ist erkennbar ein N&E-/ViKANG-Post, schlage `ne-linkedin-writer` für Generierung/Fakten-Check vor, statt nur zu glätten. Das Profil koppelt sich NICHT an N&E-Fakten; die Regel ist allgemein: Hat ein Schwester-Skill mit Fakten-Guardrail den Text erzeugt, dessen Guardrail respektieren.

---

## Vorher/Nachher-Paare

### Paar 1: Vollbild-Slop LinkedIn (Gate = 6 Signale, durchgreifen)

**Vorher:**
> Es geht nicht um Produktivität.
>
> Es geht um Klarheit. 🎯
>
> 3 Dinge, die ich diese Woche gelernt habe: 🚀
>
> ✅ Fokus schlägt Multitasking
> ✅ Weniger ist mehr
> ✅ Mut zur Lücke
>
> Lass das sacken. 👇
>
> Kommentiere mit JA, wenn du zustimmst.
> #Leadership #Produktivität #Mindset #Erfolg #Growth

**Nachher:**
> Diese Woche habe ich unser Daily von 30 auf 8 Minuten gekürzt.
>
> Eine Regel hat gereicht: Wer nichts blockiert, sagt nichts.
>
> Klingt banal. Hat dem Team zwei Meetings am Tag gespart – und mir die Erkenntnis, dass die meisten Status-Updates niemand braucht.
>
> Wie kurz ist euer Daily?
> #Leadership #Teamarbeit

(Antithese-Hook, Emoji-Bullets, Hook-Schablone, „Lass das sacken“, Engagement-Bait raus; EIN konkretes Detail rein; **Zeilenumbrüche und Hashtags bleiben** – das ist mobiler Lesefluss, kein Tell.)

### Paar 2: Über-Korrektur-Falle (Gate ≤2 – weitgehend stehen lassen)

**Vorher (echter Mensch):**
> Heute den ersten eigenen Stand auf der Messe abgebaut. 🎉
>
> 18 Gespräche, 3 ernsthafte Anfragen, ein Muskelkater vom Kartonschleppen.
>
> Was ich nicht erwartet hatte: Die besten Gespräche kamen nicht am Stand, sondern in der Kaffeeschlange.
>
> Macht ihr Messen lieber mit großem Stand oder klein und mobil?
> #Messe #Vertrieb #Mittelstand #Handwerk

**Nachher:** (unverändert, höchstens Mikro-Glättung)

Warum: konkrete Zahlen (18 / 3), eine echte Anekdote, EINE Antithese mit Referent (Kaffeeschlange), EIN Emoji, eine echte Frage, 4 Hashtags am Ende, Du. Gate = höchstens 1–2 Signale, aber Referenten vorhanden → menschlich. **Wenn das Profil hier eingreift, ist es zu aggressiv.**

### Paar 3: Engagement-Bait → echte Frage

**Vorher:** „Stimmst du zu? Dann kommentiere mit JA und markier jemanden, der das hören muss! 👇“
**Nachher:** „Wie handhabt ihr das im Team?“

### Paar 4: Hook-Schablone → konkrete Eröffnung

**Vorher:** „Was dir niemand über Leadership erzählt: Es ist einsam an der Spitze.“
**Nachher:** „Mein erstes Jahr als Teamlead: Ich habe drei Monate gebraucht, um zu merken, dass niemand mir mehr ehrlich Feedback gibt.“

### Paar 5: Broetry zusammenfassen (aber NICHT zur Bleiwüste)

**Vorher:**
> Ich.
>
> Habe.
>
> Es.
>
> Endlich.
>
> Verstanden.
>
> Erfolg ist kein Zufall.

**Nachher:**
> Ich habe es endlich verstanden: Erfolg ist kein Zufall.

(Extrem-Zerstückelung aufgelöst, aber als eine lesbare Zeile – nicht in einen Absatzblock gepresst.)

### Paar 6: Antithese-Hook → Beobachtung mit Referent

**Vorher:** „Es geht nicht um Reichweite. Es geht um Relevanz.“
**Nachher:** „Mein meistgesehener Post hatte 40.000 Views und null Anfragen. Der mit 600 Views brachte zwei Kunden.“

### Paar 7: Headline-Buzzword-Salat → belegte Rolle

**Vorher:** „Visionär \| Game-Changer \| Thought Leader \| Disruptor 🚀🔥💡“
**Nachher:** „CFO \| Ex-Siemens \| 12 Jahre Konzernbilanz“

### Paar 8: Instagram – Hashtag-Dichte NICHT anfassen

**Vorher (echter Mensch):**
> Endlich Feierabend nach 14 Stunden in der Backstube. 🥐
>
> Heute 240 Croissants von Hand touriert, drei sind verbrannt, der Rest war perfekt.
>
> #baeckerei #handwerk #croissant #frühschicht #backen #foodie #münchen #patisserie #süßespeisen #backliebe #bakerylife #homemade

**Nachher:** (unverändert)

Warum: Auf Instagram sind 12 Hashtags am Ende **normal**, kein Tell. Konkrete Zahl (240, 3), echte Anekdote, EIN Emoji, Du. Gate ≤2 → stehen lassen. Die Hashtags NICHT auf „3–5“ kürzen (das wäre LinkedIn-Logik, falsch übertragen).

### Paar 9: TikTok-Caption – Knappheit schützen

**Vorher (KI-glatt):** „In diesem Video zeige ich dir umfassend, wie du deine Produktivität auf das nächste Level heben kannst.“
**Nachher:** „3 Tricks für fokussiertere Tage. Welcher fehlt dir noch?“

### Paar 10: X-Post – Fragment NICHT zum Vollsatz aufblähen

**Vorher (KI-glatt):** „Es ist bemerkenswert, dass die meisten Menschen ihre Ziele nicht erreichen, weil ihnen die nötige Konsequenz in der Umsetzung fehlt.“
**Nachher:** „Die meisten erreichen ihre Ziele nicht. Nicht am Plan – an der Umsetzung.“

(Auf X ist Knappheit Konvention; EINE Antithese mit klarem Gegensatz ist hier legitim. Nicht weiter zerlegen, nicht „verlängern“.)

### Paar 11: Faux-Authentizität – flaggen statt fixen

**Vorher:** „ok das wird jetzt ein bisschen persönlich… (sorry für die tippfehler, schreib vom handy 😅) ehrlich, ich hab das auch erst viel zu spät gerafft 🙈“
**Aktion:** NICHT umschreiben, sondern markieren:
> ⚠[FROZEN: gespielte Tippfehler + „sorry, schreib vom handy“ + „🙈“ – wirkt aufgesetzt-spontan, laut LinkedIn ein KI-Marker. Durch eine echte, konkrete Anekdote ersetzen oder streichen – vom Autor entscheiden lassen.]

(Niemals selbst eine „authentische“ Lässigkeit erzeugen.)

### Paar 12: Announcement-Opener entkitschen

**Vorher:** „Wir freuen uns riesig, euch heute voller Stolz unsere bahnbrechende neue Plattform präsentieren zu dürfen! 🚀🎉“
**Nachher:** „Ab heute ist unsere Plattform live. Drei Monate Beta, 40 Testkunden, eine Sache, die wir komplett unterschätzt haben: den Import.“

(Erfindet keine Zahl, die nicht belegt ist – im echten Einsatz nur konkretisieren, wenn der Autor die Zahlen liefert; sonst vage Aussage lieber streichen als erfinden.)

---

## Workflow für das Profil

1. **Kanal erkennen oder erfragen** (LinkedIn / IG / X / TikTok / FB). Kanal entscheidet über Stufe C vs B.
2. **Sub-Genre und Register bestimmen** (Post vs Headline vs Caption; Du/Sie).
3. **Gate-Signale zählen** (die 7 oben). Eingriffstiefe nach Gate-Band wählen.
4. **0–2 Signale:** stehen lassen, höchstens Mikro-Glättung. NICHT eingreifen, nur weil kurze Zeilen + Emoji + Hashtags da sind.
5. **3+ Signale:** Slop-Strukturen auflösen (SOC1–SOC5, SOC7, SOC8). Plattform-Konventionen (Zeilenumbrüche, 1 Emoji, Hashtags, Du) schützen.
6. **Faux-Authentizität (SOC6):** FLAGGEN mit `_shared-safety.md`-Marker, nicht fixen, nicht selbst faken.
7. **Seele = konkretes Detail** aus dem Original tragend machen; NIE Zahlen/Namen/Awards erfinden.
8. **Override beachten:** keine Tippfehler/gespielte Lässigkeit einbauen; Score kanal-relativ (kurze Absätze und 1 Emoji geben 0 Punkte).
9. **Eiserne Begleitregel:** nie zur Bleiwüste zusammenziehen, Emoji/Hashtags/Du nicht antasten.
10. **Anti-KI-Audit:** „Was klingt noch nach KI?“ – besonders auf reanimierte Antithesen, neue Emoji-Bullets, ungewollt eingebaute Faux-Lässigkeit prüfen.

---

## Output-Format für social-linkedin

Liefere:
1. Eine Zeile: erkannter **Kanal + Sub-Genre + Register + Gate-Band** (z.B. „LinkedIn-Post, Du, Gate 5/7 – Vollbild-Slop“).
2. **Faux-Authentizitäts-Flags** (falls vorhanden), mit `⚠[FROZEN: …]`-Marker – ZUERST, vor der Fassung (Flag-not-fix-Haltung).
3. **Erste humanisierte Fassung** (Plattform-Konventionen erhalten).
4. „Was klingt hier noch verräterisch KI-generiert?“ – kurze Bullet-Liste.
5. **Finale Fassung** nach Audit.
6. Kurze, nach SOC-/A-B-Markern kategorisierte Änderungsliste.
7. Falls erkennbar ein N&E-/ViKANG-Post: Hinweis auf `ne-linkedin-writer`.

---

## Quellen für das social-linkedin-Profil

Alle URLs aus dem Recherche-Befund (finding-06). Konfidenz wie dort markiert.

- **onlinemarketing.de: „LinkedIn geht jetzt gegen typische ChatGPT Posts vor“ (21.05.2026)** – https://onlinemarketing.de/social-media-marketing/linkedin-geht-gegen-ai-slop-vor-typische-ki-schreibmuster – Primärquelle. Verbatim-Tells des LinkedIn-Klassifikators: Antithese-Hook, Emoji-Bullets ✅🚀👇, Halbgeviertstrich-Häufung, „absichtlich zerstückelte Absatzstrukturen mit nur wenigen Wörtern pro Zeile“ (Broetry), gespielte Tippfehler / Faux-Authentizität, 94-%-Genauigkeit, Reichweiten-Drosselung. Konfidenz: verifiziert.
- **basicthinking.de: „Weil alles gleich klingt: LinkedIn will KI-Inhalte filtern – mit eigener KI“ (22.05.2026)** – https://www.basicthinking.de/blog/2026/05/22/linkedin-will-ki-inhalte-filtern/ – bestätigt 94-%-Klassifikator + Editorial-Team-Training; Originality AI fand ~54 % KI-Beteiligung bei ~9.000 analysierten LinkedIn-Artikeln. Konfidenz: verifiziert.
- **the-decoder.de: „Kampf gegen KI-Spam: LinkedIn will den KI-Geist zurück in die Flasche drängen“ (2026)** – https://the-decoder.de/kampf-gegen-ki-spam-linkedin-will-den-ki-geist-zurueck-in-die-flasche-draengen/ – unabhängige deutsche Bestätigung: KI-assistierter Content bleibt erlaubt, generischer wird herabgestuft. Triangulation (3 Quellen). Konfidenz: verifiziert.
- **onlinemarketing.de: „LinkedIn bremst Engagement-Tricks mit neuem Ranking-System“ (13.03.2026)** – https://onlinemarketing.de/social-media-marketing/linkedin-ranking-system-engagement-bait-algorithmus-update-sign-up-interessen – Basis für die Engagement-Bait-Stufe-A-Liste: LLM-basiertes Empfehlungssystem drosselt „Comment YES“/„Tag a friend“; belohnt Relevanz/Expertise statt Viralität. **Hinweis:** Sekundär-Fachpresse nennt das Modell „360Brew / 150B params“; der Primärartikel beschreibt es generisch als „LLM-basiert“ – der Modell**name** „360Brew“ bleibt darum auf Konfidenz „wahrscheinlich“, das **Verhalten** (Bait-Drosselung) ist verifiziert.
- **blog.clickomania.ch: „Top Ten der Floskeln auf LinkedIn, Twitter, Facebook und Bluesky“ (31.10.2025)** – https://blog.clickomania.ch/2025/10/31/top-ten-der-floskeln-auf-linkedin-twitter-facebook-und-bluesky/ – Verbatim-Korpus der Social-Hook-Floskeln (Stufe B): „Über den Tellerrand hinausschauen“, „Lass das sacken“, „Hot take“, „Als jemand, der …“, „Unpopuläre Meinung“, „Der Elefant im Raum“, „Gamechanger“. Konfidenz: verifiziert.
- **t3n: „Gedankenstrich, Floskeln, Struktur: Wie du KI-generierte Texte erkennen kannst“ (2026)** – https://t3n.de/news/ki-texte-erkennen-gedankenstrich-floskeln-struktur-1736947/ – bestätigt die Antithese-/Parallelstruktur „Es ist nicht nur X, es ist auch Y“, Trikolon, Em-Dash-in-Bullets, „auf das nächste Level heben“; benennt den fragmentierten, übergangslosen Lesefluss (Broetry-Nähe). Konfidenz: verifiziert.
- **Broetry-Kritik: Tom Ling (txsling.com, 11.01.2026) „why broetry sucks“; Peter Bencsik „LinkedIn Broetry“; Fenwick Media „Dead broets society“** – https://txsling.com/2026/01/11/txsl3-cool-linkedin-post-bro-why-broetry-sucks/ – definiert und kritisiert das Ein-Zeilen-Absatz-/Massive-Whitespace-Format als algorithmus-köderndes Strecken der Dwell-Time; stützt sowohl den Broetry-Tell (SOC2) als auch die Über-Korrektur-Warnung (manche Zeilenumbrüche sind legitimer mobiler Lesefluss). Konfidenz: verifiziert.
- **ne-linkedin-writer (lokaler Schwester-Skill: `~/.claude/skills/ne-linkedin-writer/SKILL.md`)** – Kompositions-Partner. Bestätigt: delegiert deutsche Humanisierung an humanizer-de („German posts: run the draft through the humanizer-de skill“), bannt Em-/En-Dashes, Hook in den ersten ~140 Zeichen, Link im ersten Kommentar, EIN CTA, 3–5 Hashtags, harte Anti-Fabrication-Guardrail (erfindet nie Kennzahlen/Kunden/Partner/Awards). Definiert den Handoff-Vertrag, den dieses Profil respektiert und nicht dupliziert. Konfidenz: verifiziert (lokal gelesen).
