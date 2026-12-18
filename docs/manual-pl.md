# Blind Commander by Nemoviz

Dodatek do JAWS i NVDA.

## Zanim zaczniecie

Ten podręcznik opisuje tylko to, co skrypty i dodatek zmieniają lub dodają. Wszystko inne w Total Commanderze działa tak, jak opisuje jego pomoc, a wasz czytnik ekranu czyta to sam.

Nazwy i teksty pochodzące z Total Commandera (nazwy paneli, tytuły kolumn, nazwy widoków) są wypowiadane w języku Total Commandera. Przykłady w tym podręczniku pochodzą z polskiego Total Commandera.

## Pomoc w programie

- Jeśli używacie JAWS: Insert+F1 daje pomoc dla miejsca, w którym jesteście (panel, Lister, porównanie, synchronizacja, lista zakładek). Insert+H daje listę klawiszy skryptów, a Insert+F1 naciśnięte dwa razy szybko otwiera cały podręcznik. Insert+Q podaje wersję skryptów.
- Jeśli używacie NVDA: pomoc dodatku otwiera się z menedżera dodatków. Wszystkie klawisze dodatku można zmienić w Ustawienia, Zdarzenia wejścia, kategoria Total Commander.

## Wprowadzenie i podstawy

Total Commander, który do 2002 roku nazywał się Windows Commander, powstał jako windowsowa wersja Norton Commandera dla DOS. Norton Commander był nakładką na DOS, która ułatwiała pracę w wierszu poleceń, i w czasach DOS-u, a nawet wczesnych Windows 3.x, trudno było o komputer bez niego. Wraz z Windows 95 i późniejszymi wersjami stracił sens, bo miał pewne ograniczenia. Symantec wydał Norton Commandera 95, ale był bardzo wolny i ociężały i się nie przyjął. W międzyczasie szwajcarski programista Christian Ghisler zaczął w 1993 roku rozwijać Windows Commandera, którego później z powodu słowa "Windows" w nazwie przemianował na Total Commandera. W pracy okazał się lepszy i bardziej wydajny, użytkownicy go przyjęli i jest rozwijany do dziś. Więcej na www.ghisler.com.

Podstawowa zasada jest taka, że macie jednocześnie otwarte dwa panele, lewy i prawy. Każdy pokazuje folder na waszym dysku, na przykład C:\Windows i D:\Dokumenty. Skrótami klawiszowymi możecie wykonywać całą serię operacji na plikach i folderach między panelami. Oprócz zwykłych operacji możecie pakować, czyli archiwizować, i rozpakowywać najpopularniejsze formaty, takie jak .zip, .rar i .7z, bez instalowania tych programów, bo Commander obsługuje je sam.

Do tego oferuje bardzo mocne narzędzie wielokrotnej zmiany nazw, synchronizację katalogów, porównywanie plików według zawartości, klienta FTP, pracę z siecią i więcej. I wreszcie w Total Commanderze możecie zbudować własne menu Start, całkowicie według swoich potrzeb, tak że menu Start Windows w ogóle nie jest wam potrzebne.

Na oficjalnej stronie znajdziecie też mnóstwo wtyczek rozszerzających możliwości, ale to zostawiamy wam.

### Najczęstsze operacje i ich skróty

- Tab: przełączanie między panelami
- Alt+F1 i Alt+F2: zmiana dysku w lewym lub prawym panelu
- F5: kopiowanie
- F6: przenoszenie
- F7: nowy folder
- F8 lub Delete: usuwanie
- Shift+F5: kopia pliku lub folderu w tym samym miejscu pod nową nazwą
- Shift+F6: zmiana nazwy
- Alt+F5: tworzenie archiwum
- Alt+F6: rozpakowanie archiwum
- F2: odświeżenie panelu
- F3: podgląd (Lister)
- F4: edycja (pliki tekstowe, domyślnie w Notatniku)

Total Commander obejmuje prawie wszystkie funkcje skrótami klawiszowymi, a wszystkie znajdziecie w jego oficjalnej pomocy. Powyższa lista to absolutne minimum, by się odnaleźć, jeśli dopiero zaczynacie z Total Commanderem.

Większość pracy tych skryptów do JAWS i tego dodatku do NVDA polega na tym, by wszystko wokół paneli, wszystkie okna dialogowe i dodatkowe okna były poprawnie czytane, a wszystkie ich informacje dostępne, żebyście wiedzieli, co robicie. Ponieważ Commander ma naprawdę świetne pokrycie skrótami, skrypty dodają ich niewiele: tylko to, co trzeba było dodać poza Commanderem i zwykłymi poleceniami czytnika ekranu.

