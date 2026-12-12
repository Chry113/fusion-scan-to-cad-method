# Passo 3: raccordo di 2 mm sui due spigoli di punta dei bracci.
# La ricerca degli spigoli (y > 100 mm, 3 < z < 8 mm, lunghezza 3 mm) vale per il pezzo del caso reale.
import adsk.core, adsk.fusion

def run(_context: str):
    app=adsk.core.Application.get()
    r=adsk.fusion.Design.cast(app.activeProduct).rootComponent
    body=r.bRepBodies.itemByName('PARETE_LISCIA_v4')
    col=adsk.core.ObjectCollection.create()
    for e in body.edges:
        bb=e.boundingBox
        y=(bb.minPoint.y+bb.maxPoint.y)*5; z=(bb.minPoint.z+bb.maxPoint.z)*5
        if y>100 and 3<z<8 and 2.9<e.length*10<3.1: col.add(e)
    print('da raccordare',col.count)
    fi=r.features.filletFeatures.createInput()
    fi.edgeSetInputs.addConstantRadiusEdgeSet(col,adsk.core.ValueInput.createByString('2 mm'),False)
    r.features.filletFeatures.add(fi)
    body=r.bRepBodies.itemByName('PARETE_LISCIA_v4')
    print('solido',body.isSolid,'pezzi',body.lumps.count,'facce',body.faces.count,'vol',round(body.volume,1))
