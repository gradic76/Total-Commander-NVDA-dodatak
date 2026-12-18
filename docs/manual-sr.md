# Blind Commander by Nemoviz

Dodatak za JAWS i NVDA.

## Pre početka

Ovaj priručnik opisuje samo ono što skripte i dodatak menjaju ili dodaju. Sve ostalo u Total Commanderu radi kako je opisano u njegovoj pomoći, a vaš čitač ekrana to čita sam.

Nazivi i tekstovi koji dolaze iz Total Commandera (imena panela, naslovi kolona, nazivi prikaza) izgovaraju se na jeziku Total Commandera. Primeri u ovom priručniku su iz srpskog Total Commandera.

## Pomoć u programu

- Ako koristite JAWS: Insert+F1 daje pomoć za mesto na kojem ste (panel, Lister, poređenje, usklađivanje, spisak kartica). Insert+H daje spisak tastera skripti, a Insert+F1 pritisnut dvaput brzo opštu pomoć. Insert+Q kaže verziju skripti.
- Ako koristite NVDA: pomoć dodatka otvara se iz upravljača dodacima. Svi tasteri dodatka mogu se promeniti pod Podešavanja, Ulazne komande, kategorija Total Commander.

## Uvod i kratke osnove

Total Commander, koji se do 2002. zvao Windows Commander, nastao je kao Windows verzija Norton Commandera za DOS. Norton Commander bio je DOS-ovo okruženje koje je olakšavalo rad u komandnoj liniji, i u vreme DOS-a, pa čak i ranih Windowsa 3.x, teško da je postojao računar na kojem nije bio instaliran. Prelaskom na Windows 95 i kasnije verzije izgubio je smisao, jer je ipak imao određena ograničenja. Symantec je napravio verziju Norton Commander 95, ali je bila veoma spora i glomazna i nije zaživela. U međuvremenu je Christian Ghisler, švajcarski programer, 1993. počeo da razvija Windows Commander, koji je zbog reči "Windows" u imenu kasnije preimenovao u Total Commander. U radu se pokazao kvalitetnijim i boljim, korisnici su ga prihvatili i razvija se do danas. Više možete pročitati na www.ghisler.com.

Osnovni princip rada je da istovremeno imate otvorena dva panela, levi i desni. U svakom panelu otvorena je neka fascikla na vašem disku ili diskovima, npr. C:\Windows i D:\Dokumenti. Prečicama sa tastature možete raditi čitav niz radnji sa datotekama i fasciklama između dva panela. Osim standardnih radnji možete pakovati, tj. arhivirati, i raspakivati najčešće formate kao što su .zip, .rar i .7z. Pritom ne morate imati instalirane te aplikacije, jer Commander ima ugrađenu podršku za njih.

Uz sve to nudi veoma moćno višestruko preimenovanje datoteka, sinhronizaciju fascikli, poređenje datoteka po sadržaju, FTP klijent, rad sa mrežom i još ponešto. I na kraju, ali ne manje važno, u Total Commanderu možete napraviti sopstveni meni Start potpuno po svojim željama, tako da uopšte ne morate da koristite Windowsov meni Start.

Na zvaničnoj stranici možete naći i mnoštvo dodataka kojima se funkcionalnost dodatno proširuje, ali to ostavljamo vama.

### Najčešće radnje i njihove prečice

- Tab: prebacivanje između panela
- Alt+F1 i Alt+F2: promena diska u levom, odnosno desnom panelu
- F5: kopiranje
- F6: premeštanje
- F7: nova fascikla
- F8 ili Delete: brisanje
- Shift+F5: kopija datoteke ili fascikle na istom mestu, pod novim imenom
- Shift+F6: preimenovanje
- Alt+F5: pravljenje arhive
- Alt+F6: raspakivanje arhive
- F2: osvežavanje panela
- F3: pregled (Lister)
- F4: uređivanje (tekstualne datoteke, podrazumevano u Beležnici)

Total Commander ima gotovo sve funkcije pokrivene prečicama sa tastature i sve ih možete naći u njegovoj zvaničnoj pomoći. Ovo iznad je najosnovnije, da se snađete ako tek počinjete da koristite Total Commander.

