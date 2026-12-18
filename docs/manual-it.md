# Blind Commander by Nemoviz

Componente aggiuntivo per JAWS e NVDA.

## Prima di iniziare

Questo manuale descrive solo ciò che gli script e il componente aggiuntivo cambiano o aggiungono. Tutto il resto in Total Commander funziona come descritto nella sua guida, e il vostro screen reader lo legge da solo.

Nomi e testi che vengono da Total Commander (nomi dei pannelli, titoli delle colonne, nomi delle visualizzazioni) sono pronunciati nella lingua di Total Commander. Gli esempi di questo manuale vengono dal Total Commander in italiano.

## Aiuto nel programma

- Se usate JAWS: Insert+F1 dà l'aiuto per il punto in cui vi trovate (pannello, Lister, confronto, sincronizzazione, elenco delle schede). Insert+H dà l'elenco dei tasti degli script, e Insert+F1 premuto due volte rapidamente apre il manuale completo. Insert+Q dice la versione degli script.
- Se usate NVDA: l'aiuto del componente si apre dal gestore dei componenti aggiuntivi. Tutti i tasti del componente si possono cambiare in Preferenze, Tasti e gesti di immissione, categoria Total Commander.

## Introduzione e nozioni di base

Total Commander, che fino al 2002 si chiamava Windows Commander, è nato come versione per Windows di Norton Commander per DOS. Norton Commander era un'interfaccia DOS che facilitava il lavoro dalla riga di comando, e ai tempi del DOS, e persino dei primi Windows 3.x, c'era a malapena un computer senza. Con Windows 95 e le versioni successive perse il suo senso, perché aveva certi limiti. Symantec fece Norton Commander 95, ma era molto lento e pesante e non ebbe successo. Nel frattempo Christian Ghisler, programmatore svizzero, nel 1993 iniziò a sviluppare Windows Commander, che più tardi rinominò Total Commander per via della parola "Windows" nel nome. Nell'uso si è dimostrato migliore e più capace, gli utenti lo hanno adottato, e viene sviluppato ancora oggi. Per saperne di più: www.ghisler.com.

Il principio di base è avere due pannelli aperti insieme, sinistro e destro. Ognuno mostra una cartella del vostro disco, per esempio C:\Windows e D:\Documenti. Con le scorciatoie da tastiera potete fare tutta una serie di operazioni su file e cartelle tra i due pannelli. Oltre alle operazioni comuni, potete comprimere, cioè archiviare, e decomprimere i formati più diffusi come .zip, .rar e .7z, senza avere installati quei programmi, perché Commander li gestisce da sé.

In più offre uno strumento di rinomina multipla molto potente, la sincronizzazione delle cartelle, il confronto dei file per contenuto, un client FTP, l'accesso alla rete e altro ancora. Infine, in Total Commander potete creare un vostro menu Start, interamente come lo volete, così da non aver affatto bisogno del menu Start di Windows.

Sul sito ufficiale trovate anche molti plugin che ne ampliano le funzioni, ma questo lo lasciamo a voi.

### Le azioni più comuni e le loro scorciatoie

- Tab: passare da un pannello all'altro
- Alt+F1 e Alt+F2: cambiare unità nel pannello sinistro o destro
- F5: copiare
- F6: spostare
- F7: nuova cartella
- F8 o Canc: eliminare
- Maiusc+F5: copiare un file o una cartella nello stesso posto, con un nuovo nome
- Maiusc+F6: rinominare
- Alt+F5: creare un archivio
- Alt+F6: decomprimere un archivio
- F2: aggiornare il pannello
- F3: visualizzare (Lister)
- F4: modificare (file di testo, nel Blocco note per impostazione predefinita)

Total Commander copre quasi tutte le sue funzioni con scorciatoie da tastiera, e le trovate tutte nella sua guida ufficiale. L'elenco sopra è il minimo per orientarvi se iniziate ora con Total Commander.

