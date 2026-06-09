# Kommunikation, Füller und Hedging (Muster 20–29)

## Inhalt
- 20 Chatbot-Artefakte
- 21 Knowledge-Cutoff-Disclaimer
- 22 Sykophantische Tonalität
- 23 Füllphrasen
- 24 Übermäßiges Hedging
- 25 Generische positive Schlüsse
- 26 Bindestrich-Wortpaare
- 27 Persuasive Autoritäts-Topoi
- 28 Wegweiser-Phrasen (Signposting)
- 29 Fragment-Überschriften

---

## KOMMUNIKATIONS-MUSTER

### 20. Chatbot-Artefakte – Stufe A

**Wörter, auf die du achten solltest:** Klar! Hier ist; Selbstverständlich! Ich helfe gerne; Natürlich!; Auf jeden Fall!; Tolle Frage!; Ich freue mich, Ihnen dabei zu helfen!; Hier ist ein umfassender Überblick; Lassen Sie mich das für Sie aufschlüsseln; Ich hoffe, das hilft!; Lassen Sie mich wissen, wenn Sie noch etwas brauchen!; Zögern Sie nicht, sich zu melden; Gibt es sonst noch etwas, bei dem ich helfen kann?; Ich hoffe, diese E-Mail erreicht Sie gut

**Problem:** Chatbot-Korrespondenz, die als Inhalt eingefügt wurde. In Forschung von Strzelecki tauchten "Als KI-Sprachmodell ..." Phrasen in 1362 Fachartikeln auf, davon 89 in peer-reviewed Journalen.

**Vorher:**
> Klar! Hier ist eine Übersicht zur Französischen Revolution. Ich hoffe, das hilft! Lass mich wissen, wenn du noch etwas brauchst.

**Nachher:**
> Die Französische Revolution begann 1789. Auslöser waren Finanzkrise und Hungersnot.

---

### 21. Knowledge-Cutoff-Disclaimer – Stufe A

**Wörter, auf die du achten solltest:** Stand [Datum]; bis zu meinem letzten Update; Stand meines letzten Wissensupdates; Stand meiner Trainingsdaten; obwohl spezifische Details begrenzt sind; obwohl spezifische Details rar sind; basierend auf verfügbaren Informationen; als KI-Sprachmodell habe ich keinen Zugriff auf

**Problem:** Disclaimer der KI über unvollständige Information bleiben im Text stehen.

**Vorher:**
> Obwohl spezifische Details zur Gründung des Unternehmens in den verfügbaren Quellen nicht ausführlich dokumentiert sind, scheint es irgendwann in den 1990ern entstanden zu sein.

**Nachher:**
> Das Unternehmen wurde laut Handelsregister 1994 gegründet.

---

### 22. Sykophantische Tonalität – Stufe A

**Problem:** Übertrieben positive, hofierende Sprache. OpenAI musste April 2025 ein GPT-4o-Update wegen Schmeichelei zurückrollen.

**Vorher:**
> Das ist eine ausgezeichnete Frage! Sie haben absolut recht, dass dies ein komplexes Thema ist. Was für ein durchdachter Punkt zu den wirtschaftlichen Faktoren!

**Nachher:**
> Die wirtschaftlichen Faktoren sind hier relevant.

---

## FÜLLER UND HEDGING

### 23. Füllphrasen – Stufe B (kanonischer Ort für "Im Wesentlichen")

**Vorher → Nachher:**
- "Um dieses Ziel zu erreichen" → "Dafür"
- "Aufgrund der Tatsache, dass es regnete" → "Weil es regnete"
- "Zu diesem Zeitpunkt" → "Jetzt"
- "Im Falle, dass Sie Hilfe brauchen" → "Falls Sie Hilfe brauchen"
- "Das System verfügt über die Fähigkeit, ... zu verarbeiten" → "Das System kann ... verarbeiten"
- "Es ist wichtig zu beachten, dass die Daten zeigen" → "Die Daten zeigen"
- "Im Hinblick auf" → "Zu"
- "Im Rahmen von" → "Bei"
- "Vor dem Hintergrund von" → "Wegen"
- "In diesem Zusammenhang" (oft) → ersatzlos streichen
- "Im Wesentlichen" → "Im Kern" oder ersatzlos
- "In Bezug auf" → "Zu" oder "Bei"

---

### 24. Übermäßiges Hedging (Heckenausdrücke) – Stufe B

**Problem:** Heckenausdrücke ("vielleicht, gewissermaßen, im Grunde, durchaus, sozusagen") sind in deutscher Wissenschaftsprosa normal und teils Pflicht. KI **stapelt** sie. Tell ist der Stapel, nicht das einzelne Hedge (siehe Stufe-C-Whitelist im SKILL.md).

