#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""typografie.py – Deterministischer Normalisierer für deutsche Typografie.

Teil des Skills *humanizer-de*. Behebt die regelbasierten Typografie-Tells aus
Muster 19 (gerade Anführungszeichen, Em-Dash, ASCII-Auslassungspunkte, englische
Tausender, US-Datumsformat, gerader Apostroph, ASCII-Malzeichen), damit das
Sprachmodell diese Ermessens-freie Arbeit nicht selbst und damit fehleranfällig
erledigen muss.

Designprinzipien (siehe finding-08, finding-04):
  * Pure Standardbibliothek (re, sys, argparse), keine externen Abhängigkeiten.
  * NIEMALS Inhalt anfassen: nur Interpunktion und Format, nie Wörter/Zahlenwerte.
  * Geschützte Regionen werden VOR der Ersetzung maskiert und danach
    unverändert zurückgespielt: Code-Blöcke (```...``` und `...`), URLs und
    E-Mail-Adressen sowie ausdrücklich markiertes Englisch (<<EN>>...<</EN>>).
  * Idempotenz: Bereits korrekte Typografie bleibt unangetastet, ein zweiter
    Lauf ändert nichts mehr.
  * Stabiler Fehlermodus: Bei seltsamer Eingabe (z.B. ungerade Anzahl gerader
    Anführungszeichen) wird konservativ verfahren statt abzustürzen.

Varietäten:
  * Standard (de-DE): „ … “ , ‚ … ‘ , – mit Spatien, 10.000.
  * --ch (Schweizer Hochdeutsch): ß → ss, « … » , ‹ … › , 10'000.

Verwendung:
    python3 typografie.py datei.txt            # normalisiert nach stdout
    python3 typografie.py < datei.txt          # liest stdin
    python3 typografie.py --ch datei.txt       # Schweizer Regelsatz
    python3 typografie.py --in-place datei.txt # schreibt zurück in die Datei
    python3 typografie.py --selftest           # interne Selbsttests

