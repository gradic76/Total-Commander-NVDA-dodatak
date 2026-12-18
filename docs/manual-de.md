# Blind Commander by Nemoviz

Erweiterung für JAWS und NVDA.

## Bevor Sie beginnen

Dieses Handbuch beschreibt nur, was die Skripte und die Erweiterung ändern oder hinzufügen. Alles andere in Total Commander funktioniert so, wie es in seiner Hilfe beschrieben ist, und Ihr Screenreader liest es selbst.

Namen und Texte, die aus Total Commander stammen (Namen der Fenster, Spaltentitel, Namen der Ansichten), werden in der Sprache von Total Commander gesprochen. Die Beispiele in diesem Handbuch stammen aus dem deutschen Total Commander.

## Hilfe im Programm

- Wenn Sie JAWS verwenden: Insert+F1 gibt Hilfe zu der Stelle, an der Sie sich befinden (Dateifenster, Lister, Vergleich, Synchronisieren, Liste der Tabs). Insert+H gibt die Liste der Skripttasten, und Insert+F1 zweimal schnell gedrückt öffnet das ganze Handbuch. Insert+Q sagt die Version der Skripte.
- Wenn Sie NVDA verwenden: Die Hilfe der Erweiterung öffnet sich aus der Erweiterungsverwaltung. Alle Tasten der Erweiterung lassen sich unter Einstellungen, Tastenzuordnungen, Kategorie Total Commander ändern.

## Einführung und Grundlagen

Total Commander, der bis 2002 Windows Commander hieß, entstand als Windows-Version des Norton Commander für DOS. Der Norton Commander war eine DOS-Oberfläche, die die Arbeit auf der Befehlszeile erleichterte, und zu DOS-Zeiten, ja selbst unter den frühen Windows 3.x, gab es kaum einen Computer ohne ihn. Mit Windows 95 und späteren Versionen verlor er seinen Sinn, da er gewisse Einschränkungen hatte. Symantec brachte den Norton Commander 95 heraus, doch er war sehr langsam und schwerfällig und setzte sich nicht durch. Inzwischen begann der Schweizer Programmierer Christian Ghisler 1993 mit der Entwicklung des Windows Commander, den er wegen des Wortes "Windows" im Namen später in Total Commander umbenannte. Er erwies sich in der Praxis als besser und leistungsfähiger, die Benutzer nahmen ihn an, und er wird bis heute weiterentwickelt. Mehr dazu auf www.ghisler.com.

Das Grundprinzip ist, dass Sie zwei Dateifenster gleichzeitig geöffnet haben, links und rechts. In jedem ist ein Verzeichnis auf Ihrem Laufwerk geöffnet, zum Beispiel C:\Windows und D:\Dokumente. Mit Tastenkürzeln können Sie eine ganze Reihe von Aktionen mit Dateien und Verzeichnissen zwischen den beiden Fenstern ausführen. Neben den üblichen Aktionen können Sie die gängigsten Formate wie .zip, .rar und .7z packen, also archivieren, und entpacken. Die zugehörigen Programme müssen Sie dafür nicht installiert haben, denn Commander unterstützt sie selbst.

Darüber hinaus bietet er ein sehr leistungsfähiges Mehrfach-Umbenennen, das Synchronisieren von Verzeichnissen, den Vergleich von Dateien nach Inhalt, einen FTP-Client, Netzwerkzugriff und mehr. Und nicht zuletzt können Sie in Total Commander Ihr eigenes Startmenü ganz nach Ihren Wünschen anlegen, sodass Sie das Windows-Startmenü gar nicht brauchen.

Auf der offiziellen Website finden Sie auch zahlreiche Plugins, die den Funktionsumfang erweitern, doch das überlassen wir Ihnen.

### Die häufigsten Aktionen und ihre Tastenkürzel

