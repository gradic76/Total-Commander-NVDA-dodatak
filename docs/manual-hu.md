# Blind Commander by Nemoviz

Bővítmény JAWS-hoz és NVDA-hoz.

## Mielőtt elkezdené

Ez a kézikönyv csak azt írja le, amit a szkriptek és a bővítmény megváltoztatnak vagy hozzáadnak. Minden más a Total Commanderben úgy működik, ahogy a súgója leírja, és a képernyőolvasó magától olvassa.

A Total Commanderből származó nevek és szövegek (panelnevek, oszlopcímek, nézetnevek) a Total Commander nyelvén hangzanak el. A kézikönyv példái a magyar Total Commanderből valók.

## Súgó a programban

- Ha JAWS-t használ: az Insert+F1 az aktuális helyhez ad súgót (panel, Lister, összehasonlítás, szinkronizálás, fülek listája). Az Insert+H a szkriptek billentyűinek listáját adja, az Insert+F1 kétszer gyorsan lenyomva pedig megnyitja a teljes kézikönyvet. Az Insert+Q megmondja a szkriptek verzióját.
- Ha NVDA-t használ: a bővítmény súgója a bővítménykezelőből nyílik. A bővítmény minden billentyűje módosítható a Beállítások, Beviteli parancsok, Total Commander kategória alatt.

## Bevezetés és alapok

A Total Commander, amely 2002-ig Windows Commander néven futott, a DOS-os Norton Commander Windows-változataként született. A Norton Commander DOS-felület volt, amely megkönnyítette a parancssori munkát, és a DOS idején, sőt a korai Windows 3.x alatt is aligha volt számítógép nélküle. A Windows 95-tel és a későbbi verziókkal értelmét vesztette, mert voltak korlátai. A Symantec kiadta a Norton Commander 95-öt, de nagyon lassú és nehézkes volt, és nem terjedt el. Közben Christian Ghisler svájci programozó 1993-ban elkezdte fejleszteni a Windows Commandert, amelyet később a névben szereplő "Windows" szó miatt Total Commanderre nevezett át. A gyakorlatban jobbnak és képesebbnek bizonyult, a felhasználók elfogadták, és ma is fejlesztik. Bővebben: www.ghisler.com.

Az alapelv az, hogy egyszerre két panel van nyitva, bal és jobb. Mindegyik egy mappát mutat a lemezén, például C:\Windows és D:\Dokumentumok. Billentyűparancsokkal a két panel között a fájlokkal és mappákkal műveletek egész sorát végezheti. A szokásos műveletek mellett a leggyakoribb formátumokat, mint a .zip, .rar és .7z, tömörítheti, azaz archiválhatja, és kibonthatja anélkül, hogy ezeket a programokat telepítenie kellene, mert a Commander maga kezeli őket.

Ezen felül nagyon erős csoportos átnevezést, mappaszinkronizálást, fájlok tartalom szerinti összehasonlítását, FTP-klienst, hálózati munkát és még sok mást kínál. Végül pedig a Total Commanderben saját Start menüt is készíthet, teljesen az igényei szerint, így a Windows Start menüjére egyáltalán nincs szüksége.

A hivatalos oldalon sok bővítőmodult is talál, amelyek tovább bővítik a képességeit, de ezt Önre bízzuk.

### A leggyakoribb műveletek és billentyűparancsaik

- Tab: váltás a panelek között
- Alt+F1 és Alt+F2: meghajtóváltás a bal, illetve a jobb panelen
- F5: másolás
- F6: áthelyezés
- F7: új mappa
- F8 vagy Delete: törlés
- Shift+F5: fájl vagy mappa másolása ugyanoda, új néven
- Shift+F6: átnevezés
- Alt+F5: archívum készítése
- Alt+F6: archívum kibontása
- F2: panel frissítése
- F3: megtekintés (Lister)
- F4: szerkesztés (szöveges fájlok, alapértelmezés szerint a Jegyzettömbben)

A Total Commander szinte minden funkcióját billentyűparancsokkal fedi le, és mindet megtalálja a hivatalos súgójában. A fenti lista a legszükségesebb, hogy eligazodjon, ha most kezdi használni a Total Commandert.

Ezeknek a JAWS-szkripteknek és ennek az NVDA-bővítménynek a munkája nagyrészt abban áll, hogy minden, ami a panelekkel kapcsolatos, minden párbeszédablak és további ablak helyesen legyen felolvasva, és minden információjuk elérhető legyen, hogy tudja, mit csinál. Mivel a Commander billentyűparancsokkal valóban kiválóan lefedett, a szkriptek kevés sajátot adnak hozzá: csak azt, amire a Commanderen és a képernyőolvasó szokásos parancsain túl szükség volt.

