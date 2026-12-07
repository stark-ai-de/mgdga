# Projektentscheidungen mit Hindsight wiederfinden

Der [Compose-Stack](compose.yaml) startet Hindsight und llama.cpp. Beim ersten Start lädt llama.cpp das Modell (rund 3,5 GB). Für die folgenden Befehle in der Wurzel des [Material-Checkouts](../README.md#das-python-beispiel-aus-dem-vortrag) werden Docker Compose und freie Ports 8888 und 9999 benötigt.

```sh
docker compose -f hindsight/compose.yaml up -d
docker compose -f hindsight/compose.yaml ps
```

Unter `http://localhost:9999` eine Bank mit der ID `mgdga` anlegen und eine ausgewählte Projektentscheidung mit ihrem Ursprung hinterlegen. Die folgenden Befehle verbinden Pi im gewünschten Projekt mit dieser Bank.

```sh
pi mcp add --local hindsight --url http://127.0.0.1:8888/mcp/mgdga/
pi mcp list
```

Bei einer anderen Bank-ID den letzten Pfadabschnitt anpassen. Mit `docker compose -f hindsight/compose.yaml stop` im Material-Checkout die Dienste anhalten. Die Volumes behalten Bank und Modell. [Hindsight · Compose-Vorlage](https://github.com/hindsightai/hindsight/blob/v1.2.1/docker/docker-compose/local-llm/docker-compose.yaml) · [MCP pro Bank](https://github.com/hindsightai/hindsight/blob/v1.2.1/hindsight-docs/docs/developer/mcp-server.md)

## Treffer mit Laya sortieren

Für diese Erweiterung auf dem Mac `ollama pull laya:322m-multilingual-bf16` ausführen. Der Versuch im Vortrag lief mit Ollama 0.40.21. Unter `services.hindsight` bindet diese Ergänzung die Vorlage in die lokale Compose-Datei ein.

```yaml
    env_file:
      - ../beispiele/hindsight-laya.env.example
```

Den Hindsight-Dienst mit `docker compose -f hindsight/compose.yaml up -d hindsight` neu erstellen. Die [Umgebungsvorlage](../beispiele/hindsight-laya.env.example) verwendet für Docker Desktop auf macOS `host.docker.internal:11434`. Ollama muss dort aus dem Container erreichbar sein. [Laya · Modell-Tag](https://ollama.com/library/laya:322m-multilingual-bf16) · [Hindsight · Decision Models](https://github.com/hindsightai/hindsight/blob/v1.2.1/hindsight-docs/docs/developer/decision-models.mdx)
