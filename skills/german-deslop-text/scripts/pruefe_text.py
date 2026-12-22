#!/usr/bin/env python3
"""Sucht in deutschen Sachtexten nach Mustern, die ein Programm sicher findet.

Aufruf:  python3 pruefe_text.py DATEI [DATEI ...]     oder  -  für die Standardeingabe

Der Text ist Markdown oder reiner Text. Das Skript meldet Fundstellen und ändert nichts. Ob eine Fundstelle ein Fehler ist,
entscheidet, wer den Text überarbeitet. Code, Zitatblöcke und Text in deutschen
Anführungszeichen gelten als wörtlich und werden übersprungen.

Rückgabewert: 0 keine Fundstelle, 1 Fundstellen, 2 Fehler beim Aufruf oder Lesen.

SPDX-License-Identifier: MIT
"""
import re
import sys


def bereich(von, bis):
    return chr(von) + "-" + chr(bis)


# Bildzeichen, Symbole und Pfeile. Haken, Sterne und Kästchen gelten als Schrift und fehlen hier.
BILD = (bereich(0x1F1E6, 0x1F1FF) + bereich(0x1F300, 0x1FAFF) + bereich(0x2600, 0x2604) + bereich(0x2607, 0x260F)
        + bereich(0x2614, 0x2665) + bereich(0x2667, 0x2712) + bereich(0x2728, 0x27BF) + bereich(0x23E9, 0x23FA)
        + bereich(0x2B05, 0x2B07) + bereich(0x231A, 0x231B) + "⭐⭕")
EMOJI = "[" + BILD + "][" + BILD + chr(0x200D) + chr(0xFE0F) + "]*"

ZEIT = r"(?:Mo|Di|Mi|Do|Fr|Sa|So|(?:Mon|Diens|Donners|Frei|Sams|Sonn)tag|Mittwoch|Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)"

MUSTER = [
    ("emoji", "Emoji entfernen", EMOJI + "|[" + "".join(map(chr, (0x25B6, 0x25C0, 0x2139, 0x203C, 0x2049))) + "]" + chr(0xFE0F) + "|[0-9#*]" + chr(0xFE0F) + "?" + chr(0x20E3)),
    ("gedankenstrich", "Punkt, Komma, Doppelpunkt oder Nebensatz statt Gedankenstrich",
     r"—|(?<=\s)–(?=[\s,.!?])|(?<=[^\W\d]) --? (?=[^\W\d])|(?<=[^\W\d])--(?=[^\W\d])"),
    ("semikolon", "Punkt oder Nebensatz statt Semikolon", r";"),
    ("anführungszeichen", "deutsche Anführungszeichen setzen: „…“", r'(?<!\d)"|”|(?<!\S)“(?=\w)'),
    ("chat-rest", "Rest aus dem Chat entfernen",
     r"\bGerne!|\b(?:Gerne|Natürlich|Klar|Selbstverständlich)[!.,] [Hh]ier (?:ist|sind|kommt)|\bGute Frage!"
     r"|\bHier ist (?:(?:deine?|Ihre?) (?:\w+e |\w+er )?(?:Text|Fassung|Entwurf|Übersicht|Version|Antwort|Liste|Zusammenfassung)|die (?:überarbeitete|gewünschte|angepasste)|der (?:überarbeitete|gewünschte|angepasste))\b"
     r"|[Ii]ch hoffe, [^.!?\n]{1,50} (?:hilft|helfen|gefällt|hilfreich)\b|[Ll]ass(?:en Sie)? (?:es )?mich wissen"
     r"|[Ss]tand meines Wissens|[Mm]öchte(?:st du|n Sie), dass ich|[Ww]enn (?:du möchtest|Sie möchten), kann ich"
     r"|\bSoll ich (?:dir|Ihnen|noch|auch|daraus)\b"),
    ("ankündigung", "mit der Aussage beginnen",
     r"[Ii]m Folgenden\b|[Nn]achfolgend (?:wird|werden)\b"
     r"|[Ii]n diesem (?:Abschnitt|Kapitel|Artikel|Dokument) (?:wird|werden|geht|erfahren|zeigen|erläutern)"
     r"|[Dd]ieser? (?:Abschnitt|Kapitel|Artikel) (?:erklärt|beschreibt|zeigt|erläutert|behandelt)\b"),
    ("floskel", "streichen oder durch die Aussage ersetzen",
     r"[Ee]s ist (?:grundsätzlich |stets |auch )?zu beachten|[Ee]s (?:gilt|ist) (?:zu betonen|hervorzuheben|festzuhalten)"
     r"|[Ee]s sei (?:darauf hingewiesen|angemerkt|erwähnt)|[Ii]m Rahmen de[rs] [^\W\d_]*(?:ung|tion|tät|projekts?)\b"
     r"|[Ii]n der heutigen (?:Zeit|Welt)|[Aa]bschließend lässt sich sagen|[Nn]icht zuletzt\b"
     r"|[Zz]usammenfassend (?:lässt sich|kann man)|[Ll]etztendlich\b"),
    ("bedeutung", "sagen, wofür es wichtig ist",
     r"von (?:zentraler|entscheidender|großer|hoher|besonderer) (?:Bedeutung|Wichtigkeit)"
     r"|spiel(?:t|en) (?:dabei |hier |auch )?eine (?:zentrale|wichtige|entscheidende|große|wesentliche) Rolle\b"
     r"|[Ee]s ist wichtig,? (?:zu|dass)\b"),
    ("gegensatz", "nur, wenn Leser das Verneinte wirklich annehmen",
     r"\b(?:[Nn]icht(?! nur\b| allein\b)|[Kk]eine?[nmrs]?)\b(?:(?!\n[ \t]*(?:\n|[-*+] |\d+[.)] |#))[^.!?:]){1,120}? sondern\b"
     r"|(?<=[.!?] )Sondern\b"),
    ("nominalstil", "Verb statt Substantiv",
     r"\berfolg(?:t|en|te|ten)\b|\bDurchführung (?:der|des|einer|eines|von)\b"
     r"|\bzu[rm] (?:Anwendung|Durchführung|Einsatz) (?:komm|bring|gelang)\w*"),
    ("absicherung", "eine Einschränkung genügt",
     r"\bk(?:ann|önnen|önnte|önnten)\b[^.,!?\n]{0,30}\b(?:möglicherweise|eventuell|unter Umständen|vielleicht)\b"
     r"|\b(?:möglicherweise|eventuell|unter Umständen|gegebenenfalls|vielleicht)\b[^.!?\n]{0,30}\b(?:möglicherweise|eventuell|unter Umständen|gegebenenfalls|vielleicht)\b"),
]