Więcej w dalszej części.

## Panele plików

### Poruszanie się

- Strzałkami w górę i w dół przechodzicie po plikach i folderach.
- Element ".." prowadzi z powrotem do folderu nadrzędnego i słychać też, dokąd prowadzi, na przykład ".. Dokumenty".
- F2 i Control+R odświeżają panel, z krótkim dźwiękiem.

### Przejście między panelami

Total Commander jest podzielony na lewy i prawy panel, między którymi przechodzicie Tabem. Przy przejściu ogłaszany jest panel (lewy lub prawy), a jeśli panel ma otwartych kilka zakładek, także numer aktywnej zakładki, a potem element, na którym jesteście.

### Zaznaczanie

W Total Commanderze tradycyjnie zaznacza się klawiszem Insert. Ponieważ Insert jest domyślnie klawiszem czytnika ekranu, było to trochę niewygodne. Na szczęście Total Commander pozwala zaznaczać także spacją, co rozwiązało problem.

Gdy na elemencie naciśniecie spację, usłyszycie "zaznaczone", a ponowne naciśnięcie na tym samym elemencie da "niezaznaczone". Kilka elementów zaznaczacie po prostu przechodząc po liście strzałkami i po drodze zaznaczając spacją to, czego potrzebujecie. W przeciwieństwie do Eksploratora Windows nie musicie przy tym trzymać Control.

Uwaga: spacja na folderze oblicza jego rozmiar i pokazuje go zamiast &lt;DIR&gt; w kolumnie rozmiaru w widoku Pełny. Przy dużych folderach może to potrwać; możecie to wyłączyć w menu Konfiguracja, Ustawienia, strona Operacje.

Klawisz Insert nie stracił całkiem swojej funkcji: naciśnięty dwa razy szybko nadal zaznacza, ale zachowuje się trochę inaczej niż spacja. Po zaznaczeniu Insert automatycznie przechodzi do następnego elementu, więc słyszycie na przykład "Dokument 1.docx zaznaczone, Dokument 2.docx". Zaznaczenie folderu Insertem nie oblicza jego rozmiaru.

Różnice między oboma klawiszami są niewielkie i którykolwiek wybierzecie, nie popełnicie błędu. Insert przydaje się, gdy zaznaczacie kilka plików po kolei, bo sam schodzi w dół. Spacja ma tę zaletę, że naciskacie ją tylko raz i łatwiej z nią poznać rozmiar folderu. To tylko kwestia przyzwyczajenia.

### Kolumny i szczegóły

- Alt+1 do Alt+9: kolumny za nazwą, z tytułem z nagłówka, na przykład "Rozmiar: 99". Kolumny odpowiadają kolejności w Total Commanderze, więc działają w każdym widoku i z waszymi własnymi kolumnami. W widoku Pełny: Alt+1 rozmiar, Alt+2 data i czas, Alt+3 atrybuty. Kolumna, której nie ma: "Niedostępne". Naciśnięte dwa razy szybko: wszystkie dane kolumn elementu w oknie przeglądu.
- Cały wiersz elementu z pozycją: klawisz czytnika ekranu i strzałka w górę (Insert+strzałka w górę). Jeśli używacie NVDA z układem klawiatury laptopa: NVDA+L.
- Wiersz stanu aktywnego panelu (liczba i rozmiar zaznaczonych): z JAWS Insert+Page Down; z NVDA NVDA+End (w układzie laptopa NVDA+Shift+End). Z NVDA: End to klawisz w bloku ze strzałkami, a nie End na klawiaturze numerycznej, bo klawisz NVDA z numerycznym Endem to własne polecenie NVDA.
- Wiersz stanu i wolne miejsce drugiego panelu, na przykład do sprawdzenia celu przed kopiowaniem: z JAWS Shift+Insert+Page Down; z NVDA NVDA+Shift+End. Z NVDA w układzie laptopa to polecenie nie ma domyślnego klawisza, bo NVDA+Shift+End jest tam wierszem stanu; przypiszcie mu własny w Ustawienia, Zdarzenia wejścia, kategoria Total Commander.
- Alt+Shift+P: aktywny panel i jego ścieżka, na przykład "Lewy panel, c:\Dokumenty". Naciśnięte dwa razy szybko kopiuje ścieżkę do schowka.

