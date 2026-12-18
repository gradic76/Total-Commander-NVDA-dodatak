# Razvojna bilješka dodatka

Staro README dodatka (do 2026-12-18): što je napravljeno i izmjereno, po područjima, s datumima odluka. Korisnički tekst je sada zajednički priručnik (docs\prirucnik-hr.md, docs\manual-en.md). Ovdje ostaje kao povijest i podsjetnik zašto je nešto tako napravljeno.

# Total Commander NVDA dodatak

NVDA dodatak koji olakšava rad u Total Commanderu (64-bitni i 32-bitni TC, bilo koji jezik sučelja). Sestrinski projekt Total Commander JAWS skripti, s istim tipkama gdje god je to moguće.

Dizajn i projekt: Nemoguća vizija; Kodiranje: Claude (Anthropic). Licenca: GPL-2.0 (LICENSE.txt).

Stanje: razvoj, verzija 0.1.0, faza 1 (ploča). Nije objavljeno.

## Što radi

Ploča s datotekama:

- Strelice čitaju samo ime stavke, a mape bez oznake <DIR>. Ostali stupci su na Alt+broj.
- ".." kaže i kamo vodi, npr. ".. proba".
- Položaj se broji bez "..", npr. "3 od 5". Čuje se ako je u NVDA-u uključeno izgovaranje položaja objekta.
- Označena stavka: "odabrano" prije imena (NVDA-ova riječ za stanje).
- Razmaknica (osnovni način): označi ili makne oznaku, kursor ostaje; kaže "odabrano Mapa A" ili "nije odabrano Mapa A", bez položaja. Ako se ništa ne promijeni (razmaknica upisuje razmak u TC-ov naredbeni redak u kojem već ima teksta), ne kaže ništa. (Isto u JAWS-u, 2026-12-01.)
- Insert pritisnut dvaput brzo (oba Inserta ostaju NVDA tipke; NVDA dvostruki pritisak sam propušta TC-u): označi stavku i prijeđe na sljedeću; kaže stavku i njezino novo stanje, pa stavku na koju je kursor sletio ("Mapa A odabrano", "Mapa B 2 od 5"). Bez broja označenih i bez čekanja na statusni redak (broj je na NVDA+End). Na ".." ne označava. (Isto u JAWS-u.)
- Stupci bez TC-ovih šiljastih zagrada: "DIR", a ne "<DIR>".
- Ulazak u drugu mapu (Enter, Backspace): najprije nova putanja, pa stavka. Ulazak u ploču (Tab, povratak iz dijaloga): samo ploča i stavka, jednom.

Stablo mapa (Ctrl+F8 u ploči i dijalog Alt+F10):

- Strelice kažu ime mape, je li rasklopljena ili sklopljena (ako ima podmapa) i razinu, NVDA-ovim riječima. Razinu NVDA kaže kad se promijeni. U dijalogu Alt+F10 sve su grane uvijek otvorene i strelice samo pomiču, pa ondje nema stanja grane, samo ime i razina (Gordan, 2026-11-26).
- Strelica desno otvara granu i odmah prelazi na prvu podmapu: najprije se čuje "rasklopljeno", pa podmapa. Strelica lijevo na otvorenoj grani zatvara je: "sklopljeno" i razina.
- TC stanje grane ne daje, pa ga dodatak zaključuje iz onoga što se vidi i pritisne (kao JAWS skripta). Na početku, prije kretanja, otvorena grana može se čuti kao sklopljena. Virtualne mape (Radna površina, Mreža) nemaju razinu ni stanje.

Alt+F10: odmah se čuje "Stablo mapa", jer TC najprije pretražuje disk u prozoru napretka koji kaže samo "Total Commander". U tom prozoru Ctrl+F1 i Ctrl+F2 ne mijenjaju prikaz, nego TC ponovno pretražuje disk; izlazi se Enterom ili Escom.

