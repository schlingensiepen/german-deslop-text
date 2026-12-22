# german-deslop-text

Regeln für klare deutsche Sachtexte, für Menschen und für KI-Agenten.

Sprachmodelle schreiben flüssig, aber oft unklar. Sie kündigen an, was gleich kommt, loben, wo eine Angabe fehlt, und verbinden Aussagen, ohne den Zusammenhang zu nennen. Solche Muster heißen im Englischen „AI slop“. Die Regeln hier benennen sie und zeigen an Beispielen, wie es klarer geht.

Ob ein Text von einer KI stammt, können die Regeln nicht feststellen. Sie sind auch nicht dafür gedacht, das zu verbergen.

## Was Sie hier finden

- [docs/regeln.md](docs/regeln.md) enthält alle Regeln mit Begründung und Beispielen.
- [skills/german-deslop-text](skills/german-deslop-text/SKILL.md) enthält dieselben Regeln als Skill für KI-Agenten, dazu eine Prüfliste und ein kleines Prüfskript.

## Mit den Regeln schreiben

Lesen Sie [die Regeln](docs/regeln.md) einmal durch und nehmen Sie sich einen eigenen Text vor. Jede Regel nennt ihren Grund. So können Sie selbst entscheiden, wann eine Ausnahme sinnvoll ist.

## Den Skill einrichten

Der Skill ist ein Ordner mit Textdateien. Laden Sie zuerst das Repository herunter:

```sh
git clone https://github.com/schlingensiepen/german-deslop-text.git
```

Für Claude Code kopieren Sie den Ordner in Ihr Skill-Verzeichnis:

```sh
mkdir -p ~/.claude/skills
cp -r german-deslop-text/skills/german-deslop-text ~/.claude/skills/
```

Danach genügt ein Auftrag wie „Überarbeite bericht.md mit dem Skill german-deslop-text“. Anderen Agenten, die Dateien lesen können, nennen Sie den Pfad zur Datei `SKILL.md`.

## Mitmachen

Die Regeln sind ein Anfang, und Ihre Erfahrung hilft weiter. Einen Wunsch oder Fehler melden Sie als Issue. Für offene Fragen sind die Discussions da, für fertige Vorschläge Pull Requests. Wie das geht, steht in [CONTRIBUTING.md](CONTRIBUTING.md).

## Lizenz

Die Texte stehen unter [CC BY 4.0](LICENSE). Sie dürfen sie nutzen und verändern, auch geschäftlich, wenn Sie die Quelle nennen. Das Prüfskript und seine Tests stehen unter der [MIT-Lizenz](skills/german-deslop-text/scripts/LICENSE).
