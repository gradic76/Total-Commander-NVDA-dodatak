# Zadaci

Stanje 2026-11-26.

## Podjela rada (Gordan, 2026-11-25)

- Dvije kopije NVDA-a: Claudeova radna (D:\Claude\Alati\NVDA, za Sandbox) i Gordanova instalirana (postavke u %APPDATA%\nvda).
- Dodatak se razvija sinkronizirano: tools\deploy.ps1 stavlja istu verziju u radnu kopiju, s -Author i u Gordanov NVDA.
- Claude radi i mjeri u Sandboxu; Gordan presuđuje uhom na svojoj kopiji, usput korekcije.
- U Gordanovoj kopiji extendedTotalCMD je uklonjen (Gordan, 2026-11-25). U radnoj kopiji je onemogućen; za mjerenje "s extendedTotalCMD" uključuje se samo u Sandboxu.
- 2026-11-26 navečer (Gordan): Claude radi sam u Sandboxu, isporuka u Gordanov NVDA tek kad Gordan bude prisutan, sve odjednom ili dio po dio.

## Isporučeno Gordanu i provjereno uhom

- Ploča: imena, "..", položaj, putanja pri promjeni mape, stupci Alt+1 do 9 s naslovima (i nakon ponovnog pokretanja NVDA-a), "prazno" za stupac bez sadržaja, Alt+Shift+P i A, NVDA+End, NVDA+strelica gore.
- Označavanje: "odabrano" prije imena, Insert s brojem označenih.
- Insert profil i postavke dodatka (izbor Inserta, vraćanje profila).
- Stablo na Ctrl+F8; najave prikaza i sortiranja; Alt+F10 najava.
- Prepisivanje (sažetak).

- 2026-11-28, provjereno uhom: napredak (ukupno iz veličina, vrijeme, ponovno iscrtavanje), zvukovi (rub popisa, ponovno čitanje, veličina slova), Lister (veličina slova, Esc iz cijelog zaslona), gumbi ">>", natpisi: brza pretraga, naredbeni redak, povijest naredbenog retka, trake s tipkama.

## Isporučeno Gordanu, čeka uho

- Pitanje i naslov kod potvrda (F8); izbornik diskova (Alt+F1/F2) s imenima iz Windowsa.
- Napredak: utišane trake, javljanje svakih 25 s, NVDA+End sažetak (treba poslušati na pravom kopiranju).

## Gotovo u Sandboxu, nije isporučeno (isporuka kad Gordan bude prisutan)

- Kod podijeljen u paket appModules\totalcmd (tc, panel, tree, drives, dialogs, lister, compare, sync, labels); kontrola nakon podjele bez promjene ponašanja.
- NVDA+B u svim TC-ovim dijalozima (naslov i sav tekst, i iscrtani); pakiranje: "Stupanj sažimanja 0".
- Lister: kratki naslov, načini prikaza 1 do 8, F2 zvuk, F6/F11/Alt+Enter uključeno/isključeno, NVDA+End položaj u postocima.
- Usporedba po sadržaju: sažetak pri otvaranju, okna redak po redak, Sljedeća/Prethodna razlika.
- Usklađivanje mapa: retci kao ime i odnos, Ctrl+Shift+L/E/N/R/D/S sa statusnim retkom, imena polja i gumba.
- Višestruko preimenovanje: redak pregleda (staro i novo ime), gumb "Učitaj ili uredi imena".
- Izmjereno bez potrebe za izmjenom: F7, pretraga Alt+F7 s rezultatima, atributi, prozor Stablo mapa (Tab: Potvrdi, Poništi, Ispiši, Pomoć, disk, "Everything", popis).

## Za Gordanovu presudu (uhom)

