# Originalquellen mit Karakeep wiederfinden

Der [Compose-Stack](compose.yaml) startet Karakeep, einen Browser für die Archivierung und Meilisearch. Die Befehle beginnen in der Wurzel des [Material-Checkouts](../README.md#das-python-beispiel-aus-dem-vortrag) und benötigen Docker Compose und einen freien Port 3000.

```sh
cd karakeep
if [ ! -e .env ]; then
  (umask 077; printf 'NEXTAUTH_SECRET=%s\nMEILI_MASTER_KEY=%s\n' "$(openssl rand -hex 32)" "$(openssl rand -hex 32)" > .env)
fi
docker compose up -d
docker compose ps
```

Unter `http://localhost:3000` ein lokales Konto anlegen und eine URL speichern. Der Eintrag führt zum Lesetext, zur archivierten Fassung (wenn vorhanden) und zur Originalquelle. Mit `docker compose stop` im Ordner `karakeep` die Dienste anhalten. Lesezeichen und Suchindex bleiben in den Volumes. [Karakeep · Compose-Vorlage](https://github.com/karakeep-app/karakeep/blob/v0.35.0/docker/docker-compose.yml)

## Quellen aus Pi lesen

Unter *Settings → API Keys* einen Schlüssel mit Leserechten für Lesezeichen erstellen. Bei laufendem Karakeep im Terminal des gewünschten Projekts den Schlüssel auf Nachfrage einfügen und mit Enter bestätigen. Pi anschließend aus demselben Terminal starten.

```zsh
read -rs 'KARAKEEP_API_KEY?Karakeep-API-Schlüssel: '
export KARAKEEP_API_KEY
pi mcp add --local karakeep --env KARAKEEP_API_ADDR=http://localhost:3000 --env 'KARAKEEP_API_KEY=${KARAKEEP_API_KEY}' -- npx -y @karakeep/mcp@0.35.0
pi mcp list
```

Die einfachen Anführungszeichen speichern den Variablennamen in der Projektkonfiguration. Mit `search-bookmarks` die ID der Quelle suchen und mit `get-bookmark-content` ihren Lesetext öffnen. [Karakeep · MCP-Anbindung](https://github.com/karakeep-app/karakeep/blob/v0.35.0/docs/docs/05-integrations/03-mcp.md)
