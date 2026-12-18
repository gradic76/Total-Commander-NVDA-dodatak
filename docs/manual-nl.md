# Blind Commander by Nemoviz

Uitbreiding voor JAWS en NVDA.

## Voordat u begint

Deze handleiding beschrijft alleen wat de scripts en de add-on veranderen of toevoegen. Al het andere in Total Commander werkt zoals de eigen help beschrijft, en uw schermlezer leest het zelf.

Namen en teksten die van Total Commander komen (namen van de panelen, kolomkoppen, namen van weergaven) worden uitgesproken in de taal van Total Commander. De voorbeelden in deze handleiding komen uit de Nederlandse Total Commander.

## Hulp in het programma

- Als u JAWS gebruikt: Insert+F1 geeft hulp voor de plek waar u bent (paneel, Lister, vergelijken, synchroniseren, lijst met tabs). Insert+H geeft de lijst met scripttoetsen, en Insert+F1 twee keer snel ingedrukt opent de hele handleiding. Insert+Q zegt de versie van de scripts.
- Als u NVDA gebruikt: de help van de add-on opent u vanuit het add-onbeheer. Alle toetsen van de add-on kunt u wijzigen onder Opties, Invoerhandelingen, categorie Total Commander.

## Inleiding en basis

Total Commander, dat tot 2002 Windows Commander heette, ontstond als Windows-versie van Norton Commander voor DOS. Norton Commander was een DOS-omgeving die het werken op de opdrachtregel makkelijker maakte, en in de DOS-tijd, en zelfs onder de vroege Windows 3.x, was er nauwelijks een computer zonder. Met Windows 95 en latere versies verloor het zijn zin, omdat het bepaalde beperkingen had. Symantec bracht Norton Commander 95 uit, maar dat was erg traag en log en sloeg nooit aan. Intussen begon de Zwitserse programmeur Christian Ghisler in 1993 aan Windows Commander, dat hij later vanwege het woord "Windows" in de naam omdoopte tot Total Commander. In de praktijk bleek het beter en krachtiger, gebruikers omarmden het, en het wordt nog steeds ontwikkeld. Meer op www.ghisler.com.

Het basisprincipe is dat u twee panelen tegelijk open hebt, links en rechts. Elk toont een map op uw schijf, bijvoorbeeld C:\Windows en D:\Documenten. Met sneltoetsen voert u tussen de twee panelen allerlei handelingen met bestanden en mappen uit. Naast de gewone handelingen kunt u de meest gebruikte formaten zoals .zip, .rar en .7z inpakken, dus archiveren, en uitpakken zonder dat die programma's geïnstalleerd zijn, omdat Commander ze zelf ondersteunt.

Verder biedt het een zeer krachtig hulpmiddel voor uitgebreid hernoemen, synchroniseren van directory's, vergelijken van bestanden op inhoud, een FTP-client, netwerktoegang en meer. En tot slot kunt u in Total Commander uw eigen Startmenu maken, helemaal naar wens, zodat u het Startmenu van Windows helemaal niet nodig hebt.

Op de officiële website vindt u ook veel plug-ins die de functies uitbreiden, maar dat laten we aan u over.

### De meest gebruikte handelingen en hun sneltoetsen

- Tab: wisselen tussen de panelen
- Alt+F1 en Alt+F2: station wisselen in het linker- of rechterpaneel
- F5: kopiëren
- F6: verplaatsen
- F7: nieuwe map
- F8 of Delete: verwijderen
- Shift+F5: kopie van een bestand of map op dezelfde plek onder een nieuwe naam
- Shift+F6: hernoemen
- Alt+F5: archief maken
- Alt+F6: archief uitpakken
- F2: paneel vernieuwen
- F3: bekijken (Lister)
- F4: bewerken (tekstbestanden, standaard in Kladblok)

Total Commander dekt bijna alle functies af met sneltoetsen, en u vindt ze allemaal in de officiële help. De lijst hierboven is het minimum om uw weg te vinden als u net met Total Commander begint.

Het meeste werk in deze JAWS-scripts en deze NVDA-add-on draait erom dat alles rond de panelen, alle dialoogvensters en extra vensters goed wordt gelezen en dat al hun informatie beschikbaar is, zodat u weet wat u doet. Omdat Commander werkelijk uitstekende sneltoetsen heeft, voegen de scripts er maar een paar eigen toe: alleen wat bovenop de gewone opdrachten van Commander en van de schermlezer nodig was.

