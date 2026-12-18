# Blind Commander by Nemoviz

Dodatek za JAWS in NVDA.

## Preden začnete

Ta priročnik opisuje le to, kar skripti in dodatek spreminjajo ali dodajajo. Vse drugo v Total Commanderju deluje, kot je opisano v njegovi pomoči, vaš bralnik zaslona pa to bere sam.

Imena in besedila, ki prihajajo iz Total Commanderja (imena plošč, naslovi stolpcev, imena prikazov), so izgovorjena v jeziku Total Commanderja. Primeri v tem priročniku so iz slovenskega Total Commanderja.

## Pomoč v programu

- Če uporabljate JAWS: Insert+F1 da pomoč za mesto, kjer ste (plošča, Lister, primerjava, sinhronizacija, seznam zavihkov). Insert+H da seznam tipk skriptov, Insert+F1, pritisnjena dvakrat hitro, pa odpre celoten priročnik. Insert+Q pove različico skriptov.
- Če uporabljate NVDA: pomoč dodatka se odpre iz upravitelja dodatkov. Vse tipke dodatka lahko spremenite v Nastavitve, Kretnje vnosa, kategorija Total Commander.

## Uvod in osnove

Total Commander, ki se je do leta 2002 imenoval Windows Commander, je nastal kot različica Norton Commanderja za Windows. Norton Commander je bil vmesnik za DOS, ki je olajšal delo v ukazni vrstici, in v času DOS-a, celo zgodnjih Windows 3.x, skoraj ni bilo računalnika brez njega. Z Windows 95 in poznejšimi različicami je izgubil smisel, saj je imel določene omejitve. Symantec je izdal Norton Commander 95, vendar je bil zelo počasen in okoren in se ni prijel. Medtem je švicarski programer Christian Ghisler leta 1993 začel razvijati Windows Commander, ki ga je pozneje zaradi besede "Windows" v imenu preimenoval v Total Commander. Pri delu se je izkazal za boljšega in zmogljivejšega, uporabniki so ga sprejeli in se razvija še danes. Več na www.ghisler.com.

Osnovno načelo je, da imate hkrati odprti dve plošči, levo in desno. Vsaka kaže mapo na vašem disku, na primer C:\Windows in D:\Dokumenti. S tipkovnimi bližnjicami lahko med ploščama izvajate celo vrsto opravil z datotekami in mapami. Poleg običajnih opravil lahko pakirate, torej arhivirate, in razpakirate najpogostejše oblike, kot so .zip, .rar in .7z, ne da bi imeli nameščene te programe, saj jih Commander podpira sam.

Poleg tega ponuja zelo zmogljivo sočasno preimenovanje, sinhronizacijo map, primerjavo datotek po vsebini, odjemalca FTP, delo z omrežjem in še kaj. In ne nazadnje lahko v Total Commanderju naredite svoj meni Start, popolnoma po svojih željah, tako da menija Start v Windows sploh ne potrebujete.

Na uradni strani najdete tudi veliko vtičnikov, ki dodatno razširijo zmožnosti, a to prepuščamo vam.

### Najpogostejša opravila in njihove bližnjice

- Tab: preklapljanje med ploščama
- Alt+F1 in Alt+F2: menjava pogona v levi oziroma desni plošči
- F5: kopiranje
- F6: premikanje
- F7: nova mapa
- F8 ali Delete: brisanje
- Shift+F5: kopija datoteke ali mape na istem mestu pod novim imenom
- Shift+F6: preimenovanje
- Alt+F5: izdelava arhiva
- Alt+F6: razpakiranje arhiva
- F2: osvežitev plošče
- F3: ogled (Lister)
- F4: urejanje (besedilne datoteke, privzeto v Beležnici)

Total Commander pokrije skoraj vse funkcije s tipkovnimi bližnjicami in vse jih najdete v njegovi uradni pomoči. Zgornje je čisti minimum, da se znajdete, če s Total Commanderjem šele začenjate.