1. Micanje oznake ne kaže "nije odabrano" (stvar ukusa, Gordan 2026-11-26: razmislit ćemo).
2. Položaj na svakoj strelici prema NVDA-ovoj postavci (prijedlog: ostaviti).
3. Lister: čitaj sve u Sandboxu stane nakon prvog retka (vjerojatno nijemi sintetizator); poslušati.
4. Zvukovi (rub popisa, ponovno čitanje, veličina slova) su tonovi, jer JAWS-ove datoteke pripadaju Freedom Scientificu; odobriti ili zamijeniti uhom.
5. Lister, plus i minus: mijenja li TC u tekstnom načinu uopće veličinu slova (dodatak uvijek mjeri 11 točaka).
6. Lister, Ctrl+strelica gore/dolje: Lister ne pomiče kursor, samo prikaz, pa NVDA čita isti odlomak (izmjereno 2026-11-28). Oponašati odlomke ili ostaviti?

## Posebna faza (Gordan, 2026-11-28): usporedba, usklađivanje, višestruko preimenovanje

Čitaju se, ali je praćenje razlika i redaka konfuzno (koje okno, skače li fokus, ponavljanje). Gordan ima ideje za NVDA i JAWS; radi se zajedno, kasnije.

- Usklađivanje (2026-11-29): pregled po radnji (kopira se, briše se, preskače se, ništa se ne radi, jednake), rečenica o simetričnom i asimetričnom načinu, o razmaknici i o kvačici "po sadržaju", ćelije samo s onim što razlikuje datoteke, datum riječima. Simetrično provjereno uhom; asimetrično i zadnje izmjene čekaju uho.
- Kvačica "po sadržaju" ima gumb ">>" s dijalogom "Korisnički definirana funkcija uspoređivanja po vrsti datoteke" (pluginovi; Gordanova snimka 2026-11-29). Nije izmjereno; pregled ga ne spominje.

- Usporedba po sadržaju (2026-11-29, tests\faza3\32-37): Alt+Shift+V pregled (comparereview.py). Odluka: razlike određuje TC (boja u modelu prikaza, okna se pomiču WM_VSCROLL i vraćaju), dodatak ne uspoređuje sam (Gordan: bez nesuglasja s TC-ovim opcijama); cijeli redak s diska po TC-ovu broju retka (okno reže duge retke). Binarne datoteke samo broj. TC-ova memorija nije dostupna (nema sučelja). Gotovo u Sandboxu, čeka uho. Otvoreno: brzina na vrlo dugim datotekama (oko 0,3 s po stranici, granica 400 stranica). "Promijenjeno" uvijek (Gordan: uvijek ili nikad), riječi i znakovi unutar TC-ova retka. Uređivanje (Alt+E) ne daje tekst (WM_GETTEXT 0, okna iscrtana; tests\faza3\38), ali ima Vrati prethodno, Kopiraj <- i Kopiraj ->. Tok izmjeren (tests\faza3\39): Alt+E Uređivanje, Alt+S i Alt+R razlike (dodatak kaže lijevi i desni redak), Kopiraj -> prepiše trenutnu razliku (TC numerira izmijenjeni redak s 0; pregled tada kaže "Desno, izmijenjeno:" i tekst iz okna), na disku ništa dok se ne spremi; pri zatvaranju TC pita "Desna datoteka je promijenjena!" (Spremi desnu, Spremi desnu kao, Ne spremaj, Poništi), Enter sprema. Tipke za Kopiraj su Alt+< i Alt+> (prema & u natpisu; nije isprobano tipkom, Gordanu nije uspjelo). Otvoreno: Vrati prethodno. Gordanova greška (2026-11-29: htio 8. redak, izmijenio se 1.) objašnjena 2026-12-06 (tests\faza3\43): Kopiraj uzima TC-ov trenutni redak, koji je 1. dok ga ne pomaknu strelice u samom oknu ili Sljedeća/Prethodna razlika; strelice izvan okna (na gumbima) ga ne miču. Tab od okna do gumba odabir ne kvari (tests\faza3\42). Nije greška dodatka; siguran put (Alt+S/Alt+R pa Kopiraj) upisan u pomoć.

## Alt+Shift+P i Alt+Shift+A spojeni (Gordan, 2026-12-06)

Alt+Shift+P kaže "Lijeva ploča, <putanja>" / "Desna ploča, <putanja>" (strana iz WM_USER+50 kao broj, riječi dodatka u prijevodu); dvaput kopira putanju. Alt+Shift+A ukinut (sad ide TC-u, koji otvara izbornik Podešavanje). Gotovo i izmjereno (tests\faza3\51). ZA JAWS (prijenos na kraju): isto, Alt+Shift+A ukinuti.

