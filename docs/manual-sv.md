# Blind Commander by Nemoviz

Tillägg för JAWS och NVDA.

## Innan du börjar

Den här handboken beskriver bara det som skripten och tillägget ändrar eller lägger till. Allt annat i Total Commander fungerar som dess hjälp beskriver, och din skärmläsare läser det själv.

Namn och texter som kommer från Total Commander (panelernas namn, kolumnrubriker, namn på visningslägen) uttalas på Total Commanders språk. Exemplen i handboken kommer från svenska Total Commander.

## Hjälp i programmet

- Om du använder JAWS: Insert+F1 ger hjälp för platsen där du är (panel, Lister, jämförelse, synkronisering, listan över flikar). Insert+H ger listan över skripttangenter, och Insert+F1 tryckt två gånger snabbt öppnar hela handboken. Insert+Q säger skriptens version.
- Om du använder NVDA: tilläggets hjälp öppnas från tilläggshanteringen. Alla tilläggets tangenter kan ändras under Inställningar, Inmatningsgester, kategorin Total Commander.

## Introduktion och grunder

Total Commander, som fram till 2002 hette Windows Commander, kom till som en Windows-version av Norton Commander för DOS. Norton Commander var ett DOS-gränssnitt som gjorde arbetet på kommandoraden enklare, och under DOS-tiden, ja till och med under de tidiga Windows 3.x, fanns det knappt en dator utan den. Med Windows 95 och senare versioner förlorade den sin mening, eftersom den hade vissa begränsningar. Symantec gav ut Norton Commander 95, men den var mycket långsam och tung och slog aldrig igenom. Under tiden började den schweiziske programmeraren Christian Ghisler 1993 utveckla Windows Commander, som han senare döpte om till Total Commander på grund av ordet "Windows" i namnet. I praktiken visade den sig bättre och mer kapabel, användarna tog den till sig, och den utvecklas än i dag. Läs mer på www.ghisler.com.

Grundprincipen är att du har två paneler öppna samtidigt, vänster och höger. Var och en visar en mapp på din disk, till exempel C:\Windows och D:\Dokument. Med kortkommandon kan du göra en lång rad åtgärder med filer och mappar mellan de två panelerna. Utöver de vanliga åtgärderna kan du packa, alltså arkivera, och packa upp de vanligaste formaten som .zip, .rar och .7z utan att ha programmen installerade, eftersom Commander själv stöder dem.

Dessutom erbjuder den ett mycket kraftfullt massomdöpningsverktyg, synkronisering av mappar, jämförelse av filer efter innehåll, en FTP-klient, nätverksåtkomst och mer. Och sist men inte minst kan du i Total Commander göra din egen Start-meny helt efter dina önskemål, så att du inte alls behöver Windows Start-meny.

På den officiella webbplatsen hittar du också många insticksprogram som utökar funktionerna, men det lämnar vi åt dig.

### De vanligaste åtgärderna och deras kortkommandon

- Tab: växla mellan panelerna
- Alt+F1 och Alt+F2: byt enhet i vänster eller höger panel
- F5: kopiera
- F6: flytta
- F7: ny mapp
- F8 eller Delete: ta bort
- Shift+F5: kopia av en fil eller mapp på samma plats under ett nytt namn
- Shift+F6: byt namn
- Alt+F5: skapa ett arkiv
- Alt+F6: packa upp ett arkiv
- F2: uppdatera panelen
- F3: visa (Lister)
- F4: redigera (textfiler, som standard i Anteckningar)

Total Commander täcker nästan alla funktioner med kortkommandon, och du hittar alla i dess officiella hjälp. Listan ovan är det minsta du behöver för att hitta rätt om du just har börjat med Total Commander.