Večina dela teh skriptov za JAWS in tega dodatka za NVDA je v tem, da se vse okoli plošč, vsa pogovorna okna in dodatna okna pravilno berejo in da so vsi njihovi podatki dostopni, da veste, kaj počnete. Ker ima Commander res odlično pokritost z bližnjicami, skripti dodajo malo svojih: le tisto, kar je bilo treba dodati poleg Commanderja in običajnih ukazov bralnika zaslona.

Več v nadaljevanju.

## Plošči z datotekami

### Premikanje

- S puščicama gor in dol se premikate po datotekah in mapah.
- Element ".." vodi nazaj v nadrejeno mapo, slišite pa tudi, kam vodi, na primer ".. Dokumenti".
- F2 in Control+R osvežita ploščo, s kratkim zvokom.

### Prehod med ploščama

Total Commander je razdeljen na levo in desno ploščo, med katerima prehajate s tipko Tab. Ob prehodu se najavi plošča (leva ali desna), in če ima plošča odprtih več zavihkov, tudi številka dejavnega zavihka, nato element, na katerem ste.

### Označevanje

V Total Commanderju se tradicionalno označuje s tipko Insert. Ker je Insert privzeto tipka bralnika zaslona, je bilo to nekoliko nerodno. Na srečo Total Commander omogoča označevanje tudi s preslednico, kar je rešilo težavo.

Ko na elementu pritisnete preslednico, slišite "izbrano", ob ponovnem pritisku na istem elementu pa "ni izbrano". Več elementov označite preprosto tako, da se po seznamu premikate s puščicami in sproti s preslednico označite, kar potrebujete. Za razliko od Raziskovalca v Windows vam pri tem ni treba držati tipke Control.

Opomba: preslednica na mapi izračuna njeno velikost in jo prikaže namesto &lt;DIR&gt; v stolpcu velikosti v prikazu Polni prikaz. Pri velikih mapah lahko to traja; izklopite ga lahko v meniju Nastavitve, Možnosti, stran Operacije.

Tipka Insert ni povsem izgubila svoje funkcije: pritisnjena dvakrat hitro še vedno označuje, vendar se obnaša nekoliko drugače od preslednice. Po označitvi Insert samodejno preide na naslednji element, tako da slišite na primer "Dokument 1.docx izbrano, Dokument 2.docx". Označevanje mape z Insertom ne izračuna njene velikosti.

Razlike med tipkama so majhne in katero koli izberete, ne boste zgrešili. Insert je priročen, ko označujete več datotek zaporedoma, ker se sam premakne navzdol. Preslednica ima prednost, da jo pritisnete le enkrat in z njo laže pridete do velikosti mape. Gre le za navado.

### Stolpci in podrobnosti

- Alt+1 do Alt+9: stolpci za imenom, z naslovom iz glave, na primer "Velikost: 99". Stolpci sledijo vrstnemu redu v Total Commanderju, zato delujejo v vsakem prikazu in z vašimi lastnimi stolpci. V polnem prikazu: Alt+1 velikost, Alt+2 datum in čas, Alt+3 atributi. Stolpec, ki ne obstaja: "Ni na voljo". Pritisnjeno dvakrat hitro: vsi podatki stolpcev elementa v preglednem oknu.
- Cela vrstica elementa s položajem: tipka bralnika zaslona in puščica gor (Insert+puščica gor). Če uporabljate NVDA s postavitvijo tipkovnice za prenosnik: NVDA+L.
- Vrstica stanja dejavne plošče (število in velikost označenih): z JAWS Insert+Page Down; z NVDA NVDA+End (v postavitvi za prenosnik NVDA+Shift+End). Z NVDA: End je tipka v bloku s puščicami, ne End na številčnici, saj je tipka NVDA z End na številčnici NVDA-jev lasten ukaz.
- Vrstica stanja in prosti prostor druge plošče, na primer za preverjanje cilja pred kopiranjem: z JAWS Shift+Insert+Page Down; z NVDA NVDA+Shift+End. Z NVDA v postavitvi za prenosnik ta ukaz nima privzete tipke, ker je tam NVDA+Shift+End vrstica stanja; dodelite mu svojo v Nastavitve, Kretnje vnosa, kategorija Total Commander.
- Alt+Shift+P: dejavna plošča in njena pot, na primer "Leva plošča, c:\Dokumenti". Pritisnjeno dvakrat hitro se pot kopira v odložišče.

