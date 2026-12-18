# Blind Commander by Nemoviz

Skripte za JAWS i dodatak za NVDA za Total Commander. Hrvatski izvorni tekst README-a, zajednički za oba projekta.

## Što je ovo

Skripte za JAWS i dodatak za NVDA koji Total Commander čine potpuno upotrebljivim s čitačem ekrana. Rade s Total Commanderom na bilo kojem jeziku sučelja i s njegovim tvorničkim postavkama. Postavke Total Commandera ne mijenjaju.

Skripte i dodatak rade jednako i koriste iste tipke. Gdje se tipke razlikuju, priručnik to navodi posebno za svaki čitač ekrana.

## Što donosi

- Ploče s datotekama: strelice čitaju samo ime stavke, a ostali podaci su na tipkama Alt+1 do Alt+9. Označavanje se uvijek čuje.
- Kartice mapa, popis kartica i povijest mapa: uvijek se zna na kojoj ste kartici i gdje.
- Dijalozi Total Commandera: pitanja i potvrde čuju se odmah pri otvaranju, a cijeli dijalog može se pročitati jednim prečacem.
- Kopiranje, premještanje i brisanje: napredak na zahtjev i svakih 25 sekundi, bez neprestanog javljanja postotaka.
- Lister (F3): način prikaza, traženje i položaj u datoteci.
- Usporedba po sadržaju, usklađivanje mapa i višestruko preimenovanje: čitljivi su, a uz to imaju i pregled cijelog rezultata u virtualnom prozoru (Alt+Shift+V).
- Neimenovane kontrole sada imaju izvorne nazive, uz par iznimki.

## Što je potrebno

- Total Commander 11, 64-bitni. Na njemu su rađene skripte i dodatak, ranije inačice probajte na vlastitu odgovornost.
- Ako koristite JAWS: JAWS 2025 ili noviji.
- Ako koristite NVDA: NVDA 2026.1 ili noviji, starije inačice na vlastitu odgovornost. Dodatak radi i s 32-bitnim Total Commanderom.

## Instalacija

Instalacijski program još ne postoji. Planirano je da nudi tri potvrdna okvira: JAWS, NVDA i preporučene postavke Total Commandera, pa instalira jedno, drugo, treće ili sve. Za JAWS pronalazi instalirane verzije JAWS-a 2025 i novije i u svaku stavlja skripte. Za NVDA predaje dodatak NVDA-u, koji ga instalira na uobičajen način. Preporučene postavke su na izbor: prije promjene pokazuje se popis promjena, a postojeća datoteka s postavkama sprema se kao kopija.

Ako koristite NVDA: dodatak ne može raditi s drugim Total Commander dodacima. Prije instalacije onemogućite ili uklonite druge dodatke.

## Jezik

Ono što čitač ekrana izgovara, a dolazi iz Total Commandera, prati jezik Total Commandera. Vlastite poruke skripti i dodatka postoje na 21 jeziku; 19 zadano ugrađenih jezika te dodatno hrvatski i srpski.

- Ako koristite JAWS: jezik poruka birate u Quick Settings (Insert+V).
- Ako koristite NVDA: poruke prate jezik NVDA-a.

## Pomoć

- Ako koristite JAWS: Insert+F1 daje pomoć za mjesto na kojem ste, Insert+H popis tipki skripti, a Insert+F1 pritisnut dvaput brzo opću pomoć.
- Ako koristite NVDA: pomoć dodatka je u upravitelju dodataka, a tipke se mogu promijeniti u NVDA-u pod Postavke, Ulazne geste, kategorija Total Commander.

Cijeli priručnik: [prirucnik-hr.md](docs/prirucnik-hr.md).

## Javite nam

Dijalozi dodataka (pluginova) za Total Commander uglavnom su obični Windowsovi dijalozi, koje čitač ekrana čita sam. Ako naiđete na dio Total Commandera ili nekog dodatka koji se ne čita, [javite nam](mailto:support@nemoviz.org).

## Autori i licenca

Dizajn i projekt: Nemoguća vizija. Kodiranje: Claude (Anthropic).

JAWS skripte: licenca MIT. NVDA dodatak: licenca GPL-2.0.
