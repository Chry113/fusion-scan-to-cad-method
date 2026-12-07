# Caso reale: copristrumentazione moto da scansione

Pezzo interno di una moto d'epoca, scansione STL rumorosa, un lato riparato con colla a caldo. Obiettivo: modello liscio, due lati coerenti, due alette forate identiche, base piana per stampa in PA6-CF.

## Sequenza che ha funzionato
1. Forms (T-spline) per la superficie, spessore con Thicken a 3 mm, un solo solido.
2. Bordo superiore unico e liscio, calcolato su fasce angolari di 0.5 gradi con filtri.
3. Aletta disegnata a mano su un lato, specchiata sul lato opposto con `mirrorFeatures` su un piano di simmetria.
4. Parete del lato riparato resa uguale a quella del lato buono con uno schizzo a spline del profilo e estrusioni di taglio (soluzione dell'utente: le due pareti risultano quasi identiche, senza gradini).
5. Base resa piana con un taglio orizzontale a 0.4 mm: prima il bordo inferiore era inclinato di circa 0.3 mm e le punte scendevano a -0.12 mm, quindi lo slicer sollevava il pezzo e il primo strato era irregolare.

## Cosa e' fallito
- Sostituzione del settore di parete con copia specchiata (tagli radiali): scarto di raggio 0.3-1 mm = gradino e linea visibile, rifiutato dall'utente piu' volte.
- Unione senza taglio netto: scalini minori sul lato interno.
- Estrusione automatica di una spline in una sola direzione sulla parete curva: bordo a blocchi, rifiutato.
- Ciclo di sonde `pointContainment`: blocca Fusion.

## Dati utili (specifici del pezzo)
- Differenza raggio tra i due lati: 0.5-1 mm vicino al fondo, quasi zero in alto.
- Quote del bordo nella discesa verso la punta: lato buono piu' alto di 4-6 mm del lato riparato prima della correzione.
- Un bordo inferiore inclinato anche di 0.3 mm basta a far appoggiare il pezzo su una linea.

## Lezione
Quando due lati non sono davvero simmetrici, non sostituire le superfici: modifica solo il profilo del bordo e mantieni la superficie della parete. Poi controlla con numeri e con una vista dall'alto prima di dire che e' finito.