### Widoki i sortowanie

W Total Commanderze możecie wyświetlać i porządkować pliki i foldery na wiele sposobów. Wszystkie możliwości i ich skróty są w menu Widok. Skrypty i dodatek dbają tylko o to, by każdy wybór był poprawnie wypowiedziany, nazwami Commandera.

### Drzewo folderów

Control+F8 pokazuje drzewo folderów w aktywnym panelu. Poruszacie się strzałkami: strzałka w prawo otwiera zamkniętą gałąź, a strzałka w lewo zamyka otwartą, jak w każdym klasycznym widoku drzewa.

Alt+F10 otwiera osobne okno z drzewem folderów. Tu wszystkie gałęzie są od razu otwarte i nie da się ich zamknąć; strzałkami słyszycie nazwę folderu i poziom.

## Zakładki folderów

Od wersji 6.0 (2003) Total Commander ma w panelach także zakładki, jakie od lat znacie z przeglądarek internetowych i innych programów. To znacznie poszerza możliwości: nie jesteście już ograniczeni do dwóch folderów, lewego i prawego, ale możecie mieć ich otwartych w zakładkach niemal dowolnie wiele, co jest bardzo praktyczne przy intensywniejszej pracy.

Oprócz wszystkich poleceń Commandera dla zakładek, ze skryptami lub dodatkiem możecie używać też tych skrótów:

- Control+1 do Control+9: przejście do zakładki o tym numerze. Naciśnięte dwa razy szybko: słychać też jej ścieżkę. Jeśli naciśniecie Control+4, a macie otwarte tylko trzy zakładki, usłyszycie "Niedostępne".
- Control+Tab, Control+Shift+Tab: następna i poprzednia zakładka, w kółko.
- Alt+Shift+T: otwarta zakładka, na przykład "Zakładka 2 z 3", i jej ścieżka. Naciśnięte dwa razy szybko: menu zakładek, które Total Commander otwiera inaczej tylko prawym przyciskiem myszy.

Zablokowane zakładki rozpoznaje się po znaku * w nazwie, dlatego nie wyłączajcie tej opcji w konfiguracji (Zakładki folderów).

Wszystkie operacje na zakładkach (otwieranie, zamykanie, przełączanie) są ogłaszane.

### Lista zakładek i historia folderów

Control+Shift+A otwiera listę zakładek, a Alt+strzałka w dół historię folderów. Przy otwarciu słychać "Zakładki" lub "Historia folderów". Strzałki czytają element, także gdy jest taki sam jak poprzedni. Enter otwiera element, a Escape zamyka listę.

- Lista zakładek: element i jego pozycja w swojej części, na przykład "Dokumenty, 2 z 4". Przy wejściu do zamkniętych zakładek słychać napis Total Commandera "Ostatnio zamknięte karty", a przy powrocie "Zakładki".
- Historia folderów: górna część zawiera najczęściej odwiedzane foldery z liczbą odwiedzin. Dolna część zawiera ostatnie. Przy przejściu między częściami słychać "Najczęściej odwiedzane" lub "Ostatnie". Pozycja nie jest podawana, bo historia jest dłuższa niż okno.

Klawiszami Page Up i Page Down przeskakujecie między grupami tych list.

## Małe kontrolki

### Szybkie wyszukiwanie

Szybkie wyszukiwanie, podobne do skoku po pierwszej literze w Eksploratorze Windows, zaczyna się, gdy zaczniecie pisać nazwę szukanego elementu. W przeciwieństwie do Eksploratora, gdzie macie na to mało czasu, tu otwiera się pole do wpisywania i nie musicie się spieszyć. Im więcej znaków wpiszecie, tym mniej elementów zostaje w panelu. Escape zamyka pole wyszukiwania, a strzałkami w górę i w dół wybieracie wynik. Z listy wyników wychodzicie przez element "..", Backspace lub Alt+strzałka w lewo.

### Wiersz poleceń

Total Commander ma własny wiersz poleceń, więc nie musicie ciągle otwierać wiersza poleceń Windows ani PowerShella. Docieracie do niego strzałką w lewo lub w prawo i wpisujecie lub wklejacie tam polecenia.

Alt+F8: historia wiersza poleceń.

Przy wejściu do Total Commandera i powrocie z okna dialogowego słychać tylko "Total Commander", a nie cały tytuł z nazwą użytkownika i właścicielem licencji. Zwykłe polecenie waszego czytnika ekranu dla tytułu okna nadal podaje cały tytuł.