## Ideja: hrvatski prijevod TC-a (Gordan, 2026-12-09, samo ideja)

TC-ov hr prijevod je loš (npr. "Rad sa datotekama", miješanje izraza). Obujam: WCMD_HR.LNG 2.126 nizova (~9.300 riječi), WCMD_HR.INC 579 (~2.500), WCMD_HR.MNU 109 (~440); engleski je ugrađen u program, pa bi se uređivao postojeći hr uz njemački ili drugi jezik kao provjeru. Gordan bi prije toga provjerio s Ghislerom (da prijevod bude globalno koristan). Nakon toga uskladiti TC-ove riječi u oba projekta. Otom potom.

## Za sljedeću verziju (Gordan, 2026-12-06)

- Uređivač vlastitih stupaca (TCustomColumnForm, tests\faza3\50): po stupcu naslov, širina, sadržaj polja, poravnanje, "+"; Tab dolazi samo do širine i klizača. Ideja: tipke dodatka za kretanje po stupcima i poljima (prvo izmjeriti može li dodatak dati fokus tim kontrolama), Alt+Shift+V pregled pogleda kao tablica. U README i pomoći kao poznato ograničenje. Isto u JAWS skripti (ondje možda dodatni kursori i radnje na prečac; gumb "+" ondje je već bio zabilježen kao nečitljiv).

## Sys Info (Gordan, 2026-11-29)

U izborniku Naredbe odmah uz Usklađivanje mapa; Gordan na njega nailazi i nije čitljiv. Izmjereno (tests\faza3\29-31): podaci samo iscrtani, Tab ide samo Potvrdi, Pomoć, kartice. NVDA nema ugrađeno virtualiziranje prozora kao JAWS Insert+Alt+W; pregled zaslona daje vrijednosti bez natpisa. Gordanova odluka: čitanje pri otvaranju i promjeni kartice, i Alt+Shift+V (sysinfo.py). Gotovo u Sandboxu, čeka uho. JAWS skripti ne treba ništa (Gordan, 2026-12-01: Insert+B i virtualizacija čitaju sve).

## Iz JAWS projekta: označavanje (Gordan, 2026-12-01; u JAWS skripti napravljeno i provjereno uhom)

NOVA ODLUKA (Gordan, 2026-12-06, za oba čitača): bez postavke za Insert. Razmaknica je osnovni način; oba Inserta ostaju tipke čitača; dvostruki brzi pritisak na Insert označava i prelazi dalje. U NVDA-u napravljeno (tests\faza3\46: NVDA sam propušta dvostruki pritisak, skripta dodatka i dalje govori "Mapa A odabrano"); globalPlugins (postavka i profil) uklonjen; Gordanov profil "Total Commander" briše se ručno (NVDA+Ctrl+P). ZA JAWS (prijenos na kraju): ukloniti Quick Settings "Advanced selection key" i "Usage", fiksno oba Inserta JAWS tipke i označavanje dvostrukim pritiskom; provjeriti propušta li JAWS sam dvostruki Insert ili to radi skripta.

PRENESENO u dodatak 2026-12-06 (9912cce, tests\faza3\44-45): točke 1 i 2 napravljene; točka 3 u NVDA-u nije potrebna (izmjereno: NVDA ne izgovara redak s "?", jer ime stavke je samo prvi stupac); točka 4 ide u priručnik. Čeka Gordanovo uho.

