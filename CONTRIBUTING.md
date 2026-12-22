# Mitmachen

Dieses Projekt liegt auf GitHub. Welcher Weg für Ihren Beitrag passt, hängt davon ab, wie fertig er ist.

## Issue: ein Wunsch oder ein Fehler

Ein Issue ist eine Meldung an das Projekt. Öffnen Sie eines, wenn eine Regel fehlt, wenn eine Regel oder ein Beispiel nicht stimmt oder wenn das Prüfskript falsch meldet.

- **[Regel vorschlagen](https://github.com/schlingensiepen/german-deslop-text/issues/new?template=regel-vorschlagen.md):** Es öffnet sich ein Textfeld mit kurzen Fragen. Sie beschreiben, welches Muster Sie stört und warum es das Lesen erschwert. Dazu kommen ein Beispiel und Ihr Vorschlag, wie es klarer wäre. Was Sie nicht wissen, lassen Sie offen.
- **[Fehler melden](https://github.com/schlingensiepen/german-deslop-text/issues/new?template=fehler-melden.md):** Auch hier stehen die Fragen schon im Textfeld. Sie nennen die Stelle und schreiben, was passiert ist und was Sie erwartet haben. Geht es um den Skill, nennen Sie bitte auch den Agenten und das Modell.
- **[Alle Issues ansehen](https://github.com/schlingensiepen/german-deslop-text/issues):** Hier sehen Sie, was andere schon gemeldet haben. Gibt es Ihr Thema bereits, schreiben Sie einfach einen Kommentar dazu.

Zum Lesen brauchen Sie keine Anmeldung, zum Schreiben ein kostenloses Konto bei GitHub. Ihr Beitrag ist öffentlich. Am meisten hilft ein echtes Textbeispiel. Entfernen Sie daraus vorher Namen und vertrauliche Angaben.

## Discussion: eine offene Frage

Die Discussions sind das Forum des Projekts. Dorthin gehört, was noch kein fertiger Wunsch ist, zum Beispiel eine Frage zu einer Regel, eine Erfahrung mit dem Skill oder ein Widerspruch. Auch Geschmacksfragen besprechen Sie am besten zuerst dort.

- **[Anregung schreiben](https://github.com/schlingensiepen/german-deslop-text/discussions/new?category=ideas):** Sie beginnen ein neues Gespräch mit einem Titel und einem freien Text. Die Idee darf unfertig sein, andere können darauf antworten.
- **[Erfahrung mit dem Skill berichten](https://github.com/schlingensiepen/german-deslop-text/discussions/4):** Der Link führt zu einem laufenden Gespräch. Schreiben Sie unten einen Kommentar: Womit arbeiten Sie, was hat gut funktioniert und was nicht?
- **[Frage stellen](https://github.com/schlingensiepen/german-deslop-text/discussions/new?category=q-a):** Hier fragen Sie, wenn Ihnen eine Regel oder der Skill unklar ist. Die hilfreichste Antwort lässt sich markieren, damit andere sie schnell finden.
- **[Alle Diskussionen ansehen](https://github.com/schlingensiepen/german-deslop-text/discussions):** Hier lesen Sie mit und antworten, wo Sie etwas beitragen möchten.

## Pull Request: ein fertiger Vorschlag

Mit einem Pull Request schlagen Sie eine Änderung an den Dateien selbst vor. Am einfachsten geht das direkt im Browser:

- **[docs/regeln.md bearbeiten](https://github.com/schlingensiepen/german-deslop-text/edit/main/docs/regeln.md):** Die Datei mit allen Regeln öffnet sich zum Bearbeiten. GitHub legt dafür eine Kopie in Ihrem Konto an, das Original bleibt unverändert. Nach dem Speichern führt GitHub Sie zum Pull Request. Dort schreiben Sie kurz, was Sie geändert haben und warum.

Ich sehe mir den Vorschlag an und antworte Ihnen dort. Damit er zu den übrigen Regeln passt, gilt:

- Regeln ändern Sie nur in `docs/regeln.md`. Die Kopie im Ordner des Skills und die Prüfliste in `SKILL.md` entstehen daraus. Ich erzeuge sie neu. Bitte ändern dort nichts, sonst wird es für mich aufwendiger, sollte Ihnen etwas an der Umsetzung in `SKILL.md` schreiben Sie mir gerne einen Issue dazu.
- Jede Regel hat dieselbe Form: ein Absatz mit der Regel, dann „Warum“, „Nicht so“, „Eher so“ und wahlweise „Ausnahme“. Der erste Absatz erscheint auch in der Prüfliste und muss dort allein verständlich sein.
- Die Begründung nennt zuerst, was die Leser von der Regel haben.
- Das gute Beispiel enthält nur Angaben, die schon im schlechten stehen, und lässt keine Tatsache weg. Es verstößt gegen keine andere Regel.
- Beispiele stammen aus dem Alltag und sind in eigenen Worten geschrieben.
- Wenn Sie das Prüfskript ändern, ergänzen Sie bitte auch einen Test.

Lassen Sie vorher bitte die Tests und das Prüfskript laufen:

```sh
python3 -B -m unittest discover tests
python3 -B skills/german-deslop-text/scripts/pruefe_text.py docs/regeln.md
```

Die Regeln entstehen außerhalb dieses Repos. Passt Ihr Vorschlag, übernehme ich ihn zuerst dort und führe danach Ihren Pull Request zusammen. Ihr Beitrag bleibt so in der Historie sichtbar.

## Was eine gute Regel ausmacht

Eine gute Regel hilft Lesern beim Verstehen. Sie gilt für viele Sachtexte, also für Anleitungen, Berichte, Dokumentation und Lehrtexte, und lässt sich an einem Beispiel zeigen. Regeln, die nur dazu dienen, die Herkunft eines Texts zu erkennen oder zu verbergen, passen nicht hierher.

## Lizenz Ihrer Beiträge

Ihr Beitrag steht unter der Lizenz der Datei, die Sie ändern. Für Texte ist das CC BY 4.0, für das Prüfskript und die Tests die MIT-Lizenz. Schicken Sie mir nur Texte und Code, die Sie selbst geschrieben haben oder unter dieser Lizenz weitergeben dürfen.