Daarover hieronder meer.

## Bestandspanelen

### Bewegen

- Met pijl omhoog en pijl omlaag gaat u door bestanden en mappen.
- Het item ".." leidt terug naar de bovenliggende map, en u hoort ook waarheen, bijvoorbeeld ".. Documenten".
- F2 en Ctrl+R vernieuwen het paneel met een kort geluid.

### Wisselen tussen de panelen

Total Commander is verdeeld in een linker- en een rechterpaneel, waartussen u wisselt met Tab. Bij het wisselen wordt het paneel gemeld (links of rechts), en als het paneel meerdere tabs open heeft ook het nummer van de actieve tab, daarna het item waarop u staat.

### Markeren

In Total Commander markeert men traditioneel met de Insert-toets. Omdat Insert standaard de toets van de schermlezer is, was dat wat omslachtig. Gelukkig kan Total Commander ook markeren met de spatiebalk, en dat loste het probleem op.

Als u op een item de spatiebalk indrukt, hoort u "geselecteerd", en nog een keer op hetzelfde item geeft "niet geselecteerd". Meerdere items markeert u eenvoudig door met de pijltoetsen door de lijst te gaan en onderweg met de spatiebalk te markeren wat u nodig hebt. Anders dan in Windows Verkenner hoeft u Ctrl niet ingedrukt te houden.

Let op: de spatiebalk op een map berekent de grootte van de map en toont die in plaats van &lt;DIR&gt; in de kolom grootte in de weergave Lang. Bij grote mappen kan dat even duren; u kunt het uitzetten in het menu Configuratie, Opties, pagina Werking.

De Insert-toets heeft zijn rol niet helemaal verloren: twee keer snel ingedrukt markeert hij nog steeds, maar hij gedraagt zich iets anders dan de spatiebalk. Na het markeren gaat Insert automatisch naar het volgende item, zodat u bijvoorbeeld hoort "Document 1.docx geselecteerd, Document 2.docx". Een map markeren met Insert berekent de grootte niet.

De verschillen tussen de twee toetsen zijn klein, en welke u ook kiest, u gaat niet de fout in. Insert is handig als u meerdere bestanden achter elkaar markeert, omdat hij zelf doorgaat. De spatiebalk heeft als voordeel dat u maar één keer drukt en makkelijker de grootte van de map krijgt. Het is gewoon een kwestie van gewoonte.

### Kolommen en details

- Alt+1 tot Alt+9: de kolommen na de naam, met de kop uit de kolomkoppen, bijvoorbeeld "Grootte: 99". De kolommen volgen de volgorde in Total Commander, dus ze werken in elke weergave en met uw eigen kolommen. In de weergave Lang: Alt+1 grootte, Alt+2 datum en tijd, Alt+3 attributen. Een kolom die niet bestaat: "Niet beschikbaar". Twee keer snel ingedrukt: alle kolomgegevens van het item in een overzichtsvenster.
- De hele rij van het item met positie: de schermlezertoets en pijl omhoog (Insert+pijl omhoog). Als u NVDA gebruikt met de laptopindeling: NVDA+L.
- De statusbalk van het actieve paneel (aantal en grootte van de gemarkeerde items): met JAWS Insert+Page Down; met NVDA NVDA+End (in de laptopindeling NVDA+Shift+End). Bij NVDA: End is de toets in het blok met de pijltoetsen, niet End op het numerieke toetsenbord, omdat de NVDA-toets met de numerieke End een eigen NVDA-opdracht is.
- De statusbalk en vrije ruimte van het andere paneel, bijvoorbeeld om het doel te controleren voor het kopiëren: met JAWS Shift+Insert+Page Down; met NVDA NVDA+Shift+End. Bij NVDA in de laptopindeling heeft deze opdracht geen standaardtoets, omdat NVDA+Shift+End daar de statusbalk is; wijs er zelf een toe onder Opties, Invoerhandelingen, categorie Total Commander.
- Alt+Shift+P: het actieve paneel en zijn pad, bijvoorbeeld "Linkerpaneel, c:\Documenten". Twee keer snel ingedrukt wordt het pad naar het klembord gekopieerd.