Ova JAWS skripta, odnosno NVDA dodatak, najviše posla ima oko toga da se sve oko panela i rada sa njima, svi dijalozi i dodatni prozori pravilno čitaju i da sve informacije u njima budu dostupne, kako biste znali šta radite. Pošto Commander zaista ima odličnu pokrivenost prečicama, skripta nema mnogo svojih: dodato je samo ono što je trebalo dodati mimo Commandera i mimo uobičajenih komandi čitača ekrana.

Malo više o tome u nastavku.

## Paneli sa datotekama

### Kretanje

- Strelicama gore i dole krećete se po datotekama i fasciklama.
- Stavka ".." je korak nazad u nadređenu fasciklu, a čuje se i kuda vodi, npr. ".. Dokumenti".
- F2 i Control+R osvežavaju sadržaj panela, uz kratak zvuk.

### Prelazak između panela

Total Commander je podeljen na levi i desni panel, između kojih se krećete Tabom. Pri prelasku se najavljuje panel (levo ili desno), a ako panel ima više otvorenih kartica, čuje se i broj aktivne kartice, pa stavka na kojoj ste.

### Označavanje

U Total Commanderu tradicionalni način označavanja je taster Insert. Pošto je Insert podrazumevano taster čitača ekrana, to je bilo pomalo nezgodno. Srećom, Total Commander nudi i razmaknicu kao drugi taster za označavanje, i to je rešilo problem.

Kada na stavci pritisnete razmaknicu, čućete "odabrano", a ponovnim pritiskom razmaknice na istu stavku "nije odabrano". Više stavki označavate jednostavno tako što se po spisku krećete strelicama i usput razmaknicom označavate ono što vam treba. Za razliku od Windowsovog Explorera, ne morate pritom da držite Control.

Napomena: pritiskom razmaknice na fasciklu izračunava se njena veličina i prikazuje umesto oznake &lt;DIR&gt; u koloni veličine u prikazu Puni prikaz. Kod većih fascikli to može potrajati, a ovu mogućnost možete isključiti u meniju Konfigurisanje, Opcije, stranica Operacije.

Taster Insert nije sasvim izgubio funkciju i može se koristiti za označavanje dvostrukim pritiskom, ali obratite pažnju da se ponaša malo drugačije od razmaknice. Označavanje Insertom posle označavanja automatski pomera fokus na sledeću stavku, pa čujete npr. "Datoteka 1.docx odabrano, Datoteka 2.docx". Označavanje Insertom na fasciklama ne izračunava njihovu veličinu.

Razlike između ova dva tastera nisu velike i koji god izaberete, nećete pogrešiti. Insert je zgodan kada označavate više datoteka zaredom, jer se automatski spušta na sledeću stavku. Razmaknica ima prednost što je pritiskate samo jednom i što njome lakše dolazite do veličine fascikle. To je samo stvar navike.

### Kolone i detalji

- Alt+1 do Alt+9: kolone iza imena, sa naslovom iz zaglavlja, na primer "Veličina: 99". Kolone prate redosled u Total Commanderu, pa rade u svakom prikazu i sa vašim sopstvenim kolonama. U punom prikazu: Alt+1 veličina, Alt+2 datum i vreme, Alt+3 atributi. Kolona koje nema: "Nije dostupno". Pritisnuto dvaput brzo: svi podaci kolona stavke u preglednom prozoru.
- Ceo red stavke sa položajem: taster čitača ekrana i strelica gore (Insert+strelica gore). Ako koristite NVDA sa rasporedom tastature za laptop: NVDA+L.
- Statusni red aktivnog panela (broj i veličina označenih): ako koristite JAWS, Insert+Page Down; ako koristite NVDA, NVDA+End (sa rasporedom za laptop NVDA+Shift+End). Ako koristite NVDA: End je taster iz bloka sa strelicama, a ne End na numeričkoj tastaturi, jer je NVDA taster sa numeričkim Endom NVDA-ova sopstvena komanda.
- Statusni red i slobodan prostor drugog panela, na primer za proveru odredišta pre kopiranja: ako koristite JAWS, Shift+Insert+Page Down; ako koristite NVDA, NVDA+Shift+End. Ako koristite NVDA sa rasporedom za laptop, ova komanda nema podrazumevani taster, jer je NVDA+Shift+End tamo statusni red; dodelite joj sopstveni pod Podešavanja, Ulazne komande, kategorija Total Commander.
- Alt+Shift+P: aktivni panel i njegova putanja, na primer "Levi panel, c:\Dokumenti". Pritisnuto dvaput brzo, putanja se kopira u ostavu.

