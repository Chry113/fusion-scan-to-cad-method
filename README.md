# Fusion 360: dalla scansione STL a un CAD pulito e stampabile

*English summary at the bottom of this page.*

## A cosa serve

Hai un pezzo reale (di un'auto, di una moto, di un oggetto introvabile) e lo hai scansionato in 3D. Il file che esce dallo scanner (STL) è una nuvola di triangoli: rumorosa, con buchi, con le riparazioni fatte sul pezzo originale, e non si può modificare come un normale modello CAD.

Questo repository è un **metodo** per trasformare quella scansione in un modello pulito in Autodesk Fusion (ex Fusion 360): superfici lisce, pareti coerenti tra i due lati, elementi simmetrici davvero uguali, base piana pronta per la stampa 3D.

È nato da un caso reale, un copristrumentazione di una moto d'epoca, ed è scritto in modo onesto: ci sono sia le cose che hanno funzionato sia quelle che hanno fallito.

**Non è** un programma con un pulsante che fa tutto da solo. È una linea guida, più alcune funzioni già provate per l'API Python di Fusion.

## Per chi è

- Chi fa reverse engineering di pezzi con Fusion e vuole evitare i tentativi sbagliati già fatti.
- Chi lavora con un assistente AI (per esempio Claude) e vuole che segua sempre lo stesso metodo: `SKILL.md` è scritto come skill per agenti.

Se invece ti serve solo convertire una mesh già pulita (derivata da un CAD) in un solido liscio con un solo pulsante, guarda l'add-in [MeshLiscia-Fusion](https://github.com/Chry113/MeshLiscia-Fusion).

## Come si usa

### A mano, come checklist
1. Apri `SKILL.md` e leggi la sezione 0 ("Prima di iniziare").
2. Segui le sezioni nell'ordine: leggere la scansione, superficie liscia, pareti uguali, elementi specchiati, base piana, verifica.
3. Prima di fare un passo che sembra furbo, controlla la sezione "Cosa NON fare".
4. Se ti serve scrivere codice per Fusion, copia le funzioni da `scripts/fusion_helpers.py` e adattale (unità in centimetri nell'API, millimetri nelle funzioni dove indicato).

### Con un assistente AI
1. Carica `SKILL.md` come skill (o incollalo nelle istruzioni del progetto).
2. Chiedi per esempio: *"Ricostruisci questo pezzo dalla scansione allegata, segui il metodo"*.
3. L'assistente deve chiederti prima tutte le misure in un solo messaggio, lavorare per versioni (`_v1`, `_v2`, mai sovrascrivere) e dirti alla fine cosa non è stato controllato.

### Il flusso in breve
1. **Scansione** → leggi i numeri sulla mesh, distingui i difetti dello scanner dalle caratteristiche reali del pezzo.
2. **Superficie liscia** con Forms (T-spline), non copiando la mesh, poi spessore con Thicken.
3. **Pareti uguali** sui due lati con schizzo a spline + estrusione come utensile, senza sostituire settori interi (creano gradini).
4. **Alette e linguette** specchiate con `mirrorFeatures`.
5. **Base piana** con un taglio orizzontale, altrimenti lo slicer solleva il pezzo.
6. **Verifica** numerica e visiva, ed esportazione STL.

## Contenuto

| File | A cosa serve |
|---|---|
| `SKILL.md` | La linea guida completa, in forma di skill per agenti e di checklist. |
| `scripts/fusion_helpers.py` | Funzioni per l'API Python di Fusion, eseguite con successo su un progetto reale. |
| `scripts/superficie_unica/` | Tre passi: superficie B-spline adattata alla faccia interna, ritaglio del bordo e spessore, raccordo delle punte. Parametri legati al pezzo del caso reale. |
| `docs/caso-copristrumentazione.md` | Il caso reale con decisioni ed errori. |
| `docs/passaggi-dai-video.md` | Passaggi ricavati da sei video di reverse engineering (pezzi meccanici, superfici libere, Forms), **non ancora provati**. |
| `docs/da-provare.md` | Strumenti e tecniche trovati nella documentazione e da altri autori, **non ancora provati** qui. |

## Requisiti

- Autodesk Fusion su Windows o Mac. Le parti con Forms e le funzioni di conversione mesh dipendono dalla tua licenza: la conversione Prismatica di una mesh non è disponibile con la licenza per uso personale.
- Per le funzioni in `scripts/`: l'editor di script di Fusion (Utilities → Scripts and Add-Ins) e Python incluso in Fusion. Non serve installare nulla.

## Limiti onesti

- I valori numerici del caso reale sono quelli di quel pezzo, non regole generali.
- Il metodo è stato provato su un solo progetto completo. Dove non l'ho verificato lo scrivo.
- Non è un metodo automatico: richiede decisioni tue, soprattutto su quale lato della scansione è quello affidabile.

## Licenza

MIT. Correzioni e contributi sono benvenuti: apri una issue o una pull request.

---

## English summary

**What it is:** a documented method (not a one-click tool) for turning a noisy 3D scan (STL) of a real part into a clean, editable, 3D-printable model in Autodesk Fusion. It comes from a real project (a vintage motorcycle instrument cover) and lists both what worked and what failed.

**What you get:** a step-by-step guideline (`SKILL.md`, usable as a checklist or as an AI agent skill), tested Fusion Python API helpers (`scripts/fusion_helpers.py`) and a case study.

**How to use it:** follow `SKILL.md` in order (read the scan → smooth Forms surface → matching walls → mirrored features → flat print base → verify), or load it as a skill in your AI assistant.

**Note:** for a one-button mesh-to-smooth-solid add-in see [MeshLiscia-Fusion](https://github.com/Chry113/MeshLiscia-Fusion).
