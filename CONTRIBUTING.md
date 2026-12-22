# Mitmachen

Sie können an den Regeln mitarbeiten oder am Prüfskript. Für beides gibt es einen eigenen Abschnitt. Haben Sie eine Frage oder möchten Sie von Ihren Erfahrungen berichten, lesen Sie bei [Fragen, Anregungen und Erfahrungen](#fragen-anregungen-und-erfahrungen) weiter.

Zum Lesen brauchen Sie keine Anmeldung, zum Schreiben ein kostenloses Konto bei GitHub. Alle Beiträge sind öffentlich. Entfernen Sie deshalb Namen und vertrauliche Angaben aus Ihren Beispielen.

## Regeln vorschlagen und verbessern

Eine gute Regel hilft Lesern beim Verstehen. Sie gilt für viele Sachtexte, also für Anleitungen, Berichte, Dokumentation und Lehrtexte, und lässt sich an einem Beispiel zeigen. Regeln, die nur dazu dienen, die Herkunft eines Texts zu erkennen oder zu verbergen, passen nicht hierher.

### Eine Regel beschreiben

Sie müssen die Regel nicht fertig formulieren. Es genügt, wenn Sie beschreiben, was Sie stört. GitHub nennt so eine Meldung „Issue“.

- **[Regel vorschlagen](https://github.com/schlingensiepen/german-deslop-text/issues/new?template=regel-vorschlagen.md):** Es öffnet sich ein Textfeld mit kurzen Fragen. Sie beschreiben, welches Muster Sie stört und warum es das Lesen erschwert. Dazu kommen ein Beispiel und Ihr Vorschlag, wie es klarer wäre. Was Sie nicht wissen, lassen Sie offen.
- **[Fehler in einer Regel melden](https://github.com/schlingensiepen/german-deslop-text/issues/new?template=fehler-melden.md):** Auch hier stehen die Fragen schon im Textfeld. Sie nennen die Regel oder das Beispiel und schreiben, was daran nicht stimmt.
- **[Alle Meldungen ansehen](https://github.com/schlingensiepen/german-deslop-text/issues):** Hier sehen Sie, was andere schon geschrieben haben. Gibt es Ihr Thema bereits, schreiben Sie einfach einen Kommentar dazu.

### Eine Regel selbst schreiben

Sie können den Text der Regeln auch direkt im Browser ändern. GitHub nennt so einen fertigen Vorschlag „Pull Request“.

- **[docs/regeln.md bearbeiten](https://github.com/schlingensiepen/german-deslop-text/edit/main/docs/regeln.md):** Die Datei mit allen Regeln öffnet sich zum Bearbeiten. GitHub legt dafür eine Kopie in Ihrem Konto an, das Original bleibt unverändert. Nach dem Speichern führt GitHub Sie zum Pull Request. Dort schreiben Sie kurz, was Sie geändert haben und warum.

Damit Ihre Regel zu den übrigen passt, beachten Sie bitte:

- Jede Regel hat dieselbe Form: ein Absatz mit der Regel, dann „Warum“, „Nicht so“, „Eher so“ und wahlweise „Ausnahme“. Der erste Absatz erscheint auch in der Prüfliste des Skills und muss dort allein verständlich sein.
- Die Begründung nennt zuerst, was die Leser von der Regel haben.
- Das gute Beispiel enthält nur Angaben, die schon im schlechten stehen, und lässt keine Tatsache weg. Es verstößt gegen keine andere Regel.
- Beispiele stammen aus dem Alltag und sind in eigenen Worten geschrieben.

Ändern Sie bitte nur `docs/regeln.md`. Die Kopie im Ordner des Skills und die Prüfliste in `SKILL.md` erzeuge ich daraus neu. Änderungen dort machen es für mich aufwendiger. Gefällt Ihnen etwas an der Umsetzung in `SKILL.md` nicht, schreiben Sie mir gern ein [Issue](https://github.com/schlingensiepen/german-deslop-text/issues/new?template=fehler-melden.md) dazu.

Ich sehe mir Ihren Vorschlag an und antworte Ihnen dort. Die Regeln entstehen außerhalb dieses Repos. Passt Ihr Vorschlag, übernehme ich ihn zuerst dort und führe danach Ihren Pull Request zusammen. Ihr Beitrag bleibt so in der Historie sichtbar.

## Das Prüfskript verbessern

Das Prüfskript sucht in Texten nach Mustern, die ein Programm sicher erkennt. Es liegt in `skills/german-deslop-text/scripts/pruefe_text.py`.

### Einen Fehler im Skript melden

Dafür müssen Sie nicht programmieren können. Besonders hilfreich sind Sätze, die das Skript zu Unrecht meldet oder die es übersieht.

- **[Fehler melden](https://github.com/schlingensiepen/german-deslop-text/issues/new?template=fehler-melden.md):** Im Textfeld stehen kurze Fragen. Fügen Sie den Satz ein und schreiben Sie, was das Skript gemeldet hat und was Sie erwartet haben.

### Das Skript selbst ändern

Bitte achten Sie auf diese Punkte:

- Ergänzen Sie in `tests/test_pruefe_text.py` einen Test, der Ihre Änderung zeigt.
- Das Skript läuft ab Python 3.8 und braucht keine weiteren Pakete. Das soll so bleiben.
- Das Skript meldet nur Fundstellen und ändert keine Texte.

**Am besten auf Ihrem Rechner:** Legen Sie über [Fork](https://github.com/schlingensiepen/german-deslop-text/fork) eine Kopie des Projekts in Ihrem Konto an und laden Sie diese herunter. Ändern Sie dort das Skript und den Test. Lassen Sie danach die Tests laufen und prüfen Sie, ob das Skript in den Regeln nichts Falsches meldet:

```sh
python3 -B -m unittest discover tests
python3 -B skills/german-deslop-text/scripts/pruefe_text.py docs/regeln.md
```

Schicken Sie mir die Änderung dann als Pull Request.

**Zur Not im Browser:** Das geht ohne Installation. GitHub führt die Tests aus, sobald der Pull Request angelegt ist.

1. Öffnen Sie [das Prüfskript zum Bearbeiten](https://github.com/schlingensiepen/german-deslop-text/edit/main/skills/german-deslop-text/scripts/pruefe_text.py). GitHub legt dafür eine Kopie in Ihrem Konto an. Speichern Sie Ihre Änderung und legen Sie den Pull Request an.
2. Öffnen Sie im Pull Request oben den Link zu Ihrem Zweig. Er heißt meist `patch-1`. Sie sind jetzt in Ihrer Kopie.
3. Öffnen Sie dort `tests/test_pruefe_text.py`, ergänzen Sie den Test und speichern Sie in denselben Zweig. Der Pull Request übernimmt die Änderung von selbst.
4. Sehen Sie unten im Pull Request nach dem Ergebnis der Tests. Ein grüner Haken heißt, dass alles passt. Bei einem ersten Beitrag muss ich den Lauf eventuell erst freigeben.

Ein Beispiel für einen ganzen Text liegt in [tests/beispiele](tests/beispiele): die Kartoffelernte in einer schlechten und einer guten Fassung. Welche Fehler das Skript in der schlechten finden muss, steht in `tests/test_pruefe_text.py`.

Wissen Sie nicht, wie der Test aussehen muss? Dann schreiben Sie nur den Satz dazu, den das Skript melden oder nicht melden soll. Den Test ergänze ich.

## Fragen, Anregungen und Erfahrungen

Für alles, was noch kein fertiger Vorschlag ist, gibt es das Forum des Projekts. GitHub nennt es „Discussions“. Auch Widerspruch und Geschmacksfragen sind dort richtig.

- **[Anregung schreiben](https://github.com/schlingensiepen/german-deslop-text/discussions/new?category=ideas):** Sie beginnen ein neues Gespräch mit einem Titel und einem freien Text. Die Idee darf unfertig sein, andere können darauf antworten.
- **[Erfahrung mit dem Skill berichten](https://github.com/schlingensiepen/german-deslop-text/discussions/4):** Der Link führt zu einem laufenden Gespräch. Schreiben Sie unten einen Kommentar: Womit arbeiten Sie, was hat gut funktioniert und was nicht?
- **[Frage stellen](https://github.com/schlingensiepen/german-deslop-text/discussions/new?category=q-a):** Hier fragen Sie, wenn Ihnen eine Regel oder der Skill unklar ist. Die hilfreichste Antwort lässt sich markieren, damit andere sie schnell finden.
- **[Alle Diskussionen ansehen](https://github.com/schlingensiepen/german-deslop-text/discussions):** Hier lesen Sie mit und antworten, wo Sie etwas beitragen möchten.

## Lizenz Ihrer Beiträge

Ihr Beitrag steht unter der Lizenz der Datei, die Sie ändern. Für Texte ist das CC BY 4.0, für das Prüfskript und die Tests die MIT-Lizenz. Schicken Sie mir nur Texte und Code, die Sie selbst geschrieben haben oder unter dieser Lizenz weitergeben dürfen.
