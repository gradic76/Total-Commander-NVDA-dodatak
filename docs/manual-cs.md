# Blind Commander by Nemoviz

Doplněk pro JAWS a NVDA.

## Než začnete

Tato příručka popisuje jen to, co skripty a doplněk mění nebo přidávají. Vše ostatní v Total Commanderu funguje tak, jak popisuje jeho nápověda, a váš odečítač obrazovky to čte sám.

Názvy a texty, které pocházejí z Total Commanderu (názvy panelů, nadpisy sloupců, názvy zobrazení), se vyslovují v jazyce Total Commanderu. Příklady v této příručce jsou z české verze Total Commanderu.

## Nápověda v programu

- Pokud používáte JAWS: Insert+F1 dává nápovědu k místu, kde jste (panel, Lister, porovnání, synchronizace, seznam záložek). Insert+H dává seznam kláves skriptů a Insert+F1 stisknuté dvakrát rychle otevře celou příručku. Insert+Q řekne verzi skriptů.
- Pokud používáte NVDA: nápověda doplňku se otevírá ze správce doplňků. Všechny klávesy doplňku lze změnit v Možnosti, Klávesové příkazy, kategorie Total Commander.

## Úvod a základy

Total Commander, který se do roku 2002 jmenoval Windows Commander, vznikl jako verze Norton Commanderu pro Windows. Norton Commander bylo rozhraní pro DOS, které usnadňovalo práci v příkazovém řádku, a v době DOSu, a dokonce i raných Windows 3.x, nebyl snad počítač, kde by nebyl nainstalován. S Windows 95 a pozdějšími verzemi ztratil smysl, protože měl určitá omezení. Symantec vydal Norton Commander 95, ale byl velmi pomalý a těžkopádný a neujal se. Mezitím švýcarský programátor Christian Ghisler v roce 1993 začal vyvíjet Windows Commander, který později kvůli slovu "Windows" v názvu přejmenoval na Total Commander. V práci se ukázal jako lepší a schopnější, uživatelé ho přijali a vyvíjí se dodnes. Více na www.ghisler.com.

Základní princip je, že máte současně otevřené dva panely, levý a pravý. Každý ukazuje složku na vašem disku, například C:\Windows a D:\Dokumenty. Klávesovými zkratkami můžete mezi oběma panely dělat celou řadu operací se soubory a složkami. Kromě běžných operací můžete balit, tedy archivovat, a rozbalovat nejběžnější formáty jako .zip, .rar a .7z, aniž byste měli nainstalované příslušné programy, protože Commander je podporuje sám.

Navíc nabízí velmi silné hromadné přejmenování, synchronizaci složek, porovnání souborů podle obsahu, FTP klienta, práci se sítí a další. A v neposlední řadě si v Total Commanderu můžete vytvořit vlastní nabídku Start přesně podle svých představ, takže nabídku Start ve Windows vůbec nepotřebujete.

Na oficiálních stránkách najdete i spoustu zásuvných modulů, které funkce dále rozšiřují, ale to necháváme na vás.

### Nejčastější operace a jejich zkratky

- Tab: přepínání mezi panely
- Alt+F1 a Alt+F2: změna jednotky v levém, resp. pravém panelu
- F5: kopírování
- F6: přesun
- F7: nová složka
- F8 nebo Delete: odstranění
- Shift+F5: kopie souboru nebo složky na stejném místě pod novým názvem
- Shift+F6: přejmenování
- Alt+F5: vytvoření archivu
- Alt+F6: rozbalení archivu
- F2: obnovení panelu
- F3: zobrazení (Lister)
- F4: úprava (textové soubory, ve výchozím stavu v Poznámkovém bloku)

Total Commander pokrývá téměř všechny funkce klávesovými zkratkami a všechny je najdete v jeho oficiální nápovědě. Výše uvedené je naprosté minimum, abyste se zorientovali, pokud s Total Commanderem teprve začínáte.

