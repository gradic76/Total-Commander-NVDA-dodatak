# Blind Commander by Nemoviz

Supliment pentru JAWS și NVDA.

## Înainte de a începe

Acest manual descrie doar ce schimbă sau adaugă scripturile și suplimentul. Tot restul în Total Commander funcționează așa cum descrie ajutorul său, iar cititorul de ecran îl citește singur.

Numele și textele care vin din Total Commander (numele panourilor, titlurile coloanelor, numele afișărilor) sunt rostite în limba Total Commander. Exemplele din acest manual provin din Total Commander în limba română.

## Ajutor în program

- Dacă folosiți JAWS: Insert+F1 dă ajutor pentru locul în care vă aflați (panou, Lister, comparare, sincronizare, lista filelor). Insert+H dă lista tastelor scripturilor, iar Insert+F1 apăsat de două ori repede deschide manualul complet. Insert+Q spune versiunea scripturilor.
- Dacă folosiți NVDA: ajutorul suplimentului se deschide din administratorul de suplimente. Toate tastele suplimentului se pot schimba în Preferințe, Gesturi de intrare, categoria Total Commander.

## Introducere și noțiuni de bază

Total Commander, care până în 2002 s-a numit Windows Commander, s-a născut ca versiune pentru Windows a lui Norton Commander pentru DOS. Norton Commander era o interfață DOS care ușura lucrul în linia de comandă, iar pe vremea DOS-ului, și chiar a primelor Windows 3.x, nu prea exista calculator fără el. Odată cu Windows 95 și versiunile ulterioare și-a pierdut rostul, pentru că avea anumite limitări. Symantec a scos Norton Commander 95, dar era foarte lent și greoi și nu s-a impus. Între timp, programatorul elvețian Christian Ghisler a început în 1993 să dezvolte Windows Commander, pe care mai târziu l-a redenumit Total Commander din cauza cuvântului "Windows" din nume. În practică s-a dovedit mai bun și mai capabil, utilizatorii l-au adoptat și este dezvoltat și astăzi. Mai multe pe www.ghisler.com.

Principiul de bază este că aveți deschise în același timp două panouri, stâng și drept. Fiecare arată un folder de pe discul dumneavoastră, de exemplu C:\Windows și D:\Documente. Cu comenzi rapide de la tastatură puteți face o mulțime de operații cu fișiere și foldere între cele două panouri. Pe lângă operațiile obișnuite, puteți comprima, adică arhiva, și dezarhiva formatele cele mai răspândite, cum ar fi .zip, .rar și .7z, fără să aveți instalate acele programe, pentru că Commander le suportă singur.

În plus, oferă un utilitar foarte puternic de redenumire multiplă, sincronizarea folderelor, compararea fișierelor după conținut, un client FTP, lucrul în rețea și altele. Și, nu în ultimul rând, în Total Commander vă puteți face propriul meniu Start, întru totul după dorință, astfel încât să nu mai aveți deloc nevoie de meniul Start din Windows.

Pe site-ul oficial găsiți și multe pluginuri care îi extind funcțiile, dar asta vă rămâne dumneavoastră.

### Cele mai frecvente operații și comenzile lor rapide

- Tab: trecerea de la un panou la altul
- Alt+F1 și Alt+F2: schimbarea unității în panoul stâng, respectiv drept
- F5: copiere
- F6: mutare
- F7: folder nou
- F8 sau Delete: ștergere
- Shift+F5: copie a unui fișier sau folder în același loc, cu nume nou
- Shift+F6: redenumire
- Alt+F5: crearea unei arhive
- Alt+F6: dezarhivarea unei arhive
- F2: reîmprospătarea panoului
- F3: vizualizare (Lister)
- F4: editare (fișiere text, implicit în Notepad)

Total Commander acoperă aproape toate funcțiile cu comenzi rapide de la tastatură, iar pe toate le găsiți în ajutorul său oficial. Lista de mai sus este minimul necesar ca să vă descurcați dacă abia începeți cu Total Commander.