### Prikazi in razvrščanje

V Total Commanderju lahko datoteke in mape prikažete in razvrstite na več načinov. Vse možnosti in njihove bližnjice najdete v meniju Prikaz. Skripti in dodatek le poskrbijo, da je vsaka izbira pravilno izgovorjena, z imeni Commanderja.

### Drevo map

Control+F8 prikaže drevo map v dejavni plošči. Premikate se s puščicami: puščica desno odpre zaprto vejo, puščica levo pa zapre odprto, kot v vsakem klasičnem drevesnem prikazu.

Alt+F10 odpre ločeno okno z drevesom map. Tu so vse veje takoj odprte in se ne dajo zapreti; s puščicami slišite ime mape in raven.

## Zavihki map

Od različice 6.0 (2003) ima Total Commander v ploščah tudi zavihke, kakršne že leta poznate iz spletnih brskalnikov in drugih programov. To močno razširi možnosti: niste več omejeni na dve mapi, levo in desno, temveč jih imate lahko v zavihkih odprtih skoraj poljubno veliko, kar je za intenzivnejše delo zelo praktično.

Poleg vseh ukazov Commanderja za zavihke lahko s skripti ali dodatkom uporabljate tudi te bližnjice:

- Control+1 do Control+9: prehod na zavihek s to številko. Pritisnjeno dvakrat hitro: slišite tudi njegovo pot. Če pritisnete Control+4, imate pa odprte le tri zavihke, slišite "Ni na voljo".
- Control+Tab, Control+Shift+Tab: naslednji in prejšnji zavihek, v krogu.
- Alt+Shift+T: odprti zavihek, na primer "Zavihek 2 od 3", in njegova pot. Pritisnjeno dvakrat hitro: meni zavihkov, ki ga Total Commander sicer odpre le z desnim gumbom miške.

Zaklenjene zavihke prepoznate po znaku * v imenu, zato te možnosti v nastavitvah (Zavihki map) ne izklapljajte.

Vsa opravila z zavihki (odpiranje, zapiranje, preklapljanje) se najavijo.

### Seznam zavihkov in zgodovina map

Control+Shift+A odpre seznam zavihkov, Alt+puščica dol pa zgodovino map. Ob odprtju slišite "Zavihki" oziroma "Zgodovina map". Puščice berejo element, tudi ko je enak prejšnjemu. Enter odpre element, Escape zapre seznam.

- Seznam zavihkov: element in njegov položaj v svojem delu, na primer "Dokumenti, 2 od 4". Ob vstopu v zaprte zavihke slišite napis Total Commanderja "Trenutno zaprti zavihki", ob vrnitvi pa "Zavihki".
- Zgodovina map: zgornji del vsebuje najpogosteje obiskane mape s številom obiskov. Spodnji del vsebuje nedavne. Ob prehodu med deloma slišite "Najpogosteje obiskane" oziroma "Nedavne". Položaj se ne izgovori, ker je zgodovina daljša od okna.

S tipkama Page Up in Page Down skačete med skupinami v teh seznamih.

## Majhni kontrolniki

### Hitro iskanje

Hitro iskanje, podobno skoku po prvi črki v Raziskovalcu v Windows, začnete tako, da začnete tipkati ime iskanega elementa. Za razliko od Raziskovalca, kjer imate za to precej malo časa, se tu odpre polje za vnos in vam se ni treba muditi. Več znakov kot vnesete, manj elementov ostane v plošči. Escape zapre polje za iskanje, s puščicama gor in dol pa izberete rezultat. S seznama rezultatov odidete prek elementa "..", s tipko Backspace ali z Alt+puščica levo.

### Ukazna vrstica

Total Commander ima svojo ukazno vrstico, zato vam ni treba ves čas odpirati ukazne vrstice Windows ali PowerShella. Do nje pridete s puščico levo ali desno in vanjo tipkate ali lepite ukaze.

Alt+F8: zgodovina ukazne vrstice.

Ob vstopu v Total Commander in vrnitvi iz pogovornega okna slišite le "Total Commander", ne celotnega naslova z uporabniškim imenom in imetnikom licence. Običajni ukaz vašega bralnika zaslona za naslov okna še vedno da celoten naslov.

