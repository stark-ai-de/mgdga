# KI im Entwickler-Setup

Begleitmaterial zum Vortrag von Marcel Mayer (stark AI). Alle Beispiele lassen sich im Browser nachlesen. Wer etwas selbst ausprobieren möchte, kann bei einem einzelnen Thema einsteigen.

- **Den Agenten einrichten.** Unter [Pi und T3 auf macOS](setup/README.md) stehen Installation, Modellwahl und die Beispiele für Context7, CLI-Werkzeuge und Git-Worktrees.
- **Dem Agenten Anweisungen geben.** Die [persönliche Belegregel](beispiele/APPEND_SYSTEM.md) ergänzt das Pi-Profil. Die [Projektregel](beispiele/projektregel.md) gehört in die `AGENTS.md` eines Projekts. Der [Skill `cli-suche`](beispiele/cli-suche/SKILL.md) bündelt eine wiederverwendbare Suchroutine.
- **Code finden.** [CodeGraph](codegraph/README.md) ermittelt die direkten Aufrufer einer Funktion. [GrepAI](grepai/README.md) findet den passenden Codeausschnitt anhand einer Frage.
- **Projektwissen wiederfinden.** [Hindsight](hindsight/README.md) speichert Entscheidungen in einer Projektbank. [Karakeep](karakeep/README.md) archiviert Originalquellen.

## Das Python-Beispiel aus dem Vortrag

Welche Funktionen rufen `local_targets` direkt auf? Im [Quelltext](tools/repo_links.py#L33-L43) stehen beide Aufrufe. Das Programm listet lokale Markdown-Verweise auf. Mit `--missing` zeigt es nur fehlende Ziele und bleibt bei intakten Links still.

```sh
git clone https://github.com/stark-ai-de/mgdga.git
cd mgdga
python3 tools/repo_links.py
python3 tools/repo_links.py --missing
```

Zum Ausführen genügen Git und Python ab 3.9.
