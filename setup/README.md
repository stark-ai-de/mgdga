# Setup im eigenen Projekt

## Pi in einem Projekt starten

Pi 1.7.0 aus dem Vortrag braucht Node.js ab 22.19 und npm. Die folgenden Befehle installieren Pi und starten es im aktuellen Projektordner.

```sh
node --version
npm install -g @earendil-works/pi-coding-agent@1.7.0
pi
```

In Pi verbindet `/login github-copilot` ein Konto mit Copilot-Zugang. Mit `/model` ein freigegebenes Modell wählen. `/thinking` zeigt die verfügbaren Denkstufen. [Pi · Anmeldung](https://docs.pi.dev/latest/subscriptions)

Wer [T3 Code](https://github.com/pingdotgg/t3code/releases) verwendet, aktiviert Pi unter *Settings → Providers*, aktualisiert den Provider und öffnet dasselbe Projekt. Für den neuen Thread Pi wählen. T3 verwendet die Pi-Installation und das Profil auf dem Rechner, auf dem der T3-Server läuft. [T3 · Pi einrichten](https://github.com/pingdotgg/t3code/blob/f68d36d8aa9ca83eff811f285c4d20fc31e1a3bd/docs/user/providers-pi.md)

## Regeln und Skills

Pi lädt die Projektkonfiguration in einem als vertrauenswürdig bestätigten Checkout. Beim ersten Start von `pi` im Projektordner die Vertrauensabfrage bestätigen. Dann berücksichtigt auch `pi mcp list` die lokalen Server.

- **Persönliche Anweisung.** Die [Belegregel](../beispiele/APPEND_SYSTEM.md) an `~/.pi/agent/APPEND_SYSTEM.md` anhängen. Eine neue Pi-Sitzung lädt sie. Eine gleichnamige Datei im Ordner `.pi/` des vertrauten Startverzeichnisses hat Vorrang.
- **Projektregel.** Die [Vorlage](../beispiele/projektregel.md) an die `AGENTS.md` des Projekts anpassen.
- **Suchroutine.** Die [Skill-Datei](../beispiele/cli-suche/SKILL.md) unter `.agents/skills/cli-suche/SKILL.md` im Projekt ablegen. In Pi `/reload` ausführen. Im Material-Checkout passt der Auftrag `/skill:cli-suche Finde die Aufrufe von local_targets.` [Weitere Skills von stark AI](https://github.com/stark-ai-de/agent-skills)

## Code im Material-Checkout suchen

In der Wurzel von `mgdga` lässt sich dieselbe Funktion als Text und als Aufruf suchen. Auf macOS lassen sich die Werkzeuge mit Homebrew installieren. Der letzte Befehl zeigt den Git-Status in kompakter Form.

```sh
brew install ripgrep ast-grep rtk
rg -n 'local_targets' tools/repo_links.py
ast-grep run --lang python --pattern 'local_targets($A, $B)' tools/repo_links.py
rtk git status
```

## Paketdokumentation mit Context7 nachschlagen

```sh
pi mcp add context7 --url https://mcp.context7.com/mcp --exposure direct
pi mcp list
```

Die Verbindung gilt für das Pi-Profil. Falls eine Anmeldung nötig ist, in Pi `/mcp` öffnen und Context7 auswählen. Die Versionsangabe aus dem Projekt mit dem gefundenen Dokumentationsabschnitt abgleichen. [Context7 für Pi](https://context7.com/docs/clients/pi) · [Pi 1.7.0 · MCP](https://github.com/earendil-works/pi/blob/v1.7.0/packages/coding-agent/docs/mcp.md)

## Einen zweiten Arbeitsordner öffnen

```sh
git worktree add -b feature/statusanzeige ../statusanzeige HEAD
git worktree list
```

Ausgehend vom aktuellen Commit entsteht neben dem Checkout ein Ordner für den neuen Branch. Branchname und Zielpfad müssen frei sein. Pi oder T3 kann anschließend diesen Ordner öffnen.
