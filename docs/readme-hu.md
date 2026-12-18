# Blind Commander by Nemoviz

JAWS-szkriptek és NVDA-bővítmény a Total Commanderhez.

## Mi ez

Szkriptek JAWS-hoz és bővítmény NVDA-hoz, amelyek a Total Commandert képernyőolvasóval teljesen használhatóvá teszik. A Total Commanderrel bármilyen felületi nyelven és a gyári beállításaival működnek. A Total Commander beállításait nem változtatják meg.

A szkriptek és a bővítmény egyformán működnek, és ugyanazokat a billentyűket használják. Ahol a billentyűk eltérnek, a kézikönyv képernyőolvasónként külön adja meg őket.

## Mit nyújt

- Fájlpanelek: a nyilak csak az elem nevét olvassák, a többi adat az Alt+1–Alt+9 billentyűkön van. A kijelölés mindig hallható.
- Fájlablak fülek, a fülek listája és a mappaelőzmények: mindig tudja, melyik fülön van és hol.
- A Total Commander párbeszédablakai: a kérdések és megerősítések azonnal hallhatók megnyitáskor, a teljes ablak pedig egy billentyűparanccsal felolvasható.
- Másolás, áthelyezés és törlés: előrehaladás kérésre és 25 másodpercenként, folytonos százalékbemondás nélkül.
- Lister (F3): megjelenítési mód, keresés és pozíció a fájlban.
- Tartalom szerinti összehasonlítás, mappaszinkronizálás és csoportos átnevezés: olvashatók, és mindegyik a teljes eredmény áttekintésével egy virtuális ablakban (Alt+Shift+V).
- A név nélküli vezérlők most a valódi nevükkel szerepelnek, néhány kivétellel.

## Mi szükséges

- Total Commander 11, 64 bites. Ezen készültek a szkriptek és a bővítmény; korábbi verziók saját felelősségre.
- JAWS-szal: JAWS 2025 vagy újabb.
- NVDA-val: NVDA 2026.1 vagy újabb, régebbi verziók saját felelősségre. A bővítmény a 32 bites Total Commanderrel is működik.

## Telepítés

A telepítő három jelölőnégyzetet kínál: JAWS, NVDA és a Total Commander ajánlott beállításai, és egyet, kettőt vagy mindet telepíti. JAWS-hoz megkeresi a telepített JAWS 2025 és újabb verziókat, és mindegyikbe elhelyezi a szkripteket. NVDA-hoz átadja a bővítményt az NVDA-nak, amely a szokásos módon telepíti. Az ajánlott beállítások választhatók: előbb megjelenik a változások listája, a meglévő beállítási fájl pedig másolatként mentésre kerül.

NVDA-val: a bővítmény nem működhet együtt más Total Commander-bővítményekkel. Telepítés előtt tiltsa le vagy távolítsa el őket.

## Nyelv

Amit a képernyőolvasó a Total Commanderből felolvas, az a Total Commander nyelvét követi. A szkriptek és a bővítmény saját üzenetei 21 nyelven léteznek: a Total Commanderrel érkező 19-en, valamint horvátul és szerbül.

- JAWS-szal: az üzenetek nyelvét a Quick Settingsben (Insert+V) választja ki.
- NVDA-val: az üzenetek az NVDA nyelvét követik.

## Súgó

- JAWS-szal: az Insert+F1 az aktuális helyhez ad súgót, az Insert+H a szkriptek billentyűinek listáját, az Insert+F1 kétszer gyorsan lenyomva pedig megnyitja a teljes kézikönyvet.
- NVDA-val: a bővítmény súgója a bővítménykezelőben van, a billentyűk pedig az NVDA Beállítások, Beviteli parancsok, Total Commander kategória alatt módosíthatók.

A teljes kézikönyv: [manual-hu.md](manual-hu.md).

## Írjon nekünk

A Total Commander bővítőmoduljainak párbeszédablakai többnyire szokásos Windows-ablakok, amelyeket a képernyőolvasó magától olvas. Ha a Total Commander vagy egy bővítőmodul olyan részére bukkan, amely nem olvasható, [írjon nekünk](mailto:support@nemoviz.org).

## Szerzők és licenc

Tervezés és projekt: Nemoguća vizija. Programozás: Claude (Anthropic).

JAWS-szkriptek: MIT-licenc. NVDA-bővítmény: GPL-2.0-licenc.