Prikazi i sortiranje: TC-ove tipke (Ctrl+F1 do Ctrl+F8, Ctrl+Shift+F1, F2 i F8, Ctrl+Q, Ctrl+T, Ctrl+F10, Ctrl+F11) kažu novi prikaz TC-ovim riječima iz izbornika (npr. "Samo imena datoteka", "Po veličini", "Stablo mapa"); ponovno čitanje ploče nakon toga šuti 1,5 s. (Isto u JAWS-u.) U prikazu samo imena stavka se čita kao i u punom prikazu.

Tipke (NVDA; u zagradi JAWS skripta):

- Alt+1 do Alt+9: stupci iza imena, s naslovom iz zaglavlja TC-a, npr. "Veličina: 99". Stupac bez slova i brojki (atributi mape "----"): NVDA-ova riječ "prazno". Stupca kojeg nema: "Nije dostupno". Dvaput brzo: svi stupci u preglednom prozoru. (Isto u JAWS-u.)
- NVDA+strelica gore (laptop: NVDA+L): cijeli redak i položaj. (JAWS: Insert+strelica gore.)
- NVDA+End (laptop: NVDA+Shift+End): statusni redak aktivne ploče. U dijalozima i drugim prozorima NVDA-ova vlastita naredba. (JAWS: Insert+Page Down.)
- Alt+Shift+P: aktivna ploča i njezina putanja ("Lijeva ploča, c:\app\proba\lijevo"); dvaput brzo kopira putanju u međuspremnik. Strana se čita iz TC-ova sučelja kao broj, riječi su dodatka, pa ne ovise o jeziku TC-a. Alt+Shift+A je ukinut i spojen s ovom naredbom (Gordan, 2026-12-06; isto u JAWS skripti pri prijenosu).

Sve tipke mogu se promijeniti u NVDA-u: Postavke, Ulazne geste, kategorija Total Commander.

## Naslov

- Ulazak u TC i povratak iz dijaloga: samo "Total Commander", ne cijeli naslov ("korisnik^ - Total Commander (x64) 11.56 - vlasnik licence"). NVDA+T i dalje čita cijeli naslov. (Isto u JAWS-u, odluka 2026-11-18.)

## Male kontrole

- Brzo traženje (slovo u ploči): "Brzo traženje", bez TC-ova internog naslova "QUICKSEARCH" ("Quick Search") i praznog okna oko polja (2026-12-09).
- Kartice mapa (Gordan 2026-12-07, isto u JAWS skripti): kartica predstavlja putanju, pa se nakon radnji s karticama stavka ne govori. Ctrl+1 do Ctrl+9 (dodatak šalje TC-ovu naredbu; TC-ove postavke se ne diraju), Ctrl+Tab, Ctrl+Shift+Tab: "Kartica 2" (i "zaključana", po TC-ovoj zvjezdici u imenu kartice); Ctrl+broj dvaput brzo: putanja (broj je rekao prvi pritisak); kartice kojih nema "Nije dostupno". Alt+Shift+T: "Kartica 2 od 3" i putanja; dvaput brzo izbornik kartica (TC ga inače otvara samo desnim klikom; s jednom karticom "Nije dostupno"). Ctrl+T, Ctrl+strelica gore: "Otvorena kartica, 3 od 3". Ctrl+W: "Kartica 3 zatvorena, Kartica 3 od 3" i putanja. Promjene iz izbornika kartica i u drugoj ploči kažu se pri povratku u ploču ("Otvorena kartica u drugoj ploči"). Broj kartica i aktivna kartica čitaju se iz TC-ove trake kartica (standardna Windowsova kontrola). TC-ova tipka Ctrl+Shift+A: popis kartica.
- Popis kartica (Ctrl+Shift+A) i povijest mapa (Alt+strelica dolje), isto u JAWS skripti (Gordan 2026-12-08): pri otvaranju "Kartice" ili "Povijest mapa" po tipki, umjesto TC-ova internog naslova "PathSelForm"; na svakoj strelici stavka, i kad je ista kao prethodna (TC tada ne javlja promjenu). Popis kartica: stavka i položaj u svojem dijelu ("lijevo, 2 od 3"); na ulasku u zatvorene kartice TC-ov natpis "Nedavno zatvorene kartice", pri povratku "Kartice". Povijest mapa: bez položaja; najčešće posjećene s brojem posjeta ("C:\app\proba\lijevo\, 2"), na ulasku u ostatak "Nedavne". Istaknuti redak i dijelovi čitaju se iz NVDA-ova modela prikaza (druga boja pozadine, veći razmak među dijelovima), uz ponovno iscrtavanje popisa.
- Naredbeni redak: "Naredbeni redak"; s otvorenom povijesti (Alt+F8): "Povijest naredbenog retka".
- Trake s tipkama (Alt+Shift+F11, Alt+Shift+F12): pri ulasku "Vrpca s gumbima" ili "Okomita vrpca s gumbima"; gumbi su gumbi (NVDA je govorio "nepoznato"). (Natpisi kao u JAWS-u.)

