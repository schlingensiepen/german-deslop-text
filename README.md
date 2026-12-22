**Mitstreiter gesucht!** Ich möchte die Regeln und den Skill gemeinsam mit anderen weiterentwickeln. Schreiben Sie mir, welche Muster Sie in deutschen Texten stören, oder probieren Sie den Skill aus und berichten Sie davon. Wie Sie mitmachen, steht in [CONTRIBUTING.md](CONTRIBUTING.md).

# german-deslop-text

Regeln für klare deutsche Sachtexte. Sie richten sich an Menschen, die Anleitungen, Berichte, Dokumentation oder Lehrtexte schreiben, und an KI-Agenten, die solche Texte schreiben oder überarbeiten.

Der Name kommt von „Slop“. So heißen im Englischen Texte, die ein Sprachmodell ohne Sorgfalt erzeugt hat. Sie lesen sich flüssig und bleiben doch unklar: Sie kündigen an, statt zu sagen, loben, wo eine Angabe fehlt, und reihen Aussagen aneinander, ohne den Zusammenhang zu nennen. Menschen schreiben dieselben Muster auch. Die Regeln benennen diese Muster, begründen, warum sie das Lesen erschweren, und zeigen an Beispielen, wie es klarer geht.

Das Ziel ist Klarheit für die Leser. Ob ein Text von einer KI stammt, lässt sich mit den Regeln nicht feststellen. Sie sind auch nicht dafür gedacht, das zu verbergen. Ich denke bei einem Sachtext ist es am Ende eigentlich egal, ob der von einer KI geschrieben wurde. Der Sachtext hat ja den primären Zweck Information zu transportieren. Entsprechend sollte er geschrieben sein. An vielen Stellen, gerade im Bereich der Produktdokumentation, wünscht man (oder zumindest ich) sich manchmal regelrecht, der Text sei mit KI geschrieben worden. Weil man die leise Hoffnung hat, dass man ihn dann auch verstehen könnte. 

## Inhalt

- [docs/regeln.md](docs/regeln.md) enthält alle Regeln, jede mit ihrem Grund, einem Beispielpaar und den Ausnahmen.
- [skills/german-deslop-text](skills/german-deslop-text/SKILL.md) enthält dieselben Regeln als Skill. Ein Skill ist ein Ordner mit einer Anleitung, die ein KI-Agent bei passenden Aufträgen liest. Zu diesem Skill gehören eine Prüfliste und ein Prüfskript.
- `tests` enthält die Tests für das Prüfskript und für die Beispiele in den Regeln. In [tests/beispiele](tests/beispiele) sehen Sie einen schlechten und einen guten Text über die Kartoffelernte.

## Mit den Regeln schreiben

Lesen Sie [die Regeln](docs/regeln.md) einmal durch und gehen Sie dann einen eigenen Text damit durch. Jede Regel nennt ihren Grund. Passt der Grund in einem Fall nicht, gilt dort auch die Regel nicht.

Die Regeln ändern die Form eines Texts, nie seinen Inhalt. Fehlt in einem Satz eine Angabe, etwa eine Zahl oder ein Grund, hilft keine Regel weiter. Dann müssen Sie die Angabe beschaffen.

## Das Projekt herunterladen

Der Skill und das Prüfskript liegen im Repository, also in der Ablage dieses Projekts auf GitHub. So laden Sie es herunter:

```sh
git clone https://github.com/schlingensiepen/german-deslop-text.git
```

Die folgenden Befehle geben Sie in dem Ordner ein, in dem Sie `git clone` ausgeführt haben.

## Einen Text prüfen

Das Prüfskript sucht nach Mustern, die ein Programm sicher erkennt, zum Beispiel Gedankenstriche, Semikolons, bekannte Floskeln und Sätze mit mehr als 30 Wörtern. Es braucht Python ab Version 3.8 und keine weiteren Pakete. Der Text ist Markdown oder reiner Text.

```sh
python3 german-deslop-text/skills/german-deslop-text/scripts/pruefe_text.py bericht.md
```

Mit `-` statt eines Dateinamens liest das Skript von der Standardeingabe. Es nennt zu jeder Fundstelle die Zeile und die Regel und ändert nichts. Sein Rückgabewert ist 0 ohne Fundstelle, 1 bei Fundstellen und 2 bei einem Fehler im Aufruf oder beim Lesen.

Eine Fundstelle ist ein Hinweis. Ob sie ein Fehler ist, entscheiden Sie. Die meisten Regeln kann kein Programm prüfen, deshalb ersetzt das Skript das Lesen nicht.

## Den Skill einrichten

Für Claude Code kopieren Sie den Ordner des Skills in Ihr Skill-Verzeichnis (Stand Dezember 2026):

```sh
mkdir -p ~/.claude/skills
cp -r german-deslop-text/skills/german-deslop-text ~/.claude/skills/
```

Danach genügt ein Auftrag wie „Überarbeite bericht.md mit dem Skill german-deslop-text“. Der Agent ändert dann die Datei und nennt seine Annahmen, Streichungen und offenen Fragen in der Antwort. Mit „Prüfe bericht.md“ bekommen Sie nur Befunde, und die Datei bleibt unverändert.

Anderen Agenten, die Dateien lesen können, nennen Sie den Pfad zur Datei `SKILL.md`.

## Mitmachen

Die Regeln sind nicht vollständig. Melden Sie Muster, die fehlen, und Regeln, die in Ihren Texten nicht passen. Auf GitHub gibt es dafür diese Wege:

- Ein **[Issue](https://github.com/schlingensiepen/german-deslop-text/issues/new/choose)** ist eine Meldung an das Projekt. Dorthin gehören Wünsche und Fehler. Kurze Fragen im Textfeld führen Sie durch die Meldung.
- Die **[Discussions](https://github.com/schlingensiepen/german-deslop-text/discussions)** sind das Forum des Projekts. Dorthin gehören offene Fragen, Anregungen und Erfahrungen mit dem Skill.
- Ein **[Pull Request](CONTRIBUTING.md#eine-regel-selbst-schreiben)** ist ein fertiger Änderungsvorschlag an den Dateien. Das geht auch direkt im Browser.

Regeln ändern Sie nur in `docs/regeln.md`. Zu einer Änderung am Prüfskript gehört ein Test. Die Einzelheiten stehen in [CONTRIBUTING.md](CONTRIBUTING.md).

## Lizenz

Die Texte stehen unter [CC BY 4.0](LICENSE). Sie dürfen sie nutzen, verändern und weitergeben, auch geschäftlich. Dafür nennen Sie den Urheber, weisen auf die Lizenz hin und kennzeichnen Ihre Änderungen. Die Namensnennung lautet:

> Jörn Schlingensiepen, german-deslop-text, https://github.com/schlingensiepen/german-deslop-text

Das Prüfskript und die Tests stehen unter der [MIT-Lizenz](skills/german-deslop-text/scripts/LICENSE). Sie dürfen beides nutzen, verändern und weitergeben, solange der Lizenztext beiliegt.