Většina práce těchto skriptů pro JAWS a tohoto doplňku pro NVDA spočívá v tom, aby se vše kolem panelů, všechny dialogy a další okna správně četly a všechny jejich informace byly dostupné, abyste věděli, co děláte. Protože Commander má opravdu výborné pokrytí zkratkami, skripty jich přidávají málo: jen to, co bylo potřeba přidat nad rámec Commanderu a běžných příkazů odečítače obrazovky.

Více v následujících oddílech.

## Panely se soubory

### Pohyb

- Šipkami nahoru a dolů procházíte soubory a složky.
- Položka ".." vede zpět do nadřazené složky a uslyšíte i kam vede, například ".. Dokumenty".
- F2 a Control+R obnoví panel, s krátkým zvukem.

### Přechod mezi panely

Total Commander je rozdělen na levý a pravý panel, mezi kterými přecházíte Tabem. Při přechodu se ohlásí panel (levý nebo pravý), a pokud má panel otevřeno více záložek, také číslo aktivní záložky, potom položka, na které jste.

### Výběr

V Total Commanderu se tradičně vybírá klávesou Insert. Protože Insert je ve výchozím stavu klávesou odečítače obrazovky, bylo to trochu nepohodlné. Naštěstí Total Commander umožňuje vybírat i mezerníkem, a to problém vyřešilo.

Když na položce stisknete mezerník, uslyšíte "vybráno", a dalším stisknutím na stejné položce "nevybráno". Více položek vyberete jednoduše tak, že procházíte seznam šipkami a cestou mezerníkem vybíráte, co potřebujete. Na rozdíl od Průzkumníka Windows přitom nemusíte držet Control.

Poznámka: mezerník na složce spočítá její velikost a zobrazí ji místo &lt;DIR&gt; ve sloupci velikosti v zobrazení Podrobnosti. U velkých složek to může trvat; vypnout to můžete v nabídce Konfigurace, Možnosti, stránka Funkce.

Klávesa Insert neztratila svou funkci úplně: stisknutá dvakrát rychle stále vybírá, ale chová se trochu jinak než mezerník. Po výběru Insert automaticky přejde na další položku, takže uslyšíte například "Dokument 1.docx vybráno, Dokument 2.docx". Výběr složky Insertem nepočítá její velikost.

Rozdíly mezi oběma klávesami jsou malé a ať zvolíte kteroukoli, neuděláte chybu. Insert se hodí, když vybíráte více souborů za sebou, protože se posouvá sám. Mezerník má výhodu, že ho stisknete jen jednou a snáz s ním zjistíte velikost složky. Je to jen věc zvyku.

### Sloupce a podrobnosti

- Alt+1 až Alt+9: sloupce za názvem, s nadpisem ze záhlaví, například "Velikost: 99". Sloupce odpovídají pořadí v Total Commanderu, takže fungují v každém zobrazení i s vašimi vlastními sloupci. V zobrazení Podrobnosti: Alt+1 velikost, Alt+2 datum a čas, Alt+3 atributy. Sloupec, který neexistuje: "Není k dispozici". Stisknuto dvakrát rychle: všechny údaje sloupců položky v přehledovém okně.
- Celý řádek položky s pozicí: klávesa odečítače obrazovky a šipka nahoru (Insert+šipka nahoru). Pokud používáte NVDA s rozložením klávesnice pro notebook: NVDA+L.
- Stavový řádek aktivního panelu (počet a velikost vybraných): s JAWS Insert+Page Down; s NVDA NVDA+End (v rozložení pro notebook NVDA+Shift+End). S NVDA: End je klávesa v bloku se šipkami, ne End na numerické klávesnici, protože klávesa NVDA s numerickým Endem je vlastní příkaz NVDA.
- Stavový řádek a volné místo druhého panelu, například pro kontrolu cíle před kopírováním: s JAWS Shift+Insert+Page Down; s NVDA NVDA+Shift+End. S NVDA v rozložení pro notebook tento příkaz nemá výchozí klávesu, protože NVDA+Shift+End je tam stavový řádek; přiřaďte mu vlastní v Možnosti, Klávesové příkazy, kategorie Total Commander.
- Alt+Shift+P: aktivní panel a jeho cesta, například "Levý panel, c:\Dokumenty". Stisknuto dvakrát rychle se cesta zkopíruje do schránky.

