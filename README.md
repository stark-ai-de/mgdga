# KI im Entwickler-Setup

Begleitmaterial zum Vortrag von Marcel Mayer (stark AI). Alle Beispiele lassen sich im Browser nachlesen. Wer etwas selbst ausprobieren möchte, kann bei einem einzelnen Thema einsteigen.

- **Den Agenten einrichten.** Die [Setup-Anleitung](setup/README.md) zeigt Anmeldung und Modellwahl am Beispiel von Pi sowie die Befehle für Context7, Codesuche und Git-Worktrees.
- **Dem Agenten Anweisungen geben.** Die [persönliche Belegregel](beispiele/APPEND_SYSTEM.md) ergänzt das Pi-Profil. Die [Projektregel](beispiele/projektregel.md) gehört in die `AGENTS.md` eines Projekts. Der [Skill `cli-suche`](beispiele/cli-suche/SKILL.md) bündelt eine wiederverwendbare Suchroutine.
- **Code finden.** [CodeGraph](codegraph/README.md) ermittelt die direkten Aufrufer einer Funktion. [GrepAI](grepai/README.md) findet den passenden Codeausschnitt anhand einer Frage.
- **Projektwissen wiederfinden.** [Hindsight](hindsight/README.md) speichert Entscheidungen in einer Projektbank. [Karakeep](karakeep/README.md) archiviert Originalquellen.

## Lokale Kopie

```sh
git clone https://github.com/stark-ai-de/mgdga.git
```

Wer wie auf der Einstiegsfolie nur Gemma für Hindsight laden möchte, führt den folgenden Befehl im selben Ordner aus. Docker mit Compose muss laufen. Beim ersten Start lädt der Modellserver rund 3,5 GB.

```sh
docker compose -f mgdga/hindsight/compose.yaml up -d llama
```

## Das Python-Beispiel aus dem Vortrag

Welche Funktionen rufen `local_targets` direkt auf? Im [Quelltext](tools/repo_links.py#L33-L43) stehen beide Aufrufe. Das Programm listet lokale Markdown-Verweise auf. Mit `--missing` zeigt es nur fehlende Ziele und bleibt bei intakten Links still.

```sh
cd mgdga
python3 tools/repo_links.py
python3 tools/repo_links.py --missing
```

Für dieses Beispiel genügen der geklonte Ordner und Python ab 3.9.
