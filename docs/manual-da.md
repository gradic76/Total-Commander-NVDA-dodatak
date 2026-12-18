# Blind Commander by Nemoviz

Tilføjelse til JAWS og NVDA.

## Før du begynder

Denne vejledning beskriver kun det, som scripts og tilføjelsen ændrer eller tilføjer. Alt andet i Total Commander virker, som dets hjælp beskriver, og din skærmlæser læser det selv.

Navne og tekster, der kommer fra Total Commander (rudernes navne, kolonneoverskrifter, navne på visninger), udtales på Total Commanders sprog. Eksemplerne i denne vejledning er fra det danske Total Commander.

## Hjælp i programmet

- Hvis du bruger JAWS: Insert+F1 giver hjælp til det sted, du er (rude, Lister, sammenligning, synkronisering, listen over faneblade). Insert+H giver listen over scripttaster, og Insert+F1 trykket to gange hurtigt åbner hele vejledningen. Insert+Q siger scriptenes version.
- Hvis du bruger NVDA: tilføjelsens hjælp åbnes fra tilføjelsesstyring. Alle tilføjelsens taster kan ændres under Opsætning, Håndter kommandoer, kategorien Total Commander.

## Introduktion og grundlag

Total Commander, som indtil 2002 hed Windows Commander, opstod som en Windows-udgave af Norton Commander til DOS. Norton Commander var en DOS-brugerflade, der gjorde arbejdet på kommandolinjen lettere, og i DOS-tiden, ja selv under de tidlige Windows 3.x, var der næppe en computer uden den. Med Windows 95 og senere udgaver mistede den sin mening, fordi den havde visse begrænsninger. Symantec udsendte Norton Commander 95, men den var meget langsom og tung og slog aldrig an. I mellemtiden begyndte den schweiziske programmør Christian Ghisler i 1993 at udvikle Windows Commander, som han senere omdøbte til Total Commander på grund af ordet "Windows" i navnet. I praksis viste den sig bedre og mere kapabel, brugerne tog den til sig, og den udvikles stadig i dag. Læs mere på www.ghisler.com.

Grundprincippet er, at du har to ruder åbne på samme tid, venstre og højre. Hver viser en mappe på dit drev, for eksempel C:\Windows og D:\Dokumenter. Med tastaturgenveje kan du udføre en lang række handlinger med filer og mapper mellem de to ruder. Ud over de almindelige handlinger kan du pakke, altså arkivere, og udpakke de mest almindelige formater som .zip, .rar og .7z uden at have programmerne installeret, fordi Commander selv understøtter dem.

Desuden byder den på en meget kraftig multi-omdøbning, synkronisering af mapper, sammenligning af filer efter indhold, en FTP-klient, netværksadgang og mere. Og sidst, men ikke mindst, kan du i Total Commander lave din egen Start-menu helt efter ønske, så du slet ikke behøver Windows' Start-menu.

På det officielle websted finder du også mange plugins, der udvider funktionerne, men det overlader vi til dig.

### De mest almindelige handlinger og deres genveje

- Tab: skift mellem ruderne
- Alt+F1 og Alt+F2: skift drev i venstre eller højre rude
- F5: kopier
- F6: flyt
- F7: ny mappe
- F8 eller Delete: slet
- Shift+F5: kopi af en fil eller mappe samme sted under et nyt navn
- Shift+F6: omdøb
- Alt+F5: opret et arkiv
- Alt+F6: udpak et arkiv
- F2: opdater ruden
- F3: vis (Lister)
- F4: rediger (tekstfiler, som standard i Notesblok)

Total Commander dækker næsten alle funktioner med tastaturgenveje, og du finder dem alle i dets officielle hjælp. Listen ovenfor er det mindste, du har brug for for at finde rundt, hvis du lige er begyndt med Total Commander.