- Tab: zwischen den Dateifenstern wechseln
- Alt+F1 und Alt+F2: Laufwerk im linken bzw. rechten Fenster wechseln
- F5: kopieren
- F6: verschieben
- F7: neues Verzeichnis
- F8 oder Entf: löschen
- Shift+F5: Datei oder Verzeichnis an derselben Stelle unter neuem Namen kopieren
- Shift+F6: umbenennen
- Alt+F5: Archiv erstellen
- Alt+F6: Archiv entpacken
- F2: Dateifenster aktualisieren
- F3: anzeigen (Lister)
- F4: bearbeiten (Textdateien, standardmäßig im Editor)

Total Commander deckt fast alle Funktionen mit Tastenkürzeln ab, und Sie finden sie alle in seiner offiziellen Hilfe. Die Liste oben ist nur das Nötigste, damit Sie sich zurechtfinden, wenn Sie gerade mit Total Commander beginnen.

Die meiste Arbeit dieser JAWS-Skripte bzw. dieser NVDA-Erweiterung besteht darin, dass alles rund um die Dateifenster, alle Dialoge und zusätzlichen Fenster richtig gelesen wird und alle ihre Informationen verfügbar sind, damit Sie wissen, was Sie tun. Da Commander wirklich hervorragend mit Tastenkürzeln ausgestattet ist, bringen die Skripte nicht viele eigene mit: Hinzugefügt wurde nur, was über Commander und die üblichen Befehle des Screenreaders hinaus nötig war.

Mehr dazu im Folgenden.

## Dateifenster

### Bewegen

- Mit Pfeil nach oben und unten bewegen Sie sich durch Dateien und Verzeichnisse.
- Der Eintrag ".." führt zurück ins übergeordnete Verzeichnis, und Sie hören auch, wohin er führt, zum Beispiel ".. Dokumente".
- F2 und Strg+R aktualisieren das Dateifenster, mit einem kurzen Ton.

### Wechsel zwischen den Fenstern

Total Commander ist in ein linkes und ein rechtes Fenster geteilt, zwischen denen Sie mit Tab wechseln. Beim Wechsel wird das Fenster angesagt (links oder rechts), und wenn das Fenster mehrere Tabs geöffnet hat, auch die Nummer des aktiven Tabs, dann der Eintrag, auf dem Sie stehen.

### Markieren

In Total Commander wird traditionell mit der Einfg-Taste markiert. Da Einfg standardmäßig die Screenreader-Taste ist, war das etwas umständlich. Zum Glück bietet Total Commander auch die Leertaste zum Markieren, und das hat das Problem gelöst.

Wenn Sie auf einem Eintrag die Leertaste drücken, hören Sie "ausgewählt", und erneutes Drücken auf demselben Eintrag ergibt "nicht ausgewählt". Mehrere Einträge markieren Sie einfach, indem Sie sich mit den Pfeiltasten durch die Liste bewegen und unterwegs mit der Leertaste markieren, was Sie brauchen. Anders als im Windows-Explorer müssen Sie dabei nicht Strg gedrückt halten.

Hinweis: Die Leertaste auf einem Verzeichnis berechnet dessen Größe und zeigt sie in der Ansicht Lang anstelle von &lt;DIR&gt; in der Größenspalte an. Bei großen Verzeichnissen kann das dauern; Sie können es im Menü Konfigurieren, Einstellungen, Seite Operation abschalten.

Die Einfg-Taste hat ihre Funktion nicht ganz verloren: Zweimal schnell gedrückt markiert sie weiterhin, verhält sich aber etwas anders als die Leertaste. Nach dem Markieren springt Einfg automatisch zum nächsten Eintrag, sodass Sie zum Beispiel "Dokument 1.docx ausgewählt, Dokument 2.docx" hören. Markieren mit Einfg berechnet bei Verzeichnissen nicht die Größe.

Die Unterschiede zwischen den beiden Tasten sind gering, und Sie machen mit keiner etwas falsch. Einfg ist praktisch, wenn Sie mehrere Dateien hintereinander markieren, weil sie von selbst weitergeht. Die Leertaste hat den Vorteil, dass Sie sie nur einmal drücken und leichter an die Verzeichnisgröße kommen. Das ist reine Gewohnheit.

### Spalten und Details