Gordan je u dužem radu s TC-om ocijenio da je dosadašnji Insert usporavao. Isto prenijeti u dodatak (stanje dodatka provjeriti prije izmjene):
1. Insert: kaže označenu stavku pa njezino novo stanje, pa stavku na koju je kursor sletio ("Datoteka 1 odabrano, Datoteka 2"; kod micanja "nije odabrano"). Bez brojeva iz statusne trake i bez čekanja na nju; brojevi ostaju na naredbi za statusnu traku (NVDA+End). Razlozi: stanje izrečeno ispred sljedećeg imena zvučalo je kao da je označena sljedeća stavka; bez sljedećeg imena nije se znalo što slijedi; brojevi i čekanje usporavali su nizove od 30 Inserta. Insert se ponaša kao strelica dolje koja usput označava. Na ".." Insert ne označava, kaže se samo stavka na koju je sletio.
2. Razmaknica je osnovni način označavanja (poznat, ne pomiče kursor). Insert je napredna mogućnost: u JAWS-u Quick Settings "Advanced selection key", zadano None (oba Inserta ostaju tipke čitača); stavka "None (use Space)" je sada samo "None", jer razmaknica radi neovisno o postavci. Spremljeni izbor korisnika ostaje. U dodatku isto: zadano bez Insert označavanja, Insert u postavkama dodatka kao napredna mogućnost.
3. Razmaknica na neizračunatoj mapi: TC javi promjenu imena stavke (NameChange, novo ime je cijeli redak s "?" i tabulatorima, ručka prozora 0), a JAWS ga je izgovarao. Utišano: u ploči se promjena imena s tabulatorom ne izgovara; izgovara se samo "odabrano"/"nije odabrano" i ime. Izračunata veličina se više ne izgovara (Gordan: tišina; veličina je na Alt+1). U NVDA-u izmjeriti dolazi li isti događaj (nameChange) i izgovara li ga NVDA.
4. Za priručnik oba čitača: razmaknica na mapi računa veličinu ako je to uključeno u TC-ovoj Konfiguraciji (Upravljanje, tvornički uključeno); kad u naredbenom retku ima teksta, razmaknica vjerojatno upisuje razmak (nije izmjereno).

## Zamatanje, prvi korak (2026-12-18)

- Verzija 1.0.0 (manifest), ime "Blind Commander by Nemoviz" u manifestu (hr i en); interno ime dodatka je blindCommander (promijenjeno iz nemovizTotalCommander 2026-12-18, prije prvog izdanja; Gordan), kategorija ulaznih gesti "Total Commander".
- Pomoć dodatka (addon\doc\hr, en\readme.html) sada se pravi iz zajedničkog priručnika: tools\make-manual-html.ps1 (docs\prirucnik-hr.md, docs\manual-<jezik>.md). Deploy i build ga pozivaju. Kad stignu prijevodi priručnika, svaki manual-<kod>.md daje addon\doc\<kod>\readme.html.
- README.md je zajednički README (docs\readme-hr.md); staro README je docs\razvoj-dodatka.md (povijest i izmjereni nalazi).
- Paket: tools\build.ps1 daje dist\blindCommander-1.0.0.nvda-addon (77 KB; zip s tar.exe, imena bez "./", bez .po i .pyc). Provjereno: manifest.ini je u korijenu zipa. Raspakiran i pokrenut u Sandboxu (sandbox-tc.ps1 -Addon -AddonFolder): radi. Prava instalacija kroz NVDA probana (dvostruki klik i upravitelj dodataka): radi, Pomoć dodatka otvara priručnik (Gordan, 2026-12-18).
- NVDA+Shift+End (stolni raspored): statusni redak i slobodni prostor druge ploče ("Desna ploča, <status>, <slobodno>"; WM_USER+50 11 i 12 za slobodni prostor). IZMJERENO u Sandboxu (tests\faza3\60): obje ploče daju ime strane, status i slobodni prostor. Čeka Gordanovo uho. (Pokusnoj kopiji TC-a ključ povremeno nestane; vrati se kad Gordan pokrene tu kopiju.)
- Redoslijed (JAWS projekt, 2026-12-18): NVDA paket, installer (Sandbox), prijevodi priručnika na 19 jezika, konačna gradnja.
## Preneseno iz JAWS projekta u dodatak (2026-12-09), PROVJERENO UHOM 2026-12-09 (Gordan: "sve radi sad kako treba", s ispravcima iz 567cfd9: dvostruki Ctrl+broj, brzo traženje, vrpca s gumbima, kartica uz ime ploče)

