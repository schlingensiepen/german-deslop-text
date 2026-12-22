# Mitmachen

Dieses Projekt liegt auf GitHub. Welcher Weg für Ihren Beitrag passt, hängt davon ab, wie fertig er ist.

## Issue: ein Wunsch oder ein Fehler

Ein Issue ist eine Meldung an das Projekt. Sie legen es im Reiter „Issues“ an. Öffnen Sie eines, wenn eine Regel fehlt, wenn eine Regel oder ein Beispiel nicht stimmt oder wenn das Prüfskript falsch meldet.

Beim Anlegen wählen Sie die Vorlage „Regel vorschlagen“ oder „Fehler melden“. Beide liegen im Ordner `.github/ISSUE_TEMPLATE`. Am meisten hilft ein echtes Textbeispiel. Entfernen Sie daraus vorher Namen und vertrauliche Angaben.

## Discussion: eine offene Frage

Die Discussions sind das Forum des Projekts. Dorthin gehört, was noch kein fertiger Wunsch ist, zum Beispiel eine Frage zu einer Regel, eine Erfahrung mit dem Skill oder ein Widerspruch. Auch Geschmacksfragen besprechen Sie am besten zuerst dort.

## Pull Request: ein fertiger Vorschlag

Mit einem Pull Request schlagen Sie eine Änderung an den Dateien selbst vor. Dafür gilt:

- Regeln ändern Sie nur in `docs/regeln.md`. Die Kopie im Ordner des Skills und die Prüfliste in `SKILL.md` entstehen daraus. Wer das Repo betreut, erzeugt sie neu. Sie ändern dort nichts.
- Jede Regel hat dieselbe Form: ein Absatz mit der Regel, dann „Warum“, „Nicht so“, „Eher so“ und wahlweise „Ausnahme“. Der erste Absatz erscheint auch in der Prüfliste und muss dort allein verständlich sein.
- Die Begründung nennt zuerst, was die Leser von der Regel haben.
- Das gute Beispiel enthält nur Angaben, die schon im schlechten stehen, und lässt keine Tatsache weg. Es verstößt gegen keine andere Regel.
- Beispiele stammen aus dem Alltag und sind in eigenen Worten geschrieben.
- Wenn Sie das Prüfskript ändern, ergänzen Sie einen Test.

Führen Sie vor dem Einreichen die Tests aus und lassen Sie das Prüfskript über die geänderten Texte laufen:

```sh
python3 -B -m unittest discover tests
python3 -B skills/german-deslop-text/scripts/pruefe_text.py docs/regeln.md
```

Die Regeln entstehen außerhalb dieses Repos. Wer das Repo betreut, übernimmt einen angenommenen Vorschlag zuerst dort und führt danach Ihren Pull Request zusammen. Ihr Beitrag bleibt so in der Historie sichtbar.

## Was eine gute Regel ausmacht

Eine gute Regel hilft Lesern beim Verstehen. Sie gilt für viele Sachtexte, also für Anleitungen, Berichte, Dokumentation und Lehrtexte, und lässt sich an einem Beispiel zeigen. Regeln, die nur dazu dienen, die Herkunft eines Texts zu erkennen oder zu verbergen, passen nicht hierher.

## Lizenz Ihrer Beiträge

Ihr Beitrag steht unter der Lizenz der Datei, die Sie ändern. Für Texte ist das CC BY 4.0, für das Prüfskript und die Tests die MIT-Lizenz. Reichen Sie nur ein, was Sie selbst geschrieben haben oder unter dieser Lizenz weitergeben dürfen.
