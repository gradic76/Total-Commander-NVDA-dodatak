# Blind Commander by Nemoviz

JAWS-skript och NVDA-tillägg för Total Commander.

## Vad är det

Skript för JAWS och ett tillägg för NVDA som gör Total Commander fullt användbart med skärmläsare. De fungerar med Total Commander på alla gränssnittsspråk och med dess standardinställningar. De ändrar inte Total Commanders inställningar.

Skripten och tillägget fungerar likadant och använder samma tangenter. Där tangenterna skiljer sig anger handboken dem för varje skärmläsare.

## Vad det ger

- Filpaneler: piltangenterna läser bara objektets namn, övriga data finns på Alt+1 till Alt+9. Markering hörs alltid.
- Mappflikar, listan över flikar och mapphistoriken: du vet alltid vilken flik du är på och var.
- Total Commanders dialogrutor: frågor och bekräftelser hörs så fort de öppnas, och en hel dialogruta kan läsas med ett kortkommando.
- Kopiering, flyttning och borttagning: förlopp på begäran och var 25:e sekund, utan ständiga procent.
- Lister (F3): visningsläge, sökning och position i filen.
- Jämförelse av filinnehåll, synkronisering av mappar och massomdöpning: läsbara, och var och en med en översikt över hela resultatet i ett virtuellt fönster (Alt+Shift+V).
- Kontroller utan namn har nu sina riktiga namn, med några få undantag.

## Vad du behöver

- Total Commander 11, 64-bitars. Skripten och tillägget är gjorda på den; tidigare versioner på egen risk.
- Med JAWS: JAWS 2025 eller senare.
- Med NVDA: NVDA 2026.1 eller senare, äldre versioner på egen risk. Tillägget fungerar även med 32-bitars Total Commander.

## Installation

Installationsprogrammet erbjuder tre kryssrutor: JAWS, NVDA och de rekommenderade inställningarna för Total Commander, och installerar en, två eller alla. För JAWS hittar det de installerade versionerna av JAWS 2025 och senare och lägger skripten i var och en. För NVDA lämnar det tillägget till NVDA, som installerar det på vanligt sätt. De rekommenderade inställningarna är valfria: först visas listan över ändringar, och den befintliga inställningsfilen sparas som en kopia.

Med NVDA: tillägget kan inte köras tillsammans med andra tillägg för Total Commander. Inaktivera eller ta bort dem före installationen.

## Språk

Det som skärmläsaren säger och som kommer från Total Commander följer Total Commanders språk. Skriptens och tilläggets egna meddelanden finns på 21 språk: de 19 som följer med Total Commander samt kroatiska och serbiska.

- Med JAWS: du väljer meddelandenas språk i Quick Settings (Insert+V).
- Med NVDA: meddelandena följer NVDA:s språk.

## Hjälp

- Med JAWS: Insert+F1 ger hjälp för platsen där du är, Insert+H listan över skripttangenter, och Insert+F1 tryckt två gånger snabbt öppnar hela handboken.
- Med NVDA: tilläggets hjälp finns i tilläggshanteringen, och tangenterna ändras i NVDA under Inställningar, Inmatningsgester, kategorin Total Commander.

Hela handboken: [manual-sv.md](manual-sv.md).

## Skriv till oss

Dialogrutorna i insticksprogram för Total Commander är oftast vanliga Windows-dialogrutor som skärmläsaren läser själv. Om du stöter på en del av Total Commander eller ett insticksprogram som inte läses, [skriv till oss](mailto:support@nemoviz.org).

## Upphovsmän och licens

Design och projekt: Nemoguća vizija. Programmering: Claude (Anthropic).

JAWS-skript: MIT-licens. NVDA-tillägg: GPL-2.0-licens.