Napravljeno i izmjereno u Sandboxu (tests\faza3\54-57): kartice konačno (bb1fa2e), popis kartica i povijest mapa (e6af83a), Izaberi naredbu (03d2e42), TC-ovi tekstovi u hrvatskom prijevodu (4d53c81), "Razlika:" u pregledu usporedbe (4c1d15f). Nije preneseno jer nije bilo u bilješkama, a JAWS ga ima: uređivač vrpce s gumbima (TBUTTONCHANGEDLG: popis gumba i ikona; JAWS commit 3b99c3e) - provjeriti u velikom pregledu.

## Iz JAWS projekta: kartice, konačno (Gordan, 2026-12-07; zamjenjuje odlomak niže)

Načelo: kartica predstavlja putanju, a ne stavku u fokusu, pa se stavka nakon radnji s karticama ne govori (JAWS ju je govorio nedosljedno, stavku u fokusu ili prvu).
- Ctrl+1..9, Ctrl+Tab, Ctrl+Shift+Tab: "Kartica 2" (i "zaključana"); dvaput brzo Ctrl+broj: "Kartica 2" i puna putanja.
- Alt+Shift+T: "Kartica 2 od 3", "zaključana", puna putanja; dvaput brzo izbornik kartica (cm_DirTabsShowMenu). S jednom karticom TC nema traku ni izbornik: dvaput brzo kaže "Nije dostupno".
- Otvaranje (Ctrl+T, Ctrl+strelica gore, izbornik): "Otvorena kartica, 3 od 3" (i "zaključana"), bez stavke.
- Zatvaranje (Ctrl+W, izbornik): "Kartica 5 zatvorena, Kartica 4 od 4", "zaključana", puna putanja. Broj zatvorene kartice je ona koja je bila otvorena pri zadnjoj provjeri; brojevi kartica obiju ploča pamte se i uspoređuju nakon tipki i pri povratku fokusa u ploču (promjene iz izbornika).
- Druga ploča: "Otvorena/Zatvorena kartica u drugoj ploči".
- Zaključana: TC crta "*" ispred imena kartice (MSAA ime kartice iz trake SysTabControl32).
- Zamke: Ctrl+W zatvori karticu prije nego skripta vidi tipku, pa se polazni broj ne smije uzimati na pritisak; odmah nakon zatvaranja pretposljednje kartice traka je još vidljiva, a prazna ("Kartica 1 od 0").

## Iz JAWS projekta: Izaberi naredbu (2026-12-09)

Dijalog Izaberi naredbu (TCmdSelForm; gumb sa slikom bez imena uz polje Naredba u izborniku Start, gumbnoj traci i sl.): pri svakoj promjeni kategorije TC puni popis naredbi i šalje lažni događaj fokusa za njega, a Windows-fokus ostaje u kategorijama. JAWS je zbog toga "gubio fokus"; u JAWS skripti riješeno (lažni događaj se zanemaruje, stavku i položaj kaže skripta). Izmjeriti radi li NVDA isto. Gumbu sa slikom dati ime (oba čitača, ista riječ).

## Iz JAWS projekta: popis kartica i povijest mapa (Gordan, 2026-12-08; u JAWS skripti napravljeno i provjereno uhom)

- Pri otvaranju "Kartice" (Ctrl+Shift+A) ili "Povijest mapa" (Alt+strelica dolje), po tipki, umjesto NVDA-ova "popis"; poruke msgTcTabList, msgTcFolderHistory.
- Na svakoj strelici stavka, i kad je ista kao prethodna (npr. tri kartice "c:"): TC tada ne mijenja ime prozora, pa nema obavijesti; govoriti na tipku.
- Popis kartica: stavka i položaj u svojem dijelu ("c, 2 od 4"); na prelasku u zatvorene kartice TC-ov natpis "Nedavno zatvorene kartice" (zaseban redak, prvi u svojem dijelu), pri povratku "Kartice".
- Povijest mapa: bez položaja (vidljivi su samo neki retci); gornji dio "Najčešće posjećene" (redak završava brojem posjeta), uz stavku i broj posjeta; donji "Nedavne". Poruke msgTcMostVisited, msgTcRecentFolders.
- Izvedba u JAWS-u: istaknuti redak po drugoj boji pozadine u modelu ekrana, dijelovi po većem razmaku među retcima (39 prema 26 točaka). NVDA nema JAWS-ov model ekrana; izmjeriti što daje NVDA-ov displayModel.