Cea mai mare parte a muncii acestor scripturi pentru JAWS și a acestui supliment pentru NVDA constă în a face ca tot ce ține de panouri, toate dialogurile și ferestrele suplimentare să fie citite corect și toate informațiile lor să fie accesibile, ca să știți ce faceți. Pentru că Commander are într-adevăr o acoperire excelentă cu comenzi rapide, scripturile adaugă puține: doar ce trebuia adăugat dincolo de Commander și de comenzile obișnuite ale cititorului de ecran.

Mai multe în continuare.

## Panourile de fișiere

### Deplasarea

- Cu săgețile sus și jos vă deplasați prin fișiere și foldere.
- Elementul ".." duce înapoi în folderul părinte și auziți și unde duce, de exemplu ".. Documente".
- F2 și Control+R reîmprospătează panoul, cu un sunet scurt.

### Trecerea de la un panou la altul

Total Commander este împărțit într-un panou stâng și unul drept, între care treceți cu Tab. La trecere se anunță panoul (stâng sau drept), iar dacă panoul are mai multe file deschise, și numărul filei active, apoi elementul pe care vă aflați.

### Selectarea

În Total Commander se selectează în mod tradițional cu tasta Insert. Pentru că Insert este implicit tasta cititorului de ecran, asta era cam incomod. Din fericire, Total Commander permite selectarea și cu bara de spațiu, ceea ce a rezolvat problema.

Când apăsați bara de spațiu pe un element, auziți "selectat", iar la o nouă apăsare pe același element "neselectat". Mai multe elemente le selectați simplu, deplasându-vă prin listă cu săgețile și selectând pe drum cu bara de spațiu ce vă trebuie. Spre deosebire de Exploratorul Windows, nu trebuie să țineți apăsat Control.

Notă: bara de spațiu pe un folder îi calculează dimensiunea și o afișează în locul lui &lt;DIR&gt; în coloana de dimensiune a afișării Complet. La foldere mari poate dura; o puteți dezactiva în meniul Configurare, Opțiuni, pagina Operații.

Tasta Insert nu și-a pierdut cu totul rostul: apăsată de două ori repede selectează în continuare, dar se comportă puțin altfel decât bara de spațiu. După selectare, Insert trece automat la elementul următor, așa că auziți de exemplu "Document 1.docx selectat, Document 2.docx". Selectarea unui folder cu Insert nu îi calculează dimensiunea.

Diferențele dintre cele două taste sunt mici și oricare ați alege-o, nu greșiți. Insert e util când selectați mai multe fișiere la rând, pentru că trece singură mai departe. Bara de spațiu are avantajul că o apăsați o singură dată și că află mai ușor dimensiunea unui folder. E doar o chestiune de obișnuință.

### Coloane și detalii

- Alt+1 până la Alt+9: coloanele de după nume, cu titlul din antet, de exemplu "Dimensiune: 99". Coloanele urmează ordinea din Total Commander, deci funcționează în orice afișare și cu coloanele proprii. În afișarea Complet: Alt+1 dimensiune, Alt+2 dată și oră, Alt+3 atribute. O coloană care nu există: "Indisponibil". Apăsat de două ori repede: toate datele coloanelor elementului într-o fereastră de consultare.
- Rândul întreg al elementului cu poziția: tasta cititorului de ecran și săgeata sus (Insert+săgeată sus). Dacă folosiți NVDA cu aranjamentul de tastatură pentru laptop: NVDA+L.
- Linia de stare a panoului activ (numărul și dimensiunea elementelor selectate): cu JAWS, Insert+Page Down; cu NVDA, NVDA+End (în aranjamentul pentru laptop NVDA+Shift+End). Cu NVDA: End este tasta din blocul săgeților, nu End de pe tastatura numerică, pentru că tasta NVDA cu End numeric este o comandă proprie NVDA.
- Linia de stare și spațiul liber al celuilalt panou, de exemplu pentru verificarea destinației înainte de copiere: cu JAWS, Shift+Insert+Page Down; cu NVDA, NVDA+Shift+End. Cu NVDA în aranjamentul pentru laptop, această comandă nu are tastă implicită, pentru că acolo NVDA+Shift+End este linia de stare; atribuiți-i una proprie în Preferințe, Gesturi de intrare, categoria Total Commander.
- Alt+Shift+P: panoul activ și calea lui, de exemplu "Panoul stâng, c:\Documente". Apăsat de două ori repede, calea se copiază în clipboard.

