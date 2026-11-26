# Zadaci

Stanje 2026-11-26.

## Podjela rada (Gordan, 2026-11-25)

- Dvije kopije NVDA-a: Claudeova radna (D:\Claude\Alati\NVDA, za Sandbox) i Gordanova instalirana (postavke u %APPDATA%\nvda).
- Dodatak se razvija sinkronizirano: alat za razvojnu instalaciju stavlja istu verziju u obje kopije.
- Prvo Claude sam: sva mjerenja (faza 0) i osnova dodatka. Zatim Gordan prolazi dodatak na svojoj kopiji zajedno s Claudeom i usput radimo korekcije.
- U Gordanovoj kopiji extendedTotalCMD je uklonjen (Gordan, 2026-11-25). U radnoj kopiji je onemogućen; za mjerenje "s extendedTotalCMD" uključuje se samo u kopiji unutar Sandboxa.
- U Gordanovu kopiju dodatak se prvi put stavlja tek u Gordanovoj fazi, uz najavu.

## Gotovo

- Faza 0 (2026-11-26): mjerenja bez dodatka i s extendedTotalCMD, nalazi u docs\stanje.md. Napredak kopiranja nije izmjeren (vidi stanje.md).
- Kostur dodatka (2026-11-26): addon\manifest.ini (nemovizTotalCommander 0.1.0), addon\appModules\totalcmd.py, prijevod addon\locale\hr, pomoć addon\doc\hr i en; tools\msgfmt.ps1, tools\deploy.ps1 (radna kopija; s -Author i Gordanov NVDA).
- Faza 1, ploča, izmjereno u Sandboxu (tests\faza1, ispis u tests\faza1\ispis), uho još nije presudilo:
  - strelice: samo ime, mape bez <DIR>; ".." kaže kamo vodi (".. proba"); položaj bez ".." ("3 od 5");
  - označena stavka: "odabrano" (NVDA-ovo stanje "checked"; vidi Za Gordanovu presudu);
  - nova mapa (Enter, Backspace): putanja bez "*.*", pa stavka; ulazak u ploču (Tab, povratak iz dijaloga) bez putanje i jednom;
  - Alt+1 do Alt+9: stupac s naslovom iz zaglavlja ("Veličina: 99"), i kad je sortirano po drugom stupcu; dvaput: svi stupci u preglednom prozoru;
  - NVDA+strelica gore: cijeli redak i položaj; NVDA+End: statusni redak aktivne ploče (u dijalogu NVDA-ov); Alt+Shift+P putanja (dvaput kopira); Alt+Shift+A aktivna ploča.

- Faza 2, prvi dio (2026-11-26), izmjereno u Sandboxu, čeka uho: pitanje u TCheckMsgBox/TExtMsgForm pri otvaranju; sažetak prepisivanja (TOverWriteForm); NVDA+End sažetak napretka (TDLG2FILEACTION*); NVDA+B u tim dijalozima (display model).

## Za Gordanovu presudu (uhom)

1. Riješeno 2026-11-26 (Gordan): "odabrano" (NVDA-ova riječ za selected) prije imena; Insert kaže broj označenih, pa sljedeću stavku; "DIR" bez zagrada. Izmjereno u Sandboxu, čeka uho.
2. Micanje oznake ne kaže "nije odabrano", samo ime i položaj. JAWS skripta kaže "Not Selected".
3. Položaj se čuje na svakoj strelici ako je u NVDA-u uključeno izgovaranje položaja (kod tebe jest). JAWS skripta ga na strelicama ne kaže. Prijedlog: ostaviti NVDA-ovoj postavci.
4. Poruke su u kodu na engleskom (gettext msgid), a hrvatski je prijevod. Tako korisnik NVDA-a na jeziku bez prijevoda čuje engleski, a ne hrvatski. Izvorni tekst i dalje pišemo na hrvatskom.

## Sljedeće

1. Stablo mapa (Ctrl+F8 provjereno uhom 2026-11-26; Alt+F10 bez stanja grane, Gordanova primjedba). Najave prikaza i sortiranja (Gordan, 2026-11-26), izmjereno u Sandboxu, čeka uho.
2. Prozor Stablo mapa (Alt+F10, TCHANGETREEDLG): filtri i ostale kontrole na Tabu izmjeriti (Gordan, 2026-11-26); slova kao prvo slovo mape rade kod Gordana nakon pune pretrage, u Sandboxu nakon prekinute nisu (uzrok neutvrđen).
3. Prozor napretka TDLG2FILEACTIONMIN (i pretraga diska na Alt+F10: natpisi i gumb Zaustavi skriveni od čitača, čuje se samo "Total Commander, okno"). Napredak kopiranja: izmjeriti s mnogo datoteka ili sporijim kopiranjem; dijalog prepisivanja i pitanje F8 (faza 2).
3. Gordanov prolaz na njegovoj kopiji (deploy.ps1 -Author, uz najavu), korekcije. Ondje provjeriti i WM_USER+50 prema povišenom TC-u.
4. Insert: profil "Total Commander" i postavke dodatka (izbor Inserta kao u JAWS-u, vraćanje profila), 2026-11-26; izmjereno u Sandboxu, čeka uho.
5. Dugi naslov glavnog prozora ("Total Commander (x64) 11.56 - ...") pri povratku iz dijaloga; JAWS skripta ga skraćuje na "Total Commander" (cjelina brbljanja viška).
