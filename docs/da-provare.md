# Da provare (non ancora verificato in questo metodo)

Elenco di strumenti e tecniche trovati nella documentazione ufficiale e in progetti di altri autori. **Nessuno di questi è stato provato qui**: non sono regole del metodo, finché non vengono verificati su un pezzo reale e spostati in `SKILL.md`.

## Dalla documentazione Autodesk
- **Crea sezione mesh + Adatta curve alla sezione.** In Mesh → Create si crea uno schizzo con la linea di intersezione tra un piano e la mesh; poi, nello schizzo, *Fit Curves To Mesh Section* adatta archi, spline o cerchi a quella linea. Si ripete su più piani per ricostruire il pezzo come solido o superficie. Documentazione: help.autodesk.com, pagine "Create a mesh section sketch" e "Fit curves to mesh sections".
- **Convert Mesh (Prismatica).** Con le facce raggruppate converte una mesh in solido con piani, cilindri e coni. Con la licenza per uso personale la conversione Prismatica non è disponibile.
- **Quad mesh → T-spline.** Il convertitore accetta solo mesh a quadrilateri; le scansioni sono triangoli, quindi serve prima una rimesh (per esempio con lo strumento gratuito Instant Meshes). Secondo Autodesk la conversione Organica richiede la Product Design Extension.

## Add-in e strumenti di altri autori (progetti giovani, da valutare)
- IgorSurface (github.com/igor3dprint-bit/IgorSurface): riconosce piani, cilindri, sfere e coni sulla scansione e crea schizzi; sezioni e loft automatico.
- Mesh to Part (github.com/iagoandreu/mesh-to-part): da mesh a solido o T-spline, con misura dello scarto rispetto alla scansione.
- mesh2cad (github.com/emirmrkaljevic/mesh2cad): da STL a STEP con superfici analitiche, adatto a pezzi meccanici senza raccordi.
- ScanImprover (github.com/SphaeroX/ScanImprover): riparazione e allineamento della scansione prima di Fusion.

## Video segnalati (non ancora guardati)
- Playlist "Reverse Engineering - Fusion360" di Making for Motorsport.
- "STL/Mesh to Solid in Fusion 360 - Reverse Engineering Workflow" (youtube.com/watch?v=0HlsKLEX0z4).
- "I Rebuilt This Broken Part with a 3D Scanner and Fusion" (youtube.com/watch?v=zebAWY5Rfbk).

## Come promuovere una voce a regola del metodo
1. Provarla su un pezzo reale e annotare il risultato (numeri, vista dall'alto).
2. Se funziona, scriverla in `SKILL.md` con il passo esatto; se fallisce, in "Cosa NON fare".
3. Eliminarla da questo elenco.