### Afișări și sortare

În Total Commander puteți afișa și ordona fișierele și folderele în multe feluri. Toate posibilitățile și comenzile lor rapide sunt în meniul Afișare. Scripturile și suplimentul doar se îngrijesc ca fiecare alegere să fie rostită corect, cu denumirile Commander.

### Arborele de foldere

Control+F8 afișează arborele de foldere în panoul activ. Vă deplasați cu săgețile: săgeata dreapta deschide o ramură închisă, iar săgeata stânga închide una deschisă, ca în orice afișare clasică de arbore.

Alt+F10 deschide o fereastră separată cu arborele de foldere. Aici toate ramurile sunt deschise de la început și nu se pot închide; cu săgețile auziți numele folderului și nivelul.

## File cu foldere

Din versiunea 6.0 (2003), Total Commander are în panouri și file, ca acelea pe care le cunoașteți de ani buni din browserele web și din alte programe. Asta lărgește mult posibilitățile: nu mai sunteți limitat la două foldere, stâng și drept, ci puteți avea deschise în file aproape oricâte, ceea ce e foarte practic pentru o muncă mai intensă.

Pe lângă toate comenzile Commander pentru file, cu scripturile sau suplimentul puteți folosi și aceste comenzi rapide:

- Control+1 până la Control+9: trecerea la fila cu acel număr. Apăsat de două ori repede: auziți și calea ei. Dacă apăsați Control+4 și aveți deschise doar trei file, auziți "Indisponibil".
- Control+Tab, Control+Shift+Tab: fila următoare și cea anterioară, în cerc.
- Alt+Shift+T: fila deschisă, de exemplu "Fila 2 din 3", și calea ei. Apăsat de două ori repede: meniul filelor, pe care altfel Total Commander îl deschide doar cu clic dreapta.

Filele blocate se recunosc după semnul * din nume, așa că nu dezactivați această opțiune în configurare (File cu locații).

Toate acțiunile cu file (deschidere, închidere, comutare) sunt anunțate.

### Lista filelor și istoricul folderelor

Control+Shift+A deschide lista filelor, iar Alt+săgeată jos istoricul folderelor. La deschidere auziți "File", respectiv "Istoricul folderelor". Săgețile citesc elementul, chiar și când e la fel cu cel anterior. Enter deschide elementul, iar Escape închide lista.

- Lista filelor: elementul și poziția lui în partea sa, de exemplu "Documente, 2 din 4". La intrarea în filele închise auziți inscripția Total Commander "File închise recent", iar la întoarcere "File".
- Istoricul folderelor: partea de sus conține folderele cele mai vizitate, cu numărul de vizite. Partea de jos conține cele recente. La trecerea între părți auziți "Cele mai vizitate", respectiv "Recente". Poziția nu se spune, pentru că istoricul e mai lung decât fereastra.

Cu Page Up și Page Down săriți între grupurile acestor liste.

## Controale mici

### Căutarea rapidă

Căutarea rapidă, asemănătoare saltului după prima literă din Exploratorul Windows, pornește când începeți să tastați numele elementului căutat. Spre deosebire de Explorator, unde aveți destul de puțin timp, aici se deschide un câmp de introducere și nu trebuie să vă grăbiți. Cu cât tastați mai multe caractere, cu atât rămân mai puține elemente în panou. Escape închide câmpul de căutare, iar cu săgețile sus și jos alegeți un rezultat. Ieșiți din lista de rezultate prin elementul "..", cu Backspace sau cu Alt+săgeată stânga.

### Linia de comandă

Total Commander are propria linie de comandă, astfel încât nu trebuie să deschideți mereu linia de comandă Windows sau PowerShell. Ajungeți la ea cu săgeata stânga sau dreapta și acolo tastați sau lipiți comenzi.

Alt+F8: istoricul liniei de comandă.

La intrarea în Total Commander și la întoarcerea dintr-un dialog auziți doar "Total Commander", nu titlul întreg cu numele utilizatorului și titularul licenței. Comanda obișnuită a cititorului de ecran pentru titlul ferestrei dă în continuare titlul întreg.

