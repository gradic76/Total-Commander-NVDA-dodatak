# Blind Commander by Nemoviz

Dodatak za JAWS i NVDA. Priručnik, hrvatski izvorni tekst (zajednički za JAWS skripte i NVDA dodatak; isti tekst je u oba repozitorija).

## Prije početka

Ovaj priručnik opisuje samo ono što skripte i dodatak mijenjaju ili dodaju. Sve ostalo u Total Commanderu radi kako je opisano u njegovoj pomoći, a vaš čitač ekrana to čita sam.

Nazivi i tekstovi koji dolaze iz Total Commandera (imena ploča, naslovi stupaca, nazivi prikaza) izgovaraju se na jeziku Total Commandera. Primjeri u ovom priručniku su iz hrvatskog Total Commandera.

## Pomoć u programu

- Ako koristite JAWS: Insert+F1 daje pomoć za mjesto na kojem ste (ploča, Lister, usporedba, usklađivanje, popis kartica). Insert+H daje popis tipki skripti, a Insert+F1 pritisnut dvaput brzo opću pomoć. Insert+Q kaže verziju skripti.
- Ako koristite NVDA: pomoć dodatka otvara se iz upravitelja dodataka. Sve tipke dodatka mogu se promijeniti pod Postavke, Ulazne geste, kategorija Total Commander.

## Uvod i kratke osnove

Total Commander, koji se do 2002. zvao Windows Commander, nastao je kao Windows inačica Norton Commandera za DOS. Norton Commander bio je DOS-ovo sučelje koje je olakšavalo rad u naredbenom retku, i u vrijeme DOS-a, pa čak i ranih Windowsa 3.x, teško da je postojalo računalo na kojem nije bio instaliran. Prelaskom na Windows 95 i kasnije inačice izgubio je smisao, jer je ipak imao određena ograničenja u radu. Symantec je napravio inačicu Norton Commander 95, no bila je jako spora i glomazna i nije zaživjela. U međuvremenu je Christian Ghisler, švicarski programer, 1993. počeo razvijati Windows Commander, koji je zbog riječi "Windows" u imenu kasnije preimenovao u Total Commander. U radu se pokazao kvalitetnijim i boljim, korisnici su ga prihvatili i razvija se do danas. Više možete pročitati na www.ghisler.com.

Osnovni princip rada je da istovremeno imate otvorene dvije ploče, lijevu i desnu. U svakoj ploči otvorena je određena mapa na vašem disku ili diskovima, npr. C:\Windows i D:\Dokumenti. Tipkovnim prečacima možete raditi cijeli niz radnji s datotekama i mapama između dviju ploča. Osim standardnih radnji imate mogućnost pakiranja, tj. arhiviranja, i raspakiravanja najčešćih formata poput .zip, .rar i .7z. Pritom ne morate imati instalirane te aplikacije, jer Commander ima ugrađenu podršku za njih.

Uz sve to nudi vrlo moćno višestruko preimenovanje datoteka, usklađivanje mapa, usporedbu datoteka po sadržaju, FTP klijent, rad s mrežom i još ponešto. I na kraju, ali ne manje važno, u Total Commanderu možete izraditi vlastiti izbornik Start potpuno prema svojim željama i potrebama, tako da uopće ne morate koristiti Windowsov izbornik Start.

Na službenoj stranici možete pronaći i mnoštvo dodataka kojima se može dodatno proširiti funkcionalnost, ali to ostavljamo vama.

### Najčešće radnje i njihovi prečaci

- Tab: prebacivanje između ploča
- Alt+F1 i Alt+F2: promjena pogona u lijevoj, odnosno desnoj ploči
- F5: kopiranje
- F6: premještanje
- F7: nova mapa
- F8 ili Delete: brisanje
- Shift+F5: kopija datoteke ili mape na istom mjestu, pod novim imenom
- Shift+F6: preimenovanje
- Alt+F5: izrada arhive
- Alt+F6: raspakiravanje arhive
- F2: osvježavanje ploče
- F3: pregled (Lister)
- F4: uređivanje (tekstualne datoteke, zadano u Bloku za pisanje)

Total Commander ima gotovo sve funkcije pokrivene tipkovničkim prečacima i sve ih možete pronaći u službenoj pomoći za program. Ovo iznad je najosnovnije, da se možete snaći ako tek počinjete koristiti Total Commander.