Det meste af arbejdet i disse JAWS-scripts og denne NVDA-tilføjelse går ud på, at alt omkring ruderne, alle dialoger og ekstra vinduer læses rigtigt, og at alle deres oplysninger er tilgængelige, så du ved, hvad du gør. Da Commander virkelig har fremragende genveje, tilføjer scripts kun få egne: kun det, der skulle tilføjes ud over Commander og skærmlæserens sædvanlige kommandoer.

Mere om det nedenfor.

## Filruder

### Bevægelse

- Med pil op og pil ned bevæger du dig gennem filer og mapper.
- Elementet ".." fører tilbage til den overordnede mappe, og du hører også, hvor det fører hen, for eksempel ".. Dokumenter".
- F2 og Control+R opdaterer ruden med en kort lyd.

### Skift mellem ruderne

Total Commander er delt i en venstre og en højre rude, som du skifter mellem med Tab. Når du skifter, annonceres ruden (venstre eller højre), og hvis ruden har flere faneblade åbne, også nummeret på det aktive faneblad, derefter det element, du står på.

### Markering

I Total Commander markerer man traditionelt med Insert-tasten. Da Insert som standard er skærmlæserens tast, var det lidt besværligt. Heldigvis kan Total Commander også markere med mellemrumstasten, og det løste problemet.

Når du trykker på mellemrumstasten på et element, hører du "valgt", og et nyt tryk på samme element giver "ikke valgt". Flere elementer markerer du ganske enkelt ved at bevæge dig gennem listen med piletasterne og undervejs markere det, du skal bruge, med mellemrumstasten. I modsætning til Windows Stifinder behøver du ikke holde Control nede.

Bemærk: mellemrumstasten på en mappe beregner mappens størrelse og viser den i stedet for &lt;DIR&gt; i størrelseskolonnen i visningen Lang visning. For store mapper kan det tage tid; du kan slå det fra i menuen Opsætning, Indstillinger, siden Operation.

Insert-tasten har ikke helt mistet sin rolle: trykket to gange hurtigt markerer den stadig, men den opfører sig lidt anderledes end mellemrumstasten. Efter markeringen går Insert automatisk videre til næste element, så du hører for eksempel "Dokument 1.docx valgt, Dokument 2.docx". Markering af en mappe med Insert beregner ikke dens størrelse.

Forskellene mellem de to taster er små, og uanset hvilken du vælger, går du ikke galt. Insert er praktisk, når du markerer flere filer i træk, fordi den selv går videre. Mellemrumstasten har den fordel, at du kun trykker én gang og lettere får mappens størrelse. Det er bare en vanesag.

### Kolonner og detaljer

- Alt+1 til Alt+9: kolonnerne efter navnet, med overskriften fra kolonnehovedet, for eksempel "Størrelse: 99". Kolonnerne følger rækkefølgen i Total Commander, så de virker i enhver visning og med dine egne kolonner. I visningen Lang visning: Alt+1 størrelse, Alt+2 dato og klokkeslæt, Alt+3 attributter. En kolonne, der ikke findes: "Ikke tilgængelig". Trykket to gange hurtigt: alle elementets kolonnedata i et oversigtsvindue.
- Hele elementets række med position: skærmlæsertasten og pil op (Insert+pil op). Hvis du bruger NVDA med tastaturlayoutet til bærbar: NVDA+L.
- Statuslinjen for den aktive rude (antal og størrelse af markerede): med JAWS Insert+Page Down; med NVDA NVDA+End (i layoutet til bærbar NVDA+Shift+End). Med NVDA: End er tasten i blokken med piletasterne, ikke End på det numeriske tastatur, fordi NVDA-tasten med den numeriske End er NVDA's egen kommando.
- Statuslinjen og den ledige plads i den anden rude, for eksempel for at tjekke destinationen før kopiering: med JAWS Shift+Insert+Page Down; med NVDA NVDA+Shift+End. Med NVDA i layoutet til bærbar har denne kommando ingen standardtast, fordi NVDA+Shift+End der er statuslinjen; tildel den din egen under Opsætning, Håndter kommandoer, kategorien Total Commander.
- Alt+Shift+P: den aktive rude og dens sti, for eksempel "Venstre rude, c:\Dokumenter". Trykket to gange hurtigt kopieres stien til udklipsholderen.

