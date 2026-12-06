# GrepAI im lokalen Checkout

Das Embedding-Modell und der GOB-Index laufen auf dem eigenen Gerät. Ollama vor dem ersten Abruf starten. Unter macOS steht GrepAI über Homebrew bereit.

```sh
brew install yoanbernabeu/tap/grepai
ollama pull bge-m3
```

Im gewünschten Checkout den Index anlegen. Ein erstes Terminal für den Watcher offen lassen.

```sh
grepai init --provider ollama --model bge-m3 --backend gob
grepai watch
```

Ein zweites Terminal in derselben Repo-Wurzel öffnen. Eine Frage nach dem Verhalten findet Kandidaten im Index. Die Fundstelle im Checkout gegenlesen.

```sh
grepai search "Wie findet das Projekt fehlende interne Markdown-Verweise?"
pi mcp add --local grepai -- grepai mcp-serve .
pi mcp list
```

Pi im Terminal oder den Pi-Provider in T3 mit diesem Checkout verwenden. Die Erstindizierung zählt als Vorbereitung. [GrepAI](https://github.com/yoanbernabeu/grepai) · [Ollama für macOS](https://ollama.com/download/mac)
