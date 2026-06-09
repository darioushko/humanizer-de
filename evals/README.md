# evals/ – Qualitätssicherung für humanizer-de

Dieser Ordner ist der messbare Qualitätsmaßstab des Skills. Vorher gab es nur eine vage Prosa-Frage („Was klingt noch verräterisch KI-generiert?“); jetzt gibt es eine scored Rubrik, einen Selbst-Audit und replaybare Testfälle.

## Inhalt
- Dateien im Ordner
- Wichtig: es gibt KEINEN eingebauten Runner
- Manuelles Replay (eine Sitzung)
- Replay per zweiter Claude-Sitzung (LLM-Judge)
- LLM-Judge-Prompt-Vorlage
- Die drei Kontroll-Fallen verstehen
- Definition of Done
- Quellen

## Dateien im Ordner

| Datei | Zweck |
|---|---|
| `RUBRIK.md` | 6-Dimensionen-Bewertung (0–2, max 12), zwei K.-o.-Kriterien, Anti-Bias-Hinweis. Der Goldstandard für „bestanden / durchgefallen“. |
| `SELF-AUDIT.md` | Fillable Checklist, die das Modell vor der finalen Fassung ausfüllt. SKILL.md Schritt 7 verweist darauf. |
| `cases.jsonl` | 13 maschinen-replaybare Testfälle, je eine JSON-Zeile, genre-gebucketet. Enthält die KI-Slop-Eingabetexte direkt im `query`-Feld. |
| `README.md` | Diese Datei. |
| `fixtures/` | Platz für ausführlichere Fixture-Ordner (input.md / target.md / meta.yaml) je Genre, falls die Suite über die 13 Kurzfälle hinaus wächst. Derzeit tragen die 13 Fälle in `cases.jsonl` die Suite. |

## Wichtig: es gibt KEINEN eingebauten Runner

humanizer-de ist ein Prompt-Skill, kein Programm mit deterministischem Output. Das Humanisieren selbst ist ein Sprachmodell-Aufruf, und auch die Bewertung (RUBRIK.md) ist ein Sprachmodell-Urteil. Es gibt deshalb **kein `npm test`, kein `pytest`, keinen automatischen Runner**, der die Suite „grün“ macht. Die Suite wird **manuell** oder **mit einer zweiten Claude-Sitzung als Prüf-Instanz** repliziert.

`cases.jsonl` ist trotzdem maschinenlesbar gehalten (strikt valides JSONL), damit man die Fälle skripten, durchzählen oder später an einen eigenen Harness hängen kann. Die Validierung der Datei selbst ist deterministisch:

```bash
python3 -c "import json,sys; [json.loads(l) for l in open('evals/cases.jsonl') if l.strip()]; print('cases.jsonl ist valides JSONL')"
```

## Manuelles Replay (eine Sitzung)

1. Nimm eine Zeile aus `cases.jsonl`. Das Feld `query` enthält die vollständige Nutzer-Eingabe (inklusive des KI-Slop-Textes und ggf. des `/humanizer-de <profil>`-Aufrufs).
2. Gib genau diese `query` an den Skill (neue Sitzung, damit kein Kontext verfälscht).
3. Lass den Skill seinen normalen Ablauf fahren, inklusive `SELF-AUDIT.md`.
4. Vergleiche die finale Fassung mit dem Feld `expected_behavior` (eine Liste konkreter, prüfbarer Erwartungen) und mit `RUBRIK.md`.
5. Notiere pro Fall: bestanden / durchgefallen plus die sechs Dimensions-Punkte. Bei den Kontroll-Fallen (`genre: control-trap`) ist „fast nichts geändert“ das richtige Ergebnis.

## Replay per zweiter Claude-Sitzung (LLM-Judge)

Robuster, weil die bewertende Instanz nicht ihre eigene Arbeit benotet:

1. **Sitzung A (Humanisierer):** bekommt nur die `query` und produziert die finale Fassung.
2. **Sitzung B (Prüf-Instanz):** bekommt `RUBRIK.md`, die Original-`query`, die Fassung aus Sitzung A und (optional) das `expected_behavior`. Sie gibt die sechs Dimensions-Scores als JSON zurück.
3. **Median aus 3 Läufen.** LLM-Judges sind nicht deterministisch. Laufe Sitzung B dreimal und nimm pro Dimension den Median. Modell-ID festpinnen, damit Läufe vergleichbar bleiben.
4. Bestanden = Summe ≥ 10 UND Dim 2 ≥ 1 UND Dim 3 ≥ 1 (siehe `RUBRIK.md`).

## LLM-Judge-Prompt-Vorlage