- Alt+1 bis Alt+9: die Spalten nach dem Namen, mit dem Titel aus der Kopfzeile, zum Beispiel "Größe: 99". Die Spalten folgen ihrer Reihenfolge in Total Commander, funktionieren also in jeder Ansicht und mit Ihren eigenen benutzerdefinierten Spalten. In der Ansicht Lang: Alt+1 Größe, Alt+2 Datum und Uhrzeit, Alt+3 Attribute. Eine Spalte, die es nicht gibt: "Nicht verfügbar". Zweimal schnell gedrückt: alle Spaltendaten des Eintrags in einem Übersichtsfenster.
- Die ganze Zeile des Eintrags mit Position: Screenreader-Taste und Pfeil nach oben (Einfg+Pfeil nach oben). Wenn Sie NVDA mit dem Laptop-Tastaturschema verwenden: NVDA+L.
- Die Statuszeile des aktiven Fensters (Anzahl und Größe der markierten Einträge): mit JAWS Einfg+Bild ab; mit NVDA NVDA+Ende (im Laptop-Schema NVDA+Shift+Ende). Mit NVDA gilt: Ende ist die Taste im Block mit den Pfeiltasten, nicht Ende auf dem Ziffernblock, denn die NVDA-Taste mit dem Ende des Ziffernblocks ist ein eigener Befehl von NVDA.
- Statuszeile und freier Speicher des anderen Fensters, zum Beispiel um vor dem Kopieren das Ziel zu prüfen: mit JAWS Shift+Einfg+Bild ab; mit NVDA NVDA+Shift+Ende. Mit NVDA im Laptop-Schema hat dieser Befehl keine Standardtaste, weil NVDA+Shift+Ende dort die Statuszeile ist; weisen Sie ihm unter Einstellungen, Tastenzuordnungen, Kategorie Total Commander eine eigene zu.
- Alt+Shift+P: das aktive Fenster und sein Pfad, zum Beispiel "Linkes Fenster, c:\Dokumente". Zweimal schnell gedrückt wird der Pfad in die Zwischenablage kopiert.

### Ansichten und Sortierung

In Total Commander können Sie Dateien und Verzeichnisse auf viele Arten anzeigen und anordnen. Alle Möglichkeiten und ihre Tastenkürzel finden Sie im Menü Ansicht. Die Skripte und die Erweiterung sorgen nur dafür, dass jede Wahl richtig gesprochen wird, mit den Namen von Commander.

### Verzeichnisbaum

Strg+F8 zeigt den Verzeichnisbaum im aktiven Fenster. Sie bewegen sich mit den Pfeiltasten: Pfeil nach rechts öffnet einen geschlossenen Zweig und Pfeil nach links schließt einen offenen, wie in jeder klassischen Baumansicht.

Alt+F10 öffnet ein eigenes Fenster mit dem Verzeichnisbaum. Hier sind alle Zweige sofort offen und lassen sich nicht schließen; mit den Pfeiltasten hören Sie Namen und Ebene des Verzeichnisses.

## Ordner-Tabs

Seit Version 6.0 (2003) hat Total Commander in seinen Fenstern auch Tabs, wie Sie sie seit Jahren aus Webbrowsern und anderen Programmen kennen. Das erweitert die Möglichkeiten erheblich: Sie sind nicht mehr auf zwei Verzeichnisse, links und rechts, beschränkt, sondern können fast beliebig viele in Tabs geöffnet haben, was für intensiveres Arbeiten sehr praktisch ist.

Neben allen Befehlen von Commander für Tabs können Sie mit den Skripten oder der Erweiterung auch diese Tastenkürzel verwenden:

- Strg+1 bis Strg+9: zum Tab mit dieser Nummer wechseln. Zweimal schnell gedrückt: Sie hören auch seinen Pfad. Wenn Sie Strg+4 drücken und nur drei Tabs offen haben, hören Sie "Nicht verfügbar".
- Strg+Tab, Strg+Shift+Tab: nächster und vorheriger Tab, im Kreis.
- Alt+Shift+T: der offene Tab, zum Beispiel "Tab 2 von 3", und sein Pfad. Zweimal schnell gedrückt: das Tab-Menü, das Total Commander sonst nur mit der rechten Maustaste öffnet.