Bővebben az alábbiakban.

## Fájlpanelek

### Mozgás

- A fel és le nyíllal a fájlok és mappák között mozog.
- A ".." elem visszavisz a szülőmappába, és azt is hallja, hová vezet, például ".. Dokumentumok".
- Az F2 és a Control+R rövid hanggal frissíti a panelt.

### Váltás a panelek között

A Total Commander bal és jobb panelre oszlik, ezek között a Tab billentyűvel vált. Váltáskor a panel bejelentésre kerül (bal vagy jobb), és ha a panelen több fül is nyitva van, az aktív fül száma is, majd az elem, amelyen áll.

### Kijelölés

A Total Commanderben hagyományosan az Insert billentyűvel jelölnek ki. Mivel az Insert alapértelmezés szerint a képernyőolvasó billentyűje, ez kissé kényelmetlen volt. Szerencsére a Total Commander a szóközzel is enged kijelölni, és ez megoldotta a problémát.

Ha egy elemen lenyomja a szóközt, a "kijelölve" szót hallja, ugyanazon az elemen újra lenyomva pedig a "nincs kijelölve" szót. Több elemet egyszerűen úgy jelöl ki, hogy a listában nyilakkal mozog, és közben szóközzel kijelöli, amire szüksége van. A Windows Intézővel ellentétben ehhez nem kell nyomva tartania a Control billentyűt.

Megjegyzés: a szóköz egy mappán kiszámítja a mappa méretét, és a Teljes nézet méret oszlopában a &lt;DIR&gt; helyett megjeleníti. Nagy mappáknál ez eltarthat egy ideig; kikapcsolhatja a Beállítások menü, Általános beállítások, Működés lapján.

Az Insert billentyű nem vesztette el teljesen a szerepét: kétszer gyorsan lenyomva továbbra is kijelöl, de kissé másként viselkedik, mint a szóköz. Kijelölés után az Insert automatikusan a következő elemre lép, így például ezt hallja: "Dokumentum 1.docx kijelölve, Dokumentum 2.docx". Mappa kijelölése Inserttel nem számítja ki a méretét.

A két billentyű közti különbség kicsi, és bármelyiket választja, nem hibázik. Az Insert akkor hasznos, ha több fájlt jelöl ki egymás után, mert magától lép tovább. A szóköz előnye, hogy csak egyszer kell lenyomni, és könnyebben megtudja vele a mappa méretét. Ez csak megszokás kérdése.

### Oszlopok és részletek

- Alt+1–Alt+9: a név utáni oszlopok, a fejléc címével, például "Méret: 99". Az oszlopok a Total Commanderbeli sorrendet követik, így minden nézetben és a saját oszlopaival is működnek. Teljes nézetben: Alt+1 méret, Alt+2 dátum és idő, Alt+3 attribútumok. Nem létező oszlop: "Nem érhető el". Kétszer gyorsan lenyomva: az elem összes oszlopadata egy áttekintő ablakban.
- Az elem teljes sora a pozícióval: a képernyőolvasó billentyűje és a fel nyíl (Insert+fel nyíl). Ha NVDA-t használ laptop billentyűzetkiosztással: NVDA+L.
- Az aktív panel állapotsora (a kijelöltek száma és mérete): JAWS-szal Insert+Page Down; NVDA-val NVDA+End (laptopkiosztásban NVDA+Shift+End). NVDA esetén: az End a nyilak blokkjában lévő billentyű, nem a numerikus billentyűzet Endje, mert az NVDA billentyű a numerikus Enddel az NVDA saját parancsa.
- A másik panel állapotsora és szabad helye, például a cél ellenőrzésére másolás előtt: JAWS-szal Shift+Insert+Page Down; NVDA-val NVDA+Shift+End. NVDA laptopkiosztásban ennek a parancsnak nincs alapértelmezett billentyűje, mert ott az NVDA+Shift+End az állapotsor; rendeljen hozzá sajátot a Beállítások, Beviteli parancsok, Total Commander kategória alatt.
- Alt+Shift+P: az aktív panel és útvonala, például "Bal panel, c:\Dokumentumok". Kétszer gyorsan lenyomva az útvonal a vágólapra kerül.

