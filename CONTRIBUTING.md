# Mitmachen

Schön, dass Sie helfen wollen. Es gibt dafür drei Wege.

## Issue: ein Wunsch oder ein Fehler

Öffnen Sie ein Issue, wenn Sie eine Regel vorschlagen möchten oder etwas nicht stimmt. Für beides gibt es eine Vorlage. Am meisten hilft ein echtes Beispiel. Entfernen Sie daraus vorher Namen und vertrauliche Angaben.

## Discussion: eine offene Frage

Nutzen Sie die Discussions, wenn Sie noch keinen fertigen Wunsch haben. Dort ist Platz für Fragen, Erfahrungen und Widerspruch.

## Pull Request: ein fertiger Vorschlag

1. Ändern Sie Regeln nur in `docs/regeln.md`. Die Kopie im Skill und die Prüfliste erzeugen wir daraus neu.
2. Eine neue Regel braucht eine Begründung, ein schlechtes und ein gutes Beispiel. Schreiben Sie alles in eigenen Worten.
3. Ändern Sie das Prüfskript, ergänzen Sie einen Test und führen Sie die Tests aus:

   ```sh
   python3 -m unittest discover tests
   ```

Wir pflegen die Regeln in einer eigenen Quelle und erzeugen daraus die Dateien hier. Nehmen wir Ihren Vorschlag an, tragen wir ihn zuerst dort ein und führen dann Ihren Pull Request zusammen. Ihr Beitrag bleibt so in der Historie sichtbar.

## Was gut passt

Eine gute Regel hilft beim Verstehen. Sie gilt für viele Sachtexte und lässt sich an einem Beispiel zeigen. Reine Geschmacksfragen besprechen Sie am besten zuerst in den Discussions.

## Lizenz Ihrer Beiträge

Ihr Beitrag steht unter der Lizenz der Datei, die Sie ändern. Für Texte ist das CC BY 4.0, für das Prüfskript und die Tests die MIT-Lizenz. Reichen Sie nur ein, was Sie selbst geschrieben haben oder unter dieser Lizenz weitergeben dürfen.