### Visninger og sortering

I Total Commander kan du vise og ordne filer og mapper på mange måder. Alle muligheder og deres genveje finder du i menuen Vis. Scripts og tilføjelsen sørger kun for, at hvert valg udtales rigtigt, med Commanders egne navne.

### Mappetræ

Control+F8 viser mappetræet i den aktive rude. Du bevæger dig med piletasterne: pil højre åbner en lukket gren, og pil venstre lukker en åben, som i enhver klassisk trævisning.

Alt+F10 åbner et separat vindue med mappetræet. Her er alle grene åbne fra start og kan ikke lukkes; med piletasterne hører du mappens navn og niveau.

## Faneblade

Siden version 6.0 (2003) har Total Commander også faneblade i ruderne, som dem du i årevis har kendt fra webbrowsere og andre programmer. Det udvider mulighederne betydeligt: du er ikke længere begrænset til to mapper, venstre og højre, men kan have næsten så mange åbne i faneblade, som du vil, hvilket er meget praktisk ved mere intensivt arbejde.

Ud over alle Commanders kommandoer til faneblade kan du med scripts eller tilføjelsen også bruge disse genveje:

- Control+1 til Control+9: skift til fanebladet med det nummer. Trykket to gange hurtigt: du hører også dets sti. Hvis du trykker Control+4 og kun har tre faneblade åbne, hører du "Ikke tilgængelig".
- Control+Tab, Control+Shift+Tab: næste og forrige faneblad, i ring.
- Alt+Shift+T: det åbne faneblad, for eksempel "Faneblad 2 af 3", og dets sti. Trykket to gange hurtigt: fanebladsmenuen, som Total Commander ellers kun åbner med højreklik.

Låste faneblade kendes på tegnet * i navnet, så slå ikke den indstilling fra i opsætningen (Faneblade).

Alle handlinger med faneblade (åbne, lukke, skifte) annonceres.

### Listen over faneblade og mappehistorikken

Control+Shift+A åbner listen over faneblade, og Alt+pil ned mappehistorikken. Når de åbnes, hører du "Faneblade" eller "Mappehistorik". Piletasterne læser elementet, også når det er det samme som det forrige. Enter åbner elementet, og Escape lukker listen.

- Listen over faneblade: elementet og dets position i sin del, for eksempel "Dokumenter, 2 af 4". Når du går ind i de lukkede faneblade, hører du Total Commanders overskrift "Faneblade lukket for nyligt", og når du går tilbage, "Faneblade".
- Mappehistorik: den øverste del indeholder de mest besøgte mapper med antal besøg. Den nederste del indeholder de seneste. Når du går mellem delene, hører du "Mest besøgte" eller "Seneste". Positionen siges ikke, fordi historikken er længere end vinduet.

Med Page Up og Page Down springer du mellem grupperne i disse lister.

## Små kontroller

### Hurtigsøgning

Hurtigsøgningen, der ligner springet efter første bogstav i Windows Stifinder, starter, når du begynder at skrive navnet på det element, du søger. I modsætning til Stifinder, hvor du har ret kort tid, åbnes her et indtastningsfelt, og du behøver ikke skynde dig. Jo flere tegn du skriver, jo færre elementer bliver der tilbage i ruden. Escape lukker søgefeltet, og med pil op og pil ned vælger du et resultat. Du forlader resultatlisten via elementet "..", med Backspace eller med Alt+pil venstre.

### Kommandolinje

Total Commander har sin egen kommandolinje, så du ikke hele tiden skal åbne Windows' kommandoprompt eller PowerShell. Du kommer til den med pil venstre eller højre og skriver eller indsætter kommandoer der.

Alt+F8: kommandolinjens historik.

