"""Prüft das Skript und die Beispiele in docs/regeln.md. SPDX-License-Identifier: MIT"""
import importlib.util
import pathlib
import re
import subprocess
import sys
import unittest

WURZEL = pathlib.Path(__file__).resolve().parent.parent
SKRIPT = WURZEL / "skills" / "german-deslop-text" / "scripts" / "pruefe_text.py"
spec = importlib.util.spec_from_file_location("pruefe_text", SKRIPT)
modul = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(modul)


def regeln(text):
    return [f[1] for f in modul.pruefe(text)]


def beispiele():
    text = (WURZEL / "docs" / "regeln.md").read_text(encoding="utf-8")
    for teil in re.split(r"^### ", text, flags=re.M)[1:]:
        titel = teil.split("\n", 1)[0]
        nicht, eher = (re.search(r"\*\*" + label + r":\*\*\n\n((?:>.*\n?)+)", teil)
                       for label in ("Nicht so", "Eher so"))
        yield (titel, *(re.sub(r"^> ?", "", b[1], flags=re.M) for b in (nicht, eher)))


FAELLE = {
    "emoji": "Fertig ✅",
    "gedankenstrich": "Das Licht geht aus – das spart Strom.",
    "semikolon": "Der Antrag liegt vor; die Prüfung läuft.",
    "anführungszeichen": 'Klicken Sie auf "Weiter.',
    "chat-rest": "Ich hoffe, das hilft.",
    "ankündigung": "Im Folgenden geht es um Kabel.",
    "floskel": "Es ist zu beachten, dass Regen fällt.",
    "bedeutung": "Ordnung ist von zentraler Bedeutung.",
    "gegensatz": "Das ist kein Zufall, sondern Absicht.",
    "nominalstil": "Die Lieferung erfolgt am Montag.",
    "absicherung": "Das kann möglicherweise helfen.",
    "langer-satz": "Der Hund " + "läuft schnell " * 16 + "nach Hause.",
    "fett": "**Eins** und **zwei** und **drei**.",
    "satzanfang": "Das Rad rollt. Das Rad quietscht. Das Rad bremst.",
    "überschrift": "# Rückgabe von Büchern\n\nDie Rückgabe von Büchern ist einfach.",
}

ERWARTET = {
    "Das Semikolon bleibt die Ausnahme": "semikolon",
    "„Wichtig“ braucht ein Wofür": "bedeutung",
    "Keine Füllwörter und Floskeln": "floskel",
    "Den Inhalt nicht ankündigen": "ankündigung",
    "Nichts abwehren, was niemand behauptet hat": "gegensatz",
    "Keine Reste aus dem Chat": "chat-rest",
    "Gleiche Satzanfänge nur mit Absicht": "satzanfang",
    "Kein Gedankenstrich im Fließtext": "gedankenstrich",
    "Deutsche Anführungszeichen": "anführungszeichen",
    "Keine Emojis": "emoji",
    "Verben statt Substantive": "nominalstil",
    "Eine Einschränkung genügt": "absicherung",
    "Der letzte Satz wiederholt nicht": "floskel",
    "Fett bleibt sparsam": "fett",
}