## Okna dialogowe

Dzięki skryptom i dodatkowi wszystkie okna dialogowe (kopiowanie, pakowanie, przesyłanie FTP i inne) są poprawnie czytane. Całe okno dialogowe przeczytacie Insert+B, a podsumowanie postępu kopiowania Insert+Page Down w JAWS lub NVDA+End w NVDA.

Podczas kopiowania, przenoszenia i usuwania czytnik ekranu co 25 sekund sam podaje bieżący plik i łączny procent.

## Lister (F3)

- Wszystkie polecenia i wyniki są wypowiadane.
- Aby czytać pliki tekstowe strzałkami, kursor tekstowy musi być włączony (F6 go włącza i wyłącza).
- Pozycja w pliku: Insert+Page Down w JAWS, NVDA+End w NVDA.
- Plus i minus powiększają lub zmniejszają czcionkę, z komunikatem i dźwiękiem; Control+0 przywraca zapisany rozmiar.

## Krótkie przewodniki

### Wielokrotna zmiana nazw

1. W panelu zaznaczcie pliki, którym chcecie zmienić nazwy.
2. Control+M otwiera Narzędzie wielokrotnej zamiany.
3. W polu "Matryca zamiany: nazwa pliku" wpiszcie nową postać nazwy. [N] to stara nazwa, a [C] licznik; na przykład "Wakacje [C]" daje Wakacje 1, Wakacje 2 i tak dalej.
4. W razie potrzeby wpiszcie w pola "Szukaj" i "Zamień na", co ma zostać zastąpione w nazwach.
5. Alt+Shift+V otwiera przegląd wszystkich starych i nowych nazw. Sprawdźcie je i wróćcie Escape.
6. Tabem przejdźcie do przycisku Start! i naciśnijcie Enter.
7. Jeśli wynik wam nie odpowiada, przycisk Cofnij przywraca poprzednie nazwy.

### Synchronizacja katalogów

1. Otwórzcie jeden folder w lewym panelu, a drugi w prawym.
2. W menu Polecenia wybierzcie Synchronizuj katalogi.
3. W razie potrzeby zaznaczcie Podkatalogi, Wg zawartości lub Asymetrycznie.
4. Naciśnijcie przycisk Porównaj.
5. Przechodźcie po wynikach strzałkami. Przy każdym pliku słychać, co się z nim stanie, a spacja zmienia działanie.
6. Alt+Shift+V otwiera przegląd: co zostanie skopiowane, usunięte lub pominięte, z liczbami.
7. Przycisk Synchronizuj otwiera okno z kierunkami kopiowania; potwierdzenie rozpoczyna synchronizację.

### Porównanie zawartości plików

1. Ustawcie kursor na jednym pliku w lewym panelu i na drugim w prawym albo zaznaczcie dwa pliki w tym samym panelu.
2. W menu Pliki wybierzcie Porównaj wg zawartości.
3. Słychać oba pliki i liczbę różnic.
4. Przyciski Następna różnica i Poprzednia różnica prowadzą od różnicy do różnicy. Z NVDA: słychać wiersz lewego, potem prawego pliku. Z JAWS: wiersze słychać tylko w trybie edycji, a poza nim tylko wiersz stanu, bo tam nie da się ustalić, która różnica jest bieżąca.
5. Alt+Shift+V otwiera przegląd wszystkich różnic z oboma wierszami i tym, czym wiersz się różni.
6. Aby kopiować wiersze z jednej strony na drugą, włączcie Tryb edycji, przejdźcie do wiersza i skopiujcie go przyciskiem "Kopiuj ->" lub "Kopiuj <-". Zmiany są zapisywane przy zamknięciu okna.

## Informacja o systemie (menu Polecenia)

- Z JAWS: Insert+B czyta okno, a wirtualizacja okna JAWS (Insert+Alt+W) pokazuje wszystkie dane.
- Z NVDA: dane wybranej zakładki są czytane przy otwarciu i przy zmianie zakładki, wiersz po wierszu, a Alt+Shift+V pokazuje je w oknie wirtualnym.

## Znane ograniczenia

Tworzenie i edycja własnych kolumn nie są jeszcze możliwe, bo klawisz Tab nie dociera do niektórych pól tego okna. Postaramy się to rozwiązać w jednej z kolejnych wersji.