Ova JAWS skripta, odnosno NVDA dodatak, ima najviše posla oko toga da se sve oko ploča i rada s njima, svi dijalozi i dodatni prozori pravilno čitaju i da sve informacije u njima budu dostupne, kako biste znali što radite. S obzirom na to da Commander stvarno ima odličnu pokrivenost prečacima, skripta nema previše svojih: dodano je samo ono što je trebalo dodati mimo Commandera i mimo uobičajenih naredbi čitača ekrana.

Malo više o tome u nastavku.

## Ploče s datotekama

### Kretanje

- Strelicama gore i dolje krećete se po datotekama i mapama.
- Stavka ".." je korak natrag u nadređenu mapu, a čuje se i kamo vodi, npr. ".. Dokumenti".
- F2 i Control+R osvježavaju sadržaj ploče, uz kratki zvuk.

### Prelazak između ploča

Total Commander podijeljen je na lijevu i desnu ploču, između kojih se krećete Tabom. Pri prelasku se najavljuje ploča (lijevo ili desno), a ako ploča ima više otvorenih kartica, čuje se i broj aktivne kartice, pa stavka na kojoj ste.

### Označavanje

U Total Commanderu tradicionalni način označavanja je tipka Insert. S obzirom na to da je Insert zadano tipka čitača ekrana, to je bilo pomalo nezgodno. Srećom, Total Commander nudi i razmaknicu kao drugu tipku za označavanje, i to je riješilo problem.

Kad na stavci pritisnete razmaknicu, čut ćete "odabrano", a ponovnim pritiskom razmaknice na istu stavku "nije odabrano". Više stavki označavate jednostavno tako da se po popisu krećete strelicama i usput razmaknicom označavate ono što vam treba. Za razliku od Windowsovog Explorera, ne morate pritom držati Control.

Napomena: pritiskom razmaknice na mapu izračunava se njezina veličina i prikazuje umjesto oznake &lt;DIR&gt; u stupcu veličine u prikazu Svi atributi datoteka. Kod većih mapa to može potrajati, a ovu mogućnost možete isključiti u izborniku Podešavanje, Opća podešavanja, stranica Upravljanje.

Tipka Insert nije sasvim izgubila funkciju i može se koristiti za označavanje dvostrukim pritiskom, no obratite pažnju da se ponaša malo drugačije od razmaknice. Označavanje Insertom nakon označavanja automatski pomiče fokus na sljedeću stavku, pa čujete npr. "Datoteka 1.docx odabrano, Datoteka 2.docx". Označavanje Insertom na mapama ne izračunava njihovu veličinu.

Razlike između ove dvije tipke nisu velike i koju god odaberete, nećete pogriješiti. Insert je zgodan kad označavate više datoteka zaredom, jer se automatski spušta na sljedeću stavku. Razmaknica ima prednost što je pritišćete samo jednom i što njome lakše dolazite do veličine mape. To je samo stvar navike.

### Stupci i detalji

- Alt+1 do Alt+9: stupci iza imena, s naslovom iz zaglavlja, na primjer "Veličina: 99". Stupci slijede redoslijed u Total Commanderu, pa rade u svakom prikazu i s vašim vlastitim stupcima. U prikazu svih atributa: Alt+1 veličina, Alt+2 datum i vrijeme, Alt+3 atributi. Stupac kojeg nema: "Nije dostupno". Pritisnuto dvaput brzo: svi podaci stupaca stavke u preglednom prozoru.
- Cijeli redak stavke s položajem: tipka čitača ekrana i strelica gore (Insert+strelica gore). Ako koristite NVDA s prijenosnim rasporedom tipkovnice: NVDA+L.
- Statusni redak aktivne ploče (broj i veličina označenih): ako koristite JAWS, Insert+Page Down; ako koristite NVDA, NVDA+End (s prijenosnim rasporedom NVDA+Shift+End). Ako koristite NVDA: End je tipka iz bloka sa strelicama, a ne End na numeričkoj tipkovnici, jer je NVDA tipka s numeričkim Endom NVDA-ova vlastita naredba.
- Statusni redak i slobodni prostor druge ploče, na primjer za provjeru odredišta prije kopiranja: ako koristite JAWS, Shift+Insert+Page Down; ako koristite NVDA, NVDA+Shift+End. Ako koristite NVDA s prijenosnim rasporedom tipkovnice, ta naredba nema zadanu tipku, jer je NVDA+Shift+End ondje statusni redak; dodijelite joj vlastitu pod Postavke, Ulazne geste, kategorija Total Commander.
- Alt+Shift+P: aktivna ploča i njezina putanja, na primjer "Lijeva ploča, c:\Dokumenti". Pritisnuto dvaput brzo, putanja se kopira u međuspremnik.