Når du går ind i Total Commander og vender tilbage fra en dialog, hører du kun "Total Commander", ikke hele titlen med brugernavn og licensindehaver. Din skærmlæsers sædvanlige kommando for vinduets titel giver stadig hele titlen.

## Dialoger

Takket være scripts og tilføjelsen læses alle dialoger (kopiering, pakning, FTP-overførsel og andre) korrekt. En hel dialog læser du med Insert+B, og en opsummering af kopieringens fremskridt med Insert+Page Down i JAWS eller NVDA+End i NVDA.

Under kopiering, flytning og sletning siger skærmlæseren af sig selv hvert 25. sekund den aktuelle fil og den samlede procent.

## Lister (F3)

- Alle kommandoer og resultater udtales.
- For at læse tekstfiler med piletasterne skal tekstmarkøren være slået til (F6 slår den til og fra).
- Positionen i filen: Insert+Page Down i JAWS, NVDA+End i NVDA.
- Plus og minus gør skriften større eller mindre, med annoncering og lyd; Control+0 gendanner den gemte størrelse.

## Korte vejledninger

### Multi-omdøbning

1. Marker i ruden de filer, du vil omdøbe.
2. Control+M åbner Multi-omdøbning.
3. Skriv den nye form for navnet i feltet "Omdøb maske: Filnavn". [N] er det gamle navn, [C] en tæller; for eksempel giver "Ferie [C]" Ferie 1, Ferie 2 og så videre.
4. Skriv om nødvendigt i felterne "Søg efter" og "Erstat med", hvad der skal erstattes i navnene.
5. Alt+Shift+V åbner en oversigt over alle gamle og nye navne. Tjek dem, og vend tilbage med Escape.
6. Gå med Tab til knappen Start!, og tryk Enter.
7. Hvis du ikke er tilfreds med resultatet, henter knappen Fortryd de gamle navne tilbage.

### Synkroniser mapper

1. Åbn én mappe i venstre rude og en anden i højre.
2. Vælg Synkroniser mapper i menuen Kommandoer.
3. Afkryds efter ønske Undermapper, Efter indhold eller Asymmetrisk.
4. Tryk på knappen Sammenlign.
5. Gå gennem resultaterne med piletasterne. Ved hver fil hører du, hvad der vil ske med den, og mellemrumstasten ændrer handlingen.
6. Alt+Shift+V åbner en oversigt: hvad der kopieres, slettes eller springes over, med tallene.
7. Knappen Synkroniser åbner en dialog med kopiretningerne; når du bekræfter, starter synkroniseringen.

### Sammenlign filers indhold

1. Stil markøren på én fil i venstre rude og den anden i højre, eller marker to filer i samme rude.
2. Vælg Sammenlign indhold i menuen Fil.
3. Du hører begge filer og antallet af forskelle.
4. Knapperne Næste forskel og Forrige forskel fører fra forskel til forskel. Med NVDA: du hører linjen fra venstre, så fra højre fil. Med JAWS: linjerne høres kun i tilstanden Rediger, og uden for den kun statuslinjen, fordi man der ikke kan vide, hvilken forskel der er den aktuelle.
5. Alt+Shift+V åbner en oversigt over alle forskelle med begge linjer og det, linjen adskiller sig i.
6. For at kopiere linjer fra den ene side til den anden slår du Rediger til, går til linjen og kopierer den med "Kopier ->" eller "Kopier <-". Ændringerne gemmes, når vinduet lukkes.

## System Information (menuen Kommandoer)

- Med JAWS: Insert+B læser vinduet, og JAWS' vinduesvirtualisering (Insert+Alt+W) viser alle data.
- Med NVDA: dataene for det valgte faneblad læses ved åbning og ved skift af faneblad, linje for linje, og Alt+Shift+V viser dem i et virtuelt vindue.

## Kendte begrænsninger

Oprettelse og redigering af egne kolonner er endnu ikke mulig, fordi Tab-tasten ikke når nogle af felterne i den dialog. Vi forsøger at løse det i en senere version.
