# Code Review Agent Demo

Diese Demo enthält absichtlich unsichere, aber frei erfundene Python-Beispiele. Die Datei ist nur als Text für den Reviewer gedacht und soll nicht ausgeführt werden.

## Lokal ausführen

1. Backend wie in der [Projekt-README](../../README.md#lokale-entwicklung) starten.
2. Im Repository-Root die Demo als Code-Text an die lokale API senden. Voraussetzung ist `jq`:

   ```bash
   jq -n --rawfile code examples/review-demo/sample.py \\
     '{code: $code, dateiname: "sample.py"}' |
     curl -X POST http://localhost:8000/review \\
       -H "Content-Type: application/json" \\
       --data-binary @-
   ```

3. Den Bericht mit [expected-findings.md](expected-findings.md) vergleichen.

Das Modell kann Findings übersehen oder anders formulieren. Es ist kein Ersatz für menschliche Prüfung oder einen vollständigen Security-Audit.

## Datenhinweis

Review-Code wird an Google Gemini zur Analyse gesendet. Die öffentliche Demo ist für synthetische oder ausdrücklich freigegebene Beispiele gedacht. Keine vertraulichen oder proprietären Kundendateien an den öffentlichen Dienst senden. Für einen Kundenpilot müssen API-Zugriff, Datenfluss und Aufbewahrung vorab geklärt sein.