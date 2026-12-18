# Blind Commander by Nemoviz

JAWS-scripts og NVDA-tilføjelse til Total Commander.

## Hvad er det

Scripts til JAWS og en tilføjelse til NVDA, der gør Total Commander fuldt brugbar med en skærmlæser. De virker med Total Commander på ethvert brugerfladesprog og med dets standardindstillinger. De ændrer ikke Total Commanders indstillinger.

Scripts og tilføjelse virker ens og bruger de samme taster. Hvor tasterne er forskellige, angiver vejledningen dem særskilt for hver skærmlæser.

## Hvad det giver

- Filruder: piletasterne læser kun elementets navn, de øvrige data ligger på Alt+1 til Alt+9. Markering høres altid.
- Faneblade, listen over faneblade og mappehistorikken: du ved altid, hvilket faneblad du er på, og hvor.
- Total Commanders dialoger: spørgsmål og bekræftelser høres, så snart de åbnes, og en hel dialog kan læses med én genvej.
- Kopiering, flytning og sletning: fremskridt på anmodning og hvert 25. sekund, uden konstante procenter.
- Lister (F3): visningstilstand, søgning og position i filen.
- Sammenligning efter indhold, synkronisering af mapper og multi-omdøbning: læsbare, og hver med en oversigt over hele resultatet i et virtuelt vindue (Alt+Shift+V).
- Kontroller uden navn har nu deres rigtige navne, med få undtagelser.

## Hvad du skal bruge

- Total Commander 11, 64-bit. Scripts og tilføjelse er lavet på den; tidligere versioner på eget ansvar.
- Med JAWS: JAWS 2025 eller nyere.
- Med NVDA: NVDA 2026.1 eller nyere, ældre versioner på eget ansvar. Tilføjelsen virker også med 32-bit Total Commander.

## Installation

Installationsprogrammet tilbyder tre afkrydsningsfelter: JAWS, NVDA og de anbefalede indstillinger til Total Commander, og installerer ét, to eller alle. Til JAWS finder det de installerede versioner af JAWS 2025 og nyere og lægger scripts i hver. Til NVDA giver det tilføjelsen til NVDA, som installerer den på sædvanlig vis. De anbefalede indstillinger er valgfrie: først vises listen over ændringer, og den eksisterende indstillingsfil gemmes som en kopi.

Med NVDA: tilføjelsen kan ikke køre sammen med andre tilføjelser til Total Commander. Deaktiver eller fjern dem før installationen.

## Sprog

Det, skærmlæseren siger, og som kommer fra Total Commander, følger Total Commanders sprog. Scriptenes og tilføjelsens egne meddelelser findes på 21 sprog: de 19, der følger med Total Commander, samt kroatisk og serbisk.

- Med JAWS: du vælger meddelelsernes sprog i Quick Settings (Insert+V).
- Med NVDA: meddelelserne følger NVDA's sprog.

## Hjælp

- Med JAWS: Insert+F1 giver hjælp til det sted, du er, Insert+H listen over scripttaster, og Insert+F1 trykket to gange hurtigt åbner hele vejledningen.
- Med NVDA: tilføjelsens hjælp findes i tilføjelsesstyring, og tasterne ændres i NVDA under Opsætning, Håndter kommandoer, kategorien Total Commander.

Hele vejledningen: [manual-da.md](manual-da.md).

## Skriv til os

Dialogerne i plugins til Total Commander er for det meste almindelige Windows-dialoger, som skærmlæseren selv læser. Hvis du støder på en del af Total Commander eller et plugin, der ikke læses, så [skriv til os](mailto:support@nemoviz.org).

## Forfattere og licens

Design og projekt: Nemoguća vizija. Programmering: Claude (Anthropic).

JAWS-scripts: MIT-licens. NVDA-tilføjelse: GPL-2.0-licens.