### Prikazi i sortiranje

U Total Commanderu fascikle i datoteke u panelima možete prikazati i rasporediti na više načina. Sve mogućnosti i prečice za njih naći ćete u meniju Prikaz. Skripta i dodatak samo pomažu da se svaki izbor pravilno izgovori, Commanderovim nazivima.

### Stablo fascikli

Control+F8 prikazuje stablo fascikli u aktivnom panelu. Po stablu se krećete strelicama: strelica desno otvara zatvorenu granu, a strelica levo zatvara otvorenu, kao u svakom klasičnom prikazu stabla.

Alt+F10 otvara poseban prozor sa stablom fascikli. Ovde su sve grane odmah otvorene i ne mogu se zatvarati, a krećući se strelicama čujete ime fascikle i nivo.

## Kartice fascikli

Od verzije 6.0 (2003.) Total Commander u panelima ima i kartice, kakve godinama poznajete iz veb-pregledača i još nekih aplikacija. Time su znatno povećane mogućnosti rada sa fasciklama i datotekama: više niste ograničeni samo na dve fascikle, levu i desnu, nego ih u karticama možete imati otvorenih gotovo neograničeno, što je veoma praktično za intenzivniji rad.

Uz sve Commanderove komande za kartice, sa skriptom ili dodatkom možete koristiti i sledeće prečice:

- Control+1 do Control+9: prelazak na karticu sa tim brojem. Pritisnuto dvaput brzo: čuje se i njena putanja. Ako pritisnete Control+4, a imate otvorene samo tri kartice, čućete "Nije dostupno".
- Control+Tab, Control+Shift+Tab: sledeća i prethodna kartica, ukrug.
- Alt+Shift+T: otvorena kartica, na primer "Kartica 2 od 3", i njena putanja. Pritisnuto dvaput brzo: meni kartica, koji Total Commander inače otvara samo desnim klikom miša.

Zaključane kartice prepoznaju se po znaku * u nazivu, zato tu mogućnost nemojte isključivati u konfiguraciji (Kartice fascikli).

Sve radnje sa karticama (otvaranje, zatvaranje, prelazak) najavljuju se govorom.

### Spisak kartica i istorija fascikli

Control+Shift+A otvara spisak kartica, a Alt+strelica dole istoriju fascikli. Pri otvaranju se čuje "Kartice", odnosno "Istorija fascikli". Strelice čitaju stavku, i kada je ista kao prethodna. Enter otvara stavku, a Escape zatvara spisak.

- Spisak kartica: stavka i položaj u svom delu, na primer "Dokumenti, 2 od 4". Pri prelasku u zatvorene kartice čuje se Total Commanderov natpis "Nedavno zatvorene kartice", a pri povratku "Kartice".
- Istorija fascikli: gornji deo su najčešće posećene fascikle, uz koje se čuje broj poseta. Donji deo su nedavne fascikle. Pri prelasku između delova čuje se "Najčešće posećene", odnosno "Nedavne". Položaj se ne govori, jer je istorija duža od prozora.

Između grupa u ovim spiskovima možete skakati tasterima Page Up i Page Down.

## Male kontrole

### Brza pretraga

Brzu pretragu, sličnu kretanju prvim slovom u Windowsovom Exploreru, pokrećete tako što počnete da kucate naziv stavke koju tražite. Za razliku od Explorera, gde za to imate prilično ograničeno vreme, ovde se otvara polje za unos u kojem ne morate da žurite. Kako unosite sve više znakova, u panelu ostaje sve manje stavki. Tasterom Escape zatvarate polje za pretragu, a strelicama gore i dole birate rezultat. Iz spiska rezultata izlazite preko stavke "..", Backspaceom ili sa Alt+strelica levo.

### Komandna linija

Total Commander ima i sopstvenu komandnu liniju, pa ne morate stalno da otvarate komandnu liniju Windowsa ili PowerShell. Aktivirate je strelicom levo ili desno i u nju kucate ili lepite komande.

Alt+F8: istorija komandne linije.

