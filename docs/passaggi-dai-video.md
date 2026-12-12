# Passaggi ricavati da tre video di reverse engineering in Fusion

Questi passaggi vengono da trascrizioni e descrizioni di tre video guardati in un browser. **Nessuno è stato ancora provato in questo metodo**: restano qui finché non vengono verificati su un pezzo reale, e solo allora si spostano in `SKILL.md`.

I tre video sono adatti a pezzi **meccanici** (piani, cilindri, fori, smussi). Il metodo di `SKILL.md` resta il riferimento per le superfici libere e rumorose.

## 1. Flusso per sezioni (comune ai tre video)
Idea: invece di convertire la mesh, la si usa come riferimento e si ricostruisce il pezzo con schizzi, estrusioni e tagli normali, che restano parametrici.

1. **Allinea e centra la mesh** prima di tutto (Inserisci mesh, poi centra e porta sopra il piano di lavoro).
2. **Piani di riferimento medi.** Una scansione non ha piani davvero piani. Con la mesh in modifica diretta, Costruisci → *Piano per tre punti*, scegliendo vertici della mesh: il piano deve mediare l'errore su tutta la zona. Un piano per ogni parete o faccia importante.
3. **Crea schizzo da sezione di mesh** (Mesh → Create). Il cursore sposta il piano di taglio. Scegli una quota in cui il pezzo è uniforme: dove la plastica è consumata o deformata la sezione risulta falsata.
4. **Adatta curve alla sezione di mesh** (nello schizzo → Create). Tre possibilità:
   - spline chiusa con tolleranza bassa (0,1): veloce, ma copia i difetti della scansione;
   - linee, archi e cerchi tracciati a mano: più lento, ma il disegno è pulito (scelta preferita nei video);
   - per i fori, l'opzione cerchio.
5. **Estrudi su due lati** (estrusione simmetrica o a due distanze) fino ai piani di riferimento, riaccendendo la mesh per vedere dove fermarsi. Per essere più precisi: piani di riferimento ed estrusione fino a quei piani.
6. **Pezzi successivi.** Per ogni parte nuova, nuova sezione di mesh. Selezionando uno schizzo esistente se ne ottiene uno complanare, e si può proiettare il bordo del corpo già fatto invece di ridisegnarlo. Poi estrusione con *Unisci* o *Taglia*.
7. **Raccordi grandi subito, piccoli per ultimi** (video 3). Gli smussi si misurano sulla sezione della mesh e poi si impostano con due distanze.
8. **Parametri utente** (video 2). Una quota importante (per esempio il diametro di un cilindro) diventa un parametro in Modifica parametri → Parametro utente. Cambiando il valore tutta la geometria si ricalcola.
9. **Parti sottili da togliere:** si tagliano con un'estrusione di taglio, non con il tasto Canc.
10. **Fori non catturati dallo scanner:** si fanno a stima e si dichiara che sono stime.

## 2. Verifica (video 1 e 3)
- Inserire di nuovo la mesh sopra il corpo finito e confrontare a vista: nel video 1 questo ha mostrato smussi fatti dove la mesh non li aveva.
- Il video 3 confronta il CAD con la scansione in un altro programma (analisi di deviazione, tolleranza 0,05 mm): nel suo caso scarto tra 0,25 e 0,5 mm, attribuito a un raccordo e a una tasca fatti in fretta.
- Dichiarare la deviazione, non solo "sembra uguale".

## 3. Preparazione della scansione (video 2)
- Pulire il pezzo e, se è rotto, incollarlo prima di scansionarlo.
- Scansionare due lati, ruotando il pezzo di 180 gradi, e unire le due scansioni.
- Togliere i bordi frastagliati delle zone prese solo in parte: verranno coperte dall'altro lato.
- Chiudere i fori della mesh solo se serve ristamparla così com'è, altrimenti non serve per il reverse engineering.
- Esportare in STL e orientare la mesh rispetto al sistema di riferimento prima di importarla.

## 4. Strumento alternativo del video 1 (da valutare)
Il video 1 usa le web app gratuite **Cutaway** (Slice per tagliare le sezioni, Fitting per adattare archi e linee, con vincoli di concentricità, raggio uguale e parallelismo) e un add-in gratuito che importa le sezioni in Fusion sui piani esatti in cui sono state tagliate. Secondo la descrizione, funziona anche con la licenza personale. Link nella descrizione del video: cutawayhq.com e il repository GitHub dell'add-in (indirizzo non letto per intero). Da provare prima di consigliarlo.

## 5. Limiti dichiarati dagli autori
- Il video 3: sezioni di mesh usate "circa il 90% delle volte", ma per superfici organiche (spoiler, paraurti) con Fusion c'è molta più fatica. Il video 3 confronta con programmi dedicati a pagamento.
- Con la licenza Education: uso non commerciale e al massimo 10 progetti attivi insieme (dal video 3).

## Cosa non è stato letto
Il video 2 dura 1 ora e 7 minuti: ho letto la trascrizione fino a circa 1:04:48. Il resto (rifiniture finali ed esportazione) non l'ho letto. Gli altri video della playlist di Making for Motorsport e le altre proposte della colonna laterale di YouTube non li ho guardati.
