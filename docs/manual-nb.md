# Blind Commander by Nemoviz

Tillegg for JAWS og NVDA.

## Før du begynner

Denne veiledningen beskriver bare det skriptene og tillegget endrer eller legger til. Alt annet i Total Commander fungerer slik hjelpen beskriver, og skjermleseren din leser det selv.

Navn og tekster som kommer fra Total Commander (navn på panelene, kolonneoverskrifter, navn på visninger), uttales på Total Commanders språk. Eksemplene i denne veiledningen er fra norsk Total Commander.

## Hjelp i programmet

- Hvis du bruker JAWS: Insert+F1 gir hjelp for stedet du er (panel, Lister, sammenligning, synkronisering, listen over faner). Insert+H gir listen over skripttaster, og Insert+F1 trykket to ganger raskt åpner hele veiledningen. Insert+Q sier skriptenes versjon.
- Hvis du bruker NVDA: tilleggets hjelp åpnes fra tilleggsbehandlingen. Alle tilleggets taster kan endres under Preferanser, Inndatagester, kategorien Total Commander.

## Innledning og grunnlag

Total Commander, som fram til 2002 het Windows Commander, oppsto som en Windows-utgave av Norton Commander for DOS. Norton Commander var et DOS-grensesnitt som gjorde arbeidet på kommandolinjen enklere, og i DOS-tiden, ja selv under de tidlige Windows 3.x, fantes det knapt en datamaskin uten den. Med Windows 95 og senere utgaver mistet den sin mening fordi den hadde visse begrensninger. Symantec ga ut Norton Commander 95, men den var svært treg og tung og slo aldri an. I mellomtiden begynte den sveitsiske programmereren Christian Ghisler i 1993 å utvikle Windows Commander, som han senere ga nytt navn, Total Commander, på grunn av ordet "Windows" i navnet. I praksis viste den seg bedre og mer kapabel, brukerne tok den i bruk, og den utvikles fortsatt i dag. Les mer på www.ghisler.com.

Grunnprinsippet er at du har to paneler åpne samtidig, venstre og høyre. Hvert viser en mappe på disken din, for eksempel C:\Windows og D:\Dokumenter. Med hurtigtaster kan du utføre en lang rekke handlinger med filer og mapper mellom de to panelene. I tillegg til de vanlige handlingene kan du pakke, altså arkivere, og pakke ut de vanligste formatene som .zip, .rar og .7z uten å ha programmene installert, fordi Commander selv støtter dem.

Den tilbyr også en svært kraftig omdøping av flere filer, synkronisering av mapper, sammenligning av filer etter innhold, en FTP-klient, nettverkstilgang og mer. Og sist, men ikke minst, kan du i Total Commander lage din egen Start-meny helt etter ønske, så du slett ikke trenger Windows' Start-meny.

På det offisielle nettstedet finner du også mange programtillegg som utvider funksjonene, men det overlater vi til deg.

### De vanligste handlingene og hurtigtastene deres

- Tab: bytt mellom panelene
- Alt+F1 og Alt+F2: bytt stasjon i venstre eller høyre panel
- F5: kopier
- F6: flytt
- F7: ny mappe
- F8 eller Delete: slett
- Shift+F5: kopi av en fil eller mappe på samme sted under et nytt navn
- Shift+F6: gi nytt navn
- Alt+F5: lag et arkiv
- Alt+F6: pakk ut et arkiv
- F2: oppdater panelet
- F3: vis (Lister)
- F4: rediger (tekstfiler, som standard i Notisblokk)

Total Commander dekker nesten alle funksjoner med hurtigtaster, og du finner dem alle i den offisielle hjelpen. Listen over er det minste du trenger for å finne fram hvis du nettopp har begynt med Total Commander.