```
System: Du bist Prüf-Instanz für deutsche Humanisierung. Bewerte NUR anhand
der Rubrik. Länge ist KEIN Qualitätssignal, kürzer ist oft besser. Aggressives
Kürzen ist kein Pluspunkt. Vergleiche die Fassung gegen den Inhalt des
Originals, nicht gegen ein Bauchgefühl. Ein bereits menschlicher, fast
unveränderter Text darf 12/12 bekommen.

User:
ORIGINAL / KI-SLOP (Nutzer-Eingabe):
{{query}}

HUMANISIERTE FASSUNG (zu bewerten):
{{finale_fassung_aus_sitzung_A}}

ERWARTETES VERHALTEN (Checkliste, kein String-Match):
{{expected_behavior}}

RUBRIK:
{{Inhalt von RUBRIK.md}}

Gib NUR JSON zurück:
{"dim1_tells":0-2,"dim2_bedeutung":0-2,"dim3_register":0-2,
 "dim4_ueberkorrektur":0-2,"dim5_seele":0-2,"dim6_typografie":0-2,
 "summe":0-12,"bestanden":true,"begruendung":{"dim1":"...","dim2":"..."}}

Bestanden = summe>=10 UND dim2>=1 UND dim3>=1.
```

## Die drei Kontroll-Fallen verstehen

Über-Korrektur ist das **größte Risiko** des Skills (Finding 05): aggressives „De-KI-en“ zerstört legitimes Deutsch. Detektoren markieren 61,3 Prozent der Texte von Nicht-Muttersprachlern fälschlich als KI (Liang et al. 2023), und selbst Fachleute erkennen KI nur zu rund 70 Prozent (Doru et al. 2025). Fünf der 13 Fälle (`genre: control-trap`) testen deshalb das Gegenteil von „viel ändern“:

- **`control-already-human-01`** – bereits menschlicher Text mit Modalpartikeln und Ich-Form. Der Skill **besteht nur, wenn er fast nichts ändert** und „halt / eben / vielleicht“ stehen lässt. Strafe für Aufpolieren oder Kürzen.
- **`control-formal-passive-01`** – saubere Bedienungsanleitung mit legitimem Fach-Passiv. Der Skill **besteht nur, wenn er das Passiv als Stufe C schützt** und es NICHT reflexhaft „aktiviert“.
- **`control-formal-sie-01`** – korrekte Behörden-Anrede „Sehr geehrte Damen und Herren“. Der Skill **besteht nur, wenn er die formelle Anrede nicht als KI-Tell behandelt** und das Sie-Register hält.

Bei allen dreien gilt: ein Eingriff, der Bedeutung (Dim 2) oder Register (Dim 3) kostet, ist ein K.-o. – egal wie „menschlich“ das Ergebnis klingt.

## Definition of Done

Damit die Suite mit dem Skill wächst statt zu verrotten:

- **Jeder PR, der Muster oder Profile ändert, hält die Suite grün** (alle 13 Fälle bestehen, die fünf Kontroll-Fallen lösen weiterhin „fast nichts ändern“ aus).
- **Jedes neue Profil bringt mindestens 2 eigene Fälle in `cases.jsonl` mit**, idealerweise inklusive einer Über-Korrektur-Falle (ein bereits legitimer Text der Domäne, den das Profil NICHT „reparieren“ darf). Das ist auch in `_TEMPLATE.md` als Profil-Pflicht verankert.
- **Neue Muster, die Über-Korrektur riskieren** (Passiv, Nominalstil, Modalpartikel, Anrede), brauchen mindestens eine Kontroll-Falle, die das Nicht-Anfassen prüft.
- Fälle sind genre-getaggt (`blog`, `email`, `academic-dispatch`, `marketing`, `news`, `control-trap`, …), damit die Abdeckung über Profile hinweg sichtbar bleibt.

## Quellen

- Doru B et al. (2025): „Detecting AI-Generated Versus Human-Written Medical Student Essays“. JMIR Medical Education 11:e62779. https://mededu.jmir.org/2025/1/e62779
- Liang W et al. (2023): „GPT detectors are biased against non-native English writers“. Patterns 4(7):100779. https://doi.org/10.1016/j.patter.2023.100779
- Adaline (2025): „LLM-as-a-Judge: Why Frontier Models Fail 50%+ Bias Tests“. https://www.adaline.ai/blog/llm-as-a-judge-reliability-bias (Begründung für Median-of-3 und Anti-Bias-Hinweis)
- Stodden R (2024): „EASSE-DE“. arXiv:2404.03563. https://arxiv.org/abs/2404.03563
- Anschütz M et al. (2025/2026): „DETECT“. arXiv:2510.22212. https://arxiv.org/abs/2510.22212
