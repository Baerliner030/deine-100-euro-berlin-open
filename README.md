# Deine 100 Euro · Berlin 2026/27

Wie verändern sich die geplanten Ausgaben Berlins? Die lokale Vorschau [index.html](index.html) herunterladen und im Browser öffnen. Sie benötigt JavaScript und funktioniert offline. Erst ein Klick auf einen externen Quellenlink ruft eine andere Website auf.

## Nachvollziehen

Die [CSV der Senatsverwaltung für Finanzen Berlin](https://daten.berlin.de/datensaetze/doppelhaushalt-2026-2027-1642871) enthält Einnahmen und Ausgaben. Wir wählen 36.135 Soll-Ausgabetitel, prüfen Jahr, Bereich, Kapitel und Titel auf Eindeutigkeit und entfernen die Obergruppen 59, 91, 96 und 98. Damit folgen wir der [Finanzierungsübersicht S. 40–41](https://www.berlin.de/sen/finanzen/haushalt/downloads/haushaltsplan-2026-27/band01_2026_2027_hge_uebersichten.pdf?ts=1777462462#page=40). Die übrigen Beträge werden vorzeichengetreu nach Haupt- und Oberfunktion summiert. Jeder Anteil ist 100 × Betrag / Jahressumme. Die Differenz wird vor der Rundung gebildet.

Die Darlehen in Kapitel 1295, Titel 86341 steigen um 298.130.000 €. Das sind 31,58 % des Anstiegs um 944.073.000 € nach Verrechnung aller Rückgänge. Rückflüsse sind möglich. Die Rechnung erlaubt keine Aussage über rechtliche Bindungen, Ist-Zahlungen oder persönliche Steuern.

## Erstellen und prüfen

Im Projektverzeichnis mit Python 3.12 ohne Optimierungsflag ausführen.

    python build.py
    python audit.py

Der Build lädt beim ersten Start die amtliche CSV als raw und prüft den SHA-256-Wert. Anschließend erzeugt er index.html aus template.html. Das Audit prüft die Ausschlüsse unabhängig über Titelpräfixe sowie Summen und Wohnungsbautitel. Bei einem neuen Datenstand auch alle Texte, Prüfwerte und Tests fachlich neu prüfen. Die Vorschau enthält redaktionelle Zahlenbeispiele.

Für die optionalen Browsertests in einer eigenen Python-Umgebung ausführen.

    python -m pip install playwright==1.62.0
    python -m playwright install chromium
    python test.py

Alternativ den Pfad zu einem vorhandenen Chromium in der Umgebungsvariablen CHROMIUM setzen. Die Tests prüfen beide Planjahre, Tastatur, Touch-Emulation, Sichtbarkeit der ersten Frage, zugängliche Namen, Detailansichten und Fehleranzeige bei falscher Summe.

## Rechte

Eigener Code steht unter [MIT](LICENSE). Eigene redaktionelle Texte und grafische Inhalte (einschließlich des eigens gezeichneten, eingebetteten Bären-SVG) stehen unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); bitte „Baerliner030, Deine 100 Euro Berlin“ nennen. Externe Bild- oder Schriftdateien sind nicht enthalten. Die Berliner Haushaltsdaten stehen separat unter der vom Anbieter ausgewiesenen Lizenz CC BY (Version nicht ausgewiesen). Siehe [Daten- und Rechtehinweise](THIRD-PARTY.txt). ChatGPT/Codex unterstützte Konzeption, Aufbereitung, Code, Texte und Tests.

## v6 · Fünf Schätzrunden

Die Startkarte bietet 2027 oder 2026 an. Ein Tipp zwischen 0 und 100 Euro ist erforderlich. Erst nach dem Auflösen werden die auf Cent gerundeten Plananteile mit dem Tipp verglichen. Nach fünf Antworten sind die neun Bereiche optional zugänglich. Die fünf Kategorien bilden nur einen Ausschnitt. Alle Spielstände liegen nur im Arbeitsspeicher der Seite. Das Bärenmotiv ist eigens als SVG gezeichnet. Mechanische Inspiration durch H5P Guess the Answer und Question Set. Keine H5P-Dateien oder Code übernommen.

Die Browserprüfung umfasst beide Jahre, alle fünf Fragen, Auflösung, Differenzrichtung, Ergebnis, Titeldetails, Wiederholung und fehlerhafte Daten. Mit ENTRY kann alternativ eine eigenständige Vorschau als Testziel gewählt werden.

## Modell und Titelvergleich

Vor dem Tipp wird die Modellrechnung erklärt. Nach jeder Antwort führt der Rechenweg zur einzelnen CSV-Zeile. Die größte absolute Differenz wird in Cent auf Basis der angezeigten Werte berechnet, bei Gleichstand werden alle betroffenen Bereiche genannt. Die Tabelle unter „Alle neun Bereiche ansehen“ verlinkt jeden Bereich mit dem Beleg. Der Vergleich beschränkt sich auf das Planpaar 2026 und 2027. Ein Vorjahr für 2026 ist im Datensatz nicht enthalten.

## Direkter Budgetzugang
Die Startkarte enthält neben dem Quiz einen direkten Zugang zum vollständigen Budget. „Zum Quiz“ kehrt zum aktuellen Tipp, zur Auflösung oder zum Ergebnis zurück; der Spielstand und das Spieljahr bleiben erhalten. Die vollständige Budgetansicht verrät die Antworten und erscheint daher nicht automatisch neben einer Schätzfrage.
