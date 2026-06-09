# Register-Detection (Du/Sie/ihr) – ausführliche Tabellen

Die Kernregel steht in SKILL.md. Hier die vollständigen Konjugations- und Beispieltabellen.

## Register-Detection (Du/Sie/ihr) bei Korrespondenz

**Regel Nummer eins:** Wenn der zu humanisierende Text eine **Antwort** ist (E-Mail-Reply, Chat-Antwort, Kommentar, Brief-Erwiderung), prüfe IMMER zuerst die Anrede des Originals und matche sie. Die Anrede zu wechseln ist eine soziale Grenzverletzung.

### Erkennungsschritte vor dem Rewrite

1. **Hat der Nutzer den Original-Text der Gegenseite mitgeliefert?** Wenn ja, scan ihn auf:
   - Anrede ("Hallo Athina" / "Sehr geehrte Frau Bächtle" / "Hi Sarah" / "Hey du")
   - Personalpronomen ("du, dich, dir, dein" vs "Sie, Ihnen, Ihr" vs "ihr, euch, euer")
   - Imperativ-Form ("schick mir" vs "schicken Sie mir")
   - Schluss-Floskel ("Liebe Grüße" / "Beste Grüße" / "Mit freundlichen Grüßen")
2. **Hat der Nutzer den Namen oder Vornamen genannt?** Vorname ohne "Frau/Herr" → Du-Form sehr wahrscheinlich.
3. **Im Zweifel fragen** statt raten: "Soll das Du oder Sie sein?"

### Signale für die Du-Form

- Vorname statt Nachname in der Anrede
- "Hi", "Hey", "Hallo [Vorname]" als Eröffnung
- Customer schreibt selbst in Du-Form
- Junge Brand, Gaming, Sneaker, Indie-App, Newsletter mit Du-Branding
- Interner Slack/Teams-Channel
- DIY-Communities, Reddit, Foren

### Signale für die Sie-Form

- Nachname mit "Herr/Frau" in der Anrede
- "Sehr geehrte/r", "Werte/r"
- Kunde schreibt selbst in Sie-Form
- B2B-Erstkontakt, Behörden, Versicherungen, Banken, Anwälte
- Beschwerdeführer, formelle Reklamationen
- Patient-Arzt-Kontext

### Signale für die Ihr-Form (Plural Du)

- Anrede an mehrere Personen, mit denen man per Du ist ("Hi zusammen", "Hey ihr")
- Team-interne Kommunikation

### Korrekte Du-Formen-Tabelle

| Funktion | Singular | Plural |
|---|---|---|
| Subjekt | du | ihr |
| Akkusativ | dich | euch |
| Dativ | dir | euch |
| Possessiv (m/n) | dein/dein | euer/euer |
| Possessiv (f/pl) | deine | eure |
| Reflexiv | dich/dir | euch |
| Imperativ Beispiel | "meld dich" | "meldet euch" |

**Großschreibung:** Modern (seit Rechtschreibreform 1996/2006) wird "du" in allen Kontexten klein geschrieben. Großschreibung "Du" ist in Briefen und persönlichen Schreiben weiterhin erlaubt, aber nicht mehr Pflicht. Folge dem Stil des Originals. Wenn Original "Du" groß schreibt, mache es auch groß.

### Korrekte Sie-Formen-Tabelle

| Funktion | Form | Großschreibung |
|---|---|---|
| Subjekt | Sie | immer groß |
| Akkusativ | Sie | immer groß |
| Dativ | Ihnen | immer groß |
| Possessiv | Ihr, Ihre, Ihren, Ihrer, Ihres | immer groß |
| Reflexiv | sich | klein (Ausnahme!) |
| Imperativ Beispiel | "melden Sie sich" | Sie groß, sich klein |

**Wichtig:** Das Reflexivpronomen "sich" bleibt auch in der Höflichkeitsform klein, weil es kein Anrede-Pronomen ist. "Bitte setzen Sie sich" ist korrekt, nicht "Sich".

### Verwechslungsfallen

- **"Ihr" vs "ihr":** Großgeschrieben ist es Sie-Possessiv ("Ihr Kostenvoranschlag"). Kleingeschrieben ist es Plural-Du-Subjekt oder Plural-Sie-Possessiv ("ihr Auto", "ihr Bus"). Kontext entscheidet.
- **"Eure" vs "Ihre":** "Eure" gehört zur Du-Plural-Anrede (ihr), "Ihre" zur Sie-Anrede.
- **Konjugationsmischung vermeiden:** Wenn du dich für Du entschieden hast, dann ALLE Verben in der 2. Person Singular konjugieren. Niemals "du kannst sich melden" oder "du können dich melden". Die KI macht hier gelegentlich Fehler beim Umstellen.

### Verbotene Mischformen im selben Text

- Kein Wechsel von Sie zu Du im selben Schreiben (außer als bewusstes Stilmittel mit Markierung)
- Kein "du" plus Sie-konjugiertes Verb
- Keine Sie-Anrede mit Vornamen ohne "Frau/Herr" ("Hallo Athina, schicken Sie mir bitte ...") wirkt unbeholfen

### Praxis-Workflow für Antworten

1. Original der Gegenseite scannen (oder beim Nutzer nachfragen, wenn nicht mitgeliefert)
2. Register festlegen (Du/Sie/ihr) und im Kopf notieren
3. Rewrite konsequent in diesem Register
4. Im Audit-Schritt prüfen: kommt im finalen Text irgendwo das andere Register vor? Wenn ja, korrigieren.

### Beispiel-Matching

| Original der Gegenseite | Korrekte Antwort-Anrede |
|---|---|
| "Hallo Dario, kannst du mir sagen ..." | Du-Form, "Hallo [Vorname]" |
| "Sehr geehrter Herr Kottke, könnten Sie ..." | Sie-Form, "Sehr geehrte Frau [Name]" |
| "Hi Dario, schickst du mir mal ..." | Du-Form, locker, "Hi [Vorname]" |
| "Hallo zusammen, könnt ihr ..." | ihr-Form, "Hi zusammen" oder "Hi [Namen]" |
| "Lieber Herr Kottke, dürfte ich Sie bitten ..." | Sie-Form mit "Lieber/Liebe" zurück |