Il grosso del lavoro di questi script per JAWS e di questo componente per NVDA consiste nel far sì che tutto ciò che riguarda i pannelli, tutte le finestre di dialogo e le finestre aggiuntive siano letti correttamente e che tutte le loro informazioni siano disponibili, perché sappiate cosa state facendo. Poiché Commander ha davvero un'ottima copertura di scorciatoie, gli script ne aggiungono poche: solo ciò che andava aggiunto oltre a Commander e ai comandi abituali dello screen reader.

Maggiori dettagli qui sotto.

## Pannelli dei file

### Spostarsi

- Freccia su e Freccia giù scorrono file e cartelle.
- L'elemento ".." riporta alla cartella superiore, e sentite anche dove porta, per esempio ".. Documenti".
- F2 e Ctrl+R aggiornano il pannello, con un breve suono.

### Passare da un pannello all'altro

Total Commander è diviso in un pannello sinistro e uno destro, tra cui si passa con Tab. Al passaggio viene annunciato il pannello (sinistro o destro), e se il pannello ha più schede aperte, anche il numero della scheda attiva, poi l'elemento su cui siete.

### Selezione

In Total Commander si seleziona tradizionalmente con il tasto Insert. Poiché Insert è per impostazione predefinita il tasto dello screen reader, la cosa era un po' scomoda. Per fortuna Total Commander permette di selezionare anche con la barra spaziatrice, e questo ha risolto il problema.

Quando premete la barra spaziatrice su un elemento, sentite "selezionato", e premendola di nuovo sullo stesso elemento "non selezionato". Per selezionare più elementi basta scorrere l'elenco con le frecce e selezionare strada facendo con la barra spaziatrice ciò che vi serve. A differenza di Esplora file di Windows, non dovete tenere premuto Ctrl.

Nota: la barra spaziatrice su una cartella ne calcola la dimensione e la mostra al posto di &lt;DIR&gt; nella colonna della dimensione nella visualizzazione Elenco completo. Con cartelle grandi può richiedere tempo; potete disattivarlo nel menu Impostazioni, Impostazioni programma, pagina Operazioni.

Il tasto Insert non ha perso del tutto la sua funzione: premuto due volte rapidamente seleziona ancora, ma si comporta un po' diversamente dalla barra spaziatrice. Dopo la selezione, Insert passa automaticamente all'elemento successivo, e sentite per esempio "Documento 1.docx selezionato, Documento 2.docx". Selezionare una cartella con Insert non ne calcola la dimensione.

Le differenze tra i due tasti sono piccole, e qualunque scegliate non sbaglierete. Insert è comodo per selezionare più file di seguito, perché scende da solo. La barra spaziatrice ha il vantaggio di premerla una volta sola e di dare più facilmente la dimensione di una cartella. È solo questione di abitudine.

### Colonne e dettagli

- Alt+1 fino ad Alt+9: le colonne dopo il nome, con il titolo dell'intestazione, per esempio "Dimensione: 99". Le colonne seguono il loro ordine in Total Commander, quindi funzionano in ogni visualizzazione e con le vostre colonne personalizzate. Nella visualizzazione Elenco completo: Alt+1 dimensione, Alt+2 data e ora, Alt+3 attributi. Una colonna che non esiste: "Non disponibile". Premuto due volte rapidamente: tutti i dati delle colonne dell'elemento in una finestra di consultazione.
- La riga intera dell'elemento con la posizione: il tasto dello screen reader e Freccia su (Insert+Freccia su). Se usate NVDA con lo schema di tastiera per portatili: NVDA+L.
- La riga di stato del pannello attivo (numero e dimensione degli elementi selezionati): con JAWS, Insert+Pagina giù; con NVDA, NVDA+Fine (nello schema per portatili NVDA+Maiusc+Fine). Con NVDA: Fine è il tasto del blocco delle frecce, non Fine del tastierino numerico, perché il tasto NVDA con il Fine numerico è un comando proprio di NVDA.
- La riga di stato e lo spazio libero dell'altro pannello, per esempio per controllare la destinazione prima di copiare: con JAWS, Maiusc+Insert+Pagina giù; con NVDA, NVDA+Maiusc+Fine. Con NVDA nello schema per portatili questo comando non ha un tasto predefinito, perché lì NVDA+Maiusc+Fine è la riga di stato; assegnatene uno vostro in Preferenze, Tasti e gesti di immissione, categoria Total Commander.
- Alt+Maiusc+P: il pannello attivo e il suo percorso, per esempio "Pannello sinistro, c:\Documenti". Premuto due volte rapidamente, il percorso viene copiato negli appunti.