# Ein Satz, der über die Überschrift nur sagt, dass sie wichtig ist
LEER = r"\b(?:ist|sind|gehör\w+|spiel\w+)\b.*\b(?:wichtig\w*|zentral\w*|Teil|Thema|Bestandteil|Rolle)\b"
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
        (r"(?<!`)(`+)(?!`)[^\n]*?[^`\n]\1(?!`)", 0),
        (r"^[ \t]*>.*$", re.M),
        (r"(?<=\])\((?:[^()\s]|\([^()\s]*\))*(?:\s\"[^\"]*\")?\)", 0),
        (r"https?://\S+", 0),
        (r"^[ \t]*\[(?:[^\]\n])+\]:[ \t].*$", re.M),
        (r"&#?\w+;", 0),
        (r"</?[A-Za-z][\w:-]*(?:\s+[A-Za-z_:][\w:.-]*(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s\"'<>]+))?)*\s*/?>", 0),
        (r"(?<=„)[^„“”\"]*(?=“)", 0),
    ):
        text = re.sub(muster, leer, text, flags=flags)
    zeilen, davor, liste = text.split("\n"), "", False
    for i, zeile in enumerate(zeilen):
        if re.match(r"\s*(?:[-*+]|\d+[.)])\s", zeile):
            liste = True
        elif zeile.strip() and not zeile.startswith((" ", "\t")):
            liste = False
        if zeile.startswith(("    ", "\t")) and not liste and (not davor.strip() or davor.startswith(("    ", "\t"))):
            zeilen[i] = " " * len(zeile)  # eingerückter Code
        davor = zeile
    return "\n".join(zeilen)


def erlaubter_strich(text, t):
    """Bis-Strich mit Leerzeichen, leere Tabellenzelle oder Überschrift."""
    if "–" not in t.group(0) and " - " not in t.group(0):
        return False
    anfang = text.rfind("\n", 0, t.start()) + 1
    davor, danach = text[anfang:t.start()].rstrip(), text[t.end():].split("\n", 1)[0].lstrip()
    return bool(davor.startswith("#")
                or re.search(r"\|$", davor) and danach.startswith("|")
                or re.search(r"\d(?: Uhr| €| %)?$", davor) and re.match(r"\d", danach)
                or re.search(r"\b" + ZEIT + r"\.?(?: \d{4})?$", davor) and re.match(r"(?:\d{1,2}\. ?)?" + ZEIT + r"\b", danach))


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


