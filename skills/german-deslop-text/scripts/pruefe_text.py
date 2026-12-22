#!/usr/bin/env python3
"""Sucht in deutschen Sachtexten nach Mustern, die ein Programm sicher findet.

Aufruf:  python3 pruefe_text.py DATEI [DATEI ...]     oder  -  für die Standardeingabe

Das Skript meldet Fundstellen und ändert nichts. Ob eine Fundstelle ein Fehler ist,
entscheidet, wer den Text überarbeitet. Code, Zitatblöcke und Text in deutschen
Anführungszeichen gelten als wörtlich und werden übersprungen.

Rückgabewert: 0 keine Fundstelle, 1 Fundstellen, 2 Fehler beim Aufruf oder Lesen.

SPDX-License-Identifier: MIT
"""
import re
import sys


def bereich(von, bis):
    return chr(von) + "-" + chr(bis)


# Flaggen, Bildzeichen, Symbole und Dingbats
EMOJI = "[" + bereich(0x1F1E6, 0x1F1FF) + bereich(0x1F300, 0x1FAFF) + bereich(0x2600, 0x27BF) + "⭐⭕]"

MUSTER = [
    ("emoji", "Emoji entfernen", EMOJI),
    ("gedankenstrich", "Punkt, Komma, Doppelpunkt oder Nebensatz statt Gedankenstrich",
     r"—|(?<=\s)–(?=[\s,.])(?!(?<=\d\s–)\s\d)|(?<=[^\W\d]) --? (?=[^\W\d])"),
    ("semikolon", "Punkt oder Nebensatz statt Semikolon", r"(?<!&amp)(?<!&nbsp)(?<!&lt)(?<!&gt);"),
    ("anführungszeichen", "deutsche Anführungszeichen setzen: „…“", r'"|”|(?<!\S)“(?=\w)'),
    ("chat-rest", "Rest aus dem Chat entfernen",
     r"\bGerne!|\bHier ist (?:die|der|das|eine|ein|dein|deine|Ihre?) (?:überarbeitete|gewünschte|angepasste|neue)"
     r"|[Ii]ch hoffe, [^.!?\n]{1,50} (?:hilft|helfen|gefällt)\b|[Ll]ass(?:en Sie)? (?:es )?mich wissen|[Ss]tand meines Wissens"
     r"|[Mm]öchtest du, dass ich|\bSoll ich (?:dir|Ihnen|noch|auch|daraus)\b"),
    ("ankündigung", "mit der Aussage beginnen",
     r"[Ii]m Folgenden\b|[Ii]n diesem (?:Abschnitt|Kapitel|Artikel|Dokument) (?:wird|werden|geht|erfahren|zeigen|erläutern)"),
    ("floskel", "streichen oder durch die Aussage ersetzen",
     r"[Ee]s ist (?:grundsätzlich |stets |auch )?zu beachten|[Ee]s (?:gilt|ist) (?:zu betonen|hervorzuheben|festzuhalten)"
     r"|[Ii]m Rahmen de[rs]\b|[Ii]n der heutigen (?:Zeit|Welt)|[Aa]bschließend lässt sich sagen"
     r"|[Nn]icht zuletzt\b|[Zz]usammenfassend lässt sich|[Ll]etztendlich\b"),
    ("bedeutung", "sagen, wofür es wichtig ist",
     r"von (?:zentraler|entscheidender|großer|hoher|besonderer) Bedeutung"
     r"|(?:zentrale|wichtige|entscheidende|große|wesentliche) Rolle\b|[Ee]s ist wichtig,? (?:zu|dass)\b"),
    ("gegensatz", "nur, wenn Leser das Verneinte wirklich annehmen",
     r"\b(?:[Nn]icht|[Kk]eine?[nmrs]?)\b[^.!?:]{1,120}?,? sondern\b"),
]

MAX_WOERTER = 30
MAX_FETT = 2


def verdecken(text):
    """Ersetzt wörtliche Teile durch Leerzeichen. Zeilen und Spalten bleiben gleich."""
    def leer(treffer):
        return re.sub(r"[^\n]", " ", treffer.group(0))

    for muster, flags in (
        (r"\A---\n.*?\n---(?=\n|\Z)", re.S),
        (r"<!--.*?-->", re.S),
        (r"^[ \t]*(`{3,}|~{3,}).*?(?:^[ \t]*\1[^\n]*$|\Z)", re.S | re.M),
        (r"`+[^`\n]+`+", 0),
        (r"^[ \t]*>.*$", re.M),
        (r"(?<=\])\([^)\s]*(?:\s\"[^\"]*\")?\)", 0),
        (r"https?://\S+", 0),
        (r"</?[A-Za-z][^<>\n]*>", 0),
        (r"(?<=„)[^„“”\"]*(?=“)", 0),
    ):
        text = re.sub(muster, leer, text, flags=flags)
    return text


