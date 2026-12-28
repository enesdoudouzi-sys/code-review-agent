# Pilotangebot: KI-gestützte Reviews für ein Python-Projekt

## Zielgruppe

Kleine Entwicklungsteams, die ihre bestehende Review-Checkliste für Python-Änderungen in einem wiederholbaren Ablauf abbilden möchten.

## Erster bezahlter Schritt

Ein bezahlter Review-Workflow-Workshop für ein Repository: Wir wählen eine kleine Menge repräsentativer, freigegebener Beispiele, vereinbaren Prüfkriterien und vergleichen den Agent-Bericht mit einer manuellen Referenzprüfung. Ergebnis ist eine Liste mit Treffern, Fehlalarmen, übersehenen Problemen und den nötigen Integrationsschritten.

Umfang, Zeit und Festpreis werden vorab schriftlich festgelegt. Die vorhandene öffentliche Demo ist nur für synthetische oder ausdrücklich freigegebene Beispiele bestimmt.

## Späterer Integrationsumfang

Nach erfolgreicher Auswertung kann ein separates Angebot eine CI-Integration, Teamregeln oder eine selbst gehostete Bereitstellung umfassen. Das erfordert vorher eine Prüfung von Authentifizierung, Quoten, Geheimnisverwaltung, Protokollierung und Weitergabe von Quellcode an Google Gemini.

## Nicht enthalten

- Garantierte Fehler- oder Schwachstellenfreiheit.
- Automatisches Mergen oder Ändern von Quellcode.
- Zertifizierter Penetrationstest oder vollständiger Sicherheits-Audit.
- Nutzung vertraulicher Kundendaten über die öffentliche Demo.

## Daten und Grenzen

Die Review-Anfrage wird an Google Gemini weitergegeben. Der bestehende API-Key-Schutz ist optional konfigurierbar; die öffentliche Demo darf nicht als geschützter Teamdienst behandelt werden. Jede Empfehlung muss von einem Entwickler geprüft werden. KI-Ausgaben können falsch oder unvollständig sein.

## Erste Nachricht

> Hallo [Name], ich entwickle einen KI-gestützten Review-Ablauf für Python-Änderungen. Im kleinen Pilot würden wir eure Prüfkriterien mit synthetischen oder ausdrücklich freigegebenen Beispielen abgleichen und Treffer sowie Fehlalarme dokumentieren. Umfang und Festpreis vereinbaren wir vorher. Das Tool merged nichts automatisch und ersetzt kein manuelles Review. Wäre ein kurzes Gespräch dazu interessant?