## Dialoguri

Datorită scripturilor și suplimentului, toate dialogurile (copiere, comprimare, transfer FTP și altele) se citesc corect. Un dialog întreg îl citiți cu Insert+B, iar rezumatul progresului copierii cu Insert+Page Down în JAWS, respectiv NVDA+End în NVDA.

În timpul copierii, mutării și ștergerii, cititorul de ecran spune singur la fiecare 25 de secunde fișierul curent și procentul total.

## Lister (F3)

- Toate comenzile și rezultatele sunt rostite.
- Pentru a citi fișiere text cu săgețile, cursorul de text trebuie să fie activat (F6 îl activează și dezactivează).
- Poziția în fișier: Insert+Page Down în JAWS, NVDA+End în NVDA.
- Plus și minus măresc, respectiv micșorează fontul, cu anunț și sunet; Control+0 readuce dimensiunea salvată.

## Ghiduri scurte

### Redenumire multiplă

1. În panou, selectați fișierele pe care vreți să le redenumiți.
2. Control+M deschide Utilitar Redenumire Multiplă.
3. În câmpul "Șablon pentru : NUME fișier" tastați noua formă a numelui. [N] este numele vechi, [C] un contor; de exemplu "Vacanță [C]" dă Vacanță 1, Vacanță 2 și așa mai departe.
4. Dacă e nevoie, tastați în câmpurile "Caută" și "Înlocuiește cu" ce trebuie înlocuit în nume.
5. Alt+Shift+V deschide o trecere în revistă a tuturor numelor vechi și noi. Verificați-le și reveniți cu Escape.
6. Mergeți cu Tab la butonul START! și apăsați Enter.
7. Dacă nu sunteți mulțumit de rezultat, butonul Anulare readuce numele anterioare.

### Sincronizarea folderelor

1. Deschideți un folder în panoul stâng și altul în cel drept.
2. În meniul Comenzi, alegeți Sincronizare structuri de foldere.
3. Dacă doriți, bifați +SubFoldere, Prin conținut sau Asimetric.
4. Apăsați butonul COMPAR.
5. Deplasați-vă prin rezultate cu săgețile. La fiecare fișier auziți ce se va întâmpla cu el, iar bara de spațiu schimbă acțiunea.
6. Alt+Shift+V deschide o trecere în revistă: ce se va copia, șterge sau omite, cu cifrele.
7. Butonul Sincronizare deschide un dialog cu direcțiile de copiere; confirmarea pornește sincronizarea.

### Compararea conținutului fișierelor

1. Puneți cursorul pe un fișier în panoul stâng și pe celălalt în cel drept, sau selectați două fișiere în același panou.
2. În meniul Fișiere, alegeți Comparare prin conținut.
3. Auziți ambele fișiere și numărul de diferențe.
4. Butoanele "Diferența >>" și "<< Diferența" duc de la o diferență la alta. Cu NVDA: auziți rândul fișierului stâng, apoi al celui drept. Cu JAWS: rândurile se aud doar în Mod Editare, iar în afara lui doar linia de stare, pentru că acolo nu se poate ști care diferență este cea curentă.
5. Alt+Shift+V deschide o trecere în revistă a tuturor diferențelor, cu ambele rânduri și cu ce diferă în rând.
6. Pentru a copia rânduri dintr-o parte în alta, activați Mod Editare, mergeți la rând și copiați-l cu "Copiere ->" sau "Copiere <-". Modificările se salvează la închiderea ferestrei.

## Informații despre sistem (meniul Comenzi)

- Cu JAWS: Insert+B citește fereastra, iar virtualizarea ferestrei din JAWS (Insert+Alt+W) arată toate datele.
- Cu NVDA: datele filei alese se citesc la deschidere și la schimbarea filei, rând cu rând, iar Alt+Shift+V le arată într-o fereastră virtuală.

## Limitări cunoscute

Crearea și editarea coloanelor proprii nu sunt încă posibile, pentru că tasta Tab nu ajunge la unele câmpuri ale acelui dialog. Vom încerca să rezolvăm asta într-o versiune ulterioară.