class Skript(unittest.TestCase):
    def test_jede_pruefung_schlaegt_an(self):
        for regel, text in FAELLE.items():
            with self.subTest(regel):
                self.assertEqual(regeln(text), [regel])
        self.assertEqual({m[0] for m in modul.MUSTER} - set(FAELLE), set())

    def test_woertliches_wird_uebersprungen(self):
        for text in ("```\na; b — c\n```", "Der Befehl `a; b` läuft.", "> Alt; und – neu",
                     "Er sagte: „Es regnet; wir gehen.“", "---\nname: a; b\n---\nText.",
                     "Siehe https://example.org/a;b dort.", "<!-- a; b -->"):
            with self.subTest(text):
                self.assertEqual(regeln(text), [])

    def test_kein_fehlalarm(self):
        for text in ("Geöffnet ist 9–12 Uhr.", "Geöffnet ist 9 – 12 Uhr.", "Ein- und Ausgang sind offen.",
                     "Das kostet z. B. 5 Euro.", "- erster Punkt\n- zweiter Punkt", "„Hallo“, sagte sie.",
                     "Berlin–Hamburg dauert lange.", "Offen ist Mo – Fr.", "Offen ist Montag - Freitag.", "| A | – |",
                     "# Teil 1 – Einführung", "A &quot;B&quot; &auml; &#8211;", "Der Schirm misst 5\" quer.",
                     "Das gilt nicht nur für Mieter, sondern auch für Gäste.", "Alles erledigt ✓",
                     "Text.\n\n    a; b\n", "- Das geht nicht\n- Anderes geht\n\nWir prüfen, sondern gehen.",
                     "Geöffnet ist von 9 Uhr – 12 Uhr.", "| **A** | **B** | **C** |\n|---|---|---|",
                     "Im Rahmen der Tür steht ein Kind.", "Sie spielte die große Rolle im Film.",
                     "# Kündigung\n\nDie Kündigung muss schriftlich vorliegen.", "Drücken Sie ▶ zum Starten.",
                     "# Verträge kündigen\n\nVerträge kündigen Sie mit einer Frist von drei Monaten.",
                     "„Alpha“ prüft. „Beta“ speichert. „Gamma“ sendet.", "Der „Alpha“ läuft. Der „Beta“ steht. Der „Gamma“ ruht.",
                     "Vom 1. Mai – 3. Juni bleibt das Büro zu.", "Hier ist Ihre Rechnung.", '[1]: https://example.org "Titel"',
                     '<img\n src="bild.png">', "Das Programm kann die Datei gegebenenfalls neu anlegen.",
                     "Wer Zeit hat, kann bleiben, und eventuell hilft jemand mit.",
                     "Es waren 18. Am Tag darauf " + "kam noch " * 13 + "Regen.", "Die E-Mail-Adresse " * 12 + "fehlt.",
                     "# Kosten\n\nKostenlos ist der Eintritt.", "# Preise\n\nPreisgünstig ist das nicht.",
                     "# Rückgabe\n\nFür die Rückgabe gilt eine Frist.",
                     "Der Bau begann im Jahr 2018. " + "Danach " + "ging es schnell " * 9 + "voran."):
            with self.subTest(text):
                self.assertEqual(regeln(text), [])

    def test_weitere_chat_reste(self):
        for text in ("Ich hoffe, diese Übersicht hilft Ihnen weiter!", "Soll ich noch eine Kurzfassung erstellen?",
                     "Möchten Sie, dass ich den Text kürze?", "Ich hoffe, das ist hilfreich."):
            with self.subTest(text):
                self.assertEqual(regeln(text), ["chat-rest"])

    def test_fruehere_luecken(self):
        for text, regel in (("Natürlich! Hier ist der Text.", "chat-rest"), ("Es regnet. Es schneit. Es stürmt.", "satzanfang"),
                            ("# Datensicherung\n\nDie Datensicherung ist ein Teil der Arbeit.", "überschrift"),
                            ("Nicht die Technik entscheidet. Sondern der Mensch.", "gegensatz"), ("Es klappt--das hilft.", "gedankenstrich"),
                            ("Der Bau begann 2018. Der Bau lief bis 2020. Der Bau endete dann.", "satzanfang"),
                            ("Er nahm ggf. " + "noch ein Brot " * 10 + "mit.", "langer-satz"), ("Los ⏰", "emoji"), ("Gilt x<y, dann weiter.\nDas ist gut; sehr sogar.\nDer Pfad führt -> dort.", "semikolon"),
                            ("Im 19. Jahrhundert " + "noch ein Mal " * 10 + "gut.", "langer-satz"), ("Info " + chr(0x2139) + chr(0xFE0F), "emoji"), ("Das klappt –!", "gedankenstrich"),
                            ("Die Prüfung erfolgt durch das Amt.", "nominalstil"), ("Die Prüfung erfolgte im März.", "nominalstil"),
                            ("__Eins__ und __zwei__ und __drei__.", "fett"), ("Hier ist Ihre neue Fassung.", "chat-rest"),
                            ("Das zeigt Abb. 3 " + "noch ein Mal " * 10 + "gut.", "langer-satz"), ("Heute hilft uns Dr. Meier " + "noch ein Mal " * 10 + "aus.", "langer-satz"),
                            ("Am 3. Mai kommt z. B. Besuch " + "noch ein Mal " * 10 + "her.", "langer-satz"), ("Schritt 1" + chr(0xFE0F) + chr(0x20E3) + " folgt.", "emoji")):
            with self.subTest(text):
                self.assertEqual(regeln(text), [regel])

    def test_bom(self):
        lauf = subprocess.run([sys.executable, SKRIPT, "-"], input="---\na: b; c\n---\nText.".encode("utf-8-sig"), capture_output=True)
        self.assertEqual(lauf.returncode, 0)

    def test_zeilennummer(self):
        self.assertEqual(modul.pruefe("Eins.\n\nZwei; drei.")[0][0], 3)

    def test_rueckgabewerte(self):
        def lauf(eingabe, *arg):
            return subprocess.run([sys.executable, SKRIPT, *arg], input=eingabe, capture_output=True).returncode
        self.assertEqual(lauf("Gut.".encode(), "-"), 0)
        self.assertEqual(lauf("a; b".encode(), "-"), 1)
        self.assertEqual(lauf(b"", "gibt-es-nicht.md"), 2)


# Welche Fehler das Skript in tests/beispiele/kartoffelernte-schlecht.md finden muss: Zeile und Regel
KARTOFFELN = [
    (1, "emoji"),
    (3, "ankündigung"), (3, "überschrift"),
    (5, "floskel"), (5, "gedankenstrich"), (5, "nominalstil"), (5, "semikolon"),
    (7, "anführungszeichen"), (7, "anführungszeichen"), (7, "bedeutung"),
    (9, "langer-satz"),
    (11, "absicherung"), (11, "gegensatz"),
    (13, "satzanfang"),
    (15, "fett"),
    (17, "chat-rest"),
]


class Kartoffelernte(unittest.TestCase):
    def lesen(self, name):
        return (WURZEL / "tests" / "beispiele" / name).read_text(encoding="utf-8")

    def test_schlechter_text(self):
        funde = [(f[0], f[1]) for f in modul.pruefe(self.lesen("kartoffelernte-schlecht.md"))]
        self.assertEqual(sorted(funde), KARTOFFELN)
        self.assertEqual({regel for _, regel in KARTOFFELN}, set(FAELLE), "jede Prüfung kommt vor")

    def test_guter_text(self):
        self.assertEqual(modul.pruefe(self.lesen("kartoffelernte-gut.md")), [])


class Beispiele(unittest.TestCase):
    def test_gute_beispiele_ohne_fund(self):
        for titel, _, eher in beispiele():
            with self.subTest(titel):
                self.assertEqual(modul.pruefe(eher), [])

    def test_schlechte_beispiele_werden_gefunden(self):
        gesehen = {t: regeln(n) for t, n, _ in beispiele()}
        for titel, regel in ERWARTET.items():
            with self.subTest(titel):
                self.assertIn(regel, gesehen[titel])


if __name__ == "__main__":
    unittest.main()