def absaetze(text):
    """Liefert (Startposition, Text, ist_Überschrift) je Absatz oder Listenpunkt."""
    start, zeilen, pos = 0, [], 0
    for zeile in text.splitlines(keepends=True) + ["\n"]:
        kopf = re.match(r"#{1,6}\s", zeile)
        neu = kopf or not zeile.strip() or re.match(r"\s*(?:[-*+]|\d+[.)])\s|\s*\|", zeile)
        if neu and zeilen:
            yield start, "".join(zeilen), False
            zeilen = []
        if kopf:
            yield pos, zeile, True
        elif zeile.strip():
            if not zeilen:
                start = pos
            zeilen.append(zeile)
        pos += len(zeile)


ABKUERZUNG = r"(?<!\bz\.)(?<!\bB\.)(?<!\bd\.)(?<!\bh\.)(?<!\bu\.)(?<!\ba\.)(?<!\bbzw\.)(?<!\bca\.)(?<!\bNr\.)(?<!\d\.)"


def saetze(absatz):
    pos = 0
    for ende in list(re.finditer(ABKUERZUNG + r"(?<=[.!?])\**\s+", absatz)) + [None]:
        stueck = absatz[pos:ende.start() if ende else len(absatz)]
        if stueck.strip():
            yield pos + len(stueck) - len(stueck.lstrip()), stueck.strip()
        if ende:
            pos = ende.end()


def staemme(text):
    return {w.lower()[:5] for w in re.findall(r"[^\W\d_]{5,}", text)}


def pruefe(text):
    """Liefert sortierte Fundstellen als (Zeile, Regel, Hinweis, Stelle)."""
    text = text.replace("\r\n", "\n")
    sicht = verdecken(text)
    funde = []

    def melden(pos, regel, hinweis, stelle):
        stelle = " ".join(stelle.split())
        funde.append((sicht.count("\n", 0, pos) + 1, regel, hinweis, stelle[:70]))

    for regel, hinweis, muster in MUSTER:
        for t in re.finditer(muster, sicht):
            kurz = t.end() - t.start() < 4
            a, b = (max(0, t.start() - 20), t.end() + 20) if kurz else t.span()
            melden(t.start(), regel, hinweis, text[a:b])

    kopf = ""
    for start, absatz, ist_kopf in absaetze(sicht):
        if ist_kopf:
            kopf = absatz
            continue
        fett = re.findall(r"\*\*[^*\n]+\*\*", absatz)
        if len(fett) > MAX_FETT:
            melden(start, "fett", f"{len(fett)} fette Stellen in einem Absatz", absatz)
        liste = list(saetze(absatz))
        for pos, satz in liste:
            woerter = len(re.findall(r"\w+", satz))
            if woerter > MAX_WOERTER and not satz.startswith("|"):
                melden(start + pos, "langer-satz", f"{woerter} Wörter, in mehrere Sätze teilen", satz)
        anfaenge = [" ".join(s.split()[:2]) for _, s in liste]
        for i in range(2, len(anfaenge)):
            if anfaenge[i] == anfaenge[i - 1] == anfaenge[i - 2] and (i == 2 or anfaenge[i - 3] != anfaenge[i]):
                melden(start + liste[i][0], "satzanfang", "drei Sätze beginnen gleich", liste[i][1])
        if kopf and liste:
            k = staemme(kopf)
            if len(k) >= 2 and k <= staemme(liste[0][1]):
                melden(start, "überschrift", "erster Satz wiederholt die Überschrift", liste[0][1])
        kopf = ""
    return sorted(funde)


def main(argumente):
    if not argumente or argumente[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argumente else 2
    gesamt = 0
    for name in argumente:
        try:
            if name == "-":
                text = sys.stdin.buffer.read().decode("utf-8")
            else:
                with open(name, encoding="utf-8") as datei:
                    text = datei.read()
        except (OSError, UnicodeDecodeError) as fehler:
            print(f"{name}: {fehler}", file=sys.stderr)
            return 2
        for zeile, regel, hinweis, stelle in pruefe(text):
            print(f"{name}:{zeile}: [{regel}] {hinweis}: {stelle}")
            gesamt += 1
    print(f"{gesamt} Fundstellen", file=sys.stderr)
    return 1 if gesamt else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
