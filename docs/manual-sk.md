# Blind Commander by Nemoviz

Doplnok pre JAWS a NVDA.

## Skôr než začnete

Táto príručka opisuje len to, čo skripty a doplnok menia alebo pridávajú. Všetko ostatné v Total Commanderi funguje tak, ako to opisuje jeho pomocník, a váš čítač obrazovky to číta sám.

Názvy a texty, ktoré pochádzajú z Total Commandera (názvy panelov, nadpisy stĺpcov, názvy zobrazení), sa vyslovujú v jazyku Total Commandera. Príklady v tejto príručke sú zo slovenskej verzie Total Commandera.

## Pomocník v programe

- Ak používate JAWS: Insert+F1 dáva pomoc k miestu, kde ste (panel, Lister, porovnanie, synchronizácia, zoznam záložiek). Insert+H dáva zoznam klávesov skriptov a Insert+F1 stlačené dvakrát rýchlo otvorí celú príručku. Insert+Q povie verziu skriptov.
- Ak používate NVDA: pomoc doplnku sa otvára zo správcu doplnkov. Všetky klávesy doplnku možno zmeniť v Nastavenia, Klávesové skratky, kategória Total Commander.

## Úvod a základy

Total Commander, ktorý sa do roku 2002 volal Windows Commander, vznikol ako verzia Norton Commandera pre Windows. Norton Commander bolo rozhranie pre DOS, ktoré uľahčovalo prácu v príkazovom riadku, a v čase DOSu, ba aj raných Windows 3.x, nebolo azda počítača, kde by nebol nainštalovaný. S Windows 95 a neskoršími verziami stratil zmysel, lebo mal určité obmedzenia. Symantec vydal Norton Commander 95, ale bol veľmi pomalý a ťažkopádny a neujal sa. Medzitým švajčiarsky programátor Christian Ghisler v roku 1993 začal vyvíjať Windows Commander, ktorý neskôr pre slovo "Windows" v názve premenoval na Total Commander. V práci sa ukázal ako lepší a schopnejší, používatelia ho prijali a vyvíja sa dodnes. Viac na www.ghisler.com.

Základný princíp je, že máte súčasne otvorené dva panely, ľavý a pravý. Každý ukazuje priečinok na vašom disku, napríklad C:\Windows a D:\Dokumenty. Klávesovými skratkami môžete medzi oboma panelmi robiť celý rad operácií so súbormi a priečinkami. Okrem bežných operácií môžete baliť, teda archivovať, a rozbaľovať najbežnejšie formáty ako .zip, .rar a .7z bez toho, aby ste mali nainštalované príslušné programy, pretože Commander ich podporuje sám.

Navyše ponúka veľmi silné hromadné premenovanie, synchronizáciu priečinkov, porovnanie súborov podľa obsahu, FTP klienta, prácu so sieťou a ďalšie. A v neposlednom rade si v Total Commanderi môžete vytvoriť vlastnú ponuku Štart presne podľa svojich predstáv, takže ponuku Štart vo Windows vôbec nepotrebujete.

Na oficiálnej stránke nájdete aj množstvo zásuvných modulov, ktoré funkcie ďalej rozširujú, ale to nechávame na vás.

### Najčastejšie operácie a ich skratky

- Tab: prepínanie medzi panelmi
- Alt+F1 a Alt+F2: zmena jednotky v ľavom, resp. pravom paneli
- F5: kopírovanie
- F6: presun
- F7: nový priečinok
- F8 alebo Delete: odstránenie
- Shift+F5: kópia súboru alebo priečinka na tom istom mieste pod novým názvom
- Shift+F6: premenovanie
- Alt+F5: vytvorenie archívu
- Alt+F6: rozbalenie archívu
- F2: obnovenie panela
- F3: zobrazenie (Lister)
- F4: úprava (textové súbory, predvolene v Poznámkovom bloku)

Total Commander pokrýva takmer všetky funkcie klávesovými skratkami a všetky ich nájdete v jeho oficiálnom pomocníkovi. To vyššie je úplné minimum, aby ste sa zorientovali, ak s Total Commanderom len začínate.