### Weergaven en sorteren

In Total Commander kunt u bestanden en mappen op veel manieren weergeven en ordenen. Alle mogelijkheden en hun sneltoetsen vindt u in het menu Weergave. De scripts en de add-on zorgen er alleen voor dat elke keuze goed wordt uitgesproken, met de eigen namen van Commander.

### Mapstructuur

Ctrl+F8 toont de mapstructuur in het actieve paneel. U beweegt met de pijltoetsen: pijl rechts opent een gesloten tak, en pijl links sluit een open tak, zoals in elke klassieke boomweergave.

Alt+F10 opent een apart venster met de mapstructuur. Daar zijn alle takken van begin af aan open en kunnen ze niet gesloten worden; met de pijltoetsen hoort u de naam en het niveau van de map.

## Directorytabs

Sinds versie 6.0 (2003) heeft Total Commander ook tabs in de panelen, zoals u die al jaren kent uit webbrowsers en andere programma's. Dat breidt de mogelijkheden flink uit: u bent niet meer beperkt tot twee mappen, links en rechts, maar kunt er bijna zoveel als u wilt open hebben in tabs, wat bij intensiever werk erg handig is.

Naast alle opdrachten van Commander voor tabs kunt u met de scripts of de add-on ook deze sneltoetsen gebruiken:

- Ctrl+1 tot Ctrl+9: naar de tab met dat nummer. Twee keer snel ingedrukt: u hoort ook het pad. Als u Ctrl+4 indrukt en maar drie tabs open hebt, hoort u "Niet beschikbaar".
- Ctrl+Tab, Ctrl+Shift+Tab: volgende en vorige tab, in een kringloop.
- Alt+Shift+T: de open tab, bijvoorbeeld "Tab 2 van 3", en het pad. Twee keer snel ingedrukt: het tabmenu, dat Total Commander anders alleen met de rechtermuisknop opent.

Vergrendelde tabs herkent u aan het teken * in de naam, dus zet die instelling in de configuratie (Directorytabs) niet uit.

Alle handelingen met tabs (openen, sluiten, wisselen) worden gemeld.

### De lijst met tabs en de mapgeschiedenis

Ctrl+Shift+A opent de lijst met tabs, en Alt+pijl omlaag de mapgeschiedenis. Bij het openen hoort u "Tabs" of "Mapgeschiedenis". De pijltoetsen lezen het item, ook als het hetzelfde is als het vorige. Enter opent het item en Escape sluit de lijst.

- Lijst met tabs: het item en zijn positie in zijn deel, bijvoorbeeld "Documenten, 2 van 4". Als u naar de gesloten tabs gaat, hoort u de kop van Total Commander "Onlangs gesloten tabbladen", en als u teruggaat "Tabs".
- Mapgeschiedenis: het bovenste deel bevat de meest bezochte mappen met het aantal bezoeken. Het onderste deel bevat de recente. Als u tussen de delen gaat, hoort u "Meest bezocht" of "Recent". De positie wordt niet gezegd, omdat de geschiedenis langer is dan het venster.

Met Page Up en Page Down springt u tussen de groepen in deze lijsten.

## Kleine besturingselementen

### Snel zoeken

Snel zoeken, vergelijkbaar met het springen op de eerste letter in Windows Verkenner, begint zodra u de naam typt van het item dat u zoekt. Anders dan in Verkenner, waar u vrij weinig tijd hebt, opent hier een invoerveld en hoeft u zich niet te haasten. Hoe meer tekens u typt, hoe minder items er in het paneel overblijven. Escape sluit het zoekveld, en met pijl omhoog en pijl omlaag kiest u een resultaat. U verlaat de lijst met resultaten via het item "..", met Backspace of met Alt+pijl links.

### Opdrachtregel

Total Commander heeft een eigen opdrachtregel, zodat u niet steeds de opdrachtprompt van Windows of PowerShell hoeft te openen. U komt er met pijl links of rechts en typt of plakt er opdrachten.

Alt+F8: geschiedenis van de opdrachtregel.

Als u Total Commander binnenkomt of terugkeert uit een dialoogvenster, hoort u alleen "Total Commander", niet de hele titel met gebruikersnaam en licentiehouder. De gewone opdracht van uw schermlezer voor de venstertitel geeft nog steeds de hele titel.

