# GrepAI im lokalen Checkout

GrepAI sucht passende Codeausschnitte im lokalen GOB-Index. Das Modell für die Embeddings läuft in [Ollama](https://ollama.com/download/mac). Sobald Ollama auf dem Mac läuft, kann es das Modell laden.

```sh
brew install yoanbernabeu/tap/grepai
ollama pull bge-m3
```

In der Wurzel des [Material-Checkouts](../README.md#das-python-beispiel-aus-dem-vortrag) den Index anlegen. Das Terminal für den Watcher offen lassen.

```sh
grepai init --provider ollama --model bge-m3 --backend gob
grepai watch
```

Nach der ersten Indizierung kann ein zweites Terminal in derselben Repo-Wurzel den Index durchsuchen.

```sh
grepai search "Wie findet das Projekt fehlende interne Markdown-Verweise?"
```

Im [Python-Beispiel](../tools/repo_links.py#L39-L43) prüft `missing_links`, ob ein Ziel existiert. Über den lokalen MCP-Server kann Pi denselben Index verwenden.

```sh
pi mcp add --local grepai -- grepai mcp-serve .
pi mcp list
```

[GrepAI · Projekt und Dokumentation](https://github.com/yoanbernabeu/grepai)
