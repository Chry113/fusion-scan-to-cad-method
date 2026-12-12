# Passaggi ricavati da video di reverse engineering in Fusion

Questi passaggi vengono da trascrizioni e descrizioni di video guardati in un browser. **Nessuno è stato ancora provato in questo metodo**: restano qui finché non vengono verificati su un pezzo reale, e solo allora si spostano in `SKILL.md`.

I tre video sono adatti a pezzi **meccanici** (piani, cilindri, fori, smussi). Il metodo di `SKILL.md` resta il riferimento per le superfici libere e rumorose.

Un quarto video, sulle **superfici libere** (plancia di un'auto), è riassunto nella sezione 6. Un quinto (supporto manometri, schizzi e Forms) è nella sezione 7. Un sesto (una superficie unica poi ritagliata) è nella sezione 8.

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

## 6. Superfici libere da scansione: video sulla plancia WRX (non ancora provato)
Video: [Reverse Engineer Car Parts for 3D Printing | WRX Dash Pod](https://www.youtube.com/watch?v=rX7RmWEzP_w), canale Learn Everything About Design, circa 56 minuti. Ricavato dalla trascrizione automatica completa e da alcuni fotogrammi.

Idea: la scansione è solo un riferimento. Si costruiscono poche superfici pulite, più grandi del necessario, e poi si tagliano tra loro.

1. **Preparazione (2:25-3:30).** Portare la scansione vicino all'origine e renderla non selezionabile. Se il pezzo non è simmetrico, non forzare la simmetria.
2. **Profili (5:00-8:40).** Sezioni della mesh ricalcate a mano con spline, poi sweep. Per le forme complesse l'autore non usa l'adattamento automatico delle curve.
3. **Superfici a zone (8:50-15:00).** Con Forms, una patch per ogni zona separata da uno spigolo netto (frontale, fianco, retro), con aggancio agli oggetti (object snap).
4. **Poche facce (circa 9:55).** Aggiungere un bordo solo dove la superficie non segue il pezzo.
5. **Aggancio alla mesh (17:50-19:10).** Prima di usare *Pull* portare i punti all'esterno della scansione, altrimenti possono agganciarsi al lato sbagliato.
6. **Bordi (13:50-23:20).** Non inseguire il contorno: estendere le superfici oltre il bordo, tagliarle con una superficie utensile e cucirle. In Fusion il taglio si fa una superficie alla volta.
7. **Loft (32:00-36:40).** Usare profili con angoli arrotondati e, se serve, dividerli sul piano di mezzo. Le guide (*rails*) possono torcere la superficie.
8. **Finitura (37:00-43:00).** Raccordi a lunghezza di corda, che mantengono larghezza uniforme anche se cambia l'angolo tra le facce, poi *Thicken* (3 mm nel video).

**Limite dichiarato dall'autore:** in Fusion la vicinanza alla scansione si giudica a occhio. Nel programma dedicato QuickSurface (dal minuto 44) c'è un'analisi a colori e l'autore ottiene un risultato più preciso in meno di 10 minuti. L'autore è affiliato a QuickSurface. La versione personale esclude l'uso commerciale ed esporta solo STL.

## 7. Video sul supporto manometri Lexus (non ancora provato)
Video: [How to Reverse Engineer a 3D scan for Dummies!](https://www.youtube.com/watch?v=tENMBrT9yfQ), Rookie Engineering ep. 14 (Siraj Meera). Ricavato dalla trascrizione completa e da pochi fotogrammi. L'autore dichiara di stare ancora imparando: vale come esempio di flusso.

1. **Scala (1:22-2:10).** Confrontare una quota della mesh con la stessa quota presa sul pezzo vero. Nel video la mesh risulta 25,4 volte più grande: dai numeri è un errore di unità (STL in millimetri importato in pollici, deduzione nostra), evitabile scegliendo **mm** in *Inserisci mesh*.
2. **Allineamento (3:20-6:40).** Design ibrido, mesh trasformata in componente, *Unground* e componente attivo. Piano su tre punti nella zona più piatta, cerchio con due linee perpendicolari, poi vincoli sull'origine.
3. **Piani di riferimento (8:50-11:20).** Piani su tre punti e piani offset sui bordi importanti.
4. **Forms (11:25-17:00).** Patch 3x3 con simmetria, poi *Clear symmetry* e unione delle patch (*Merge edges*) con lo stesso numero di bordi per lato. Poi spessore.
5. **Fori e innesti (da 17:50).** Schizzi ed estrusioni normali. Indicazione dell'autore (27:39): tenere gli schizzi semplici.
6. **Tolleranze (37:00-46:40).** Misurare tre volte e fare stampe di prova. Per manometri da 2,05 pollici: foro 2,085 largo, foro 2,055 (circa 0,13 mm in più sul diametro) stretto. Valori validi per la sua stampante e il suo ABS.

## 8. Video "una superficie e poi il ritaglio" (non ancora provato)

**Aggiornamento:** l'idea "una superficie e poi il ritaglio" e' stata poi provata sul copristrumentazione, con un calcolo della superficie diverso da quello del video (vedi `SKILL.md`, sezione 2 bis). I passaggi specifici del video restano non provati.
Video: [Fusion 360 Reverse Engineering: Mesh to Parametric Solid Model](https://www.youtube.com/watch?v=c_whgpIRgEQ), canale Vector 3D Design, 37 minuti. Non ha spiegazioni a voce: ricavato solo da pochi fotogrammi, i passaggi intermedi possono mancare.

1. **Profilo di lato (circa 1:10).** Nella vista frontale, una spline lunga con pochi punti segue la curva del pezzo.
2. **Superficie unica (circa 3:20).** Con Forms, una sola superficie segue il profilo e copre tutta la larghezza.
3. **Aggiustamento (7:00-15:40).** Superficie divisa in una griglia di facce; vertici e bordi spostati fino ad aderire alla scansione.
4. **Contorno e aperture (circa 22:30).** Schizzo disegnato guardando il pezzo dall'alto.
5. **Taglio (circa 29:10).** Schizzi estrusi come superfici per ritagliare contorno e aperture.
6. **Risultato (circa 37:00).** Telaio con spessore e bordi arrotondati (il passaggio dello spessore non è stato visto).

## Cosa non è stato letto
Il video 2 dura 1 ora e 7 minuti: ho letto la trascrizione fino a circa 1:04:48. Il resto (rifiniture finali ed esportazione) non l'ho letto. Gli altri video della playlist di Making for Motorsport e le altre proposte della colonna laterale di YouTube non li ho guardati.