Quellen für die Regeln:
  * Halbgeviertstrich (Gedankenstrich mit Spatien, Bis-Strich kompress):
    https://de.wikipedia.org/wiki/Halbgeviertstrich
  * Gedankenstrich / Spatien: https://www.typolexikon.de/gedankenstrich/
  * Anführungszeichen (DE „…“ / CH «…» / innere ‚…‘ bzw. ‹…›):
    https://www.saxoprint.de/blog/schriften/regeln-anfuehrungszeichen-setzen
  * Schweizer Hochdeutsch (ß→ss, «…», 10'000):
    https://de.wikipedia.org/wiki/Schweizer_Hochdeutsch
  * Schweizer Tausendertrennzeichen (Apostroph):
    https://www.scribbr.ch/haufig-gestellte-fragen-ch/welches-tausendertrennzeichen-wird-im-hochdeutschen-welches-im-schweizerhochdeutschen-verwendet/
"""

import argparse
import re
import sys

# --------------------------------------------------------------------------- #
# Typografische Zeichen als benannte Konstanten (keine Magie im Code).
# --------------------------------------------------------------------------- #
DQ_OPEN_DE = "„"   # „  doppeltes Anführungszeichen unten (DE öffnend)
DQ_CLOSE_DE = "“"  # “  doppeltes Anführungszeichen oben  (DE schließend)
SQ_OPEN_DE = "‚"   # ‚  einfaches Anführungszeichen unten (DE öffnend)
SQ_CLOSE_DE = "‘"  # ‘  einfaches Anführungszeichen oben  (DE schließend)

DQ_OPEN_CH = "«"   # «  Guillemet öffnend  (CH)
DQ_CLOSE_CH = "»"  # »  Guillemet schließend (CH)
SQ_OPEN_CH = "‹"   # ‹  einfaches Guillemet öffnend (CH innere Ebene)
SQ_CLOSE_CH = "›"  # ›  einfaches Guillemet schließend (CH innere Ebene)

EN_DASH = "–"      # –  Halbgeviertstrich (deutscher Gedankenstrich)
EM_DASH = "—"      # —  Geviertstrich (englischer Em-Dash, unerwünscht)
ELLIPSIS = "…"     # …  Auslassungszeichen
APOS = "’"         # ’  typografischer Apostroph
MULT = "×"         # ×  Malzeichen
NBSP = " "         # geschütztes Leerzeichen (hier nicht gesetzt, nur erkannt)

# Platzhalter-Markierung für maskierte Regionen. \x00 kommt in echtem Text
# praktisch nie vor, deshalb als Sentinel geeignet.
SENTINEL = "\x00"


# --------------------------------------------------------------------------- #
# 1. Maskierung geschützter Regionen
# --------------------------------------------------------------------------- #
# Reihenfolge ist wichtig: zuerst die größten Regionen (Fenced Code), dann
# kleinere (Inline-Code), dann URLs/E-Mails, dann markiertes Englisch. Jede
# erkannte Region wird durch \x00<index>\x00 ersetzt und im Store gesichert.

# Fenced Code: ```...``` (auch mehrzeilig, auch mit Sprach-Tag). Non-greedy.
_RE_FENCED = re.compile(r"```.*?```", re.DOTALL)
# Inline-Code: `...` (nicht über Zeilengrenzen, nicht leer).
_RE_INLINE_CODE = re.compile(r"`[^`\n]+`")
# URLs: http(s):// bis zum nächsten Leerraum.
_RE_URL = re.compile(r"\bhttps?://\S+", re.IGNORECASE)
# www.-URLs ohne Schema.
_RE_WWW = re.compile(r"\bwww\.\S+", re.IGNORECASE)
# E-Mail-Adressen.
_RE_EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
# Ausdrücklich markiertes Englisch: <<EN>> ... <</EN>> (mehrzeilig erlaubt).
_RE_EN_MARK = re.compile(r"<<EN>>.*?<</EN>>", re.DOTALL)

# Reihenfolge der Maskierung (größte/spezifischste zuerst).
_MASK_PATTERNS = (
    _RE_FENCED,
    _RE_EN_MARK,
    _RE_INLINE_CODE,
    _RE_URL,
    _RE_WWW,
    _RE_EMAIL,
)


def mask_protected(text):
    """Ersetzt geschützte Regionen durch \\x00N\\x00-Platzhalter.

    Gibt (maskierter_text, store) zurück. ``store[i]`` ist der Originaltext der
    Region mit Index i. Die Platzhalter durchlaufen die Ersetzungsregeln ohne
    verändert zu werden, weil sie weder Buchstaben, Ziffern noch Anführungs-
    zeichen enthalten.
    """
    store = []

    def make_placeholder(match):
        store.append(match.group(0))
        # \x00<index>\x00, der Index ist rein numerisch und kollidiert mit keiner Regel.
        return SENTINEL + str(len(store) - 1) + SENTINEL

    masked = text
    for pattern in _MASK_PATTERNS:
        masked = pattern.sub(make_placeholder, masked)
    return masked, store


# Erkennt einen Platzhalter \x00N\x00.
_RE_PLACEHOLDER = re.compile(SENTINEL + r"(\d+)" + SENTINEL)


def unmask(text, store):
    """Spielt die maskierten Regionen anhand des Store wieder ein.

    Robust gegen den (theoretischen) Fall, dass ein Index nicht existiert:
    dann bleibt der Platzhalter stehen, statt einen Fehler zu werfen.
    """
    def restore(match):
        idx = int(match.group(1))
        if 0 <= idx < len(store):
            return store[idx]
        return match.group(0)  # konservativ: unverändert lassen

    return _RE_PLACEHOLDER.sub(restore, text)


# --------------------------------------------------------------------------- #
# 2. Auslassungspunkte
# --------------------------------------------------------------------------- #
# Drei oder mehr Punkte werden zu einem einzigen Auslassungszeichen. Läuft vor
# der Anführungszeichen-Logik, weil "..." sonst die Zustandsmaschine verwirrt.
_RE_ELLIPSIS = re.compile(r"\.{3,}")


def fix_ellipsis(text):
    return _RE_ELLIPSIS.sub(ELLIPSIS, text)


# --------------------------------------------------------------------------- #
# 3. Gedankenstrich / Bis-Strich
# --------------------------------------------------------------------------- #
# Reihenfolge: zuerst Zahlbereiche (Bis-Strich, kompress, KEINE Spatien), damit
# der generische Wort-Gedankenstrich sie nicht mit Spatien versieht.
#
# Bis-Strich: 10-20, 5–9, S. 5 - 9  ->  10–20 (kompress).
_RE_BISSTRICH = re.compile(r"(?<=\d)\s*[-‒–—]\s*(?=\d)")

# Em-Dash (englischer Import) als Gedankenstrich -> Halbgeviert mit Spatien.
_RE_EMDASH = re.compile(r"\s*—\s*")

# Getippter Doppelbindestrich als Gedankenstrich: A -- B oder A--B -> A – B.
# Zwei oder mehr Bindestriche werden als Gedankenstrich gewertet (ein "--" ist
# nie ein Wort-Bindestrich). Es muss links UND rechts ein Nicht-Leerraum stehen
# (sonst wäre es eine Markdown-Linie "---"). Umgebende horizontale Spatien
# werden zu einfachen Spatien vereinheitlicht; Zeilenumbrüche bleiben außen vor.
_RE_DOUBLE_HYPHEN = re.compile(r"(?<=\S)[ \t]*-{2,}[ \t]*(?=\S)")

# Einfacher Bindestrich mit Spatien als Gedankenstrich: "Wort - Wort".
# Beide Seiten MÜSSEN ein Leerzeichen haben (sonst ist es ein Wort-Bindestrich
# wie "E-Mail" oder "Make-up"), und beide Seiten ein Wortzeichen.
_RE_SPACED_HYPHEN = re.compile(r"(?<=\w) - (?=\w)")


def fix_dashes(text):
    """Normalisiert Striche. Zahlbereiche zuerst (kompress), dann Gedankenstrich."""
    text = _RE_BISSTRICH.sub(EN_DASH, text)            # 10-20 -> 10–20
    text = _RE_EMDASH.sub(" " + EN_DASH + " ", text)   # Em-Dash -> – mit Spatien
    text = _RE_DOUBLE_HYPHEN.sub(" " + EN_DASH + " ", text)  # -- -> –
    text = _RE_SPACED_HYPHEN.sub(" " + EN_DASH + " ", text)  # " - " -> " – "
    return text


# --------------------------------------------------------------------------- #
# 4. Tausendertrennzeichen
# --------------------------------------------------------------------------- #
# Englisches 10,000 -> 10.000 (DE) bzw. 10'000 (CH). Greift NUR, wenn nach dem
# Komma genau drei Ziffern folgen und danach keine weitere Ziffer steht
# (sonst wäre es ein Dezimalkomma oder eine längere Zahl ohne Gruppierung).
# Mehrfache Gruppen (1,250,000) werden durch wiederholtes Anwenden erfasst.
_RE_THOUSANDS = re.compile(r"(?<=\d),(?=\d{3}(?:\D|$))")


def fix_thousands(text, swiss=False):
    sep = "'" if swiss else "."
    # Wiederholt anwenden, bis sich nichts mehr ändert (1,250,000 -> 1.250.000).
    # re.sub ersetzt nicht-überlappend; mehrere Durchläufe fangen Kettengruppen.
    prev = None
    while prev != text:
        prev = text
        text = _RE_THOUSANDS.sub(sep, text)
    return text


# --------------------------------------------------------------------------- #
# 5. US-Datumsformat M/D/Y -> TT.MM.JJJJ
# --------------------------------------------------------------------------- #
# Nur vierstellige Jahre, ein- bis zweistellige Monate/Tage. Wird mit Nullen
# aufgefüllt. Plausibilitätsprüfung: Monat 1–12, Tag 1–31; sonst unverändert
# lassen (kann ein Bruch oder Versionsstring sein).
_RE_US_DATE = re.compile(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b")


def _us_date_repl(match):
    month, day, year = match.group(1), match.group(2), match.group(3)
    m, d = int(month), int(day)
    if not (1 <= m <= 12 and 1 <= d <= 31):
        return match.group(0)  # unplausibel -> nicht anfassen
    return "{:02d}.{:02d}.{}".format(d, m, year)


def fix_us_date(text):
    return _RE_US_DATE.sub(_us_date_repl, text)


# --------------------------------------------------------------------------- #
# 6. Apostroph
# --------------------------------------------------------------------------- #
# Gerader Apostroph zwischen Wortzeichen -> typografischer Apostroph
# (Geht's, don't). Läuft VOR der Anführungszeichen-Logik, damit ein Inner-
# Apostroph nicht als einfaches schließendes Anführungszeichen fehlgedeutet wird.
# Mindestens EINE Seite muss ein Buchstabe sein. Reine Ziffer-Apostroph-Ziffer
# (10'000) bleibt unangetastet, damit der Schweizer Tausender-Apostroph (Schritt
# 4, der NACH diesem läuft) ein gerades ' bleibt.
_RE_APOS_INNER = re.compile(
    r"(?<=[^\W\d_])'(?=\w)"     # Buchstabe ' Wortzeichen
    r"|(?<=\w)'(?=[^\W\d_])")   # Wortzeichen ' Buchstabe
# Apostroph nach Wort am Wortende (auslautend): Wenn's -> wird hier NICHT
# automatisch gesetzt, weil ein schließendes einfaches Anführungszeichen genauso
# aussieht; das übernimmt bewusst die Quote-Logik (konservativ).


def fix_apostrophe(text):
    return _RE_APOS_INNER.sub(APOS, text)


# --------------------------------------------------------------------------- #
# 7. Malzeichen x zwischen Zahlen -> ×
# --------------------------------------------------------------------------- #
# 3x4, 3 x 4, 3 X 4 -> 3 × 4. Optionale Leerzeichen werden vereinheitlicht.
_RE_MULT = re.compile(r"(?<=\d)\s*[xX]\s*(?=\d)")


def fix_multiplication(text):
    return _RE_MULT.sub(" " + MULT + " ", text)


# --------------------------------------------------------------------------- #
# 8. Anführungszeichen (zustandsbasiert)
# --------------------------------------------------------------------------- #
# Gerade doppelte (") und einfache (') Anführungszeichen werden paarweise zu
# typografischen Zeichen. Die Richtung (öffnend/schließend) ergibt sich aus
# einem Zustand: erste " öffnet, nächste " schließt, usw. Bei ungerader Anzahl
# bleibt das letzte ungepaarte Zeichen ein öffnendes (konservativ) und es wird
# eine Warnung auf stderr ausgegeben.
#
# Einfache Anführungszeichen sind heikel, weil ' auch Apostroph ist. Wir setzen
# einfache Quotes nur dann, wenn sie wie ein Paar aussehen: ein ' mit voran-
# gehendem Leerraum/Satzanfang (öffnend) und ein passendes schließendes '.
# Inner-Apostrophe wurden zuvor schon zu ’ konvertiert (Schritt 6) und sind
# damit aus dem Spiel.


def fix_quotes(text, swiss=False, warn=None):
    """Wandelt gerade Anführungszeichen zustandsbasiert in typografische um.

    ``warn`` ist ein Callback(str) für Warnungen (z.B. ungepaarte Quotes);
    Standard ist None (still).
    """
    dq_open = DQ_OPEN_CH if swiss else DQ_OPEN_DE
    dq_close = DQ_CLOSE_CH if swiss else DQ_CLOSE_DE
    sq_open = SQ_OPEN_CH if swiss else SQ_OPEN_DE
    sq_close = SQ_CLOSE_CH if swiss else SQ_CLOSE_DE

    # --- doppelte Anführungszeichen ---
    # Tiefen-bewusst: bereits vorhandene typografische Anführungszeichen werden
    # mitgezählt, damit ein gerades " in teilweise korrektem Text in die RICHTIGE
    # Richtung gewandelt wird. Das sichert Idempotenz: „A" -> „A“, und „A“ bleibt
    # „A“. depth = wie viele doppelte Anführungszeichen sind gerade offen.
    # Alle möglichen öffnenden bzw. schließenden Zeichen (DE und CH), damit ein
    # einmal korrekt gesetzter Text nicht beim zweiten Lauf desynchronisiert.
    open_chars = (DQ_OPEN_DE, DQ_OPEN_CH)
    close_chars = (DQ_CLOSE_DE, DQ_CLOSE_CH)
    out = []
    depth = 0
    dq_unbalanced = False
    for ch in text:
        if ch in open_chars:
            # in die Ziel-Varietät vereinheitlichen (DE „ / CH «); idempotent.
            out.append(dq_open)
            depth += 1
        elif ch in close_chars:
            out.append(dq_close)
            if depth > 0:
                depth -= 1
        elif ch == '"':
            if depth == 0:
                out.append(dq_open)   # außerhalb -> öffnet
                depth += 1
            else:
                out.append(dq_close)  # innerhalb -> schließt
                depth -= 1
        else:
            out.append(ch)
    if depth != 0:
        # ungerade Bilanz: irgendwo blieb ein Anführungszeichen offen
        dq_unbalanced = True
    text = "".join(out)

    # --- einfache Anführungszeichen ---
    # Nur als Paar erkennbare ' werden ersetzt. Heuristik:
    #  öffnend  = ' nach Leerraum / Satzanfang / öffnender Klammer / dt. Quote,
    #             gefolgt von einem Nicht-Leerraum.
    #  schließend = ' nach Nicht-Leerraum, gefolgt von Leerraum/Satzzeichen/Ende.
    # Wir scannen zeichenweise mit Kontext und paaren zustandsbasiert.
    out = []
    sq_is_open = True
    chars = text
    n = len(chars)
    for i, ch in enumerate(chars):
        if ch != "'":
            out.append(ch)
            continue
        prev_ch = chars[i - 1] if i > 0 else ""
        next_ch = chars[i + 1] if i + 1 < n else ""
        # Ziffer ' Ziffer ist ein struktureller Trenner (Schweizer Tausender
        # 10'000), niemals Anführungszeichen/Apostroph: unverändert lassen.
        if prev_ch.isdigit() and next_ch.isdigit():
            out.append(ch)
            continue
        looks_opening = (prev_ch == "" or prev_ch.isspace()
                         or prev_ch in "([{" or prev_ch in (dq_open, sq_open)) \
            and (next_ch != "" and not next_ch.isspace())
        looks_closing = (prev_ch != "" and not prev_ch.isspace()) \
            and (next_ch == "" or next_ch.isspace()
                 or next_ch in ".,;:!?)]}" or next_ch in (dq_close,))
        if sq_is_open and looks_opening:
            out.append(sq_open)
            sq_is_open = False
        elif (not sq_is_open) and looks_closing:
            out.append(sq_close)
            sq_is_open = True
        else:
            # mehrdeutig (z.B. ein einzelnes auslautendes 's' -> Apostroph-Fall,
            # oder unklare Position): konservativ als typografischen Apostroph
            # setzen, niemals als gerades ' stehen lassen, da das ein Tell ist.
            out.append(APOS)
    text = "".join(out)

    if dq_unbalanced and warn is not None:
        warn("Ungerade Anzahl gerader doppelter Anführungszeichen, "
             "letztes als öffnendes interpretiert.")
    return text


# --------------------------------------------------------------------------- #
# 9. Eszett -> ss (nur Schweizer Modus)
# --------------------------------------------------------------------------- #
# Läuft auf dem bereits maskierten Text, sodass ß in Code/URLs/Englisch
# geschützt ist. ß und ẞ (Versal-Eszett) werden behandelt.
def fix_eszett(text):
    return text.replace("ẞ", "SS").replace("ß", "ss")


# --------------------------------------------------------------------------- #
# Orchestrierung
# --------------------------------------------------------------------------- #
def normalize(text, swiss=False, warn=None):
    """Wendet alle Regeln in der richtigen Reihenfolge an.

    Reihenfolge:
      1. Maskieren (Code/URL/E-Mail/Englisch schützen)
      2. Auslassungspunkte (vor Quotes)
      3. Striche (Bis-Strich kompress vor Gedankenstrich)
      4. Tausender
      5. US-Datum
      6. Apostroph (vor Quotes, entfernt Inner-' aus dem Spiel)
      7. Malzeichen
      8. Anführungszeichen (zuletzt, zustandsbasiert)
      9. ß -> ss (nur CH)
     10. Demaskieren

    Gibt den normalisierten Text zurück. Wirft keine Exception bei
    Standardeingaben; bei nicht-String-Eingabe wird in str() gecastet.
    """
    if text is None:
        return ""
    if not isinstance(text, str):
        text = str(text)

    masked, store = mask_protected(text)

    masked = fix_ellipsis(masked)
    masked = fix_dashes(masked)
    masked = fix_thousands(masked, swiss=swiss)
    masked = fix_us_date(masked)
    masked = fix_apostrophe(masked)
    masked = fix_multiplication(masked)
    masked = fix_quotes(masked, swiss=swiss, warn=warn)
    if swiss:
        masked = fix_eszett(masked)

    return unmask(masked, store)


# --------------------------------------------------------------------------- #
# Selbsttests (python3 typografie.py --selftest)
# --------------------------------------------------------------------------- #
def run_selftest():
    """Eingebaute Goldpaare. Validierbar ohne externe Abhängigkeiten.

    Gibt 0 zurück, wenn alle Tests bestehen, sonst 1.
    """
    # (Eingabe, Erwartung, kwargs)
    cases = [
        # --- doppelte Anführungszeichen (DE) ---
        ('Er sagte "Hallo".', 'Er sagte „Hallo“.', {}),
        # --- doppelte Anführungszeichen (CH) ---
        ('Er sagte "Hallo".', 'Er sagte «Hallo».', {"swiss": True}),
        # --- mehrere gerade Paare in einer Zeile (Tiefen-Tracking) ---
        ('"A" und "B" und "C".', '„A“ und „B“ und „C“.', {}),
        # --- bereits korrektes „ plus gerades schließendes " (Regression) ---
        ('statt „...").', 'statt „…“).', {}),
        # --- bereits vollständig korrekte DE-Typografie bleibt unverändert ---
        ('Er sagte „Hallo“.', 'Er sagte „Hallo“.', {}),
        # --- bereits korrekte CH-Guillemets bleiben unverändert ---
        ('Er sagte «Hallo».', 'Er sagte «Hallo».', {"swiss": True}),
        # --- DE „ “ wird im CH-Modus zu Guillemets vereinheitlicht ---
        ('Er sagte „Hallo“.', 'Er sagte «Hallo».', {"swiss": True}),
        # --- Auslassungspunkte ---
        ('Warte ... ', 'Warte … ', {}),
        ('Was....', 'Was…', {}),
        # --- Em-Dash -> Gedankenstrich mit Spatien ---
        ('A — B', 'A – B', {}),
        ('A—B', 'A – B', {}),
        # --- getippter Doppelbindestrich ---
        ('Wort -- Wort', 'Wort – Wort', {}),
        # --- einfacher Bindestrich mit Spatien als Gedankenstrich ---
        ('Berlin - Wien war weit', 'Berlin – Wien war weit', {}),
        # --- Bis-Strich (kompress, KEINE Spatien) ---
        ('S. 5 - 9', 'S. 5–9', {}),
        ('10-20 Grad', '10–20 Grad', {}),
        # --- Wort-Bindestrich bleibt unberührt ---
        ('E-Mail und Make-up', 'E-Mail und Make-up', {}),
        # --- Tausender DE ---
        ('10,000 Euro', '10.000 Euro', {}),
        ('1,250,000 Stück', '1.250.000 Stück', {}),
        # --- Tausender CH ---
        ('10,000 Franken', "10'000 Franken", {"swiss": True}),
        # --- Dezimalkomma bleibt (keine 3-Ziffern-Gruppe danach) ---
        ('3,14 ist Pi', '3,14 ist Pi', {}),
        ('Preis 12,50 Euro', 'Preis 12,50 Euro', {}),
        # --- US-Datum ---
        ('am 5/22/2026', 'am 22.05.2026', {}),
        ('Stand 12/31/2025', 'Stand 31.12.2025', {}),
        # --- unplausibles Datum bleibt ---
        ('Version 13/40/2026', 'Version 13/40/2026', {}),
        # --- Apostroph ---
        ("Geht's los", 'Geht’s los', {}),
        ("don't", 'don’t', {}),
        # --- Malzeichen ---
        ('3 x 4 Meter', '3 × 4 Meter', {}),
        ('3x4', '3 × 4', {}),
        # --- Eszett (nur CH) ---
        ('Straße und Fuß', 'Strasse und Fuss', {"swiss": True}),
        ('Straße bleibt', 'Straße bleibt', {}),  # DE: ß bleibt
        # --- Maskierung: Code unberührt ---
        ('Nutze `git commit -m "x"` hier',
         'Nutze `git commit -m "x"` hier', {}),
        ('```\nx = "a"\n...\n```',
         '```\nx = "a"\n...\n```', {}),
        # --- Maskierung: URL unberührt ---
        ('Siehe https://a.de/"x"...y und fertig',
         'Siehe https://a.de/"x"...y und fertig', {}),
        # --- Maskierung: E-Mail unberührt ---
        ('Mail an a.b-c@firma.de bitte', 'Mail an a.b-c@firma.de bitte', {}),
        # --- Maskierung: markiertes Englisch unberührt ---
        ('Vgl. <<EN>>"as is" -- 10,000<</EN>> Ende',
         'Vgl. <<EN>>"as is" -- 10,000<</EN>> Ende', {}),
        # --- ß in maskierter Region bleibt auch im CH-Modus ---
        ('Code: `func straße()` ok',
         'Code: `func straße()` ok', {"swiss": True}),
        # --- volles Pattern-19-Beispiel (DE) ---
        ('Er sagte "das Projekt laeuft" -- andere widersprachen. '
         'Stand 5/22/2026, ueber 10,000 Tests, 3 x 4 Meter.',
         'Er sagte „das Projekt laeuft“ – andere widersprachen. '
         'Stand 22.05.2026, ueber 10.000 Tests, 3 × 4 Meter.', {}),
        # --- leere Eingabe ---
        ('', '', {}),
        # --- nur Whitespace ---
        ('   ', '   ', {}),
    ]

    failures = []
    for i, (src, expected, kw) in enumerate(cases):
        got = normalize(src, **kw)
        if got != expected:
            failures.append((i, src, expected, got, kw))

    # Idempotenz: zweiter Lauf darf nichts mehr ändern.
    idempotent_failures = []
    for i, (src, expected, kw) in enumerate(cases):
        once = normalize(src, **kw)
        twice = normalize(once, **kw)
        if once != twice:
            idempotent_failures.append((i, once, twice, kw))

    if not failures and not idempotent_failures:
        print("selftest: alle {} Faelle bestanden (inkl. Idempotenz).".format(
            len(cases)))
        return 0

    for i, src, expected, got, kw in failures:
        sys.stderr.write(
            "FAIL #{} kw={}\n  src     : {!r}\n  expected: {!r}\n  got     : {!r}\n"
            .format(i, kw, src, expected, got))
    for i, once, twice, kw in idempotent_failures:
        sys.stderr.write(
            "NICHT IDEMPOTENT #{} kw={}\n  1x: {!r}\n  2x: {!r}\n"
            .format(i, kw, once, twice))
    sys.stderr.write("selftest: {} Fehler, {} Idempotenz-Fehler.\n".format(
        len(failures), len(idempotent_failures)))
    return 1


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def _read_input(path):
    """Liest aus Datei (path) oder stdin (path is None). UTF-8, fehlertolerant."""
    if path is None:
        data = sys.stdin.buffer.read()
        return data.decode("utf-8", errors="replace")
    with open(path, "rb") as fh:
        return fh.read().decode("utf-8", errors="replace")


def main(argv=None):
    """Einstiegspunkt. Gibt einen Exit-Code zurück.

    Exit-Codes:
      0 = ok (auch wenn nichts zu ändern war)
      2 = Eingabe-/Nutzungsfehler
    """
    parser = argparse.ArgumentParser(
        prog="typografie.py",
        description="Deutscher Typografie-Normalisierer (humanizer-de). "
                    "Liest eine Datei oder stdin, schreibt normalisiert nach stdout.",
    )
    parser.add_argument(
        "file", nargs="?", default=None,
        help="Eingabedatei (UTF-8). Ohne Argument wird von stdin gelesen.")
    parser.add_argument(
        "--ch", action="store_true",
        help="Schweizer Hochdeutsch: ss statt ß, « » statt „ “, 10'000.")
    parser.add_argument(
        "--in-place", action="store_true",
        help="Ergebnis zurück in die Eingabedatei schreiben (statt stdout).")
    parser.add_argument(
        "--selftest", action="store_true",
        help="Interne Selbsttests ausführen und beenden.")
    parser.add_argument(
        "--quiet", action="store_true",
        help="Warnungen (z.B. ungepaarte Anführungszeichen) unterdrücken.")

    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        # argparse beendet selbst; Exit-Code 2 für Nutzungsfehler beibehalten.
        return exc.code if isinstance(exc.code, int) else 2

    if args.selftest:
        return run_selftest()

    if args.in_place and args.file is None:
        sys.stderr.write("Fehler: --in-place braucht eine Eingabedatei.\n")
        return 2

    # Warn-Callback (auf stderr, sofern nicht --quiet).
    def warn(msg):
        if not args.quiet:
            sys.stderr.write("Warnung: " + msg + "\n")

    try:
        text = _read_input(args.file)
    except (OSError, IOError) as exc:
        sys.stderr.write("Fehler beim Lesen: {}\n".format(exc))
        return 2

    # Normalisierung darf nie abstürzen; defensiv abfangen und Original retten.
    try:
        result = normalize(text, swiss=args.ch, warn=warn)
    except Exception as exc:  # noqa: BLE001 (bewusst breit, nie crashen)
        sys.stderr.write(
            "Interner Fehler bei der Normalisierung, Original unverändert: {}\n"
            .format(exc))
        result = text

    if args.in_place:
        try:
            with open(args.file, "wb") as fh:
                fh.write(result.encode("utf-8"))
        except (OSError, IOError) as exc:
            sys.stderr.write("Fehler beim Schreiben: {}\n".format(exc))
            return 2
    else:
        # stdout in UTF-8, ohne zusätzliche Zeilenumbrüche.
        sys.stdout.buffer.write(result.encode("utf-8"))

    return 0


if __name__ == "__main__":
    sys.exit(main())