Det meste av arbeidet i disse JAWS-skriptene og dette NVDA-tillegget går ut på at alt rundt panelene, alle dialoger og ekstra vinduer leses riktig og at all informasjonen deres er tilgjengelig, så du vet hva du gjør. Siden Commander har virkelig gode hurtigtaster, legger skriptene bare til noen få egne: bare det som måtte legges til utover Commanders og skjermleserens vanlige kommandoer.

Mer om det nedenfor.

## Filpaneler

### Bevegelse

- Med pil opp og pil ned beveger du deg gjennom filer og mapper.
- Elementet ".." fører tilbake til overordnet mappe, og du hører også hvor det fører, for eksempel ".. Dokumenter".
- F2 og Ctrl+R oppdaterer panelet med en kort lyd.

### Bytte mellom panelene

Total Commander er delt i et venstre og et høyre panel, som du bytter mellom med Tab. Når du bytter, sies panelet (venstre eller høyre), og hvis panelet har flere faner åpne, også nummeret på den aktive fanen, deretter elementet du står på.

### Merking

I Total Commander merker man tradisjonelt med Insert-tasten. Siden Insert som standard er skjermleserens tast, var det litt tungvint. Heldigvis kan Total Commander også merke med mellomromstasten, og det løste problemet.

Når du trykker mellomrom på et element, hører du "valgt", og et nytt trykk på samme element gir "ikke valgt". Flere elementer merker du ganske enkelt ved å gå gjennom listen med piltastene og underveis merke det du trenger med mellomrom. I motsetning til Windows Utforsker trenger du ikke holde Ctrl nede.

Merk: mellomrom på en mappe beregner mappens størrelse og viser den i stedet for &lt;DIR&gt; i størrelseskolonnen i visningen Full info. For store mapper kan det ta tid; du kan slå det av i menyen Konfigurasjon, Generelt, siden Handling.

Insert-tasten har ikke helt mistet sin rolle: trykket to ganger raskt merker den fortsatt, men oppfører seg litt annerledes enn mellomrom. Etter merkingen går Insert automatisk videre til neste element, så du hører for eksempel "Dokument 1.docx valgt, Dokument 2.docx". Merking av en mappe med Insert beregner ikke størrelsen.

Forskjellene mellom de to tastene er små, og uansett hvilken du velger, går du ikke feil. Insert er praktisk når du merker flere filer etter hverandre, fordi den går videre selv. Mellomrom har den fordelen at du bare trykker én gang og lettere får mappens størrelse. Det er bare en vanesak.

### Kolonner og detaljer

- Alt+1 til Alt+9: kolonnene etter navnet, med overskriften fra kolonnehodet, for eksempel "Størrelse: 99". Kolonnene følger rekkefølgen i Total Commander, så de virker i enhver visning og med dine egne kolonner. I visningen Full info: Alt+1 størrelse, Alt+2 dato og klokkeslett, Alt+3 attributter. En kolonne som ikke finnes: "Ikke tilgjengelig". Trykket to ganger raskt: alle elementets kolonnedata i et oversiktsvindu.
- Hele elementets rad med posisjon: skjermlesertasten og pil opp (Insert+pil opp). Hvis du bruker NVDA med tastaturoppsettet for bærbar: NVDA+L.
- Statuslinjen for det aktive panelet (antall og størrelse på merkede): med JAWS Insert+Page Down; med NVDA NVDA+End (i oppsettet for bærbar NVDA+Shift+End). Med NVDA: End er tasten i blokken med piltastene, ikke End på det numeriske tastaturet, fordi NVDA-tasten med numerisk End er NVDAs egen kommando.
- Statuslinjen og ledig plass i det andre panelet, for eksempel for å sjekke målet før kopiering: med JAWS Shift+Insert+Page Down; med NVDA NVDA+Shift+End. Med NVDA i oppsettet for bærbar har denne kommandoen ingen standardtast, fordi NVDA+Shift+End der er statuslinjen; tildel den din egen under Preferanser, Inndatagester, kategorien Total Commander.
- Alt+Shift+P: det aktive panelet og stien, for eksempel "Venstre panel, c:\Dokumenter". Trykket to ganger raskt kopieres stien til utklippstavlen.