## Dijalozi

- Potvrde i pitanja (npr. brisanje, F8): naslov prozora i pitanje, koje TC samo iscrtava, čuju se odmah pri otvaranju, prije gumba. NVDA+B čita pitanje i gumbe.
- Izbornik diskova (Alt+F1, Alt+F2) i polje diska u ploči: slovo i oznaka diska ("c Lokalni disk"), "Ovaj PC", "Dokumenti", "Mreža", imenima iz Windowsa, jer TC oznake samo iscrtava. (Isto u JAWS-u.)
- Prepisivanje: pri otvaranju sažetak, npr. "Zamijeni razlika.txt. Postojeća: 36 bajta, datum. Nova: 25 bajta, datum.", pa gumb. NVDA+B: obje datoteke s punim putanjama. (Isto u JAWS-u.)
- NVDA+B u svim TC-ovim dijalozima (osim glavnog prozora i Listera) čita naslov i sav tekst prozora, i iscrtani; NVDA-ova naredba čitala je samo naslov.
- Pakiranje (Alt+F5): gumb koji pokazuje samo stupanj sažimanja zove se "Stupanj sažimanja 0". (Isto u JAWS-u.)
- Napredak kopiranja, premještanja i brisanja: automatski postoci traka su utišani (Gordan, 2026-11-26); svakih 25 sekundi čuje se trenutna datoteka i ukupni postotak ("datoteka 1732.bin, Ukupno 14 %"). NVDA+End kaže sažetak ("Ukupno 15 %, datoteka 32 %, 3.662 / 18.232 11.868,6 MB / 77.280,5 MB, preostalo 32 m"), NVDA+B sve retke prozora. Ukupni postotak računa se iz veličina, jer iscrtani postoci nisu pouzdani; prije čitanja TC prozor iscrta ponovno, inače NVDA ima samo dio teksta (izmjereno 2026-11-28). (JAWS: Insert+Page Down i Insert+B.)

## Lister (F3)

- Naslov kratko: "Lister, citaj.txt" (mapa se zna iz ploče). Isto nakon N i P (sljedeća i prethodna datoteka).
- Tipke 1 do 8 kažu način prikaza TC-ovim riječima ("Samo tekst", "Binarno (fiksna duljina retka)", "Heksadecimalno"...).
- F2 (ponovno učitavanje): kratki zvuk. F6: "Pokaži tekstni kursor uključeno/isključeno"; strelice čitaju tekst samo dok je uključen. F11: "Uvećani prozor", Alt+Enter: "Cijeli zaslon", s uključeno ili isključeno.
- NVDA+End: položaj u datoteci u postocima. (JAWS: Insert+Page Down.)
- Strelice, Ctrl+strelice, Home, End, Ctrl+Home i Ctrl+End čita NVDA sam. Traženje (F7) pročita redak s pronađenim.
- Nije izmjereno: čitaj sve (NVDA+strelica dolje). U Sandboxu stane nakon prvog retka, vjerojatno jer nijemi sintetizator ne javlja dokle je stigao; treba provjeriti uhom. Veličina slova (plus, minus) još nije vezana: NVDA tipku plus imenuje prema rasporedu tipkovnice, pa se veže na Gordanovoj tipkovnici.

