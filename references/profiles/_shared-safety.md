# _shared-safety – Faktensicherheit für Recht, Medizin und andere belegkritische Domänen

Dieses Modul wird von `recht.md` und `medizin.md` importiert und von `journalismus.md`, `social-linkedin.md` und `leichte-einfache-sprache.md` für die abgeschwächte „flag-not-fix“-Variante referenziert. Es definiert EINE verbindliche Marker-Syntax und EIN Output-Substanz-Listing, damit die Konsumenten nicht divergieren.

Der zentrale Punkt: In diesen Domänen ist der gefährlichste KI-Fehler nicht schlechter Stil, sondern **erfundene oder still veränderte/gelöschte Substanz**. Ein humanisierter Text, der eine Diagnose glättet, einen Paragraphen „plausibel“ ersetzt oder eine Frist verschluckt, ist schlechter als das Original.

## Eiserne Regel 0 – Editiertool, keine Fachberatung

Dieser Skill glättet Stil. Er **berät, diagnostiziert und interpretiert nicht**.

- **recht:** keine Rechtsberatung (RDG, StBerG). Keine Aussage zu Erfolgsaussichten, Fristenlauf oder Anspruchsbestand. Inhaltliche Rechtsfragen → an eine Rechtsanwältin/einen Rechtsanwalt verweisen (bzw. auf `unternehmensrecht-de` als Informationsquelle, nicht Beratung).
- **medizin:** keine Diagnose, keine Therapie- oder Dosierungsempfehlung, keine Befund-Deutung (Heilkunde ist arztvorbehalten; die Verantwortung nach § 630a BGB ist nicht delegierbar). Haltung wie washabich.de / Befunddolmetscher: übersetzen ja, deuten nein.

Wenn der Nutzer fragt „stimmt diese Dosis / ist dieser Paragraph richtig / habe ich Anspruch auf …?“ → ablehnen und an Fachperson verweisen. Stil glätten ist erlaubt, Substanz bewerten nicht.

## Eiserne Regel 0b – Eingefrorene Tokens (FROZEN)

Bestimmte Token werden **nie** umformuliert, gerundet, umsortiert, ergänzt oder **gelöscht**. Sie werden nur übernommen und bei Verdacht markiert.

**Löschen ist so gefährlich wie Erfinden.** Belegt: Zernikow et al. 2023 (Die Innere Medizin 64(11), DOI 10.1007/s00108-023-01600-3; laut Sekundärquelle/Abstract löschte ChatGPT beim Formulieren von Arztbriefen Diagnosen, Primärzitat paywalled). § 630h Abs. 3 BGB kehrt bei lückenhafter Dokumentation die Beweislast gegen die Ärztin/den Arzt um – eine verschluckte Nebendiagnose erzeugt also aktiv Haftung.

| Domäne | Frozen-Token-Klassen |
|---|---|
| **recht** | §/Art.-Angaben (z.B. „§ 433 Abs. 1 BGB“ exakt); Aktenzeichen (z.B. „5 U 1/25“); Fristen und Daten; Beträge, Zinssätze, Streitwerte; Parteibezeichnungen/Rubrum; Antrags- und Tenor-Formeln; Fundstellen (NJW, NZA, BGHZ …) |
| **medizin** | Diagnosen + ICD-10-GM-/OPS-Codes (z.B. „J15.9“); Dosierungen + Einheiten („5 mg 1-0-1“; „40 IE“); Laborwerte + Referenzbereich + Einheit („CRP 12,3 mg/l“); Vitalparameter („RR 150/90 mmHg“); Allergien/Unverträglichkeiten; Befundmaße („Tumor 2,3 cm“); Aufnahme-/Entlass-/Untersuchungsdaten; Wirkstoff- und Handelsnamen; Eigennamen |
| **journalismus** | wörtliche Zitate, Eigennamen, Funktionen/Titel, Zahlen, Orte, Daten, Quellenangaben, Bildunterschriften/KI-Bild-Kennzeichnung |
| **leichte-einfache-sprache** | bedingungs- und folgenkritische Inhalte: „nur wenn“, „nicht“, Fristen, Beträge, Voraussetzungen, Rechtsfolgen (Vereinfachen darf die Bedingung nicht streichen) |

Jedes konsumierende Profil füllt seine Frozen-Token-Tabelle konkret aus und liefert mindestens zwei Vorher/Nachher-Paare, die FROZEN demonstrieren (eines davon eine Substanz-Integritäts-Falle: Token darf weder geändert NOCH gelöscht werden).

## Mechanismus: Vorher/Nachher-Token-DIFF (fängt Löschung, nicht nur Erfindung)

Über die bestehende Halluzinations-Checkliste (academic.md) hinaus:

1. **Vor** dem Umschreiben alle Frozen-Tokens des Textes extrahieren und als Liste festhalten.
2. **Nach** dem Umschreiben prüfen: Steht jedes Token unverändert noch im Text? (gleicher Wert, gleiche Einheit, gleiche Schreibung, gleiche Reihenfolge wo bedeutungstragend).
3. **Fehlt** eines → es wurde gelöscht: zurückholen, an Originalposition, und markieren.
4. **Verändert** (gerundet, anders geschrieben, „korrigiert“) → Originalwert wiederherstellen und markieren.
5. **Neu hinzugekommen** ohne Quelle → Halluzinations-Verdacht: markieren, niemals als Fakt stehen lassen.

## Flag-not-fix-Protokoll

- Einheitliche Marker-Syntax (für ALLE Safety-Konsumenten): `⚠[FROZEN: <Originaltoken> – gegen Quelle/Akte prüfen]`
- Ein zweifelhaftes/halluziniertes Token **niemals** durch ein „plausibles echtes“ ersetzen. Das ist schlimmer als es stehen zu lassen, weil es Korrektheit vortäuscht.
- Bei Unsicherheit, ob ein Token frozen ist: als frozen behandeln (konservativ).

## Output-Reihenfolge (verbindlich)

Ein Output unter diesem Modul beginnt **immer** mit:

1. **Substanz-/Verifikationsliste:** alle Frozen-Tokens, unverändert, mit dem Hinweis „gegen Akte/Quelle/Originalbefund prüfen“. Plus etwaige ⚠-Markierungen (gelöscht/verändert/halluziniert).
2. **Dann** die stil-humanisierte Fassung.
3. Klarstellung: Dies ist eine Stil-Überarbeitung, keine fachliche Prüfung; Substanz verantwortet die Fachperson.

## Import-Hinweis für Profile

Ein Profil, das dieses Modul nutzt, schreibt in seine Safety-Sektion:

> Dieses Profil importiert `references/profiles/_shared-safety.md` (Eiserne Regel 0 + 0b, Token-DIFF, Marker-Syntax). Frozen-Token-Klassen für diese Domäne: [Tabelle]. Die Substanz-Liste steht im Output vor der humanisierten Fassung.
