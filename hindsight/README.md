# Lokales Projektgedächtnis mit Hindsight

Der [Compose-Stack](compose.yaml) startet Hindsight und einen lokalen llama.cpp-Modellserver. Der erste Start lädt das GGUF-Modell (ca. 3,5 GB laut Herstellerbeispiel). Docker Compose und freie Ports 8888 und 9999 werden benötigt.

```sh
docker compose -f hindsight/compose.yaml pull
docker compose -f hindsight/compose.yaml up -d
docker compose -f hindsight/compose.yaml ps
```

Die Weboberfläche unter `http://localhost:9999` öffnen und eine eigene Bank mit der ID `mgdga` verwenden. Für einen anderen Banknamen die URL unten anpassen. Das lokale Modell ist über eine OpenAI-kompatible Schnittstelle erreichbar. Der Service-Name `llama` in der Konfiguration verweist auf den lokalen Container.

```sh
pi mcp add --local hindsight --url http://127.0.0.1:8888/mcp/mgdga/
pi mcp list
```

Eine ausdrücklich zum Speichern ausgewählte Projektentscheidung kann in der Weboberfläche mit ihrem Ursprung geöffnet werden. Fürs spätere Weiterarbeiten `docker compose -f hindsight/compose.yaml stop` verwenden. Bank und Modell liegen in den Docker-Volumes.

[Hindsight · lokaler Modellserver](https://github.com/hindsightai/hindsight/blob/v1.2.1/docker/docker-compose/local-llm/docker-compose.yaml) · [MCP pro Bank](https://github.com/hindsightai/hindsight/blob/v1.2.1/hindsight-docs/docs/developer/mcp-server.md)