### Nézetek és rendezés

A Total Commanderben a fájlokat és mappákat sokféleképpen jelenítheti meg és rendezheti. Minden lehetőséget és billentyűparancsot a Nézet menüben talál. A szkriptek és a bővítmény csak arról gondoskodnak, hogy minden választás helyesen, a Commander elnevezéseivel hangozzon el.

### Mappafa

A Control+F8 a mappafát mutatja az aktív panelen. Nyilakkal mozog: a jobb nyíl kinyit egy zárt ágat, a bal nyíl bezár egy nyitottat, mint minden klasszikus fanézetben.

Az Alt+F10 külön ablakban nyitja meg a mappafát. Itt minden ág azonnal nyitva van és nem zárható be; nyilakkal a mappa nevét és szintjét hallja.

## Fájlablak fülek

A 6.0-s verzió (2003) óta a Total Commander paneljein fülek is vannak, amilyeneket évek óta ismer a webböngészőkből és más programokból. Ez jelentősen bővíti a lehetőségeket: már nem csak két mappára, a balra és a jobbra korlátozódik, hanem szinte tetszőleges számút tarthat nyitva fülekben, ami intenzívebb munkához nagyon praktikus.

A Commander fülekre vonatkozó parancsai mellett a szkriptekkel vagy a bővítménnyel ezeket a billentyűparancsokat is használhatja:

- Control+1–Control+9: váltás az adott számú fülre. Kétszer gyorsan lenyomva: az útvonalát is hallja. Ha a Control+4-et nyomja le, de csak három fül van nyitva, a "Nem érhető el" szöveget hallja.
- Control+Tab, Control+Shift+Tab: következő és előző fül, körbe.
- Alt+Shift+T: a nyitott fül, például "2. fül, összesen 3", és útvonala. Kétszer gyorsan lenyomva: a fülek menüje, amelyet a Total Commander egyébként csak jobb egérgombbal nyit meg.

A zárolt fülek a nevükben lévő * jelről ismerhetők fel, ezért ezt a beállítást ne kapcsolja ki a konfigurációban (Fájlablak fülek).

A fülekkel végzett minden művelet (megnyitás, bezárás, váltás) bejelentésre kerül.

### A fülek listája és a mappaelőzmények

A Control+Shift+A a fülek listáját, az Alt+le nyíl a mappaelőzményeket nyitja meg. Megnyitáskor a "Fülek", illetve a "Mappaelőzmények" szót hallja. A nyilak felolvassák az elemet, akkor is, ha azonos az előzővel. Az Enter megnyitja az elemet, az Escape bezárja a listát.

- A fülek listája: az elem és a helye a saját részében, például "Dokumentumok, 2 / 4". A bezárt fülekhez érve a Total Commander "Nemrég bezárt lapok" feliratát hallja, visszatéréskor a "Fülek" szót.
- Mappaelőzmények: a felső rész a leggyakrabban látogatott mappákat tartalmazza a látogatások számával. Az alsó rész a legutóbbiakat. A részek közti váltáskor a "Leggyakrabban látogatott", illetve a "Legutóbbi" szót hallja. A pozíciót nem mondja, mert az előzmények hosszabbak az ablaknál.

A Page Up és Page Down billentyűkkel a listák csoportjai között ugorhat.

## Kis vezérlők

### Gyorskeresés

A gyorskeresés, hasonlóan a Windows Intéző első betű szerinti ugrásához, akkor indul, amikor elkezdi beírni a keresett elem nevét. Az Intézővel ellentétben, ahol erre elég kevés ideje van, itt beviteli mező nyílik, és nem kell sietnie. Minél több karaktert ír be, annál kevesebb elem marad a panelen. Az Escape bezárja a keresőmezőt, a fel és le nyíllal pedig eredményt választ. Az eredménylistából a ".." elemmel, a Backspace-szel vagy az Alt+bal nyíllal lép ki.

### Parancssor

A Total Commandernek saját parancssora van, így nem kell folyton megnyitnia a Windows parancssorát vagy a PowerShellt. A bal vagy jobb nyíllal jut el hozzá, és ott írhat be vagy illeszthet be parancsokat.

Alt+F8: a parancssor előzményei.

A Total Commanderbe lépve és párbeszédablakból visszatérve csak a "Total Commander" hangzik el, nem a teljes cím a felhasználónévvel és a licenc tulajdonosával. A képernyőolvasó szokásos parancsa az ablak címére továbbra is a teljes címet adja.