## Dialoogvensters

Dankzij de scripts en de add-on worden alle dialoogvensters (kopiëren, inpakken, FTP-overdracht en andere) goed gelezen. Een heel dialoogvenster leest u met Insert+B, en een samenvatting van de voortgang van het kopiëren met Insert+Page Down in JAWS of NVDA+End in NVDA.

Tijdens kopiëren, verplaatsen en verwijderen zegt de schermlezer om de 25 seconden uit zichzelf het huidige bestand en het totale percentage.

## Lister (F3)

- Alle opdrachten en resultaten worden uitgesproken.
- Om tekstbestanden met de pijltoetsen te lezen, moet de tekstcursor aan staan (F6 zet hem aan en uit).
- Positie in het bestand: Insert+Page Down in JAWS, NVDA+End in NVDA.
- Plus en min maken de tekst groter of kleiner, met melding en geluid; Ctrl+0 herstelt de opgeslagen grootte.

## Korte handleidingen

### Uitgebreid hernoemen

1. Markeer in het paneel de bestanden die u wilt hernoemen.
2. Ctrl+M opent Uitgebreid hernoemen.
3. Typ in het veld "Hernoemmasker: bestandsnaam" de nieuwe vorm van de naam. [N] is de oude naam, [C] een teller; bijvoorbeeld "Vakantie [C]" geeft Vakantie 1, Vakantie 2 enzovoort.
4. Typ zo nodig in de velden "Zoeken naar" en "Vervangen door" wat in de namen vervangen moet worden.
5. Alt+Shift+V opent een overzicht van alle oude en nieuwe namen. Controleer ze en keer terug met Escape.
6. Ga met Tab naar de knop Start! en druk op Enter.
7. Als u niet tevreden bent met het resultaat, zet de knop Herstellen de oude namen terug.

### Directory's synchroniseren

1. Open in het linkerpaneel de ene map en in het rechterpaneel de andere.
2. Kies in het menu Opdracht Directory's synchroniseren.
3. Vink naar wens Subdirectory's, Op inhoud of Asymmetrisch aan.
4. Druk op de knop Vergelijken.
5. Ga met de pijltoetsen door de resultaten. Bij elk bestand hoort u wat ermee gaat gebeuren, en de spatiebalk wijzigt de handeling.
6. Alt+Shift+V opent een overzicht: wat wordt gekopieerd, verwijderd of overgeslagen, met de aantallen.
7. De knop Synchroniseren opent een dialoogvenster met de kopieerrichtingen; als u bevestigt, begint de synchronisatie.

### Bestanden vergelijken op inhoud

1. Zet de cursor op het ene bestand in het linkerpaneel en het andere in het rechterpaneel, of markeer twee bestanden in hetzelfde paneel.
2. Kies in het menu Bestand Vergelijken op inhoud.
3. U hoort beide bestanden en het aantal afwijkingen.
4. De knoppen Volgende afwijking en Vorige afwijking leiden van afwijking naar afwijking. Met NVDA: u hoort de regel uit het linker-, daarna uit het rechterbestand. Met JAWS: de regels zijn alleen te horen in de Wijzigingsmodus, en daarbuiten alleen de statusbalk, omdat daar niet te weten is welke afwijking de huidige is.
5. Alt+Shift+V opent een overzicht van alle afwijkingen met beide regels en waarin de regel verschilt.
6. Om regels van de ene kant naar de andere te kopiëren, zet u de Wijzigingsmodus aan, gaat u naar de regel en kopieert u hem met "Kopiëren ->" of "Kopiëren <-". De wijzigingen worden opgeslagen bij het sluiten van het venster.

## Systeeminformatie (menu Opdracht)

- Met JAWS: Insert+B leest het venster, en de venstervirtualisatie van JAWS (Insert+Alt+W) toont alle gegevens.
- Met NVDA: de gegevens van het gekozen tabblad worden bij het openen en bij het wisselen van tabblad regel voor regel gelezen, en Alt+Shift+V toont ze in een virtueel venster.

## Bekende beperkingen

Eigen kolommen maken en bewerken is nog niet mogelijk, omdat de Tab-toets sommige velden in dat dialoogvenster niet bereikt. We proberen dat in een latere versie op te lossen.