## Iz JAWS projekta: nova kartica (Gordan, 2026-12-07)

Ctrl+strelica gore (mapa pod kursorom u novoj kartici) bila je u JAWS-u tiha. JAWS skripta sad nakon Ctrl+T i Ctrl+strelice gore usporedi broj kartica prije i poslije; ako je porastao, kaže TC-ovu riječ "Otvori novu karticu" (izbornik, M3001), putanju i stavku; inače ništa (npr. na datoteci). Gordan ne zna kako je u NVDA dodatku: izmjeriti i uskladiti. Također: nakon Ctrl+broja JAWS skripta kaže uvijek putanju pa stavku (prije je stavka ponekad izostala ili došla prva).

## Odluke 2026-11-28

- Gumbi ">>": ime polja uz koje stoje i "pregledaj" (napravljeno; u atributima i Konfiguraciji nisu pregledavanje).
- "Nije odabrano" pri micanju oznake: odluka zajedno s JAWS skriptom.

## Sljedeće

1. Isporuka svega iz Sandboxa u Gordanov NVDA (puni restart, novi prijevodi i novi dio koda) i preslušavanje.
2. Lister: veličina slova (plus, minus) vezati na Gordanovoj tipkovnici; čitaj sve provjeriti uhom.
3. Dugi naslov glavnog prozora: napravljeno 2026-11-28 ("Total Commander"; NVDA+T cijeli), izmjereno u Sandboxu, čeka uho.
4. FTP (treba mreža) i red čekanja (F2 u kopiranju).
5. Faza 4: Konfiguracija (natpisi po položaju, boje, format vremena; nalazi iz JAWS projekta).
6. Faza 5: pomoć (cjelovita), prijevodi na ostale jezike, pakiranje .nvda-addon, objava.
7. WM_USER+50 prema povišenom TC-u na Gordanovu računalu (TC sada ne radi povišen).

## Iz JAWS projekta: tekstovi prema TC-ovim jezičnim datotekama (Gordan, 2026-12-09)

Pravilo za oba čitača: naša poruka koja ponavlja TC-ov tekst uzima ga iz TC-a u svakom jeziku (WCMD_<jezik>.MNU, .LNG, .INC). U JAWS skripti promijenjeno: gumbi Prikaži u usklađivanju mapa sad govore TC-ove opise (LNG 1316 "Datoteke za kopiranje s lijeva na desno", 1317 "Jednake datoteke", 1353 "Različite datoteke", 1318 "Datoteke za kopiranje s desna na lijevo", 1319 "Datoteke koje postoje na obje strane", 1320 "Datoteke koje postoje samo na jednoj strani"); hr "Vrpca s gumbima", "Okomita vrpca s gumbima", "Brzo traženje", "Brzi pregled u panelu", "Pokaži tekstni kursor". Uskladiti prijevode NVDA dodatka (locale) prema istim izvorima; pojedinosti u JAWS projektu, docs\zadaci.md.

## Iz JAWS projekta: pregled usporedbe po sadržaju (Gordan, 2026-12-09)

Redak koji kaže što se u retku razlikuje počinje s "Razlika:", a ne "Promijenjeno:" (Gordan: različiti pojmovi). U NVDA dodatku promijeniti "Changed: {changes}" (hr "Promijenjeno: {changes}") u "Difference: {changes}" / "Razlika: {changes}". Prazna strana u JAWS-u je naša riječ "prazno" (msgTcBlank). JAWS izvedba: TOTALCMD64_reviewcmp.jss.

## Iz JAWS projekta: dokumentacija i ime (Gordan, 2026-12-10)

