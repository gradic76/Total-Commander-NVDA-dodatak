# Blind Commander by Nemoviz

JAWS-Skripte und eine NVDA-Erweiterung für Total Commander.

## Was ist das

Skripte für JAWS und eine Erweiterung für NVDA, die Total Commander mit einem Screenreader voll nutzbar machen. Sie funktionieren mit Total Commander in jeder Oberflächensprache und mit seinen Werkseinstellungen. Die Einstellungen von Total Commander ändern sie nicht.

Skripte und Erweiterung arbeiten gleich und verwenden dieselben Tasten. Wo sich die Tasten unterscheiden, nennt das Handbuch sie für jeden Screenreader getrennt.

## Was es bringt

- Dateifenster: Die Pfeiltasten lesen nur den Namen des Eintrags, die übrigen Daten liegen auf Alt+1 bis Alt+9. Das Markieren ist immer zu hören.
- Ordner-Tabs, die Liste der Tabs und der Verzeichnisverlauf: Sie wissen immer, auf welchem Tab Sie sind und wo.
- Dialoge von Total Commander: Fragen und Bestätigungen sind sofort beim Öffnen zu hören, und ein ganzer Dialog lässt sich mit einem Tastenkürzel lesen.
- Kopieren, Verschieben und Löschen: Fortschritt auf Anfrage und alle 25 Sekunden, ohne ständige Prozentansagen.
- Lister (F3): Anzeigemodus, Suche und Position in der Datei.
- Vergleich nach Inhalt, Verzeichnisse synchronisieren und Mehrfach-Umbenennen: lesbar, und jeweils mit einer Übersicht des ganzen Ergebnisses in einem virtuellen Fenster (Alt+Shift+V).
- Bedienelemente ohne Namen haben jetzt ihre richtigen Namen, mit wenigen Ausnahmen.

## Was Sie brauchen

- Total Commander 11, 64-Bit. Darauf wurden Skripte und Erweiterung entwickelt; frühere Versionen auf eigene Verantwortung.
- Mit JAWS: JAWS 2025 oder neuer.
- Mit NVDA: NVDA 2026.1 oder neuer, ältere Versionen auf eigene Verantwortung. Die Erweiterung funktioniert auch mit dem 32-Bit-Total Commander.

## Installation

Das Installationsprogramm bietet drei Kontrollkästchen: JAWS, NVDA und die empfohlenen Einstellungen für Total Commander, und installiert eines, zwei oder alle. Für JAWS findet es die installierten Versionen von JAWS 2025 und neuer und legt die Skripte in jede. Für NVDA übergibt es die Erweiterung an NVDA, das sie wie gewohnt installiert. Die empfohlenen Einstellungen sind freiwillig: Vorher wird eine Liste der Änderungen gezeigt, und die bestehende Einstellungsdatei wird als Kopie gesichert.

Mit NVDA: Die Erweiterung kann nicht zusammen mit anderen Total-Commander-Erweiterungen arbeiten. Deaktivieren oder entfernen Sie diese vor der Installation.

## Sprache

Was der Screenreader aus Total Commander vorliest, folgt der Sprache von Total Commander. Die eigenen Meldungen der Skripte und der Erweiterung gibt es in 21 Sprachen: den 19, die mit Total Commander kommen, sowie Kroatisch und Serbisch.

- Mit JAWS: Die Sprache der Meldungen wählen Sie in den Quick Settings (Einfg+V).
- Mit NVDA: Die Meldungen folgen der Sprache von NVDA.

## Hilfe

- Mit JAWS: Einfg+F1 gibt Hilfe zur aktuellen Stelle, Einfg+H die Liste der Skripttasten, und Einfg+F1 zweimal schnell gedrückt öffnet das ganze Handbuch.
- Mit NVDA: Die Hilfe der Erweiterung ist in der Erweiterungsverwaltung, und die Tasten lassen sich in NVDA unter Einstellungen, Tastenzuordnungen, Kategorie Total Commander ändern.

Das ganze Handbuch: [manual-de.md](manual-de.md).

## Rückmeldung

Die Dialoge von Total-Commander-Plugins sind meist gewöhnliche Windows-Dialoge, die der Screenreader selbst liest. Wenn Sie auf einen Teil von Total Commander oder eines Plugins stoßen, der nicht gelesen wird, [schreiben Sie uns](mailto:support@nemoviz.org).

## Autoren und Lizenz

Design und Projekt: Nemoguća vizija. Programmierung: Claude (Anthropic).

JAWS-Skripte: MIT-Lizenz. NVDA-Erweiterung: GPL-2.0-Lizenz.
