# Fusion 360: dalla scansione STL a un CAD pulito e stampabile

Metodo e linea guida per il reverse engineering di pezzi (auto, moto) con Fusion 360, nato da un progetto reale e documentato con quello che ha funzionato e con quello che ha fallito.

Per chi fa reverse engineering di pezzi introvabili, sto costruendo un metodo che funzioni nella maggior parte dei casi, con scansione rumorosa, imperfezioni, parti mancanti,  riparazioni sul pezzo originale, stampa 3D.

## Contenuto
- `SKILL.md`: la linea guida, in forma di skill per agenti (es. Claude). Se la carichi come skill, l'agente la segue in automatico; puoi anche leggerla come checklist.
- `scripts/fusion_helpers.py`: funzioni per l'API Python di Fusion 360, tutte eseguite con successo.
- `docs/caso-copristrumentazione.md`: il caso reale, con le decisioni e gli errori.

## Idee principali
1. Superficie liscia con Forms, non copia della mesh, quindi niente pareti irregolari che seguono mesh di scarsa qualità.
2. Per rendere uguale una parete a quella opposta: schizzo a spline del profilo di riferimento + estrusione come utensile, tenendo la superficie della parete da modificare. Niente sostituzione di settori con tagli radiali (creano gradini).
3. Elementi piccoli del pezzo come alette, linguette etc specchiati con `mirrorFeatures`, dopo aver reso uguali le pareti su cui poggiano.
4. Base piana per la stampa con un taglio orizzontale.
5. Verifica numerica e visiva, versioni mai sovrascritte, onesta' sui limiti.

## Stato
Verificato su Fusion 360 con la sua API Python. I valori numerici nel caso reale sono quelli di quel pezzo, non regole generali.

## Licenza
MIT. Contributi e correzioni benvenuti.
