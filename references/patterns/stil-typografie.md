# Stil und Typografie (Muster 14–19)

## Inhalt
- 14 Gedankenstrich-Übernutzung
- 15 Fettdruck-Übernutzung
- 16 Inline-Header-Listen
- 17 Title Case in deutschen Überschriften
- 18 Emojis
- 19 Anführungszeichen und Typografie

---

## STIL-MUSTER

### 14. Gedankenstrich-Übernutzung (Stufe A bei Häufung; B im Einzelfall)

**Hinweis (2025/2026):** Em-Dash ist ein **geschwächter** Tell. OpenAI hat die Übernutzung im November 2025 reduziert, der Fix ist aber opt-in: Default-ChatGPT überstrapaziert den Strich weiter (Häufung bleibt also ein Tell), aber die *Abwesenheit* von Em-Dashes entlastet einen Text nicht mehr. Siehe `references/patterns/emerging-2025-2026.md`.

**Problem:** KI nutzt den langen Gedankenstrich (Em-Dash) und den Halbgeviert dichter als Menschen, weil "punchy" Sales-Copy im Training überrepräsentiert war. OpenAI hat das im November 2025 mit ChatGPT 5.1 explizit reduziert. Im Deutschen ist der Halbgeviertstrich mit Spatien (Wort – Wort) der korrekte Gedankenstrich, der lange Em-Dash gilt als englische Importware. Meist lassen sich diese Striche sauberer durch Kommata, Klammern, Punkte oder Doppelpunkte ersetzen.

**Vorher:**
> Der Begriff wird vor allem von niederländischen Institutionen propagiert — nicht von den Menschen selbst. "Niederlande, Europa" sagt niemand als Adresse — doch die Falschbezeichnung hält sich — selbst in offiziellen Dokumenten.

**Nachher:**
> Der Begriff wird vor allem von niederländischen Institutionen propagiert, nicht von den Menschen selbst. "Niederlande, Europa" sagt niemand als Adresse, doch die Falschbezeichnung hält sich, sogar in offiziellen Dokumenten.

---

### 15. Fettdruck-Übernutzung – Stufe B

**Problem:** KI fettet einzelne Phrasen mechanisch.

**Vorher:**
> Das System kombiniert **OKRs (Objectives and Key Results)**, **KPIs (Key Performance Indicators)** und visuelle Strategietools wie **Business Model Canvas (BMC)** und **Balanced Scorecard (BSC)**.

**Nachher:**
> Das System kombiniert OKRs, KPIs und visuelle Strategietools wie Business Model Canvas und Balanced Scorecard.

---

### 16. Inline-Header-Listen – Stufe B

**Problem:** KI-Listen starten oft mit gefettetem Header plus Doppelpunkt plus Erklärungssatz, der im Wesentlichen nur den Header wiederholt.

**Vorher:**
> - **Nutzererlebnis:** Das Nutzererlebnis wurde durch eine neue Oberfläche deutlich verbessert.
> - **Performance:** Die Performance wurde durch optimierte Algorithmen gesteigert.
> - **Sicherheit:** Die Sicherheit wurde durch Ende-zu-Ende-Verschlüsselung verstärkt.

**Nachher:**
> Das Update bringt eine neue Oberfläche, schnellere Ladezeiten und Ende-zu-Ende-Verschlüsselung.

---

### 17. Title Case in deutschen Überschriften – Stufe A

**Problem:** Englisches "Title Case" (alle Hauptwörter groß) ist in deutschen Überschriften falsch. KI übernimmt es trotzdem, weil das Trainingskorpus englisch geprägt ist. Im Deutschen wird nur das erste Wort und sonst nur Substantive großgeschrieben.

**Falsch (KI-Stil):**
> ## Die Wichtigsten Tipps Für Erfolgreiches Schreiben

**Richtig:**
> ## Die wichtigsten Tipps für erfolgreiches Schreiben

---

### 18. Emojis – Stufe A (in formellem Deutsch; im social-Profil teils C)

**Problem:** KI dekoriert Überschriften und Bulletpoints mit Emojis, was in formellem deutschen Schreiben fast immer falsch wirkt.

**Vorher:**
> 🚀 **Launch-Phase:** Das Produkt startet im dritten Quartal.
> 💡 **Erkenntnis:** Nutzer bevorzugen einfache Bedienung.
> ✅ **Nächste Schritte:** Folgetermin vereinbaren.

**Nachher:**
> Das Produkt startet im dritten Quartal. Die Nutzerforschung zeigte: einfache Bedienung schlägt Feature-Reichtum. Als nächstes steht ein Folgetermin an.

---

### 19. Anführungszeichen und Typografie – Stufe A (de-DE; für AT/CH siehe `varietaet`-Profil)

**Problem:** ChatGPT produziert oft gerade Anführungszeichen ("..."), englische Em-Dashes (—), englische Auslassungszeichen (...) statt der korrekten deutschen Typografie. Konkrete Tells:

- "..." statt „...“
- — statt – (mit Spatien) oder Komma
- ... statt …
- 10,000 statt 10.000
- 5/22/2026 statt 22.05.2026

**Vorher:**
> Er sagte "das Projekt läuft auf Plan" — andere widersprachen.

**Nachher:**
> Er sagte „das Projekt läuft auf Plan“. Andere widersprachen.

(Korrekte deutsche Anführungszeichen: öffnend „ (U+201E) unten, schließend “ (U+201C) oben. In der Schweiz stattdessen Guillemets « » bzw. » «, siehe `varietaet`-Profil.)

---