Väčšina práce týchto skriptov pre JAWS a tohto doplnku pre NVDA spočíva v tom, aby sa všetko okolo panelov, všetky dialógy a ďalšie okná správne čítali a všetky ich informácie boli dostupné, aby ste vedeli, čo robíte. Keďže Commander má naozaj výborné pokrytie skratkami, skripty ich pridávajú málo: len to, čo bolo treba pridať nad rámec Commandera a bežných príkazov čítača obrazovky.

Viac v nasledujúcich častiach.

## Panely so súbormi

### Pohyb

- Šípkami hore a dole prechádzate súbory a priečinky.
- Položka ".." vedie späť do nadradeného priečinka a počujete aj, kam vedie, napríklad ".. Dokumenty".
- F2 a Control+R obnovia panel, s krátkym zvukom.

### Prechod medzi panelmi

Total Commander je rozdelený na ľavý a pravý panel, medzi ktorými prechádzate Tabom. Pri prechode sa ohlási panel (ľavý alebo pravý), a ak má panel otvorených viac záložiek, aj číslo aktívnej záložky, potom položka, na ktorej ste.

### Označovanie

V Total Commanderi sa tradične označuje klávesom Insert. Keďže Insert je predvolene klávesom čítača obrazovky, bolo to trochu nepohodlné. Našťastie Total Commander umožňuje označovať aj medzerníkom, a to problém vyriešilo.

Keď na položke stlačíte medzerník, počujete "vybraté", a ďalším stlačením na tej istej položke "nevybraté". Viac položiek označíte jednoducho tak, že prechádzate zoznam šípkami a cestou medzerníkom označujete, čo potrebujete. Na rozdiel od Prieskumníka Windows pritom nemusíte držať Control.

Poznámka: medzerník na priečinku spočíta jeho veľkosť a zobrazí ju namiesto &lt;DIR&gt; v stĺpci veľkosti v zobrazení Podrobnosti. Pri veľkých priečinkoch to môže trvať; vypnúť to môžete v ponuke Konfigurácia, Možnosti, stránka Funkcie.

Kláves Insert nestratil svoju funkciu úplne: stlačený dvakrát rýchlo stále označuje, ale správa sa trochu inak ako medzerník. Po označení Insert automaticky prejde na ďalšiu položku, takže počujete napríklad "Dokument 1.docx vybraté, Dokument 2.docx". Označenie priečinka Insertom nepočíta jeho veľkosť.

Rozdiely medzi oboma klávesmi sú malé a nech zvolíte ktorýkoľvek, neurobíte chybu. Insert sa hodí, keď označujete viac súborov za sebou, lebo sa posúva sám. Medzerník má výhodu, že ho stlačíte len raz a ľahšie s ním zistíte veľkosť priečinka. Je to len vec zvyku.

### Stĺpce a podrobnosti

- Alt+1 až Alt+9: stĺpce za názvom, s nadpisom z hlavičky, napríklad "Veľkosť: 99". Stĺpce zodpovedajú poradiu v Total Commanderi, takže fungujú v každom zobrazení aj s vašimi vlastnými stĺpcami. V zobrazení Podrobnosti: Alt+1 veľkosť, Alt+2 dátum a čas, Alt+3 atribúty. Stĺpec, ktorý neexistuje: "Nie je k dispozícii". Stlačené dvakrát rýchlo: všetky údaje stĺpcov položky v prehľadovom okne.
- Celý riadok položky s pozíciou: kláves čítača obrazovky a šípka hore (Insert+šípka hore). Ak používate NVDA s rozložením klávesnice pre notebook: NVDA+L.
- Stavový riadok aktívneho panela (počet a veľkosť označených): s JAWS Insert+Page Down; s NVDA NVDA+End (v rozložení pre notebook NVDA+Shift+End). S NVDA: End je kláves v bloku so šípkami, nie End na numerickej klávesnici, lebo kláves NVDA s numerickým Endom je vlastný príkaz NVDA.
- Stavový riadok a voľné miesto druhého panela, napríklad na kontrolu cieľa pred kopírovaním: s JAWS Shift+Insert+Page Down; s NVDA NVDA+Shift+End. S NVDA v rozložení pre notebook tento príkaz nemá predvolený kláves, lebo NVDA+Shift+End je tam stavový riadok; priraďte mu vlastný v Nastavenia, Klávesové skratky, kategória Total Commander.
- Alt+Shift+P: aktívny panel a jeho cesta, napríklad "Ľavý panel, c:\Dokumenty". Stlačené dvakrát rýchlo sa cesta skopíruje do schránky.