## Usporedba po sadržaju

- Pri otvaranju: lijeva i desna datoteka i TC-ov statusni redak ("pronađeno je 2 razlika"). NVDA+B isto.
- Okna (lijevo, desno, trenutna razlika) čitaju se redak po redak; NVDA ih je čitao kao slijepljen tekst ("1:Jedan2:Dva"). U načinu Uređivanje (Alt+E, okna imaju kursor) na ulasku u okno samo redak kod kursora (to kaže NVDA sam), ne cijelo okno; nakon Kopiraj <- ili Kopiraj -> (Alt+manje od, Alt+veće od; kopira redak kod kursora) dodatak kaže izmijenjeni redak lijevo i desno ("0:" je TC-ova oznaka izmijenjenog retka). Pažnja: prvi Tab nakon Alt+E vodi u desno okno, a u redoslijedu Taba Kopiraj -> dolazi prije Kopiraj <-.
- Sljedeća i Prethodna razlika (tipkom ili gumbom, na bilo kojem jeziku TC-a): redak lijeve, pa desne datoteke, pa statusni redak. Dodatak prati okno trenutne razlike dok je usporedba otvorena. (Kao JAWS skripta, bez načina Uređivanje.)

- Alt+Shift+V: virtualni prozor s razlikama (2026-11-29). Koji se retci razlikuju određuje TC, sa svojim postavkama (zanemarivanje razmaka, čestih redaka, malih i velikih slova): dodatak čita TC-ovu boju razlike u oknima, pomiče okna kroz cijelu datoteku porukama i vraća ih na mjesto (trenutna razlika se ne miče). Za svaku razliku podnaslov s retkom, pa "Lijevo N:" i "Desno N:" s cijelim retkom (iz datoteke na disku po TC-ovu broju retka, jer okno reže duge retke; strana bez retka "prazno") i za redak prisutan na obje strane uvijek "Razlika: OVAJ, u: ovaj se; je promijenjen, u: razlikuje" (dodatak uspoređuje riječi i znakove samo unutar retka koji je TC označio, bez razmaka; Gordan 2026-11-29: uvijek ili nikad, jer se velika slova i interpunkcija na uho ne čuju). Način Uređivanje ne daje cijeli tekst (okna ostaju iscrtana, izmjereno), ali donosi gumbe Kopiraj <- i Kopiraj -> (za kasnije). Binarne datoteke (slike, Word, arhive): samo TC-ov broj razlika. Uz kvačicu "Prikaži samo razlike" isti rezultat, brže.

## Usklađivanje mapa

- Retci rezultata: ime i odnos ("razlika.txt, različito"; jednako, slijeva nadesno, zdesna nalijevo, samo lijevo, samo desno, još nije uspoređeno, preskoči). NVDA+strelica gore: cijeli redak s veličinama i datumima. (Isto u JAWS-u.)
- Ctrl+Shift+L, E, N, R, D, S (TC-ovi gumbi Prikaži, koji su samo iscrtani): ime gumba i statusni redak, iz kojeg se vidi koliko je skriveno.
- Alt+Shift+V: virtualni prozor "Rezultat usporedbe": putanje lijevo i desno, brojke redak po redak, pa što će se dogoditi pri usklađivanju: jedna rečenica o načinu (simetrično: kopira se u oba smjera, ništa se ne briše; asimetrično: desna mapa postaje kopija lijeve, a što nema lijevo briše se desno; stanje potvrdnog okvira Asimetrično, najvišeg u prozoru), "Uspoređuje se i sadržaj datoteka" kad je uključena kvačica "po sadržaju" (okvir s gumbom ">>" u istom retku), rečenica da se radnja za svaku datoteku mijenja razmaknicom, i zbroj kao u TC-ovu dijalogu Uskladi i tablica za svaku radnju: kopira se s lijeva na desno, kopira se s desna na lijevo, briše se, preskače se, ništa se ne radi, jednake. Stupci: mjesto, svaka strana, koja je novija (prema datotekama na disku). U ćelijama strane samo ono što razlikuje datoteke: različita vremena, samo vrijeme ("2. ožujka 2026. u 21:15", mjesec na jeziku NVDA-a); isto vrijeme, samo veličina; datoteka na jednoj strani, njezino vrijeme i "nema datoteke". Prati razmaknicu: radnja je ona koju je korisnik odabrao. Escape vraća u usklađivanje.

