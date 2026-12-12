---
name: fusion-scan-to-cad
description: Linea guida per ricostruire in Fusion 360 un pezzo (auto, moto) da una scansione STL, con superfici lisce, pareti coerenti tra i due lati, alette specchiate e base piana per la stampa 3D. Da seguire in automatico in ogni progetto di reverse engineering.
---

# Scansione -> CAD pulito in Fusion 360 (linea guida)

Nata dal progetto reale di un copristrumentazione moto (scansione rumorosa, riparazioni con colla a caldo, due lati quasi simmetrici). Ogni regola qui sotto e' stata provata; le cose che hanno fallito sono nella sezione "Cosa NON fare".

## 0. Prima di iniziare (sempre)
1. Cerca un metodo gia' esistente: GitHub (librerie, script, skill) e video YouTube sul reverse engineering di pezzi con Fusion (Forms, superfici da mesh). Non inventare un metodo se ne esiste uno. Per pezzi meccanici (piani, cilindri, fori) vedi anche `docs/passaggi-dai-video.md`: tecniche viste in video, non ancora provate qui.
2. Chiedi TUTTE le misure e le informazioni che ti servono in un unico messaggio, non a piu' riprese.
3. Non sovrascrivere mai un file: ogni passo importante e' una nuova versione (`..._v1`, `..._v2`, ...), con STL esportato.
4. Cambia solo cio' che e' stato chiesto. Il resto della forma non si tocca.
5. Le osservazioni dell'utente sul pezzo fisico hanno la precedenza sulle tue deduzioni.

## 1. Leggere la scansione
- Misura sui nodi della mesh (tassellazione con `surfaceTolerance` 0.01), non a occhio.
- Distingui difetti di scansione (rumore, deformazioni, colla, riparazioni) da caratteristiche reali del pezzo. Se un lato e' stato riparato, l'altro lato e' il riferimento: chiedilo all'utente.
- Se il bordo e' gia' entro circa 0.5 mm dalla scansione, lascialo stare.
- Usa coordinate polari attorno a un centro scelto (per pezzi ad arco): angolo, raggio, quota. Confronta i due lati specchiando l'angolo.

## 2. Superficie liscia (Forms / T-spline)
- Costruisci la superficie con Forms, non copiando la mesh: la superficie non deve seguire il rumore.
- Bordo superiore: massimo della quota per fasce di 0.5 gradi, filtro mediano, poi gaussiana (sigma maggiore sui tratti piatti, minore su tratti ripidi), mai sopra il massimo reale piu' 0.5 mm.
- Il bordo deve essere un'unica superficie continua, senza cuciture.
- Spessore con Thicken sulla superficie; corpo finale = un solo solido.

## 2 bis. Alternativa per una parete sottile: una superficie unica adattata alla scansione
Provata sul copristrumentazione (parete a C, 3 mm), dal metodo "una superficie e poi il ritaglio" visto in video; il calcolo della superficie e' scritto a parte (`scripts/superficie_unica/`).
1. Traccia una linea guida che segue la parete vista dall'alto. Tieni solo i nodi della faccia interna (quella che appoggia sul veicolo).
2. Adatta ai nodi una B-spline bicubica (parametri: posizione lungo la guida e quota), ricalcolando a ogni giro la posizione di ogni punto sulla superficie. Senza questo ricalcolo gli angoli svasati sbagliavano di molti millimetri.
3. Controlla il residuo anche nelle zone sporgenti: un filtro troppo stretto le scarta senza avvisare.
4. Ritaglia il bordo con una curva spline, non con tratti dritti (restano spigoli visibili).
5. Spessore verso l'esterno, base piana, raccordo sulle punte.
6. Le linguette con i fori restano fuori: vanno modellate a parte.

## 3. Rendere uguale una parete a quella del lato opposto (SENZA gradini)
Metodo che ha funzionato (sketch a spline + estrusione):
1. Scegli il lato di riferimento. Misura la differenza tra i due lati prima di intervenire.
2. Crea uno schizzo su un piano verticale perpendicolare alla direzione della parete.
3. Disegna il profilo del bordo del lato di riferimento con spline (proiezione/intersezione del corpo di riferimento), chiuso da linee.
4. Estrudi il profilo attraverso la parete (estrusione simmetrica o di lunghezza sufficiente) e usalo come utensile: taglio dove il bordo e' troppo alto, intersezione con una copia del guscio dove manca materiale.
5. Mantieni la superficie della parete del lato da modificare: cambia solo il profilo del bordo, cosi' non nascono scarti di raggio.
6. Verifica: quota del bordo ogni 1 mm lungo la parete sui due lati (scarto accettabile intorno a 0.5 mm) e una vista dall'alto vicino al raccordo.

## 4. Elementi specchiati (alette, linguette)
- Crea un piano di simmetria con offset dal piano di origine (e' l'unico piano che l'API ti fa creare in modo affidabile).
- Specchia le feature dell'elemento, non il corpo: `mirrorFeatures` sull'elenco delle feature dell'elemento (estrusioni e raccordi), poi controlla il bounding box e il volume.
- Ricorda che una parete su cui poggia l'elemento deve essere gia' uguale sui due lati (punto 3), altrimenti lo specchio crea scalini.

## 5. Base piana per la stampa
- Misura la quota minima del bordo inferiore ogni 5 gradi. Un bordo non planare (anche 0.1-0.4 mm) fa appoggiare il pezzo solo su una linea e lo slicer lo solleva.
- Taglia con un piano orizzontale a una quota maggiore del punto piu' alto del bordo inferiore (tool a scatola, taglio, `isKeepToolBodies=False`).
- Controlla: una sola faccia piana in basso, un solo solido, volume coerente.

## 6. Verifica prima di consegnare
- Numerica: quote del bordo per fasce, bounding box, volume, numero di lumps.
- Visiva: screenshot da piu' direzioni, compresa la vista dall'alto dei raccordi.
- Esporta STL (alta risoluzione) e salva una nuova versione.
- Riferisci con onesta': cosa e' stato fatto, cosa non e' stato controllato, limiti noti.

## Cosa NON fare (fallito nel progetto)
- Sostituire un settore radiale con tagli e unioni: dove i due lati differiscono di 0.3-1 mm di raggio nasce un gradino e una linea visibile.
- Sostituire la parete con la copia specchiata dell'altro lato interamente: stesso problema ai bordi della sostituzione.
- Sollevare i picchi nel filtro del bordo: distorce i fianchi.
- Loop lunghi di `pointContainment` (centinaia di chiamate): Fusion si blocca. Usa mesh, spigoli o sezioni.
- Costruire piani con `setByPlane`, punti o assi costruttivi in ambienti parametrici: `Environment is not supported`. Usa offset da piani di origine o una faccia piana come piano di schizzo.
- Lasciare il timeline marker non alla fine: le nuove feature finiscono in mezzo alla cronologia. Imposta sempre `timeline.markerPosition = timeline.count` prima di aggiungere.
- Estrarre un solo profilo da uno schizzo che contiene geometria proiettata: gli spigoli proiettati dividono il profilo. Raccogli tutti i profili che formano la regione.

## Note API Fusion verificate
Vedi `scripts/fusion_helpers.py` e `scripts/superficie_unica/`.