### Zobrazenia a triedenie

V Total Commanderi môžete súbory a priečinky zobraziť a usporiadať mnohými spôsobmi. Všetky možnosti a ich skratky nájdete v ponuke Zobraziť. Skripty a doplnok sa len starajú o to, aby sa každá voľba správne vyslovila, názvami Commandera.

### Strom priečinkov

Control+F8 zobrazí strom priečinkov v aktívnom paneli. Pohybujete sa šípkami: šípka vpravo otvorí zatvorenú vetvu a šípka vľavo zatvorí otvorenú, ako v každom klasickom stromovom zobrazení.

Alt+F10 otvorí samostatné okno so stromom priečinkov. Tu sú všetky vetvy hneď otvorené a nedajú sa zatvárať; šípkami počujete názov priečinka a úroveň.

## Záložky priečinkov

Od verzie 6.0 (2003) má Total Commander v paneloch aj záložky, aké roky poznáte z webových prehliadačov a ďalších programov. To značne rozširuje možnosti: už nie ste obmedzení na dva priečinky, ľavý a pravý, ale môžete ich mať v záložkách otvorených takmer ľubovoľne veľa, čo je pre intenzívnejšiu prácu veľmi praktické.

Okrem všetkých príkazov Commandera pre záložky môžete so skriptami alebo doplnkom používať aj tieto skratky:

- Control+1 až Control+9: prechod na záložku s týmto číslom. Stlačené dvakrát rýchlo: počujete aj jej cestu. Ak stlačíte Control+4 a máte otvorené len tri záložky, počujete "Nie je k dispozícii".
- Control+Tab, Control+Shift+Tab: ďalšia a predchádzajúca záložka, dookola.
- Alt+Shift+T: otvorená záložka, napríklad "Záložka 2 z 3", a jej cesta. Stlačené dvakrát rýchlo: ponuka záložiek, ktorú Total Commander inak otvára len pravým tlačidlom myši.

Zamknuté záložky sa spoznajú podľa znaku * v názve, preto túto možnosť v konfigurácii (Záložky priečinkov) nevypínajte.

Všetky operácie so záložkami (otvorenie, zatvorenie, prepnutie) sa ohlasujú.

### Zoznam záložiek a história priečinkov

Control+Shift+A otvorí zoznam záložiek a Alt+šípka dole históriu priečinkov. Pri otvorení počujete "Záložky", resp. "História priečinkov". Šípky čítajú položku, aj keď je rovnaká ako predchádzajúca. Enter položku otvorí, Escape zoznam zatvorí.

- Zoznam záložiek: položka a jej pozícia vo svojej časti, napríklad "Dokumenty, 2 z 4". Pri vstupe do zatvorených záložiek počujete nadpis Total Commandera "Nedávno zatvorené záložky", pri návrate "Záložky".
- História priečinkov: horná časť obsahuje najnavštevovanejšie priečinky s počtom návštev. Dolná časť obsahuje nedávne. Pri prechode medzi časťami počujete "Najnavštevovanejšie", resp. "Nedávne". Pozícia sa nehovorí, lebo história je dlhšia ako okno.

Klávesmi Page Up a Page Down preskakujete medzi skupinami v týchto zoznamoch.

## Malé ovládacie prvky

### Rýchle hľadanie

Rýchle hľadanie, podobné skoku podľa prvého písmena v Prieskumníkovi Windows, spustíte tak, že začnete písať názov hľadanej položky. Na rozdiel od Prieskumníka, kde na to máte dosť málo času, sa tu otvorí pole na zadanie a nemusíte sa ponáhľať. Čím viac znakov zadáte, tým menej položiek v paneli zostane. Escape zatvorí pole hľadania a šípkami hore a dole vyberiete výsledok. Zo zoznamu výsledkov odídete cez položku "..", Backspacom alebo Alt+šípka vľavo.

### Príkazový riadok

Total Commander má vlastný príkazový riadok, takže nemusíte stále otvárať príkazový riadok Windows alebo PowerShell. Dostanete sa doň šípkou vľavo alebo vpravo a píšete alebo vkladáte doň príkazy.

Alt+F8: história príkazového riadka.

