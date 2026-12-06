# Lokales Quellenarchiv mit Karakeep

Der [Compose-Stack](compose.yaml) startet Weboberfläche, Browser für die Archivierung und Meilisearch. In diesem Verzeichnis einmalig die lokalen Schlüssel erzeugen. Eine vorhandene Datei wird beibehalten.

```sh
cd karakeep
if [ ! -e .env ]; then
  (umask 077; printf 'NEXTAUTH_SECRET=%s\nMEILI_MASTER_KEY=%s\n' "$(openssl rand -hex 32)" "$(openssl rand -hex 32)" > .env)
fi
docker compose pull
docker compose up -d
docker compose ps
```

Unter `http://localhost:3000` ein lokales Konto öffnen. Einen vorhandenen Eintrag auswählen oder eine eigene URL speichern. Der Eintrag führt zum Lesetext, zur archivierten Fassung (wenn vorhanden) und zur Originalquelle. Ein bestehender Dienst auf Port 3000 muss einen anderen Port bekommen oder für diese Vorführung gestoppt sein.

Für eine lesende Pi-Anbindung im lokalen Konto einen API-Schlüssel mit Leserechten erstellen. `KARAKEEP_API_KEY` nur im persönlichen Terminal bzw. lokalen Profil setzen. In der **gewünschten Projektwurzel** registrieren:

```sh
pi mcp add --local karakeep --env KARAKEEP_API_ADDR=http://localhost:3000 --env 'KARAKEEP_API_KEY=${KARAKEEP_API_KEY}' -- npx -y @karakeep/mcp@0.35.0
pi mcp list
```

Auf dem Mac steht das Archiv nach `docker compose stop` beim nächsten Start wieder zur Verfügung. Lesezeichen und Suchindex liegen in den benannten Volumes. [Karakeep · offizieller Compose-Stack](https://github.com/karakeep-app/karakeep/blob/v0.35.0/docker/docker-compose.yml)