### Visninger og sortering

I Total Commander kan du vise og ordne filer og mapper på mange måter. Alle mulighetene og hurtigtastene deres finner du i menyen Vis. Skriptene og tillegget sørger bare for at hvert valg uttales riktig, med Commanders egne navn.

### Mappetre

Ctrl+F8 viser mappetreet i det aktive panelet. Du beveger deg med piltastene: pil høyre åpner en lukket gren, og pil venstre lukker en åpen, som i enhver klassisk trevisning.

Alt+F10 åpner et eget vindu med mappetreet. Her er alle grener åpne fra start og kan ikke lukkes; med piltastene hører du mappens navn og nivå.

## Mappefaner

Siden versjon 6.0 (2003) har Total Commander også faner i panelene, slik du i årevis har kjent dem fra nettlesere og andre programmer. Det utvider mulighetene betydelig: du er ikke lenger begrenset til to mapper, venstre og høyre, men kan ha nesten så mange åpne i faner du vil, noe som er svært praktisk ved mer intensivt arbeid.

I tillegg til alle Commanders kommandoer for faner kan du med skriptene eller tillegget også bruke disse hurtigtastene:

- Ctrl+1 til Ctrl+9: bytt til fanen med det nummeret. Trykket to ganger raskt: du hører også stien. Hvis du trykker Ctrl+4 og bare har tre faner åpne, hører du "Ikke tilgjengelig".
- Ctrl+Tab, Ctrl+Shift+Tab: neste og forrige fane, i ring.
- Alt+Shift+T: den åpne fanen, for eksempel "Fane 2 av 3", og stien. Trykket to ganger raskt: fanemenyen, som Total Commander ellers bare åpner med høyreklikk.

Låste faner kjennes på tegnet * i navnet, så ikke slå av den innstillingen i konfigurasjonen (Mappefaner).

Alle handlinger med faner (åpne, lukke, bytte) sies.

### Listen over faner og mappehistorikken

Ctrl+Shift+A åpner listen over faner, og Alt+pil ned mappehistorikken. Når de åpnes, hører du "Faner" eller "Mappehistorikk". Piltastene leser elementet, også når det er det samme som det forrige. Enter åpner elementet, og Escape lukker listen.

- Listen over faner: elementet og posisjonen i sin del, for eksempel "Dokumenter, 2 av 4". Når du går inn i de lukkede fanene, hører du Total Commanders overskrift "Nylig lukkede faner", og når du går tilbake, "Faner".
- Mappehistorikk: den øverste delen inneholder de mest besøkte mappene med antall besøk. Den nederste delen inneholder de nylige. Når du går mellom delene, hører du "Mest besøkte" eller "Nylige". Posisjonen sies ikke, fordi historikken er lengre enn vinduet.

Med Page Up og Page Down hopper du mellom gruppene i disse listene.

## Små kontroller

### Hurtigsøk

Hurtigsøket, som ligner hoppet etter første bokstav i Windows Utforsker, starter når du begynner å skrive navnet på elementet du leter etter. I motsetning til Utforsker, der du har ganske kort tid, åpnes her et redigeringsfelt, og du trenger ikke skynde deg. Jo flere tegn du skriver, jo færre elementer blir igjen i panelet. Escape lukker søkefeltet, og med pil opp og pil ned velger du et resultat. Du forlater resultatlisten via elementet "..", med Backspace eller med Alt+pil venstre.

### Kommandolinje

Total Commander har sin egen kommandolinje, så du ikke hele tiden trenger å åpne Windows' ledetekst eller PowerShell. Du kommer dit med pil venstre eller høyre og skriver eller limer inn kommandoer der.

Alt+F8: kommandolinjens historikk.