Pri vstupe do Total Commandera a pri návrate z dialógu počujete len "Total Commander", nie celý názov s menom používateľa a držiteľom licencie. Obvyklý príkaz vášho čítača obrazovky pre názov okna dáva stále celý názov.

## Dialógy

Vďaka skriptom a doplnku sa všetky dialógy (kopírovanie, balenie, prenos FTP a ďalšie) čítajú správne. Celý dialóg prečítate Insert+B a súhrn priebehu kopírovania Insert+Page Down v JAWS, resp. NVDA+End v NVDA.

Počas kopírovania, presúvania a odstraňovania čítač obrazovky sám každých 25 sekúnd povie aktuálny súbor a celkové percento.

## Lister (F3)

- Všetky príkazy a výsledky sa vyslovujú.
- Na čítanie textových súborov šípkami musí byť zapnutý textový kurzor (F6 ho zapína a vypína).
- Pozícia v súbore: Insert+Page Down v JAWS, NVDA+End v NVDA.
- Plus a mínus zväčšujú, resp. zmenšujú písmo, s ohlásením a zvukom; Control+0 obnoví uloženú veľkosť písma.

## Krátke návody

### Hromadné premenovanie

1. V paneli označte súbory, ktoré chcete premenovať.
2. Control+M otvorí Premenovať súbory.
3. Do poľa "Premenovacia maska: názov súboru" zadajte novú podobu názvu. [N] je starý názov, [C] počítadlo; napríklad "Dovolenka [C]" dá Dovolenka 1, Dovolenka 2 a tak ďalej.
4. Podľa potreby do polí "Hľadať" a "Nahradiť s" zadajte, čo sa má v názvoch nahradiť.
5. Alt+Shift+V otvorí prehľad všetkých starých a nových názvov. Skontrolujte ich a Escapom sa vráťte.
6. Tabom prejdite na tlačidlo Premenovať a stlačte Enter.
7. Ak nie ste s výsledkom spokojní, tlačidlo Späť vráti pôvodné názvy.

### Synchronizácia priečinkov

1. V ľavom paneli otvorte jeden priečinok a v pravom druhý.
2. V ponuke Príkazy zvoľte Synchronizovať priečinky.
3. Podľa potreby začiarknite Podpriečinky, Podľa obsahu alebo Asymetricky.
4. Stlačte tlačidlo Porovnať.
5. Šípkami prechádzajte výsledky. Pri každom súbore počujete, čo sa s ním stane, a medzerník akciu zmení.
6. Alt+Shift+V otvorí prehľad: čo sa skopíruje, odstráni alebo preskočí, s číslami.
7. Tlačidlo Synchronizovať otvorí dialóg so smermi kopírovania; potvrdením začne synchronizácia.

### Porovnanie obsahu súborov

1. Dajte kurzor na jeden súbor v ľavom paneli a na druhý v pravom, alebo označte dva súbory v tom istom paneli.
2. V ponuke Súbor zvoľte Porovnať podľa obsahu.
3. Počujete oba súbory a počet rozdielov.
4. Tlačidlá Ďalší rozdiel a Predošlý rozdiel vedú od rozdielu k rozdielu. S NVDA: počujete riadok ľavého, potom pravého súboru. S JAWS: riadky počujete len v režime úpravy, mimo neho len stavový riadok, lebo tam nemožno zistiť, ktorý rozdiel je aktuálny.
5. Alt+Shift+V otvorí prehľad všetkých rozdielov s oboma riadkami a tým, čím sa riadok líši.
6. Na kopírovanie riadkov z jednej strany na druhú zapnite Režim úpravy, prejdite na riadok a skopírujte ho tlačidlom "Kopírovať ->" alebo "Kopírovať <-". Zmeny sa uložia pri zatvorení okna.

## Systémové informácie (ponuka Príkazy)

- S JAWS: Insert+B prečíta okno a virtualizácia okna v JAWS (Insert+Alt+W) ukáže všetky údaje.
- S NVDA: údaje vybranej záložky sa čítajú pri otvorení a pri zmene záložky, riadok po riadku, a Alt+Shift+V ich ukáže vo virtuálnom okne.

## Známe obmedzenia

Vytváranie a úprava vlastných stĺpcov zatiaľ nie sú k dispozícii, lebo kláves Tab niektoré polia tohto dialógu nedosiahne. Pokúsime sa to vyriešiť v niektorej z ďalších verzií.
