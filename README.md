# MGDGA · Das eigene Entwickler-Setup mit KI

## Start auf macOS

- **Checkout öffnen.** Ein vorhandenes Projekt eignet sich für den ganzen Tag. Dieses Repository enthält die gleichen Einstiegsschritte als Kopiervorlage.
- **Werkzeuge prüfen.** Im Terminal `git --version`, `node --version` und `npm --version` aufrufen. Pi 1.7.0 verwendet Node.js ab 22.19. Eine aktuelle Node-LTS-Version erfüllt diese Voraussetzung.
- **Pi einrichten.** Im Terminal `npm install -g @earendil-works/pi-coding-agent@1.7.0` ausführen und Pi im gewünschten Projekt mit `pi` starten. In Pi `/login` öffnen, GitHub Copilot wählen, mit dem bereits lizenzierten GitHub-Konto anmelden und unter `/model` ein freigegebenes Copilot-Modell wählen. Modellumfang und Nutzung richten sich nach dem Konto.
- **Eine Oberfläche wählen.** Pi direkt im Terminal nutzen oder in T3 Code unter *Settings → Providers* Pi aktivieren. Den gleichen Checkout öffnen und Pi für die Sitzung wählen. T3 braucht Zugriff auf die lokale Pi-Installation und das angemeldete Profil. [T3 Code](https://github.com/pingdotgg/t3code/releases) · [Pi-Anmeldung](https://docs.pi.dev/latest/subscriptions)
- **Bei Interesse direkt mitladen.** Für lokale Suchwerkzeuge unter Homebrew `brew install ripgrep ast-grep rtk`. Für die späteren freiwilligen Speicherbausteine Docker mit Compose und für lokale Modelle Ollama bereithalten. Zum Lesen der Schritte genügt der Browser.

## Zum Kopieren

[Einrichtung nach Themen](setup/README.md) · [GrepAI](grepai/README.md) · [Hindsight](hindsight/README.md) · [Karakeep](karakeep/README.md)

- [Persönliche Pi-Anweisung](beispiele/APPEND_SYSTEM.md) · Den Text bei Bedarf an die eigene Datei `~/.pi/agent/APPEND_SYSTEM.md` anhängen.
- [Projektregel für Fundstellen](beispiele/projektregel.md)
- [Lokale Suchroutine als Skill](beispiele/cli-suche/SKILL.md)
- [CodeGraph im Python-Beispiel einrichten und vergleichen](codegraph/README.md)
- [Downloads für Hindsight und Karakeep](beispiele/images.yaml) · Im Ordner der heruntergeladenen Datei `docker compose -f images.yaml --profile hindsight pull` oder `docker compose -f images.yaml --profile karakeep pull` ausführen. Die Datei enthält ausschließlich die Image-Liste für den Download.
- [Lokales Laya für Hindsight](beispiele/hindsight-laya.env.example) · Optionale Erweiterung für ein vorhandenes Hindsight und Ollama. Den Tag mit `ollama pull laya:322m-multilingual-bf16` laden. Die Ollama-Adresse muss aus dem Hindsight-Prozess erreichbar sein.
- [GrepAI lokal](https://github.com/yoanbernabeu/grepai) · [Hindsight](https://github.com/hindsightai/hindsight) · [Karakeep](https://github.com/karakeep-app/karakeep)

Das kleine Python-Werkzeug listet interne Dateiverweise in den Markdown-Dokumenten dieses Repos und findet fehlende Ziele. Es läuft mit Python 3.9 oder neuer und verwendet die Standardbibliothek.

```sh
git clone https://github.com/stark-ai-de/mgdga.git
cd mgdga
python3 tools/repo_links.py
python3 tools/repo_links.py --missing
```
