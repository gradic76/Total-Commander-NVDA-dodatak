# Zadaci

Stanje 2026-11-26.

## Podjela rada (Gordan, 2026-11-25)

- Dvije kopije NVDA-a: Claudeova radna (D:\Claude\Alati\NVDA, za Sandbox) i Gordanova instalirana (postavke u %APPDATA%\nvda).
- Dodatak se razvija sinkronizirano: alat za razvojnu instalaciju stavlja istu verziju u obje kopije.
- Prvo Claude sam: sva mjerenja (faza 0) i osnova dodatka. Zatim Gordan prolazi dodatak na svojoj kopiji zajedno s Claudeom i usput radimo korekcije.
- U Gordanovoj kopiji extendedTotalCMD onemogućuje Gordan. U radnoj kopiji je već onemogućen; za mjerenje "s extendedTotalCMD" uključuje se samo u kopiji unutar Sandboxa.
- U Gordanovu kopiju dodatak se prvi put stavlja tek u Gordanovoj fazi, uz najavu.

## Sljedeće

1. Faza 0, snimka zatečenog stanja (vidi CLAUDE.md, Plan):
   - nvda.ps1: prekidač za uključivanje i isključivanje dodataka samo u kopiji unutar Sandboxa;
   - pripremiti TC kopiju s tvorničkim postavkama za Sandbox i datoteke koraka po popisu iz JAWS faze 0 (ploča, prijelaz između ploča, putanja, statusna traka, F5/F6/F8 dijalozi, napredak, prepisivanje, izbornici, Lister, usporedba, usklađivanje, Konfiguracija);
   - izmjeriti NVDA bez dodatka i s extendedTotalCMD; zapisati u docs\stanje.md;
   - provjeriti NVDA-ov model prikaza za iscrtani tekst i WM_USER+50 iz NVDA-a.
2. Postaviti kostur dodatka (manifest, appModule totalcmd64, gettext) i alat za razvojnu instalaciju u obje kopije.
3. Osnova dodatka (ploča i stablo), mjereno u Sandboxu.
4. Gordanov prolaz na njegovoj kopiji, korekcije.