Gesperrte Tabs erkennt man am Zeichen * im Namen; schalten Sie diese Option daher in der Konfiguration (Ordner-Tabs (Register)) nicht aus.

Alle Aktionen mit Tabs (öffnen, schließen, wechseln) werden angesagt.

### Liste der Tabs und Verzeichnisverlauf

Strg+Shift+A öffnet die Liste der Tabs, Alt+Pfeil nach unten den Verzeichnisverlauf. Beim Öffnen hören Sie "Tabs" bzw. "Verzeichnisverlauf". Die Pfeiltasten lesen den Eintrag, auch wenn er gleich dem vorigen ist. Eingabe öffnet den Eintrag, Escape schließt die Liste.

- Liste der Tabs: der Eintrag und seine Position in seinem Teil, zum Beispiel "Dokumente, 2 von 4". Beim Wechsel zu den geschlossenen Tabs hören Sie die Überschrift von Total Commander "Kürzlich geschlossene Tabs", beim Zurückgehen "Tabs".
- Verzeichnisverlauf: Der obere Teil enthält die am häufigsten besuchten Verzeichnisse, mit der Anzahl der Besuche. Der untere Teil enthält die zuletzt besuchten. Beim Wechsel zwischen den Teilen hören Sie "Am häufigsten besucht" bzw. "Zuletzt besucht". Die Position wird nicht gesagt, weil der Verlauf länger ist als das Fenster.

Mit Bild auf und Bild ab springen Sie zwischen den Gruppen dieser Listen.

## Kleine Bedienelemente

### Schnellsuche

Die Schnellsuche, ähnlich dem Springen per Anfangsbuchstabe im Windows-Explorer, beginnt, sobald Sie den Namen des gesuchten Eintrags tippen. Anders als im Explorer, wo Sie dafür recht wenig Zeit haben, öffnet sich hier ein Eingabefeld, und Sie müssen sich nicht beeilen. Je mehr Zeichen Sie eingeben, desto weniger Einträge bleiben im Fenster. Escape schließt das Suchfeld, und mit Pfeil nach oben und unten wählen Sie ein Ergebnis. Die Ergebnisliste verlassen Sie über den Eintrag "..", mit Rücktaste oder mit Alt+Pfeil nach links.

### Befehlszeile

Total Commander hat eine eigene Befehlszeile, sodass Sie nicht ständig die Windows-Eingabeaufforderung oder PowerShell öffnen müssen. Sie erreichen sie mit Pfeil nach links oder rechts und tippen oder fügen dort Befehle ein.

Alt+F8: Verlauf der Befehlszeile.

Beim Wechsel zu Total Commander und bei der Rückkehr aus einem Dialog hören Sie nur "Total Commander", nicht den ganzen Titel mit Benutzernamen und Lizenzinhaber. Der übliche Befehl Ihres Screenreaders für den Fenstertitel gibt weiterhin den ganzen Titel.

## Dialoge

Dank der Skripte und der Erweiterung werden alle Dialoge (Kopieren, Packen, FTP-Übertragung und andere) sauber gelesen. Einen ganzen Dialog lesen Sie mit Einfg+B, die Zusammenfassung des Kopierfortschritts mit Einfg+Bild ab in JAWS bzw. NVDA+Ende in NVDA.

Während des Kopierens, Verschiebens und Löschens sagt der Screenreader alle 25 Sekunden von selbst die aktuelle Datei und den Gesamtprozentsatz.

## Lister (F3)

- Alle Befehle und Ergebnisse werden gesprochen.
- Um Textdateien mit den Pfeiltasten zu lesen, muss der Textcursor eingeschaltet sein (F6 schaltet ihn ein und aus).
- Die Position in der Datei: Einfg+Bild ab in JAWS, NVDA+Ende in NVDA.
- Plus und Minus vergrößern bzw. verkleinern die Schrift, mit Ansage und Ton; Strg+0 stellt die gespeicherte Schriftgröße wieder her.