### Prikazi i sortiranje

U Total Commanderu mape i datoteke u pločama možete prikazati i rasporediti na više načina. Sve mogućnosti i prečace za njih naći ćete u izborniku Prikaz. Skripta i dodatak samo pomažu da se svaki odabir pravilno izgovori, Commanderovim nazivima.

### Stablo mapa

Control+F8 prikazuje stablo mapa u aktivnoj ploči. Po stablu se krećete strelicama: strelica desno otvara zatvorenu granu, a strelica lijevo zatvara otvorenu, kao u svakom klasičnom prikazu stabla.

Alt+F10 otvara zaseban prozor sa stablom mapa. Ovdje su sve grane odmah otvorene i ne mogu se zatvarati, a krećući se strelicama čujete ime mape i razinu.

## Kartice mapa

Od verzije 6.0 (2003.) Total Commander u pločama ima i kartice, kakve godinama poznajete iz web-preglednika i još nekih aplikacija. Time su znatno povećane mogućnosti rada s mapama i datotekama: više niste ograničeni samo na dvije mape, lijevu i desnu, nego ih u karticama možete imati otvorenih gotovo neograničeno, što je vrlo praktično za intenzivniji rad.

Uz sve Commanderove naredbe za kartice, sa skriptom ili dodatkom možete koristiti i sljedeće prečace:

- Control+1 do Control+9: prelazak na karticu s tim brojem. Pritisnuto dvaput brzo: čuje se i njezina putanja. Ako pritisnete Control+4, a imate otvorene samo tri kartice, čut ćete "Nije dostupno".
- Control+Tab, Control+Shift+Tab: sljedeća i prethodna kartica, ukrug.
- Alt+Shift+T: otvorena kartica, na primjer "Kartica 2 od 3", i njezina putanja. Pritisnuto dvaput brzo: izbornik kartica, koji Total Commander inače otvara samo desnim klikom miša.

Zaključane kartice prepoznaju se po znaku * u nazivu, zato tu mogućnost nemojte isključivati u Konfiguraciji (Kartice mapa).

Sve radnje s karticama (otvaranje, zatvaranje, prelazak) najavljuju se govorom.

### Popis kartica i povijest mapa

Control+Shift+A otvara popis kartica, a Alt+strelica dolje povijest mapa. Pri otvaranju čuje se "Kartice", odnosno "Povijest mapa". Strelice čitaju stavku, i kad je ista kao prethodna. Enter otvara stavku, a Escape zatvara popis.

- Popis kartica: stavka i položaj u svojem dijelu, na primjer "Dokumenti, 2 od 4". Na prelasku u zatvorene kartice čuje se Total Commanderov natpis "Nedavno zatvorene kartice", a pri povratku "Kartice".
- Povijest mapa: gornji dio su najčešće posjećene mape, uz koje se čuje broj posjeta. Donji dio su nedavne mape. Na prelasku između dijelova čuje se "Najčešće posjećene", odnosno "Nedavne". Položaj se ne govori, jer je povijest dulja od prozora.

Između grupa u ovim popisima možete skakati tipkama Page Up i Page Down.

## Male kontrole

### Brzo traženje

Brzo traženje, slično kretanju prvim slovom u Windowsovom Exploreru, pokrećete tako da krenete tipkati naziv stavke koju tražite. Za razliku od Explorera, gdje za to imate poprilično ograničeno vrijeme, ovdje se otvara polje za upisivanje u kojem ne morate žuriti. Kako upisujete sve više znakova, u ploči ostaje sve manje stavki. Tipkom Escape zatvarate polje za traženje, a strelicama gore i dolje birate rezultat. Iz popisa rezultata izlazite preko stavke "..", Backspaceom ili s Alt+strelica lijevo.

### Naredbeni redak

Total Commander ima i svoj naredbeni redak, pa ne morate stalno otvarati naredbeni redak Windowsa ili PowerShell. Aktivirate ga lijevom ili desnom strelicom i u njega upisujete ili lijepite naredbe.

Alt+F8: povijest naredbenog retka.