### Visualizzazioni e ordinamento

In Total Commander potete mostrare e ordinare file e cartelle in molti modi. Tutte le possibilità e le loro scorciatoie sono nel menu Visualizza. Gli script e il componente si occupano solo che ogni scelta sia pronunciata bene, con i nomi di Commander.

### Struttura delle cartelle

Ctrl+F8 mostra la struttura delle cartelle nel pannello attivo. Vi muovete con le frecce: Freccia destra apre un ramo chiuso e Freccia sinistra chiude uno aperto, come in ogni classica vista ad albero.

Alt+F10 apre una finestra separata con la struttura delle cartelle. Qui tutti i rami sono aperti subito e non si chiudono; con le frecce sentite il nome della cartella e il livello.

## Schede delle cartelle

Dalla versione 6.0 (2003) Total Commander ha anche le schede nei suoi pannelli, come quelle che conoscete da anni nei browser web e in altri programmi. Questo amplia molto le possibilità: non siete più limitati a due cartelle, sinistra e destra, ma potete averne aperte in schede quasi quante volete, il che è molto pratico per un lavoro più intenso.

Oltre a tutti i comandi di Commander per le schede, con gli script o il componente potete usare queste scorciatoie:

- Ctrl+1 fino a Ctrl+9: passare alla scheda con quel numero. Premuto due volte rapidamente: sentite anche il suo percorso. Se premete Ctrl+4 e avete solo tre schede aperte, sentite "Non disponibile".
- Ctrl+Tab, Ctrl+Maiusc+Tab: scheda successiva e precedente, in giro.
- Alt+Maiusc+T: la scheda aperta, per esempio "Scheda 2 di 3", e il suo percorso. Premuto due volte rapidamente: il menu delle schede, che Total Commander altrimenti apre solo con il tasto destro del mouse.

Le schede bloccate si riconoscono dal segno * nel nome, quindi non disattivate questa opzione nelle impostazioni (Schede).

Tutte le azioni con le schede (apertura, chiusura, cambio) vengono annunciate.

### Elenco delle schede e cronologia delle cartelle

Ctrl+Maiusc+A apre l'elenco delle schede, e Alt+Freccia giù la cronologia delle cartelle. All'apertura sentite "Schede" o "Cronologia cartelle". Le frecce leggono l'elemento, anche quando è uguale al precedente. Invio apre l'elemento ed Esc chiude l'elenco.

- Elenco delle schede: l'elemento e la sua posizione nella sua parte, per esempio "Documenti, 2 di 4". Entrando nelle schede chiuse sentite la dicitura di Total Commander "Schede recentemente eliminate", e tornando indietro "Schede".
- Cronologia delle cartelle: la parte superiore contiene le cartelle più visitate, con il numero di visite. Quella inferiore le recenti. Passando da una parte all'altra sentite "Più visitate" o "Recenti". La posizione non viene detta, perché la cronologia è più lunga della finestra.

Pagina su e Pagina giù saltano tra i gruppi di questi elenchi.

## Piccoli controlli

### Ricerca rapida

La ricerca rapida, simile al salto per prima lettera in Esplora file di Windows, parte appena iniziate a digitare il nome dell'elemento cercato. A differenza di Esplora file, dove avete poco tempo, qui si apre un campo di immissione e non dovete affrettarvi. Più caratteri digitate, meno elementi restano nel pannello. Esc chiude il campo di ricerca, e Freccia su e Freccia giù scelgono un risultato. Uscite dall'elenco dei risultati con l'elemento "..", con Backspace o con Alt+Freccia sinistra.

### Riga di comando

Total Commander ha una propria riga di comando, così non dovete aprire continuamente il Prompt dei comandi di Windows o PowerShell. Ci arrivate con Freccia sinistra o destra e vi digitate o incollate comandi.

Alt+F8: la cronologia della riga di comando.

