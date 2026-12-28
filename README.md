# KI Code-Review-Agent

Ein Lern- und Demo-Prototyp, der Python-Code mit einfachen Analysewerkzeugen und Google Gemini prüft und einen strukturierten Bericht zu Sicherheit, Stil und Logik erzeugt.

> **Datenhinweis:** Der öffentliche Demo-Backend-Endpunkt hat aktuell keine API-Key-Prüfung. Review-Inhalte werden an Google Gemini übermittelt. Nur synthetischen, öffentlichen oder ausdrücklich freigegebenen Code verwenden.

## Was der Prototyp kann

- Python-Code als Text prüfen und einen Bericht streamen oder vollständig zurückgeben.
- verdächtige Code-Muster, Verschachtelung und mögliche Testabdeckung untersuchen. Es wird keine vollständige Paket- oder CVE-Prüfung durchgeführt.
- Bis zu zehn Dateien pro Multi-Review-Anfrage annehmen.
- Bei öffentlichen GitHub-Pull-Requests bis zu fünf geänderte Python-Dateien prüfen.

Diese Prüfungen sind heuristisch und modellgestützt. Sie ersetzen weder Tests noch ein manuelles Review oder einen vollständigen Sicherheits-Audit.

## Demo

Die [synthetische Python-Demo](examples/review-demo/) enthält absichtlich unsichere Muster und eine manuelle Vergleichsliste. Sie ist für lokale Vorführungen gedacht und wird nicht ausgeführt.

## Lokal starten

Voraussetzungen: Python 3.11+, Node.js und ein Google Gemini API-Key.

Backend in einem Terminal:

```bash
export GOOGLE_API_KEY="dein-api-key"
pip install -r backend/requirements.txt
cd backend
uvicorn main:app --reload
```

Frontend in einem zweiten Terminal:

```bash
cd frontend
npm install
npm run dev
```

Das Frontend verwendet den Vite-Proxy zur lokalen API auf Port 8000. Öffne `http://localhost:5173`; Swagger ist unter `http://localhost:8000/docs` erreichbar.

Alternativ mit Docker Compose:

```bash
cp .env.example .env
# GOOGLE_API_KEY in .env setzen
docker compose up --build
```

## API

| Methode | Route | Funktion |
|---|---|---|
| `GET` | `/health` | Status prüfen |
| `POST` | `/review` | vollständigen Review-Bericht erzeugen |
| `POST` | `/review/stream` | Review-Fortschritt als Server-Sent Events streamen |
| `POST` | `/review/multi` | mehrere Dateien prüfen, maximal zehn |
| `POST` | `/review/pr` | öffentliche GitHub-PR-Dateien abrufen und Python-Dateien prüfen |

Beispiel für einen Code-Review:

```bash
curl -X POST http://localhost:8000/review \
  -H "Content-Type: application/json" \
  -d '{"code":"def add(a, b): return a + b", "dateiname":"math.py"}'
```

## Angebot für einen ersten Workshop

**199 € Festpreis** für einen 60-minütigen Review-Workflow-Workshop zu einem Python-Projekt. Wir vergleichen vereinbarte Prüfkriterien mit synthetischen Beispielen und dokumentieren Treffer, mögliche Fehlalarme und Lücken. Details im [Pilotangebot](docs/pilotangebot-code-review.md).

## Daten und Betriebsgrenzen

- Der aktuelle Backend-Code prüft keinen `X-API-Key`.
- Eine selbst gehostete oder teamweite Nutzung braucht vorher Authentifizierung, Quoten, Secret-Management und eine klare Datenaufbewahrung.
- Der Agent kann Probleme übersehen oder falsche Hinweise erzeugen.
- Keine vertraulichen Kundendateien an den öffentlichen Demo-Dienst senden.

## Technik

Python · FastAPI · Google Gemini · React · TypeScript · Vite · Docker · GitHub Actions

## Tests

Das Repository enthält Backend-Tests und einen CI-Workflow. Lokal ausführen:

```bash
pip install pytest httpx
pytest tests/ -v
```