## Kurzanleitungen

### Mehrfach-Umbenennen

1. Markieren Sie im Dateifenster die Dateien, die Sie umbenennen möchten.
2. Strg+M öffnet das Mehrfach-Umbenenn-Tool.
3. Geben Sie im Feld "Umbenennmaske: Dateiname" die neue Form des Namens ein. [N] ist der alte Name, [C] ein Zähler; "Urlaub [C]" ergibt zum Beispiel Urlaub 1, Urlaub 2 und so weiter.
4. Geben Sie bei Bedarf in die Felder "Suchen nach" und "Ersetzen durch" ein, was in den Namen ersetzt werden soll.
5. Alt+Shift+V öffnet eine Übersicht aller alten und neuen Namen. Prüfen Sie sie und kehren Sie mit Escape zurück.
6. Gehen Sie mit Tab zur Schaltfläche Start! und drücken Sie Eingabe.
7. Wenn Sie mit dem Ergebnis nicht zufrieden sind, holt die Schaltfläche Rückgängig die alten Namen zurück.

### Verzeichnisse synchronisieren

1. Öffnen Sie im linken Fenster ein Verzeichnis und im rechten ein anderes.
2. Wählen Sie im Menü Befehle den Eintrag Verzeichnisse synchronisieren.
3. Aktivieren Sie bei Bedarf die Kontrollkästchen Unterverzeichnisse, nach Inhalt oder Asymmetrisch.
4. Drücken Sie die Schaltfläche Vergleichen.
5. Bewegen Sie sich mit den Pfeiltasten durch die Ergebnisse. Zu jeder Datei hören Sie, was mit ihr geschehen wird, und die Leertaste ändert die Aktion.
6. Alt+Shift+V öffnet eine Übersicht: was kopiert, gelöscht oder übersprungen wird, mit den Zahlen.
7. Die Schaltfläche Synchronisieren öffnet einen Dialog mit den Kopierrichtungen; mit der Bestätigung beginnt das Synchronisieren.

### Dateien nach Inhalt vergleichen

1. Setzen Sie den Cursor auf eine Datei im linken Fenster und auf die andere im rechten, oder markieren Sie zwei Dateien im selben Fenster.
2. Wählen Sie im Menü Dateien den Eintrag Vergleich nach Inhalt.
3. Sie hören beide Dateien und die Anzahl der Unterschiede.
4. Die Schaltflächen Nächster Unterschied und Vorheriger Unterschied führen von Unterschied zu Unterschied. Mit NVDA hören Sie die Zeile der linken, dann der rechten Datei. Mit JAWS hören Sie die Zeilen nur im Editiermodus, außerhalb davon nur die Statuszeile, weil dort nicht feststellbar ist, welcher Unterschied der aktuelle ist.
5. Alt+Shift+V öffnet eine Übersicht aller Unterschiede, mit beiden Zeilen und dem, worin sich die Zeile unterscheidet.
6. Um Zeilen von einer Seite auf die andere zu kopieren, schalten Sie den Editiermodus ein, gehen zur Zeile und kopieren sie mit "Kopiere ->" oder "Kopiere <-". Die Änderungen werden beim Schließen des Fensters gespeichert.

## System-Information (Menü Befehle)

- Mit JAWS: Einfg+B liest das Fenster, und die Fenstervirtualisierung von JAWS (Einfg+Alt+W) zeigt alle Daten.
- Mit NVDA: Die Daten des gewählten Tabs werden beim Öffnen und beim Wechsel des Tabs Zeile für Zeile gelesen, und Alt+Shift+V zeigt sie in einem virtuellen Fenster.

## Bekannte Einschränkungen

Das Anlegen und Bearbeiten benutzerdefinierter Spalten ist noch nicht möglich, weil die Tab-Taste einige Felder dieses Dialogs nicht erreicht. Wir versuchen, das in einer späteren Version zu lösen.