Entrando in Total Commander e tornando da una finestra di dialogo sentite solo "Total Commander", non l'intero titolo con il nome utente e il titolare della licenza. Il comando abituale del vostro screen reader per il titolo della finestra dà sempre il titolo completo.

## Finestre di dialogo

Grazie agli script e al componente, tutte le finestre di dialogo (copia, compressione, trasferimento FTP e altre) vengono lette correttamente. Leggete un'intera finestra di dialogo con Insert+B, e il riepilogo dell'avanzamento di una copia con Insert+Pagina giù in JAWS o NVDA+Fine in NVDA.

Durante la copia, lo spostamento o l'eliminazione, lo screen reader dice da solo ogni 25 secondi il file corrente e la percentuale totale.

## Lister (F3)

- Tutti i comandi e i risultati vengono pronunciati.
- Per leggere i file di testo con le frecce, il cursore di testo deve essere attivo (F6 lo attiva e disattiva).
- La posizione nel file: Insert+Pagina giù in JAWS, NVDA+Fine in NVDA.
- Più e meno ingrandiscono o rimpiccioliscono il carattere, con annuncio e suono; Ctrl+0 ripristina la dimensione salvata.

## Guide rapide

### Rinomina multipla

1. Nel pannello, selezionate i file da rinominare.
2. Ctrl+M apre lo Strumento multi rinomina.
3. Nel campo "Maschera rinomina: nome file" digitate la nuova forma del nome. [N] è il nome vecchio e [C] un contatore; per esempio "Vacanze [C]" dà Vacanze 1, Vacanze 2 e così via.
4. Se serve, digitate nei campi "Trova" e "Sostituisci con" ciò che va sostituito nei nomi.
5. Alt+Maiusc+V apre una revisione di tutti i nomi vecchi e nuovi. Controllateli e tornate con Esc.
6. Andate con Tab al pulsante Inizia! e premete Invio.
7. Se il risultato non vi soddisfa, il pulsante Annulla ripristina i nomi precedenti.

### Sincronizzare le cartelle

1. Aprite una cartella nel pannello sinistro e un'altra nel destro.
2. Nel menu Comandi, scegliete Sincronizza cartella.
3. Se volete, selezionate Sottocartella, per contenuto o Asimmetrico.
4. Premete il pulsante Confronta.
5. Scorrete i risultati con le frecce. Per ogni file sentite cosa gli succederà, e la barra spaziatrice cambia l'azione.
6. Alt+Maiusc+V apre una revisione: cosa verrà copiato, eliminato o saltato, con i numeri.
7. Il pulsante Sincronizza apre una finestra con le direzioni di copia; confermandola inizia la sincronizzazione.

### Confrontare il contenuto dei file

1. Mettete il cursore su un file nel pannello sinistro e sull'altro nel destro, oppure selezionate due file nello stesso pannello.
2. Nel menu File, scegliete Confronta per contenuto.
3. Sentite entrambi i file e il numero di differenze.
4. I pulsanti Differenza successiva e Differenza precedente portano da una differenza all'altra. Con NVDA: sentite la riga del file sinistro, poi del destro. Con JAWS: le righe si sentono solo in modalità Modifica, e fuori da essa solo la riga di stato, perché lì non si può sapere quale sia la differenza corrente.
5. Alt+Maiusc+V apre una revisione di tutte le differenze, con entrambe le righe e ciò che differisce nella riga.
6. Per copiare righe da un lato all'altro, attivate Modifica, andate alla riga e copiatela con "Copia ->" o "Copia <-". Le modifiche vengono salvate alla chiusura della finestra.

## Informazioni sul sistema (menu Comandi)

- Con JAWS: Insert+B legge la finestra, e la virtualizzazione della finestra di JAWS (Insert+Alt+W) mostra tutti i dati.
- Con NVDA: i dati della scheda scelta vengono letti all'apertura e a ogni cambio di scheda, riga per riga, e Alt+Maiusc+V li mostra in una finestra virtuale.

## Limiti noti

Creare e modificare colonne personalizzate non è ancora possibile, perché il tasto Tab non raggiunge alcuni campi di quella finestra. Cercheremo di risolverlo in una versione successiva.