## Višestruko preimenovanje

- Alt+Shift+V (konačno, ista tipka u JAWS skripti; Gordan, 2026-12-08): virtualni prozor s tablicom svih datoteka, staro i novo ime u cijelosti, i sažetak koliko se imena mijenja. U njemu radi sve NVDA-ovo kretanje (znak po znak, s interpunkcijom; tablično Ctrl+Alt+strelice; traženje). Escape vraća u preimenovanje. Prvi prijedlog (2026-11-28); slijede usklađivanje i usporedba.

- Redak pregleda: staro i novo ime ("citaj.txt, citaj.txt"). Gumb sa slikom: "Učitaj ili uredi imena". (Isto u JAWS-u.)
- Ispravljanje pojedinih novih imena: gumb "Učitaj ili uredi imena", pa uređivanje imena. TC otvori sva nova imena u uređivaču teksta (zadano Notepad), svako u svom retku; nakon spremanja i zatvaranja TC preuzme popis. Tada TC isprazni polja maske i traženja i zamjene, ali ono što je bilo primijenjeno ostaje u popisu (TC-ovo ponašanje, Gordan 2026-11-28). Prije Preimenuj provjeriti s Alt+Shift+V.
- U usklađivanju mapa polja i gumbi bez imena: "Lijeva mapa", "Desna mapa", "Maska datoteka", "Filter datoteka", "Spremljene usporedbe". (Isto u JAWS-u.)

## Sistemske informacije (izbornik Naredbe)

- TC-ovi podaci su samo iscrtani, a Tab do njih ne dolazi (Gordan 2026-11-29: nečitljivo; NVDA-ov pregled zaslona daje vrijednosti bez natpisa). Dodatak čita podatke odabrane kartice pri otvaranju i pri svakoj promjeni kartice, redak po redak ("Ugrađeno RAM-a: 4.094 MB"); prazan podatak "prazno". Fokus se ne pomiče.
- Alt+Shift+V: podaci odabrane kartice u virtualnom prozoru (kartica kao naslov, grupe kao podnaslovi).

## TC-ovi tekstovi (2026-12-09, isto u JAWS skripti)

- Pravilo: poruka dodatka koja ponavlja TC-ov tekst preuzima ga iz TC-ovih jezičnih datoteka (WCMD_<jezik>.MNU, .LNG, .INC). Usklađeno: "Brzi pregled u panelu", "Brzo traženje", "Vrpca s gumbima", "Okomita vrpca s gumbima", "Pokaži tekstni kursor", "Izaberi naredbu" i gumbi Prikaži u usklađivanju mapa ("Datoteke za kopiranje s lijeva na desno", "Jednake datoteke", "Različite datoteke", "Datoteke za kopiranje s desna na lijevo", "Datoteke koje postoje na obje strane", "Datoteke koje postoje samo na jednoj strani"). Za ostale jezike isto pri prijevodu.

## Promijeni vrpcu s gumbima (2026-12-09, isto u JAWS skripti)

- Popis gumba i popis ikona su sličice bez teksta (NVDA je govorio "stavka popisa"). Gumb kaže svoj naputak (najniže polje dijaloga), inače naredbu (najviše polje), prazan gumb "razmak", pa položaj ("cm_srcshort, 3 od 26"); ikona samo položaj.
- Prelazak između ploča Tabom: s više kartica i aktivna kartica iza TC-ova imena ploče ("LIJEVO, Kartica 1, popis"; Gordan 2026-12-09).

## Izaberi naredbu (2026-12-09, isto u JAWS skripti)

