# Das persönliche Entwickler-Setup

Ein vorhandener Checkout genügt. Die folgenden Bausteine lassen sich einzeln übernehmen.

| Baustein | Einrichtung und Referenz |
| --- | --- |
| Pi und T3 | Mit den Schritten der [Startcheckliste](../README.md) beginnen. Pi im Checkout starten oder denselben Ordner in T3 öffnen und Pi als Provider auswählen. |
| Modell und Effort | In Pi mit `/model` das freigegebene Copilot-Modell und mit `/thinking` die angebotene Denkstufe wählen. In T3 den Pi-Provider im Composer auswählen. Modellliste und Denkstufen folgen dem Konto und dem Provider. |
| Persönliche Anweisungen | [Beispiel](../beispiele/APPEND_SYSTEM.md) in die eigene `~/.pi/agent/APPEND_SYSTEM.md` übernehmen. Eine frische Sitzung lädt die Ergänzung. |
| Repo-Regeln | Die [Regelvorlage](../beispiele/projektregel.md) an geltende `AGENTS.md` im Checkout anpassen. Eine Regel in einem Unterordner gilt in dessen Kontext. |
| MCP & Dokumentation | Context7 im gewünschten Pi-Profil verbinden. Einen Dokumentationsabschnitt mit der im Projekt tatsächlich installierten Paketversion abgleichen. |
| CLI-Werkzeuge | `rg -n 'local_targets' tools/repo_links.py` findet Text, `ast-grep run --lang python --pattern 'local_targets($A, $B)' tools/repo_links.py` sucht die Form des Aufrufs. `rtk git status` zeigt einen kompakten Git-Status. |
| Projektgedächtnis | [CodeGraph](../codegraph/README.md) · [GrepAI](../grepai/README.md) · [Hindsight](../hindsight/README.md) · [Karakeep](../karakeep/README.md) |
| Skills | [cli-suche](../beispiele/cli-suche/SKILL.md) unter `.agents/skills/cli-suche/SKILL.md` in einen eigenen Checkout kopieren. In Pi neu laden und über `/skill:cli-suche` verwenden. [Agent Skills](https://github.com/stark-ai-de/agent-skills) |
| Decision Models | Mit laufendem Ollama `ollama pull laya:322m-multilingual-bf16` ausführen. Die [optionale Recall-Konfiguration](../beispiele/hindsight-laya.env.example) gehört zu einem vorhandenen Hindsight. |
| Worktrees | `git worktree list` zeigt vorhandene Ordner. Für einen neuen freien Namen z. B. `git worktree add -b workshop/status ../mgdga-status HEAD`. Danach im neuen Ordner Pi oder T3 öffnen. |

## Context7 im Pi-Profil

```sh
pi mcp add context7 --url https://mcp.context7.com/mcp --exposure direct
pi mcp list
```

Die im Client angebotene Anmeldung für das vorhandene Konto verwenden. Ein erfolgreicher Werkzeugaufruf liefert den Abschnitt. Für Versionsfragen das passende Release des Herausgebers öffnen. [Pi · MCP](https://github.com/earendil-works/pi/blob/v1.7.0/packages/coding-agent/docs/mcp.md) · [Context7 für Pi](https://context7.com/docs/clients/pi)
