# Wer ruft `local_targets` direkt auf?

Im [Python-Beispiel](../tools/repo_links.py#L33-L43) sammelt `link_inventory` in Zeile 35 die Linkziele. In Zeile 41 verwendet `missing_links` dieselbe Funktion, um fehlende Dateien zu melden.

Die folgenden Befehle bauen in der Wurzel des [Material-Checkouts](../README.md#das-python-beispiel-aus-dem-vortrag) einen lokalen Index und fragen die Aufrufer ab.

```sh
npm install -g @colbymchenry/codegraph@1.6.7
CODEGRAPH_TELEMETRY=0 codegraph init --yes --local-only .
codegraph status . --json
codegraph callers local_targets --path . --json
```

Wer die Suche in Pi verwenden möchte, registriert den Index für diesen Checkout. In einer laufenden, vertrauten Pi-Sitzung die Konfiguration mit `/reload` neu laden.

```sh
pi mcp add --local codegraph -- codegraph serve --mcp --path . --no-telemetry
pi mcp list
```

> Welche Funktionen in tools/repo_links.py rufen local_targets direkt auf? Zeige pro Treffer Dateipfad, Zeile und den Zweck des Aufrufers. Bestätige die Fundstellen im Checkout. Lass den Arbeitsstand unverändert.

Die Zeiten auf der Folie sind Schätzungen. Für einen eigenen Zeitvergleich dieselbe Frage vor und nach der Anbindung in je einer frischen Pi-Sitzung stellen. Checkout, Modell und Denkstufe beibehalten, den Indexaufbau separat messen. [CodeGraph 1.6.7](https://github.com/colbymchenry/codegraph/tree/v1.6.7)