## Pogovorna okna

Zahvaljujoč skriptom in dodatku se vsa pogovorna okna (kopiranje, pakiranje, prenos FTP in druga) pravilno berejo. Celotno pogovorno okno preberete z Insert+B, povzetek napredka kopiranja pa z Insert+Page Down v JAWS oziroma NVDA+End v NVDA.

Med kopiranjem, premikanjem in brisanjem bralnik zaslona vsakih 25 sekund sam pove trenutno datoteko in skupni odstotek.

## Lister (F3)

- Vsi ukazi in rezultati se izgovorijo.
- Za branje besedilnih datotek s puščicami mora biti besedilni kazalec vklopljen (F6 ga vklopi in izklopi).
- Položaj v datoteki: Insert+Page Down v JAWS, NVDA+End v NVDA.
- Plus in minus povečata oziroma zmanjšata pisavo, z najavo in zvokom; Control+0 povrne shranjeno velikost.

## Kratka navodila

### Sočasno preimenovanje

1. V plošči označite datoteke, ki jih želite preimenovati.
2. Control+M odpre Sočasno preimenovanje več datotek.
3. V polje "Maska preimenovanja: ime datoteke" vnesite novo obliko imena. [N] je staro ime, [C] števec; na primer "Počitnice [C]" da Počitnice 1, Počitnice 2 in tako naprej.
4. Po potrebi v polji "Poišči" in "Zamenjaj z" vnesite, kaj naj se v imenih zamenja.
5. Alt+Shift+V odpre pregled vseh starih in novih imen. Preverite jih in se z Escape vrnite.
6. S tipko Tab pojdite do gumba Začni in pritisnite Enter.
7. Če z rezultatom niste zadovoljni, gumb Prekliči povrne prejšnja imena.

### Sinhronizacija map

1. V levi plošči odprite eno mapo, v desni pa drugo.
2. V meniju Ukazi izberite Sinhroniziraj mape.
3. Po želji označite Podmape, po vsebini ali Nesimetrično.
4. Pritisnite gumb Primerjaj.
5. Po rezultatih se premikajte s puščicami. Pri vsaki datoteki slišite, kaj se bo z njo zgodilo, preslednica pa spremeni dejanje.
6. Alt+Shift+V odpre pregled: kaj bo kopirano, izbrisano ali preskočeno, s številkami.
7. Gumb Sinhroniziraj odpre pogovorno okno s smermi kopiranja; s potrditvijo se sinhronizacija začne.

### Primerjava vsebine datotek

1. Postavite kazalec na eno datoteko v levi plošči in na drugo v desni ali označite dve datoteki v isti plošči.
2. V meniju Datoteka izberite Primerjaj po vsebini.
3. Slišite obe datoteki in število razlik.
4. Gumba Naslednja razlika in Prejšnja razlika vodita od razlike do razlike. Z NVDA: slišite vrstico leve, nato desne datoteke. Z JAWS: vrstice slišite le v urejevalnem načinu, zunaj njega le vrstico stanja, ker tam ni mogoče vedeti, katera razlika je trenutna.
5. Alt+Shift+V odpre pregled vseh razlik z obema vrsticama in tem, v čem se vrstica razlikuje.
6. Za kopiranje vrstic z ene strani na drugo vklopite Urejevalni način, pojdite na vrstico in jo kopirajte z gumbom "Kopiraj ->" ali "Kopiraj <-". Spremembe se shranijo ob zaprtju okna.

## Informacije o sistemu (meni Ukazi)

- Z JAWS: Insert+B prebere okno, virtualizacija okna v JAWS (Insert+Alt+W) pa pokaže vse podatke.
- Z NVDA: podatki izbranega zavihka se preberejo ob odprtju in ob menjavi zavihka, vrstico za vrstico, Alt+Shift+V pa jih pokaže v navideznem oknu.

## Znane omejitve

Izdelava in urejanje lastnih stolpcev še nista mogoča, ker tipka Tab ne doseže nekaterih polj tega pogovornega okna. To bomo poskušali rešiti v eni od naslednjih različic.