Det mesta av arbetet i de här JAWS-skripten och det här NVDA-tillägget går ut på att allt runt panelerna, alla dialogrutor och extra fönster läses rätt och att all deras information är tillgänglig, så att du vet vad du gör. Eftersom Commander har verkligen utmärkta kortkommandon lägger skripten bara till ett fåtal egna: bara det som behövde läggas till utöver Commanders och skärmläsarens vanliga kommandon.

Mer om det nedan.

## Filpaneler

### Förflyttning

- Med pil upp och pil ned går du genom filer och mappar.
- Objektet ".." leder tillbaka till den överordnade mappen, och du hör också vart det leder, till exempel ".. Dokument".
- F2 och Ctrl+R uppdaterar panelen med ett kort ljud.

### Växla mellan panelerna

Total Commander är delat i en vänster och en höger panel, som du växlar mellan med Tab. När du växlar sägs panelen (vänster eller höger), och om panelen har flera flikar öppna även numret på den aktiva fliken, därefter objektet du står på.

### Markering

I Total Commander markerar man traditionellt med Insert-tangenten. Eftersom Insert som standard är skärmläsarens tangent var det lite besvärligt. Lyckligtvis kan Total Commander också markera med blanksteg, och det löste problemet.

När du trycker blanksteg på ett objekt hör du "markerad", och ett nytt tryck på samma objekt ger "inte markerad". Flera objekt markerar du helt enkelt genom att gå genom listan med piltangenterna och under tiden markera det du behöver med blanksteg. Till skillnad från Utforskaren i Windows behöver du inte hålla ned Ctrl.

Observera: blanksteg på en mapp beräknar mappens storlek och visar den i stället för &lt;DIR&gt; i storlekskolumnen i visningsläget Lång. För stora mappar kan det ta tid; du kan stänga av det i menyn Konfigurera, Generella inställningar, sidan Funktioner.

Insert-tangenten har inte helt förlorat sin roll: tryckt två gånger snabbt markerar den fortfarande, men den beter sig lite annorlunda än blanksteg. Efter markeringen går Insert automatiskt vidare till nästa objekt, så du hör till exempel "Dokument 1.docx markerad, Dokument 2.docx". Att markera en mapp med Insert beräknar inte dess storlek.

Skillnaderna mellan de två tangenterna är små, och vilken du än väljer går du inte fel. Insert är praktisk när du markerar flera filer i rad, eftersom den går vidare av sig själv. Blanksteg har fördelen att du bara trycker en gång och lättare får mappens storlek. Det är bara en vanesak.

### Kolumner och detaljer

- Alt+1 till Alt+9: kolumnerna efter namnet, med rubriken från kolumnhuvudet, till exempel "Storlek: 99". Kolumnerna följer ordningen i Total Commander, så de fungerar i alla visningslägen och med dina egna kolumner. I visningsläget Lång: Alt+1 storlek, Alt+2 datum och tid, Alt+3 attribut. En kolumn som inte finns: "Inte tillgängligt". Tryckt två gånger snabbt: alla objektets kolumndata i ett översiktsfönster.
- Objektets hela rad med position: skärmläsartangenten och pil upp (Insert+pil upp). Om du använder NVDA med tangentbordslayouten för bärbar dator: NVDA+L.
- Statusraden för den aktiva panelen (antal och storlek på markerade): med JAWS Insert+Page Down; med NVDA NVDA+End (i layouten för bärbar dator NVDA+Shift+End). Med NVDA: End är tangenten i blocket med piltangenterna, inte End på det numeriska tangentbordet, eftersom NVDA-tangenten med numerisk End är NVDA:s egen kommando.
- Statusraden och ledigt utrymme i den andra panelen, till exempel för att kontrollera målet före kopiering: med JAWS Shift+Insert+Page Down; med NVDA NVDA+Shift+End. Med NVDA i layouten för bärbar dator har kommandot ingen standardtangent, eftersom NVDA+Shift+End där är statusraden; tilldela den en egen under Inställningar, Inmatningsgester, kategorin Total Commander.
- Alt+Shift+P: den aktiva panelen och dess sökväg, till exempel "Vänster panel, c:\Dokument". Tryckt två gånger snabbt kopieras sökvägen till urklipp.