### Zobrazení a řazení

V Total Commanderu můžete soubory a složky zobrazit a uspořádat mnoha způsoby. Všechny možnosti a jejich zkratky najdete v nabídce Zobrazit. Skripty a doplněk se jen starají o to, aby se každá volba správně vyslovila, názvy Commanderu.

### Strom složek

Control+F8 zobrazí strom složek v aktivním panelu. Pohybujete se šipkami: šipka vpravo otevře zavřenou větev a šipka vlevo zavře otevřenou, jako v každém klasickém stromovém zobrazení.

Alt+F10 otevře samostatné okno se stromem složek. Zde jsou všechny větve hned otevřené a nelze je zavírat; šipkami uslyšíte název složky a úroveň.

## Záložky složek

Od verze 6.0 (2003) má Total Commander v panelech i záložky, jaké léta znáte z webových prohlížečů a dalších programů. To značně rozšiřuje možnosti: už nejste omezeni na dvě složky, levou a pravou, ale můžete jich mít v záložkách otevřeno téměř libovolně mnoho, což je pro intenzivnější práci velmi praktické.

Kromě všech příkazů Commanderu pro záložky můžete se skripty nebo doplňkem používat i tyto zkratky:

- Control+1 až Control+9: přechod na záložku s tímto číslem. Stisknuto dvakrát rychle: uslyšíte i její cestu. Pokud stisknete Control+4 a máte otevřené jen tři záložky, uslyšíte "Není k dispozici".
- Control+Tab, Control+Shift+Tab: další a předchozí záložka, dokola.
- Alt+Shift+T: otevřená záložka, například "Karta 2 z 3", a její cesta. Stisknuto dvakrát rychle: nabídka záložek, kterou Total Commander jinak otevírá jen pravým tlačítkem myši.

Zamčené záložky se poznají podle znaku * v názvu, proto tuto možnost v konfiguraci (Záložky) nevypínejte.

Všechny operace se záložkami (otevření, zavření, přepnutí) se ohlašují.

### Seznam záložek a historie složek

Control+Shift+A otevře seznam záložek a Alt+šipka dolů historii složek. Při otevření uslyšíte "Karty", resp. "Historie složek". Šipky čtou položku, i když je stejná jako předchozí. Enter položku otevře, Escape seznam zavře.

- Seznam záložek: položka a její pozice ve své části, například "Dokumenty, 2 z 4". Při vstupu do zavřených záložek uslyšíte nadpis Total Commanderu "Naposledy zavřené záložky", při návratu "Karty".
- Historie složek: horní část obsahuje nejnavštěvovanější složky s počtem návštěv. Spodní část obsahuje nedávné. Při přechodu mezi částmi uslyšíte "Nejnavštěvovanější", resp. "Nedávné". Pozice se neříká, protože historie je delší než okno.

Klávesami Page Up a Page Down přeskakujete mezi skupinami v těchto seznamech.

## Malé ovládací prvky

### Rychlé hledání

Rychlé hledání, podobné skoku podle prvního písmene v Průzkumníku Windows, spustíte tak, že začnete psát název hledané položky. Na rozdíl od Průzkumníka, kde na to máte dost málo času, se zde otevře pole pro zadání a nemusíte spěchat. Čím více znaků zadáte, tím méně položek v panelu zůstane. Escape zavře pole hledání a šipkami nahoru a dolů vyberete výsledek. Ze seznamu výsledků odejdete přes položku "..", Backspacem nebo Alt+šipka vlevo.

### Příkazový řádek

Total Commander má vlastní příkazový řádek, takže nemusíte stále otevírat příkazový řádek Windows nebo PowerShell. Dostanete se do něj šipkou vlevo nebo vpravo a píšete nebo vkládáte do něj příkazy.

Alt+F8: historie příkazového řádku.