- Ime: Blind Commander (dulje "Blind Commander by Nemoviz"), zajednička dokumentacija za oba čitača. Pojedinosti u JAWS projektu, docs\zadaci.md.
- ZADATAK (Gordan: treba): statusni redak i slobodni prostor druge ploče, kao JAWS Shift+Insert+Page Down. ODLUKA (Gordan, 2026-12-10): kb(desktop):NVDA+shift+end (u stolnom rasporedu NVDA ga ne koristi, provjereno u userGuide.html; kao JAWS Shift+Insert+Page Down). U prijenosnom rasporedu bez tipke (ondje je NVDA+Shift+End statusni redak); korisnik je dodjeljuje u Ulaznim gestama. U priručniku napisano.
- Otvoreno za odluku: napredak kopiranja oba čitača javljaju sami, ali NVDA svakih 25 s, a JAWS na svakih novih 10 % ukupnog (najviše jednom u 6 s); uskladiti ili navesti kao razliku. Usporedba po sadržaju: NVDA na Sljedeća/Prethodna razlika čita retke i izvan Uređivanja, JAWS samo u Uređivanju (izvan njega statusni redak). Lister plus, minus i Control+0 rade i u NVDA-u (Gordan provjerio 2026-12-10); README dodatka to još ne kaže ("Veličina slova još nije vezana"), ispraviti.
- README dodatka zastario (provjereno prema kodu 2026-12-10): "Stanje: ... faza 1 (ploča)"; Lister "Veličina slova još nije vezana" (lister.py veže plus, minus i Control+0); Višestruko preimenovanje "Prvi prijedlog; slijede usklađivanje i usporedba" (oba su gotova). Zamijeniti zajedničkim priručnikom Blind Commandera.
- Napredak kopiranja (Gordan, 2026-12-10): JAWS uskladi s NVDA-om, svakih 25 s datoteka pa "Ukupno N %". U NVDA-u ništa.
- NVDA+End (Gordan, 2026-12-10): radi samo s Endom iz bloka sa strelicama; NVDA tipka s numeričkim Endom (Num Lock isključen) je NVDA-ova naredba (ulazak u objekt). Ne preuzimati numerički End; u priručniku napisano.

## Iz JAWS projekta: verzija, HTML priručnik, installer (Gordan, 2026-12-18)

- Verzija 1.0.0 za oba (manifest.ini: version = 1.0.0), prvo izdanje kao beta. U JAWS skripti promijenjeno.
- Zajednički priručnik i README (hr, en) su u docs; README dodatka i addon\doc\<jezik>\readme.html zamijeniti njima (HTML iz Markdowna, kao JAWS tools\make-manual-html.ps1).
- Zajednički installer je zaseban projekt; treba gotov paket .nvda-addon. Redoslijed: NVDA paket, installer (Sandbox), prijevodi priručnika na 19 jezika, konačna gradnja.
- Prijevodi (2026-12-18): docs\manual-<jezik>.md i docs\readme-<jezik>.md za svih 21 jezik kopirani iz JAWS projekta (isti tekst za oba). Za addon\doc\<jezik>\readme.html treba ih pretvoriti u HTML; NVDA-ove oznake jezika (zh_CN, nb_NO, pt_BR...) usporediti s našima (zh, nb). NAPRAVLJENO 2026-12-19: tools\make-manual-html.ps1 pravi addon\doc\<jezik>\readme.html za svih 21 jezika, a za nb i zh i kopije pod NVDA-ovim kodom (nb_NO, zh_CN); paket blindCommander-1.0.0.nvda-addon 209 KB. NIJE provjereno kako NVDA bira mapu pomoći za nb_NO i zh_CN (zato obje mape). PORUKE NA 21 JEZIKU NAPRAVLJENE 2026-12-19 (Gordan: prevesti): addon\locale\<jezik>\LC_MESSAGES\nvda.po i manifest.ini za 19 jezika uz hr i englesku izvornu. Postupak: tools\prijevodi.ps1 -Extract / -Build / -Merge; izvor: JAWS jezične datoteke (tools\prijevodi-karta.txt, isti izrazi i TC-ovi nazivi kao u skripti) i ručni prijevodi 17 opisa (tools\prijevodi-rucno.txt). Strojno, nepregledano. Odbačeno 6 neupotrebljavanih poruka (Name, Relation, Left/Right size/date). PROVJERENO u Sandboxu 2026-12-19 (NVDA na de i zh_CN, tests\rad\62): poruke dodatka govore njemački i kineski (zh_CN pada na mapu zh). Nepreslušano i nepregledano od izvornog govornika.