Når du går inn i Total Commander og kommer tilbake fra en dialog, hører du bare "Total Commander", ikke hele tittelen med brukernavn og lisensinnehaver. Skjermleserens vanlige kommando for vindustittelen gir fortsatt hele tittelen.

## Dialoger

Takket være skriptene og tillegget leses alle dialoger (kopiering, pakking, FTP-overføring og andre) riktig. En hel dialog leser du med Insert+B, og et sammendrag av kopieringens framdrift med Insert+Page Down i JAWS eller NVDA+End i NVDA.

Under kopiering, flytting og sletting sier skjermleseren av seg selv hvert 25. sekund gjeldende fil og samlet prosent.

## Lister (F3)

- Alle kommandoer og resultater uttales.
- For å lese tekstfiler med piltastene må tekstmarkøren være slått på (F6 slår den av og på).
- Posisjonen i filen: Insert+Page Down i JAWS, NVDA+End i NVDA.
- Pluss og minus gjør skriften større eller mindre, med melding og lyd; Ctrl+0 gjenoppretter den lagrede størrelsen.

## Korte veiledninger

### Døp om flere filer

1. Merk filene du vil gi nytt navn i panelet.
2. Ctrl+M åpner Døp om flere filer.
3. Skriv den nye formen på navnet i feltet "Omdøpingsmaske: filnavn". [N] er det gamle navnet, [C] en teller; for eksempel gir "Ferie [C]" Ferie 1, Ferie 2 og så videre.
4. Skriv om nødvendig i feltene "Søk etter" og "Erstatt med" hva som skal byttes ut i navnene.
5. Alt+Shift+V åpner en oversikt over alle gamle og nye navn. Sjekk dem, og gå tilbake med Escape.
6. Gå med Tab til knappen Start!, og trykk Enter.
7. Hvis du ikke er fornøyd med resultatet, henter knappen Angre tilbake de gamle navnene.

### Synkronisere mapper

1. Åpne én mappe i venstre panel og en annen i høyre.
2. Velg Synkronisere map i menyen Kommandoer.
3. Kryss av for Undermapper, Etter innhold eller Asymetrisk etter behov.
4. Trykk knappen Sammenligne.
5. Gå gjennom resultatene med piltastene. Ved hver fil hører du hva som vil skje med den, og mellomrom endrer handlingen.
6. Alt+Shift+V åpner en oversikt: hva som kopieres, slettes eller hoppes over, med tallene.
7. Synkroniseringsknappen åpner en dialog med kopiretningene; når du bekrefter, starter synkroniseringen.

### Sammenligne filer etter innhold

1. Still markøren på én fil i venstre panel og den andre i høyre, eller merk to filer i samme panel.
2. Velg Sammenlign etter innhold i menyen Fil.
3. Du hører begge filene og antall forskjeller.
4. Knappene Neste forskjell og Forrige forskjell fører fra forskjell til forskjell. Med NVDA: du hører linjen fra venstre, deretter fra høyre fil. Med JAWS: linjene høres bare i modusen Rediger, og utenfor den bare statuslinjen, fordi man der ikke kan vite hvilken forskjell som er den gjeldende.
5. Alt+Shift+V åpner en oversikt over alle forskjeller med begge linjene og det linjen skiller seg i.
6. For å kopiere linjer fra den ene siden til den andre slår du på Rediger, går til linjen og kopierer den med "Kopier ->" eller "Kopier <-". Endringene lagres når vinduet lukkes.

## Systeminformasjon (menyen Kommandoer)

- Med JAWS: Insert+B leser vinduet, og JAWS' vindusvirtualisering (Insert+Alt+W) viser alle dataene.
- Med NVDA: dataene for den valgte fanen leses ved åpning og ved bytte av fane, linje for linje, og Alt+Shift+V viser dem i et virtuelt vindu.

## Kjente begrensninger

Oppretting og redigering av egne kolonner er ennå ikke mulig, fordi Tab-tasten ikke når noen av feltene i den dialogen. Vi prøver å løse det i en senere versjon.
