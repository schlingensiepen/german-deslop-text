---
name: german-deslop-text
description: Hilft beim Schreiben und Überarbeiten klarer deutscher Sachtexte, etwa Anleitungen, Berichte, Dokumentation und Lehrtexte. Verwenden, wenn ein deutscher Sachtext entsteht oder geprüft wird, wenn ein Text schwer verständlich ist oder wenn er typische Muster von Sprachmodellen enthält. Nicht für Literatur und Werbung.
license: Texte CC BY 4.0, Skript MIT (scripts/LICENSE)
---

# Klare deutsche Sachtexte

Das Ziel ist ein Text, den man beim ersten Lesen versteht und der sagt, was gemeint ist.

## Beim Schreiben

1. Klären Sie, wer den Text liest und was die Leser danach wissen oder tun sollen. Fehlt diese Angabe und lässt sie sich nicht erschließen, fragen Sie nach.
2. Lesen Sie die Prüfliste, bevor Sie schreiben. Beispiele und Ausnahmen zu jeder Regel stehen in [references/regeln.md](references/regeln.md).
3. Schreiben Sie den Text und gehen Sie ihn danach mit der Prüfliste durch.

## Beim Überarbeiten

1. Lesen Sie den ganzen Text, bevor Sie etwas ändern. Klären Sie, wer ihn liest und wozu. Müssen Sie das annehmen, nennen Sie Ihre Annahme am Ende.
2. Lesen Sie [references/regeln.md](references/regeln.md).
3. Lassen Sie das Prüfskript laufen, wenn Sie Programme ausführen dürfen. Ersetzen Sie `SKILL_ORDNER` durch den Pfad des Ordners, in dem diese Datei liegt:

   ```sh
   python3 SKILL_ORDNER/scripts/pruefe_text.py DATEI
   ```

   Das Skript braucht Python ab Version 3.8 und keine weiteren Pakete. Es meldet Fundstellen und ändert nichts. Der Rückgabewert 1 bedeutet, dass es Fundstellen gibt. Entscheiden Sie bei jeder Fundstelle selbst, ob sie ein Fehler ist.
4. Gehen Sie den Text mit der Prüfliste durch. Das Skript findet nur einen kleinen Teil der Muster.
5. Ändern Sie nur die Form. Behalten Sie jede Tatsache und jede Einschränkung, auch Zahlen, die zur Sache gehören. Lassen Sie Zitate und Code unverändert. Lob ohne nachprüfbare Angabe ist keine Tatsache und darf entfallen. Nennen Sie am Ende, was Sie gestrichen haben.
6. Fehlt eine Angabe, erfinden Sie keine. Lassen Sie die Stelle im Text stehen, auch wenn sie dann noch gegen eine Regel verstößt. Zitieren Sie die Stelle in Ihren offenen Fragen. Das gilt auch, wenn der Text kein Problem nennt, das er löst.
7. Geben Sie zuerst den überarbeiteten Text aus. Danach folgen getrennt Ihre Annahmen, die Streichungen und die offenen Fragen.

Vorgaben des Auftraggebers gehen diesen Regeln vor, zum Beispiel ein Hausstil oder eine festgelegte Anrede.

## Prüfliste

<!-- prüfliste:anfang -->

**Klar sagen, was gemeint ist**

- Ein Gedanke je Satz: Jeder Hauptsatz kann für sich allein stehen. Gehören zwei Sachverhalte zusammen, zeigt ein Nebensatz mit „weil“, „damit“ oder „sodass“ den Zusammenhang.
- Das Semikolon bleibt die Ausnahme: Zwischen zwei Hauptsätzen steht ein Punkt. Hängen sie zusammen, wird einer davon zum Nebensatz.
- Man erkennt, wer handelt: Leser wissen bei jeder Handlung, wer sie ausführt. Das Passiv steht nur, wenn der Handelnde keine Rolle spielt oder bewusst ungenannt bleibt.
- Erst das Problem, dann die Lösung: Der Text zeigt zuerst, was ohne die Lösung schiefgeht. Dann erklärt er die Lösung.
- „Wichtig“ braucht ein Wofür: Wörter wie „wichtig“, „zentral“ oder „entscheidend“ stehen nur zusammen mit dem Grund.
- Ein Begriff, ein Wort: Ein Fachbegriff wird beim ersten Auftreten erklärt. Danach heißt dieselbe Sache immer gleich.
- Erfahrung hat einen Träger: Wer sich auf Erfahrung oder Fachleute beruft, sagt, wessen Erfahrung es ist.
- Was nur heute gilt, trägt ein Datum: Aussagen, die sich bald ändern können, nennen ihren Stand.

**Weglassen, was nichts beiträgt**

- Keine Füllwörter und Floskeln: Ein Wort bleibt nur stehen, wenn ohne es etwas fehlt.
- Den Inhalt nicht ankündigen: Der Text beginnt mit der Aussage. Er kündigt sie nicht an.
- Nichts abwehren, was niemand behauptet hat: Eine Verneinung steht nur, wenn Leser das Verneinte wirklich annehmen könnten.
- Beschreiben statt anpreisen: Der Text sagt, was eine Sache kann. Ob sie gut ist, beurteilen die Leser.
- Keine Reste aus dem Chat: Anrede, Angebote und Rückfragen des Agenten gehören nicht in den fertigen Text.
- Anzahlen und Nummern nur, wo sie nötig sind: Wie viele Punkte, Abschnitte oder Schritte ein Text hat, steht nur da, wo die Aussage es braucht.

**Den Text aufbauen**

- Der erste Satz führt weiter: Der erste Satz unter einer Überschrift wiederholt sie nicht. Geht es nicht anders, macht er sie genauer.
- Ein Absatz widerspricht sich nicht: Kein Absatz nimmt zurück, was er eben gesagt hat. Einschränkungen stehen gleich bei der Aussage.
- Drei Glieder nur bei drei Sachen: Zählen Sie auf, was es gibt, und nicht mehr.
- Gleiche Satzanfänge nur mit Absicht: Beginnen mehrere Sätze hintereinander gleich, soll das etwas betonen.
- Der Text ist ohne seine Links verständlich: Was man zum Verstehen braucht, steht im Text selbst. Links vertiefen oder belegen es. Das gilt auch für Hinweise wie „siehe Intranet“.
- So lang, wie der Gedanke es braucht: Ein Text ist fertig, wenn der Gedanke vollständig ist. Eine Mindestlänge gibt es nicht.

**Zeichen und Hervorhebungen**

- Kein Gedankenstrich im Fließtext: Statt eines Gedankenstrichs steht ein Punkt, ein Komma, ein Doppelpunkt oder ein Nebensatz.
- Deutsche Anführungszeichen: Anführungszeichen stehen unten und oben: „…“. Innerhalb einer Anführung stehen einfache: ‚…‘.
- Keine Emojis: Sachtexte kommen ohne Emojis aus.
- Fett bleibt sparsam: Fett steht bei dem, was man beim Überfliegen finden muss, zum Beispiel bei Schlüsselbegriffen und Warnungen.

**Beim Überarbeiten**

- Wörtliches bleibt wörtlich: Zitate, Code und andere übernommene Stellen sind gekennzeichnet und bleiben unverändert.
- Die Form ändern, nicht die Aussage: Eine Überarbeitung fügt keine Tatsachen hinzu und lässt keine weg. Fehlt eine Angabe, wird sie nachgefragt.

<!-- prüfliste:ende -->