## Párbeszédablakok

A szkripteknek és a bővítménynek köszönhetően minden párbeszédablak (másolás, tömörítés, FTP-átvitel és mások) helyesen olvasható. Egy teljes párbeszédablakot az Insert+B-vel olvas fel, a másolás előrehaladásának összefoglalóját JAWS-ban az Insert+Page Down, NVDA-ban az NVDA+End adja.

Másolás, áthelyezés és törlés közben a képernyőolvasó 25 másodpercenként magától bemondja az aktuális fájlt és az összesített százalékot.

## Lister (F3)

- Minden parancs és eredmény elhangzik.
- Szöveges fájlok nyilakkal való olvasásához a szövegkurzornak bekapcsolva kell lennie (az F6 be- és kikapcsolja).
- A pozíció a fájlban: JAWS-ban Insert+Page Down, NVDA-ban NVDA+End.
- A plusz és a mínusz nagyítja, illetve kicsinyíti a betűt, bejelentéssel és hanggal; a Control+0 visszaállítja a mentett méretet.

## Rövid útmutatók

### Csoportos átnevezés

1. A panelen jelölje ki az átnevezendő fájlokat.
2. A Control+M megnyitja a Csoportos átnevezést.
3. Az "Átnevezésmaszk: fájlnév" mezőbe írja be a név új formáját. Az [N] a régi név, a [C] egy számláló; például a "Nyaralás [C]" eredménye Nyaralás 1, Nyaralás 2 és így tovább.
4. Szükség esetén a "Keresendő" és "Cserél" mezőbe írja be, mit kell kicserélni a nevekben.
5. Az Alt+Shift+V megnyitja az összes régi és új név áttekintését. Ellenőrizze őket, és térjen vissza Escape-pel.
6. Tabbal lépjen az Indítás! gombra, és nyomja le az Entert.
7. Ha nem elégedett az eredménnyel, a Visszavon gomb visszaállítja a korábbi neveket.

### Mappaszinkronizálás

1. A bal panelen nyisson meg egy mappát, a jobbon egy másikat.
2. A Parancsok menüben válassza a Mappaszinkronizálás pontot.
3. Igény szerint jelölje be az Almappákat is, a Tartalom szerint vagy az Aszimmetrikus jelölőnégyzetet.
4. Nyomja meg az Összehasonlítás gombot.
5. Nyilakkal mozogjon az eredmények között. Minden fájlnál hallja, mi fog vele történni, a szóköz pedig megváltoztatja a műveletet.
6. Az Alt+Shift+V áttekintést nyit: mi lesz másolva, törölve vagy kihagyva, számokkal.
7. A Szinkronizálás gomb párbeszédablakot nyit a másolási irányokkal; jóváhagyással indul a szinkronizálás.

### Fájlok tartalmának összehasonlítása

1. Álljon a kurzorral egy fájlra a bal panelen és a másikra a jobbon, vagy jelöljön ki két fájlt ugyanazon a panelen.
2. A Fájl menüben válassza az Összehasonlítás tartalomra pontot.
3. Hallja mindkét fájlt és az eltérések számát.
4. A Következő eltérés és az Előző eltérés gomb eltérésről eltérésre visz. NVDA-val a bal, majd a jobb fájl sorát hallja. JAWS-szal a sorok csak Szerkesztő módban hallatszanak, azon kívül csak az állapotsor, mert ott nem tudható, melyik az aktuális eltérés.
5. Az Alt+Shift+V megnyitja az összes eltérés áttekintését, mindkét sorral és azzal, amiben a sor eltér.
6. Sorok egyik oldalról a másikra másolásához kapcsolja be a Szerkesztő módot, lépjen a sorra, és másolja a "Másolás ->" vagy "Másolás <-" gombbal. A változások az ablak bezárásakor mentődnek.

## Rendszerinformáció (Parancsok menü)

- JAWS-szal: az Insert+B felolvassa az ablakot, a JAWS ablakvirtualizálása (Insert+Alt+W) pedig minden adatot megmutat.
- NVDA-val: a kiválasztott fül adatai megnyitáskor és fülváltáskor soronként felolvasásra kerülnek, az Alt+Shift+V pedig virtuális ablakban mutatja őket.

## Ismert korlátok

Saját oszlopok létrehozása és szerkesztése még nem lehetséges, mert a Tab billentyű nem éri el a párbeszédablak egyes mezőit. Egy későbbi verzióban igyekszünk megoldani.
