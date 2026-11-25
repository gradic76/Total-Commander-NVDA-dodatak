# Total Commander NVDA dodatak

NVDA dodatak koji olakšava rad u Total Commanderu (64-bitni i 32-bitni TC, bilo koji jezik sučelja). Sestrinski projekt Total Commander JAWS skripti, s istim tipkama gdje god je to moguće.

Dizajn i projekt: Nemoguća vizija; Kodiranje: Claude (Anthropic). Licenca: GPL-2.0 (LICENSE.txt).

Stanje: razvoj, verzija 0.1.0, faza 1 (ploča). Nije objavljeno.

## Što radi

Ploča s datotekama:

- Strelice čitaju samo ime stavke, a mape bez oznake <DIR>. Ostali stupci su na Alt+broj.
- ".." kaže i kamo vodi, npr. ".. proba".
- Položaj se broji bez "..", npr. "3 od 5". Čuje se ako je u NVDA-u uključeno izgovaranje položaja objekta.
- Označena stavka: NVDA kaže "odabrano".
- Ulazak u drugu mapu (Enter, Backspace): najprije nova putanja, pa stavka. Ulazak u ploču (Tab, povratak iz dijaloga): samo ploča i stavka, jednom.

Tipke (NVDA; u zagradi JAWS skripta):

- Alt+1 do Alt+9: stupci iza imena, s naslovom iz zaglavlja TC-a, npr. "Veličina: 99". Dvaput brzo: svi stupci u preglednom prozoru. (Isto u JAWS-u.)
- NVDA+strelica gore (laptop: NVDA+L): cijeli redak i položaj. (JAWS: Insert+strelica gore.)
- NVDA+End (laptop: NVDA+Shift+End): statusni redak aktivne ploče. U dijalozima i drugim prozorima NVDA-ova vlastita naredba. (JAWS: Insert+Page Down.)
- Alt+Shift+P: putanja aktivne ploče; dvaput brzo kopira je u međuspremnik. (Isto u JAWS-u.)
- Alt+Shift+A: koja je ploča aktivna, s TC-ovim imenom ploče. (Isto u JAWS-u.)

Sve tipke mogu se promijeniti u NVDA-u: Postavke, Ulazne geste, kategorija Total Commander.

## Poznato

- Ovaj dodatak ne može raditi istovremeno s dodatkom extendedTotalCMD: oba zamjenjuju NVDA-ov modul za Total Commander. Prije instalacije onemogućite extendedTotalCMD.
- Insert je u NVDA-u zadano NVDA tipka, pa TC-ova naredba Insert (označi i pomakni) ne radi. Do rješenja koristite razmaknicu. Rješenje je planirano (faza 5).
- Kad TC radi s administratorskim pravima, dodatak vjerojatno treba instalirani NVDA, jer se povišenom programu poruke smiju slati samo iz povlaštenog procesa. Još nije provjereno.

## Razvoj

- docs\zadaci.md: stanje i sljedeći koraci; docs\stanje.md: mjerenja; docs\koncepcija.md: koncepcija.
- tools\deploy.ps1: razvojna instalacija u Claudeovu radnu kopiju NVDA-a, s -Author i u autorov NVDA.
- tools\msgfmt.ps1: prijevodi .po u .mo.
- tools\sandbox-tc.ps1: mjerenje govora u Windows Sandboxu (koraci u tests).
- Hrvatski je izvorni jezik tekstova; u kodu su poruke na engleskom (gettext), a hrvatski je u addon\locale\hr.