Při vstupu do Total Commanderu a při návratu z dialogu uslyšíte jen "Total Commander", ne celý titulek se jménem uživatele a držitelem licence. Obvyklý příkaz vašeho odečítače obrazovky pro titulek okna dává stále celý titulek.

## Dialogy

Díky skriptům a doplňku se všechny dialogy (kopírování, balení, přenos FTP a další) čtou správně. Celý dialog přečtete Insert+B a souhrn průběhu kopírování Insert+Page Down v JAWS, resp. NVDA+End v NVDA.

Během kopírování, přesouvání a odstraňování odečítač obrazovky sám každých 25 sekund řekne aktuální soubor a celkové procento.

## Lister (F3)

- Všechny příkazy a výsledky se vyslovují.
- Ke čtení textových souborů šipkami musí být zapnutý textový kurzor (F6 ho zapíná a vypíná).
- Pozice v souboru: Insert+Page Down v JAWS, NVDA+End v NVDA.
- Plus a minus zvětšují, resp. zmenšují písmo, s ohlášením a zvukem; Control+0 obnoví uloženou velikost písma.

## Krátké návody

### Hromadné přejmenování

1. V panelu vyberte soubory, které chcete přejmenovat.
2. Control+M otevře Hromadné přejmenování.
3. Do pole "Maska přejmenování: Název souboru" zadejte novou podobu názvu. [N] je starý název, [C] počítadlo; například "Dovolená [C]" dá Dovolená 1, Dovolená 2 a tak dále.
4. Podle potřeby do polí "Najít" a "Nahradit za" zadejte, co se má v názvech nahradit.
5. Alt+Shift+V otevře přehled všech starých a nových názvů. Zkontrolujte je a Escapem se vraťte.
6. Tabem přejděte na tlačítko Spustit a stiskněte Enter.
7. Pokud nejste s výsledkem spokojeni, tlačítko Vrátit zpět vrátí původní názvy.

### Synchronizace složek

1. V levém panelu otevřete jednu složku a v pravém druhou.
2. V nabídce Příkazy zvolte Synchronizovat složky.
3. Podle potřeby zaškrtněte Podsložky, Podle obsahu nebo Asymetricky.
4. Stiskněte tlačítko Porovnat.
5. Šipkami procházejte výsledky. U každého souboru uslyšíte, co se s ním stane, a mezerník akci změní.
6. Alt+Shift+V otevře přehled: co se zkopíruje, odstraní nebo přeskočí, s čísly.
7. Tlačítko Synchronizovat otevře dialog se směry kopírování; potvrzením začne synchronizace.

### Porovnání obsahu souborů

1. Dejte kurzor na jeden soubor v levém panelu a na druhý v pravém, nebo vyberte dva soubory ve stejném panelu.
2. V nabídce Soubor zvolte Porovnat podle obsahu.
3. Uslyšíte oba soubory a počet rozdílů.
4. Tlačítka Další rozdíl a Předchozí rozdíl vedou od rozdílu k rozdílu. S NVDA: uslyšíte řádek levého, pak pravého souboru. S JAWS: řádky uslyšíte jen v režimu úprav, mimo něj jen stavový řádek, protože tam nelze zjistit, který rozdíl je aktuální.
5. Alt+Shift+V otevře přehled všech rozdílů s oběma řádky a tím, čím se řádek liší.
6. Ke kopírování řádků z jedné strany na druhou zapněte Režim úprav, přejděte na řádek a zkopírujte ho tlačítkem "Kopírovat doprava ->" nebo "Kopírovat doleva <-". Změny se uloží při zavření okna.

## Informace o systému (nabídka Příkazy)

- S JAWS: Insert+B přečte okno a virtualizace okna v JAWS (Insert+Alt+W) ukáže všechny údaje.
- S NVDA: údaje vybrané záložky se čtou při otevření a při změně záložky, řádek po řádku, a Alt+Shift+V je ukáže ve virtuálním okně.

## Známá omezení

Vytváření a úprava vlastních sloupců zatím nejsou k dispozici, protože klávesa Tab některá pole tohoto dialogu nedosáhne. Pokusíme se to vyřešit v některé z dalších verzí.