**Vorher:**
> Es könnte unter Umständen möglicherweise argumentiert werden, dass die Maßnahme in gewisser Weise eine gewisse Wirkung haben könnte.

**Nachher:**
> Die Maßnahme könnte wirken, sicher ist das aber nicht.

---

### 25. Generische positive Schlüsse – Stufe B

**Problem:** Vage Aufwärts-Schlusssätze.

**Vorher:**
> Die Zukunft sieht vielversprechend aus. Spannende Zeiten liegen vor uns, in denen wir die Reise zur Exzellenz fortsetzen. Dies ist ein bedeutender Schritt in die richtige Richtung.

**Nachher:**
> Das Unternehmen plant, nächstes Jahr zwei weitere Standorte zu eröffnen.

---

### 26. Bindestrich-Wortpaare – Stufe B

**Wörter, auf die du achten solltest:** zukunftsorientiert, kundenfokussiert, datengetrieben, ergebnisorientiert, menschenzentriert, lösungsorientiert, qualitätsbewusst, prozessgetrieben, performance-orientiert

**Problem:** KI bildet diese Komposita gleichförmig und mit englischer Konsistenz. Echte deutsche Texte mischen oder vermeiden die zusammengesetzte Form.

**Stufe-C-Schutz:** Ein einzelnes "datengetriebene Analyse" oder "kundenorientierter Service" ist normales Deutsch. Tell ist die Kette gleichförmiger -orientiert/-getrieben/-zentriert-Komposita (3+ im selben Satz oder Absatz).

**Vorher:**
> Unser zukunftsorientiertes, datengetriebenes und kundenfokussiertes Team liefert ergebnisorientierte Lösungen.

**Nachher:**
> Unser Team arbeitet datennah und denkt vom Kunden her. Was zählt, ist das Ergebnis.

---

### 27. Persuasive Autoritäts-Topoi – Stufe B

**Phrasen, auf die du achten solltest:** Im Kern; im Grunde; was wirklich zählt, ist; letztendlich geht es um; am Ende des Tages; die wahre Kunst liegt darin; entscheidend ist dabei; der Schlüssel zum Erfolg ist; im Grunde genommen

(Hinweis: "Im Wesentlichen" wird in #23 Füllphrasen geführt, hier nicht doppelt.)

**Problem:** Diese Floskeln tun so, als würde die KI durch oberflächlichen Lärm zu einer tieferen Wahrheit vordringen, wobei der nachfolgende Satz meist nur eine banale Aussage mit Pomp wiederholt.

**Vorher:**
> Im Kern geht es um die Frage, ob Teams sich anpassen können. Was wirklich zählt, ist letztendlich die organisatorische Bereitschaft.

**Nachher:**
> Die Frage ist, ob Teams sich anpassen. Das hängt davon ab, ob die Organisation ihre Gewohnheiten ändern will.

---

### 28. Wegweiser-Phrasen (Signposting) – Stufe B

**Phrasen, auf die du achten solltest:** Lassen Sie uns eintauchen; tauchen wir ein; lassen Sie uns einen Blick werfen auf; schauen wir uns an; werfen wir einen Blick auf; lassen Sie mich erklären; hier ist, was Sie wissen müssen; beginnen wir mit; im Folgenden; mit diesem Gedanken im Hinterkopf; in der heutigen schnelllebigen Welt; in einer Welt, in der; in der heutigen digitalen Welt; immer mehr Menschen fragen sich

**Problem:** KI kündigt an, was sie gleich tun wird, statt es einfach zu tun. Macht den Text träge und gibt ihm einen Tutorial-Beigeschmack.

**Vorher:**
> Lassen Sie uns eintauchen, wie Caching in Next.js funktioniert. Hier ist, was Sie wissen müssen. In der heutigen schnelllebigen Welt ist effizientes Caching entscheidender denn je.

**Nachher:**
> Next.js cacht Daten auf mehreren Ebenen, darunter Request-Memoization, Data Cache und Router Cache.

---

### 29. Fragment-Überschriften – Stufe B

**Zeichen, auf die du achten solltest:** Eine Überschrift, gefolgt von einem einsamen Satz, der die Überschrift bloß umformuliert, bevor der eigentliche Inhalt kommt. Außerdem: zu lange, gleichförmig gebaute Überschriften nach dem Muster "Thema X: So gelingt der Einstieg".

**Vorher:**
> ## Performance
>
> Geschwindigkeit ist wichtig.
>
> Wenn Nutzer auf eine langsame Seite stoßen, springen sie ab.

**Nachher:**
> ## Performance
>
> Wenn Nutzer auf eine langsame Seite stoßen, springen sie ab.

---

