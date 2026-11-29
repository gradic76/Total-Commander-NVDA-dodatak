# Faza 0: zatečeno stanje

Izmjereno 2026-11-26 u Windows Sandboxu: NVDA 2026.3.1 (radna kopija s Gordanovim postavkama, sintetizator nijem, govor u dnevnik), TC 11.56 x64, kopija (OS) s hrvatskim sučeljem, ploče na probnim mapama. Alat: tools\sandbox-tc.ps1, koraci u tests\faza0, doslovan ispis u tests\faza0\ispis (bez = bez dodatka, ext = s extendedTotalCMD 4.1). Uho još nije presudilo.

## Okolina i mjerni alat

- NVDA ima ugrađeni appModule totalcmd, a totalcmd64 je preusmjeren na njega (EXECUTABLE_NAMES_TO_APP_MODS u appModules\__init__). Ugrađeni modul radi samo s klasom TMyListBox (stari TC), pa na LCLListBox ne utječe. extendedTotalCMD nosi svoj appModules\totalcmd.py i zamjenjuje ugrađeni. Naš modul mora se zvati isto (totalcmd), pa uz extendedTotalCMD ne može raditi istovremeno.
- Insert je u Gordanovim postavkama NVDA tipka (NVDAModifierKeys = 6: oba Inserta). TC-ov Insert (označi i pomakni) zato ne stiže do TC-a: u mjerenju se nije dogodilo ništa ni bez dodatka ni s njim. Isti problem kao kod JAWS-a (5a ondje).
- Pomoćni dodaci alatu (Skladište, 2026-11-26): -EnableAddons, -DisableAddons i -AddonFolder mijenjaju samo kopiju unutar Sandboxa; u koracima NVDA+tipka, {KP1}..{KP9}, {KPMINUS} i slično (numerička tipkovnica, pregled) te {SPACE}.
- Kopiranje velike datoteke (2 GB, fsutil) u Sandboxu je trenutačno, pa prozor napretka nije izmjeren. Treba druga proba (mnogo datoteka ili mreža).

## WM_USER+50 (TC-ovo interno sučelje)

Radi iz vanjskog procesa u Sandboxu (oba procesa iste razine prava). Na Gordanovu računalu iz JAWS projekta vratio je nule: TC ondje radi kao administrator, a pozivatelj nije bio povišen. Instalirani NVDA radi s uiAccess; je li to dovoljno za SendMessage prema povišenom TC-u, još nije provjereno.

Usporedbom s popisom prozora (EnumChildWindows):

- 1, 2: popis lijeve, desne ploče (LCLListBox); 3: aktivni popis; 4: neaktivni.
- 5, 6: zaglavlje stupaca lijevo, desno (Window bez teksta).
- 7, 8: statusna traka lijevo, desno ("0 KB / 0 KB u 0 / 3 datoteka, 0 / 2 mape").
- 9, 10: putanja s filtrom ("c:\app\proba\lijevo\*.*").
- 11, 12: oznaka i slobodni prostor diska.
- 13, 14: izbornik diska (LCLComboBox); 15, 16: roditelj ploče; 17: roditelj naredbenog retka; 18, 19: 0; 20: naredbeni redak (LCLComboBox); 21: putanja uz naredbeni redak ("c:\app\proba\lijevo>").
- 1000: aktivna ploča (1 lijevo, 2 desno); 1001, 1002: broj stavki s ".."; 1003, 1004: isto (razlika nije utvrđena); 1005, 1006: broj označenih; 1007: indeks trenutne stavke. Iz extendedTotalCMD (samo podaci o sučelju): 1007, 1008 trenutna stavka lijevo i desno, 1009, 1010 ima li ".."; 26, 27 kartice mapa.

## NVDA-ov model prikaza

Radi. Pregled zaslona (NVDA+numerički 7) čita sav iscrtani tekst glavnog prozora redak po redak: izbornik, disk i slobodni prostor, putanje, zaglavlje stupaca ("Ime", pa "Nastavak Veličina Vrijeme Atribut" u sljedećem retku), stavke, statusne trake, putanju naredbenog retka i traku funkcijskih tipki. Retci spajaju obje ploče. Iscrtani tekst dijaloga prepisivanja dobiva i extendedTotalCMD (vidi niže), a Lister se čita kao polje za uređivanje.

## Ploča (01-ploca)

Bez dodatka:

- Stavka je cijeli redak s tabulatorima ("citaj.txt, 99, datum, -a--") i "nije odabrano" na svakoj neoznačenoj stavci. Nema položaja (x od y).
- Ulazak u popis: "LIJEVO popis", pa stavka. Tab na drugu ploču: ime ploče, pa stavka dvaput.
- Enter u mapu i Backspace: samo stavka, bez nove putanje. Nakon Backspacea ".." pa mapa iz koje se izašlo.
- Razmak označi: redak bez "nije odabrano" (riječi "odabrano" nema); ponovni razmak: "nije odabrano".
- NVDA+End čita traku funkcijskih tipki ("F3 Pregledaj F4 Uredi ..."), a ne statusnu traku ploče.
- Slovo otvara brzu pretragu: "uređivanje r". Shift+F10: "Kontekst izbornik", stavke s prečacem. Alt+F1: "odabirni okvir [-c-] rasklopljeno", pa "popis [-+-]". Ctrl+D (popis omiljenih mapa): samo "Kontekst izbornik", stavka se ne čuje.
- Navigacija objektima: braća stavke su samo stavke, roditelj je popis "LIJEVO". Do putanje i statusne trake ne dolazi se s popisa.

S extendedTotalCMD:

