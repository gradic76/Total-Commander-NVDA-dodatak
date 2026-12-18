# Blind Commander by Nemoviz

Skripte za JAWS i dodatak za NVDA za Total Commander.

## Šta je ovo

Skripte za JAWS i dodatak za NVDA koji Total Commander čine potpuno upotrebljivim sa čitačem ekrana. Rade sa Total Commanderom na bilo kojem jeziku okruženja i sa njegovim fabričkim podešavanjima. Podešavanja Total Commandera ne menjaju.

Skripte i dodatak rade jednako i koriste iste tastere. Gde se tasteri razlikuju, priručnik to navodi posebno za svaki čitač ekrana.

## Šta donosi

- Paneli sa datotekama: strelice čitaju samo ime stavke, a ostali podaci su na tasterima Alt+1 do Alt+9. Označavanje se uvek čuje.
- Kartice fascikli, spisak kartica i istorija fascikli: uvek se zna na kojoj ste kartici i gde.
- Dijalozi Total Commandera: pitanja i potvrde čuju se odmah pri otvaranju, a ceo dijalog može se pročitati jednom prečicom.
- Kopiranje, premeštanje i brisanje: napredak na zahtev i svakih 25 sekundi, bez neprestanog javljanja procenata.
- Lister (F3): način prikaza, pretraga i položaj u datoteci.
- Poređenje po sadržaju, sinhronizacija fascikli i višestruko preimenovanje: čitljivi su, a uz to imaju i pregled celog rezultata u virtuelnom prozoru (Alt+Shift+V).
- Kontrole bez imena sada imaju izvorne nazive, uz par izuzetaka.

## Šta je potrebno

- Total Commander 11, 64-bitni. Na njemu su rađene skripte i dodatak; ranije verzije probajte na sopstvenu odgovornost.
- Ako koristite JAWS: JAWS 2025 ili noviji.
- Ako koristite NVDA: NVDA 2026.1 ili noviji, starije verzije na sopstvenu odgovornost. Dodatak radi i sa 32-bitnim Total Commanderom.

## Instalacija

Instalacioni program nudi tri polja za potvrdu: JAWS, NVDA i preporučena podešavanja Total Commandera, pa instalira jedno, drugo, treće ili sve. Za JAWS pronalazi instalirane verzije JAWS-a 2025 i novije i u svaku stavlja skripte. Za NVDA predaje dodatak NVDA-u, koji ga instalira na uobičajen način. Preporučena podešavanja su po izboru: pre promene prikazuje se spisak promena, a postojeća datoteka sa podešavanjima čuva se kao kopija.

Ako koristite NVDA: dodatak ne može da radi sa drugim Total Commander dodacima. Pre instalacije onemogućite ili uklonite druge dodatke.

## Jezik

Ono što čitač ekrana izgovara, a dolazi iz Total Commandera, prati jezik Total Commandera. Sopstvene poruke skripti i dodatka postoje na 21 jeziku: 19 koji dolaze sa Total Commanderom, pa još hrvatski i srpski.

- Ako koristite JAWS: jezik poruka birate u Quick Settings (Insert+V).
- Ako koristite NVDA: poruke prate jezik NVDA-a.

## Pomoć

- Ako koristite JAWS: Insert+F1 daje pomoć za mesto na kojem ste, Insert+H spisak tastera skripti, a Insert+F1 pritisnut dvaput brzo otvara ceo priručnik.
- Ako koristite NVDA: pomoć dodatka je u upravljaču dodacima, a tasteri se mogu promeniti u NVDA-u pod Podešavanja, Ulazne komande, kategorija Total Commander.

Ceo priručnik: [manual-sr.md](manual-sr.md).

## Javite nam

Dijalozi dodataka (pluginova) za Total Commander uglavnom su obični Windowsovi dijalozi, koje čitač ekrana čita sam. Ako naiđete na deo Total Commandera ili nekog dodatka koji se ne čita, [javite nam](mailto:support@nemoviz.org).

## Autori i licenca

Dizajn i projekat: Nemoguća vizija. Kodiranje: Claude (Anthropic).

JAWS skripte: licenca MIT. NVDA dodatak: licenca GPL-2.0.