Pri ulasku u Total Commander i povratku iz dijaloga čuje se samo "Total Commander", a ne ceo naslov sa imenom korisnika i vlasnikom licence. Ceo naslov i dalje daje uobičajena komanda čitača ekrana za naslov prozora.

## Dijalozi

Zahvaljujući skriptama i dodatku svi dijalozi (kopiranje, pakovanje, FTP prenos i drugi) uredno su čitljivi. Ceo dijalog možete pročitati sa Insert+B, a sažetak napretka kopiranja sa Insert+Page Down u JAWS-u, odnosno NVDA+End u NVDA-u.

Tokom kopiranja, premeštanja i brisanja čitač ekrana svakih 25 sekundi sam kaže trenutnu datoteku i ukupan procenat.

## Lister (F3)

- Sve komande i rezultati se izgovaraju.
- Za čitanje tekstualnih datoteka strelicama tekstualni kursor mora biti uključen (F6 ga uključuje i isključuje).
- Položaj u datoteci čuje se sa Insert+Page Down u JAWS-u, odnosno NVDA+End u NVDA-u.
- Tasteri + i - povećavaju, odnosno smanjuju slova, uz najavu i zvuk; Control+0 vraća veličinu slova na sačuvanu.

## Kratka uputstva

### Višestruko preimenovanje

1. U panelu označite datoteke koje želite da preimenujete.
2. Control+M otvara Višestruko preimenovanje.
3. U polje "Maska: novo ime datoteke" unesite novi oblik imena. [N] je staro ime, [C] brojač, npr. "Odmor [C]" daje Odmor 1, Odmor 2 i tako dalje.
4. Po potrebi u polja "Traži" i "Zameni sa" unesite šta se u imenima zamenjuje.
5. Alt+Shift+V otvara pregled svih starih i novih imena. Proverite ih i Escapeom se vratite.
6. Tabom dođite do dugmeta Preimenuj i pritisnite Enter.
7. Ako niste zadovoljni, dugme Opozovi vraća prethodna imena.

### Sinhronizacija fascikli

1. U levom panelu otvorite jednu fasciklu, a u desnom drugu.
2. U meniju Komande izaberite Sinhronizuj fascikle.
3. Po želji uključite polja za potvrdu Potfascikle, po sadržaju ili Asimetrično.
4. Pritisnite dugme Uporedi.
5. Strelicama se krećite po rezultatima. Uz svaku datoteku čuje se šta će se sa njom dogoditi, a razmaknica menja radnju.
6. Alt+Shift+V otvara pregled: šta će se kopirati, brisati ili preskočiti, sa brojkama.
7. Dugme Sinhronizuj otvara dijalog sa smerovima kopiranja; potvrdom počinje sinhronizacija.

### Poređenje sadržaja datoteka

1. Stavite kursor na jednu datoteku u levom panelu i na drugu u desnom, ili označite dve datoteke u istom panelu.
2. U meniju Datoteka izaberite Uporedi po sadržaju.
3. Čuju se obe datoteke i broj razlika.
4. Dugmad Sledeća razlika i Prethodna razlika vode od razlike do razlike. Ako koristite NVDA: čuje se red leve, pa desne datoteke. Ako koristite JAWS: redovi se čuju samo u režimu izmene, a van njega samo statusni red, jer se tamo ne može znati koja je razlika trenutna.
5. Alt+Shift+V otvara pregled svih razlika, sa oba reda i onim po čemu se red razlikuje.
6. Za kopiranje redova sa jedne strane na drugu uključite Režim izmene, dođite do reda, pa dugmetom "Kopiraj ->" ili "Kopiraj <-" prenesite red. Izmene se čuvaju pri zatvaranju prozora.

## Informacije o sistemu (meni Komande)

- Ako koristite JAWS: Insert+B pročita prozor, a JAWS-ova virtuelizacija prozora (Insert+Alt+W) pokazuje sve podatke.
- Ako koristite NVDA: podaci izabrane kartice čitaju se pri otvaranju i pri promeni kartice, red po red, a Alt+Shift+V ih prikazuje u virtuelnom prozoru.

## Poznata ograničenja

Pravljenje i uređivanje sopstvenih kolona zasad nisu dostupni, jer do dela polja u tom dijalogu taster Tab ne dolazi. Nastojaćemo da to rešimo u nekoj od sledećih verzija.