- Gumb sa slikom uz polje Naredba (izbornik Start, gumbna traka) TC nije imenovao; dodatak ga zove TC-ovim naslovom dijaloga koji otvara, "Izaberi naredbu" (prepoznaje se po polju za uređivanje koje ga dodiruje slijeva).
- U dijalogu popisi Kategorija i Naredba: stavka jednom (NVDA ju je na ulasku u popis govorio dvaput), s položajem; naredba kao "cm_LeftShort, Lijevo: Samo imena datoteka", bez TC-ova internog broja; na rubu popisa zvuk. NVDA, za razliku od JAWS-a, ovdje nije gubio fokus.

## Konfiguracija i drugi TC-ovi dijalozi

- Polja, odabirni okviri i gumbi bez imena dobivaju natpis po položaju (opće pravilo, kao u JAWS-u): potvrdni okvir ili iscrtani tekst lijevo u istom retku, inače natpis neposredno iznad, inače ime grupe. Npr. "Ograniči širinu zaglavlja kartice na: uređivanje 32", "Automatski nastavi prijenos... za: uređivanje 30" (TC je davao samo "s"), "Veličina ikona 32x32". Tekst popisa stranica i drugih polja ne uzima se kao natpis.
- Gumb ">>" uz polje s putanjom: ime polja i "pregledaj". Gumbi ">>" uz boje (bez polja s putanjom): ime okvira boje ("Boja slova"). Gumb "+": natpis lijevo i "+".
- Potvrdni okvir bez natpisa (Boje): ime gumba desno od njega ("Odredi boju prema vrsti datoteke..."). Okvir formata vremena ("hh:mm"): "Format vremena".
- Okviri boja (Boje, Korisnički prikaz): umjesto broja stavke TC-ova riječ za zadano ("zadano"), za stavke 1 do 16 ime standardne boje NVDA-ovim riječima (paleta izmjerena u JAWS projektu), a za zadnju stavku (vlastita boja) "prazno". Isto u otvorenom popisu.

## Poznato

- Ovaj dodatak ne može raditi istovremeno s dodatkom extendedTotalCMD: oba zamjenjuju NVDA-ov modul za Total Commander. Prije instalacije onemogućite extendedTotalCMD.
- Insert (Gordan, 2026-12-06, isto u JAWS skripti): bez postavke i bez konfiguracijskog profila. Oba Inserta ostaju NVDA tipke, a dvostruki brzi pritisak (NVDA ga sam propušta programu) označava u TC-u; dodatak tada kaže stavku i stanje. Razmaknica je osnovni način. Tko ima samo Caps Lock kao NVDA tipku, označava i jednim Insertom.
- Uređivač vlastitih stupaca (Konfiguracija, Vlastiti stupci, Novi ili Uredi): naslov, sadržaj polja, poravnanje i gumb "+" svakog stupca nisu u TC-ovu redoslijedu Taba, pa se pogled bez miša ne može složiti; do njih se dolazi samo NVDA-ovim pregledom objekata. Planirano za sljedeću verziju: tipke dodatka za kretanje po stupcima i poljima te pregled pogleda na Alt+Shift+V (2026-12-06, tests\faza3\50).
- Kad TC radi s administratorskim pravima, dodatak vjerojatno treba instalirani NVDA, jer se povišenom programu poruke smiju slati samo iz povlaštenog procesa. Još nije provjereno.

## Razvoj

- docs\zadaci.md: stanje i sljedeći koraci; docs\stanje.md: mjerenja; docs\koncepcija.md: koncepcija.
- tools\deploy.ps1: razvojna instalacija u Claudeovu radnu kopiju NVDA-a, s -Author i u autorov NVDA.
- tools\msgfmt.ps1: prijevodi .po u .mo.
- tools\sandbox-tc.ps1: mjerenje govora u Windows Sandboxu (koraci u tests).
- Hrvatski je izvorni jezik tekstova; u kodu su poruke na engleskom (gettext), a hrvatski je u addon\locale\hr.