ABKUERZUNG = "".join(r"(?<!\b" + a + r"\.)" for a in
                     ("z", "B", "d", "h", "u", "a", "bzw", "ca", "Nr", "ggf", "inkl", "vgl", "Dr", "Prof", "Abs",
                      "Art", "evtl", "exkl", "St", "Tel", "Abb", "Tab", "Kap", "S", "Bd"))


ORDNUNG = r"\b(?:[Ii]m|[Aa]m|[Dd]er|[Dd]ie|[Dd]as|[Dd]em|[Dd]en|[Dd]es|[Zz]um|[Zz]ur|[Vv]om|[Bb]eim|[Ii]ns) \d{1,2}\.$"


def saetze(absatz):
    pos = 0
    for ende in list(re.finditer(ABKUERZUNG + r"(?:(?<=[.!?])|(?<=[.!?]“)|(?<=[.!?]\)))\**\s+(?![a-zäöü])", absatz)) + [None]:
        davor = absatz[pos:ende.start()] if ende else ""
        if re.search(r"\b\d{1,2}\.$", davor) and (re.match(ZEIT + r"\b", absatz[ende.end():]) or re.search(ORDNUNG, davor)):
            continue  # „3. Mai“ oder „im 19. Jahrhundert“
        stueck = absatz[pos:ende.start() if ende else len(absatz)]
        if stueck.strip():
            yield pos + len(stueck) - len(stueck.lstrip()), stueck.strip()
        if ende:
            pos = ende.end()


def hauptwoerter(text):
    return [w.lower() for w in re.findall(r"[^\W\d_]{5,}", text)]


def gleiches_wort(a, b):
    """Gleich bis auf eine kurze Endung, etwa Buch und Buches."""
    kurz, lang = sorted((a, b), key=len)
    return lang.startswith(kurz) and len(lang) - len(kurz) < 3


def anfang(satz):
    """Erstes Wort, bei Artikeln die ersten zwei."""
    worte = satz.split()
    return " ".join(worte[:2] if worte[0] in ("Der", "Die", "Das", "Ein", "Eine") else worte[:1])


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
            if regel == "gedankenstrich" and erlaubter_strich(sicht, t):
                continue
            kurz = t.end() - t.start() < 4
            a, b = (max(0, t.start() - 20), t.end() + 20) if kurz else t.span()
            melden(t.start(), regel, hinweis, text[a:b])

    kopf = ""
    for start, absatz, ist_kopf in absaetze(sicht):
        if ist_kopf:
            kopf = absatz
            continue
        fett = re.findall(r"\*\*[^*\n]+\*\*|\b__[^_\n]+__\b", absatz)
        if len(fett) > MAX_FETT and not absatz.lstrip().startswith("|"):
            melden(start, "fett", f"{len(fett)} fette Stellen in einem Absatz", absatz)
        liste = list(saetze(absatz))
        for pos, satz in liste:
            woerter = len(re.findall(r"\w+(?:[-./]\w+)*", satz))
            if woerter > MAX_WOERTER and not satz.startswith("|"):
                melden(start + pos, "langer-satz", f"{woerter} Wörter, in mehrere Sätze teilen", satz)
        anfaenge = [anfang(text[start + pos:start + pos + len(s)]) for pos, s in liste]
        for i in range(2, len(anfaenge)):
            if anfaenge[i] == anfaenge[i - 1] == anfaenge[i - 2] and (i == 2 or anfaenge[i - 3] != anfaenge[i]):
                melden(start + liste[i][0], "satzanfang", "drei Sätze beginnen gleich", text[start + liste[i][0]:][:len(liste[i][1])])
        if kopf and liste:
            k, s = hauptwoerter(kopf), hauptwoerter(liste[0][1])
            if (k and len(s) >= len(k) and all(map(gleiches_wort, k, s))
                    and re.match(r"(?:(?:Der|Die|Das|Eine?)\s+)?" + s[0], liste[0][1], re.I)
                    and re.search(LEER if len(k) == 1 else r"\b(?:ist|sind|gehör\w+|spiel\w+|dien\w+)\b", liste[0][1])):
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
                text = sys.stdin.buffer.read().decode("utf-8-sig")
            else:
                with open(name, encoding="utf-8-sig") as datei:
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
