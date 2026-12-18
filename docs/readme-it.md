# Blind Commander by Nemoviz

Script per JAWS e componente aggiuntivo per NVDA per Total Commander.

## Che cos'è

Script per JAWS e un componente aggiuntivo per NVDA che rendono Total Commander pienamente utilizzabile con uno screen reader. Funzionano con Total Commander in qualunque lingua dell'interfaccia e con le sue impostazioni di fabbrica. Non cambiano le impostazioni di Total Commander.

Gli script e il componente funzionano allo stesso modo e usano gli stessi tasti. Dove i tasti differiscono, il manuale li indica separatamente per ogni screen reader.

## Che cosa porta

- Pannelli dei file: le frecce leggono solo il nome dell'elemento, gli altri dati sono su Alt+1 fino ad Alt+9. La selezione si sente sempre.
- Schede delle cartelle, elenco delle schede e cronologia delle cartelle: sapete sempre su quale scheda siete e dove.
- Finestre di dialogo di Total Commander: domande e conferme si sentono appena si aprono, e un'intera finestra si legge con una sola scorciatoia.
- Copia, spostamento ed eliminazione: avanzamento su richiesta e ogni 25 secondi, senza percentuali continue.
- Lister (F3): modalità di visualizzazione, ricerca e posizione nel file.
- Confronto per contenuto, sincronizzazione delle cartelle e rinomina multipla: leggibili, e ognuno con una revisione del risultato completo in una finestra virtuale (Alt+Maiusc+V).
- I controlli senza nome hanno ora i loro nomi originali, con poche eccezioni.

## Che cosa serve

- Total Commander 11, a 64 bit. Gli script e il componente sono stati fatti su di esso; le versioni precedenti a vostro rischio.
- Con JAWS: JAWS 2025 o successivo.
- Con NVDA: NVDA 2026.1 o successivo, le versioni precedenti a vostro rischio. Il componente funziona anche con Total Commander a 32 bit.

## Installazione

Il programma di installazione offre tre caselle: JAWS, NVDA e le impostazioni consigliate di Total Commander, e installa una, due o tutte. Per JAWS trova le versioni installate di JAWS 2025 e successive e vi colloca gli script. Per NVDA consegna il componente a NVDA, che lo installa nel modo consueto. Le impostazioni consigliate sono facoltative: prima viene mostrato l'elenco delle modifiche, e il file di impostazioni esistente viene salvato in copia.

Con NVDA: il componente non può funzionare insieme ad altri componenti per Total Commander. Disattivateli o rimuoveteli prima dell'installazione.

## Lingua

Ciò che lo screen reader dice e che viene da Total Commander segue la lingua di Total Commander. I messaggi propri degli script e del componente esistono in 21 lingue: le 19 fornite con Total Commander, più il croato e il serbo.

- Con JAWS: scegliete la lingua dei messaggi in Quick Settings (Insert+V).
- Con NVDA: i messaggi seguono la lingua di NVDA.

## Aiuto

- Con JAWS: Insert+F1 dà l'aiuto per il punto in cui siete, Insert+H l'elenco dei tasti degli script, e Insert+F1 premuto due volte rapidamente apre il manuale completo.
- Con NVDA: l'aiuto del componente è nel gestore dei componenti aggiuntivi, e i tasti si cambiano in NVDA in Preferenze, Tasti e gesti di immissione, categoria Total Commander.

Il manuale completo: [manual-it.md](manual-it.md).

## Scriveteci

Le finestre di dialogo dei plugin di Total Commander sono per lo più normali finestre di Windows, che lo screen reader legge da solo. Se trovate una parte di Total Commander o di un plugin che non viene letta, [scriveteci](mailto:support@nemoviz.org).

## Autori e licenza

Design e progetto: Nemoguća vizija. Programmazione: Claude (Anthropic).

Script per JAWS: licenza MIT. Componente per NVDA: licenza GPL-2.0.
