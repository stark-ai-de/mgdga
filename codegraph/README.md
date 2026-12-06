# CodeGraph im eigenen Checkout

Die freiwillige Vorführung nutzt zwei frische Pi-Sitzungen. Gleicher Git-Stand, Provider, Modell, Effort und Wortlaut machen die Suchwege vergleichbar.

## Erster Lauf

In der Repo-Wurzel Pi starten. Der erste Lauf verwendet die bisherige Suche im lokalen Checkout. Die Zeit vom Absenden bis zur Antwort mit einer externen Stoppuhr erfassen. Folgenden Prompt für beide Läufe verwenden.

> Welche Funktionen in tools/repo_links.py rufen local_targets direkt auf? Zeige pro Treffer Dateipfad, Zeile und den Zweck des Aufrufers. Bestätige die Fundstellen im Checkout. Lass den Arbeitsstand unverändert.

## CodeGraph lokal anschließen

```sh
npm install -g @colbymchenry/codegraph@1.6.7
CODEGRAPH_TELEMETRY=0 codegraph init --yes --local-only .
codegraph status . --json
pi mcp add --local codegraph -- codegraph serve --mcp --path . --no-telemetry
pi mcp list
```

## Zweiter Lauf

Eine frische Pi-Sitzung im selben Checkout öffnen. Im vertrauten Projekt die verfügbaren CodeGraph-Werkzeuge prüfen. Den identischen Prompt senden und mit derselben Stoppuhr messen. Fundstellen, Werkzeugaufrufe und Zeit nebeneinanderlegen. Ein einzelner Vergleich zeigt den Ablauf auf diesem Gerät. Den Indexaufbau als eigene Vorbereitungszeit ausweisen.

Bei Bedarf die Treffer direkt im Index und in der Datei öffnen.

```sh
codegraph callers local_targets --path . --json
rg -n 'local_targets\(' tools/repo_links.py
```