### Visningslägen och sortering

I Total Commander kan du visa och ordna filer och mappar på många sätt. Alla möjligheter och deras kortkommandon finns i menyn Visa. Skripten och tillägget ser bara till att varje val uttalas rätt, med Commanders egna namn.

### Mappträd

Ctrl+F8 visar mappträdet i den aktiva panelen. Du rör dig med piltangenterna: pil höger öppnar en stängd gren och pil vänster stänger en öppen, som i vilken klassisk trädvy som helst.

Alt+F10 öppnar ett separat fönster med mappträdet. Här är alla grenar öppna från början och kan inte stängas; med piltangenterna hör du mappens namn och nivå.

## Mappflikar

Sedan version 6.0 (2003) har Total Commander också flikar i panelerna, sådana du i åratal har känt igen från webbläsare och andra program. Det utökar möjligheterna avsevärt: du är inte längre begränsad till två mappar, vänster och höger, utan kan ha nästan hur många som helst öppna i flikar, vilket är mycket praktiskt vid mer intensivt arbete.

Utöver alla Commanders kommandon för flikar kan du med skripten eller tillägget även använda dessa kortkommandon:

- Ctrl+1 till Ctrl+9: växla till fliken med det numret. Tryckt två gånger snabbt: du hör också dess sökväg. Om du trycker Ctrl+4 och bara har tre flikar öppna hör du "Inte tillgängligt".
- Ctrl+Tab, Ctrl+Shift+Tab: nästa och föregående flik, i ring.
- Alt+Shift+T: den öppna fliken, till exempel "Flik 2 av 3", och dess sökväg. Tryckt två gånger snabbt: flikmenyn, som Total Commander annars bara öppnar med högerklick.

Låsta flikar känns igen på tecknet * i namnet, så stäng inte av den inställningen i konfigurationen (Mappflikar).

Alla åtgärder med flikar (öppna, stänga, växla) sägs.

### Listan över flikar och mapphistoriken

Ctrl+Shift+A öppnar listan över flikar och Alt+pil ned mapphistoriken. När de öppnas hör du "Flikar" eller "Mapphistorik". Piltangenterna läser objektet, även när det är samma som det föregående. Enter öppnar objektet och Escape stänger listan.

- Listan över flikar: objektet och dess position i sin del, till exempel "Dokument, 2 av 4". När du går in bland de stängda flikarna hör du Total Commanders rubrik "Nyligen stängda flikar", och när du går tillbaka "Flikar".
- Mapphistorik: den övre delen innehåller de mest besökta mapparna med antalet besök. Den nedre delen innehåller de senaste. När du går mellan delarna hör du "Mest besökta" eller "Senaste". Positionen sägs inte, eftersom historiken är längre än fönstret.

Med Page Up och Page Down hoppar du mellan grupperna i dessa listor.

## Små kontroller

### Snabbsökning

Snabbsökningen, som liknar hoppet efter första bokstaven i Utforskaren i Windows, startar när du börjar skriva namnet på objektet du söker. Till skillnad från Utforskaren, där du har ganska kort tid, öppnas här ett redigeringsfält och du behöver inte skynda dig. Ju fler tecken du skriver, desto färre objekt blir kvar i panelen. Escape stänger sökfältet, och med pil upp och pil ned väljer du ett resultat. Du lämnar resultatlistan via objektet "..", med Backsteg eller med Alt+pil vänster.

### Kommandorad

Total Commander har en egen kommandorad, så att du inte hela tiden behöver öppna Windows kommandotolk eller PowerShell. Du kommer dit med pil vänster eller höger och skriver eller klistrar in kommandon där.

Alt+F8: kommandoradens historik.