- Stavka: "citaj.txt; Size: 99; Date: ...; Attributes: -a--  3 of 5". Oznake su na engleskom ("Size", "of", "Left pannel", "QUICKSEARCH"), bez obzira na jezik NVDA-a i TC-a. ".." je "0 of 5".
- Označena stavka: "odabrano" ispred retka; NVDA+End čita statusnu traku ploče; NVDA+gore dodaje "Left pannel".
- Ostalo isto kao bez dodatka (Tab dvaput, putanja se ne izgovara, Ctrl+D bez stavke).

## Rad s datotekama (02-datoteke)

- F5 i F6: "Total Commander", pa ispravno ime polja ("Kopiraj "citaj.txt" u odabirni okvir") i sadržaj. Prije toga samo "odabrano" (stavka se pri otvaranju dijaloga označi). Potvrdni okviri su potvrdni okviri s prečacem; gumbi ispravni. Nema JAWS-ova problema s imenom polja i "3 state button".
- Prepisivanje: bez dodatka samo "Total Commander", pa "Zamijeni gumb"; NVDA+B samo "Total Commander". Koje datoteke i usporedba se ne čuju. extendedTotalCMD čita okvire iz iscrtanog teksta, ali zbijeno: "Zamijeni: C:\...\razlika.txt36 bajta, datum Datotekom: ...".
- F8 potvrda: odmah "Da gumb"; pitanje (što se briše) ne čuje se ni s dodatkom.
- F7: "Nova mapa odabirni okvir", polje s predloženim imenom; Shift+F6: polje s imenom.
- Napredak: nije izmjeren (vidi gore).

## Izbornici i Lister (03-izbornici-lister)

- Glavni izbornik (F10) čita se dobro, s prečacima ("Spakiraj (sažmi)... Alt+F5"). Strelica desno na sljedeći izbornik javlja ime prethodnog ("Datoteka podizbornik"), pa stavku novog; Esc javi pravo ime ("Označavanje").
- Lister: naslov, "uređivanje" i prvi redak; strelice gore i dolje čitaju retke, desno znak. Ctrl+strelice, Ctrl+Home i Ctrl+End pomiču, ali ništa ne govore. Čitaj sve (NVDA+dolje) u 4 s pročitao je samo prvi redak. Isto s dodatkom i bez njega.

## Alati (04-alati, otvoreni porukom WM_USER+51)

- Usporedba sadržaja: fokus je u polju s putanjom. Okna s tekstom čitaju se kao jedan komad bez razmaka među retcima ("1:Jedan2:Dva3:Tri..."); strelice u njima ne govore; razlika se čuje samo zbijeno ("2:Dva2:Dva i pol"). Gumbi (Sljedeća razlika...) vide se samo u pregledu zaslona.
- Usklađivanje mapa, Višestruko preimenovanje, Konfiguracija, Pretraga: kontrole se čitaju s imenima, vrstama i prečacima. Iznimke: gumbi ">>" bez imena, potvrdni okvir "^" u preimenovanju (vidi JAWS stanje, Konfiguracija). Popis stranica Konfiguracije: "popis", pa ime stranice.
- extendedTotalCMD tu ne mijenja ništa.

## Usklađivanje: radnje po retku (tests\faza3\20-23, primjer Laptop/Backup, 2026-11-29)

- Kod u MSAA imenu retka je radnja koju će TC izvesti: "L to R", "R to L", "DEL" (briše se na desnoj strani), "OFF" (preskače se), "UNEQ" (različit sadržaj, isti datum: nema radnje), "EQ".
- Simetrično (zadano): noviji ide preko starijeg, jednostrane datoteke kopiraju se na drugu stranu, UNEQ se ne kopira. Dijalog Uskladi (TSyncStartForm) to zbraja: "S lijeva na desno: Kopiraj 4 datoteka...", "S desna na lijevo: Kopiraj 4...", "Desno: izbriši 0 datoteka".
- Asimetrično (Alt+A, pa ponovna usporedba): samo s lijeva na desno; ono što je novije desno dobiva OFF (zato je kod Gordana ugovor bio "preskočen"), ono što je samo desno dobiva DEL. Dijalog: "S desna na lijevo: Kopiraj 0", "Desno: izbriši 1 datoteka"; nakon Potvrdi TC pita Da/Ne (TCheckMsgBox) prije brisanja.
- Razmaknica vrti radnje ovisno o vrsti retka (tests\faza3\24): datoteka s predloženim smjerom (noviji, samo lijevo, samo desno u simetričnom) predloženo i OFF; UNEQ: L to R, R to L, UNEQ; samo desno u asimetričnom: DEL, OFF, R to L. EQ nije mjeren (skriven).
- "po sadržaju" ne izjednačuje datoteke istog sadržaja i različita datuma (Film: "R to L"), suprotno komentaru u primjeru.

## Zaključak za plan

1. NVDA bez dodatka daje osnovu. Rupe: opširan redak stavke bez položaja, nema putanje pri promjeni mape, dvostruko čitanje nakon Taba, statusna traka (NVDA+End), dijalog prepisivanja, pitanje F8, usporedba, Lister (Ctrl+kretanje, čitaj sve), Insert kao NVDA tipka.
2. extendedTotalCMD rješava stavku (stupci, položaj), statusnu traku i prepisivanje, ali s engleskim oznakama i zbijeno. Ostale rupe ostaju.
3. Tehnička podloga postoji: WM_USER+50 daje ručke svih dijelova ploče, a model prikaza daje iscrtani tekst.
4. Otvoreno za mjerenje: napredak kopiranja; WM_USER+50 iz NVDA-a prema povišenom TC-u na Gordanovu računalu; Ctrl+D izbornik.