Pri ulasku u Total Commander i povratku iz dijaloga čuje se samo "Total Commander", a ne cijeli naslov s imenom korisnika i vlasnikom licence. Cijeli naslov i dalje daje uobičajena naredba čitača ekrana za naslov prozora.

## Dijalozi

Zahvaljujući skriptama i dodatku svi dijalozi (kopiranje, pakiranje, FTP prijenos i drugi) uredno su čitljivi. Cijeli dijalog možete pročitati s Insert+B, a sažetak napretka kopiranja s Insert+Page Down u JAWS-u, odnosno NVDA+End u NVDA-u.

Za vrijeme kopiranja, premještanja i brisanja čitač ekrana svakih 25 sekundi sam kaže trenutnu datoteku i ukupni postotak.

## Lister (F3)

- Sve naredbe i rezultati se izgovaraju.
- Za čitanje tekstualnih datoteka strelicama tekstni kursor mora biti uključen (F6 ga uključuje i isključuje).
- Položaj unutar datoteke čuje se s Insert+Page Down u JAWS-u, odnosno NVDA+End u NVDA-u.
- Tipke + i - povećavaju, odnosno smanjuju slova, uz najavu i zvuk; Control+0 vraća veličinu slova na spremljenu.

## Kratki vodiči

### Višestruko preimenovanje

1. U ploči označite datoteke koje želite preimenovati.
2. Control+M otvara Višestruko preimenovanje.
3. U polje "Maska za preimenovanje: Ime" upišite novi oblik imena. [N] je staro ime, [C] brojač, npr. "Odmor [C]" daje Odmor 1, Odmor 2 i tako dalje.
4. Po potrebi u polja "Traži" i "Zamijeni s" upišite što se u imenima zamjenjuje.
5. Alt+Shift+V otvara pregled svih starih i novih imena. Provjerite ih i Escapeom se vratite.
6. Tabom dođite do gumba Preimenuj i pritisnite Enter.
7. Ako niste zadovoljni, gumb Vrati staro vraća prijašnja imena.

### Usklađivanje mapa

1. U lijevoj ploči otvorite jednu mapu, a u desnoj drugu.
2. U izborniku Naredbe izaberite Uskladi mape.
3. Po želji uključite potvrdne okvire podmape, po sadržaju ili Asimetrično.
4. Pritisnite gumb Usporedi.
5. Strelicama se krećite po rezultatima. Uz svaku datoteku čuje se što će se s njom dogoditi, a razmaknica mijenja radnju.
6. Alt+Shift+V otvara pregled: što će se kopirati, brisati ili preskočiti, s brojkama.
7. Gumb Uskladi otvara dijalog sa smjerovima kopiranja; potvrdom počinje usklađivanje.

### Usporedba sadržaja datoteka

1. Stavite kursor na jednu datoteku u lijevoj ploči i na drugu u desnoj, ili označite dvije datoteke u istoj ploči.
2. U izborniku Datoteka izaberite Usporedi sadržaj.
3. Čuju se obje datoteke i broj razlika.
4. Gumbi Sljedeća razlika i Prethodna razlika vode od razlike do razlike. Ako koristite NVDA: čuje se redak lijeve, pa desne datoteke. Ako koristite JAWS: retci se čuju samo u načinu Uređivanje, a izvan njega samo statusni redak, jer se ondje ne može znati koja je razlika trenutna.
5. Alt+Shift+V otvara pregled svih razlika, s oba retka i onim što se u retku razlikuje.
6. Za kopiranje redaka s jedne strane na drugu uključite Uređivanje, dođite do retka, pa gumbom "Kopiraj ->" ili "Kopiraj <-" prenesite redak. Izmjene se spremaju pri zatvaranju prozora.

## Sistemske informacije (izbornik Naredbe)

- Ako koristite JAWS: Insert+B pročita prozor, a JAWS-ova virtualizacija prozora (Insert+Alt+W) pokazuje sve podatke.
- Ako koristite NVDA: podaci odabrane kartice čitaju se pri otvaranju i pri promjeni kartice, redak po redak, a Alt+Shift+V ih prikazuje u virtualnom prozoru.

## Poznata ograničenja

Izrada i uređivanje vlastitih stupaca zasad nisu dostupni, jer do dijela polja u tom dijalogu tipka Tab ne dolazi. Nastojat ćemo to riješiti u nekoj od sljedećih inačica.