När du går in i Total Commander och återvänder från en dialogruta hör du bara "Total Commander", inte hela titeln med användarnamn och licensinnehavare. Skärmläsarens vanliga kommando för fönstrets titel ger fortfarande hela titeln.

## Dialogrutor

Tack vare skripten och tillägget läses alla dialogrutor (kopiering, packning, FTP-överföring och andra) rätt. En hel dialogruta läser du med Insert+B, och en sammanfattning av kopieringens förlopp med Insert+Page Down i JAWS eller NVDA+End i NVDA.

Under kopiering, flyttning och borttagning säger skärmläsaren av sig själv var 25:e sekund den aktuella filen och den totala procenten.

## Lister (F3)

- Alla kommandon och resultat uttalas.
- För att läsa textfiler med piltangenterna måste textmarkören vara påslagen (F6 slår på och av den).
- Positionen i filen: Insert+Page Down i JAWS, NVDA+End i NVDA.
- Plus och minus gör texten större eller mindre, med meddelande och ljud; Ctrl+0 återställer den sparade storleken.

## Korta guider

### Massomdöpningsverktyg

1. Markera filerna du vill döpa om i panelen.
2. Ctrl+M öppnar Massomdöpningsverktyget.
3. Skriv namnets nya form i fältet "Omdöpningsmask: filnamn". [N] är det gamla namnet, [C] en räknare; till exempel ger "Semester [C]" Semester 1, Semester 2 och så vidare.
4. Skriv vid behov i fälten "Sök efter" och "Ersätt med" vad som ska bytas ut i namnen.
5. Alt+Shift+V öppnar en översikt över alla gamla och nya namn. Kontrollera dem och gå tillbaka med Escape.
6. Gå med Tab till knappen Starta! och tryck Enter.
7. Om du inte är nöjd med resultatet hämtar knappen Ångra tillbaka de gamla namnen.

### Synkronisera mappar

1. Öppna en mapp i vänster panel och en annan i höger.
2. Välj Synkronisera mappar i menyn Kommandon.
3. Kryssa vid behov i Undermappar, Efter innehåll eller Asymmetriskt.
4. Tryck på knappen Jämför.
5. Gå genom resultaten med piltangenterna. Vid varje fil hör du vad som kommer att hända med den, och blanksteg ändrar åtgärden.
6. Alt+Shift+V öppnar en översikt: vad som kopieras, tas bort eller hoppas över, med siffrorna.
7. Knappen Synkronisera öppnar en dialogruta med kopieringsriktningarna; när du bekräftar startar synkroniseringen.

### Jämför filinnehåll

1. Ställ markören på en fil i vänster panel och den andra i höger, eller markera två filer i samma panel.
2. Välj Jämför filinnehåll i menyn Arkiv.
3. Du hör båda filerna och antalet olikheter.
4. Knapparna Nästa olikhet och Föregående olikhet leder från olikhet till olikhet. Med NVDA: du hör raden från vänster, sedan från höger fil. Med JAWS: raderna hörs bara i Redigeringsläge, och utanför det bara statusraden, eftersom man där inte kan veta vilken olikhet som är den aktuella.
5. Alt+Shift+V öppnar en översikt över alla olikheter med båda raderna och det som skiljer raden åt.
6. För att kopiera rader från den ena sidan till den andra slår du på Redigeringsläge, går till raden och kopierar den med "Kopiera ->" eller "Kopiera <-". Ändringarna sparas när fönstret stängs.

## Systeminformation (menyn Kommandon)

- Med JAWS: Insert+B läser fönstret, och JAWS fönstervirtualisering (Insert+Alt+W) visar alla data.
- Med NVDA: data för den valda fliken läses vid öppning och vid byte av flik, rad för rad, och Alt+Shift+V visar dem i ett virtuellt fönster.

## Kända begränsningar

Att skapa och redigera egna kolumner är ännu inte möjligt, eftersom Tab-tangenten inte når några av fälten i den dialogrutan. Vi försöker lösa det i en senare version.
