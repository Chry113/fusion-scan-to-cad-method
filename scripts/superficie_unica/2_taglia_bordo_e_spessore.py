# Passo 2: crea la superficie, la ritaglia con una curva di bordo continua, da' 3 mm di spessore e spiana la base.
# Richiede il file temporaneo scritto dal passo 1. Crea corpi nuovi e nasconde quelli esistenti.
# SPAN (lunghezza in mm lungo la guida), l'origine X, il centro (72.6, 4.5 cm) e il rettangolo di taglio
# della base valgono per il pezzo del caso reale: vanno adattati.
import adsk.core, adsk.fusion, math, json, os, tempfile
NU,NV,ZMAX=46,14,146.0
SPAN,H=388.0,3.2   # H = passo dei punti di controllo del bordo: piu' grande = angoli piu' tondi

def knots(n): return [0.0]*3+[i/(n-3) for i in range(n-2)]+[1.0]*3

def run(_context: str):
    app=adsk.core.Application.get()
    r=adsk.fusion.Design.cast(app.activeProduct).rootComponent
    J=json.load(open(os.path.join(tempfile.gettempdir(),'copri_fit.json')))
    X,Y=J['X'],J['Y']
    U,V=knots(NU),knots(NV)
    Z=[ZMAX*(V[j+1]+V[j+2]+V[j+3])/3 for j in range(NV)]
    cps=[adsk.core.Point3D.create((X[i*NV+j]+600)/10,Y[i*NV+j]/10,Z[j]/10) for i in range(NU) for j in range(NV)]
    op=adsk.core.NurbsSurfaceProperties.OpenNurbsSurface
    surf=adsk.core.NurbsSurface.create(3,3,NU,NV,cps,U,V,[],op,op)
    bd=adsk.fusion.BRepBodyDefinition.create()
    loop=bd.lumpDefinitions.add().shellDefinitions.add().faceDefinitions.add(surf,False).loopDefinitions.add()
    cu=lambda cp,kn: adsk.core.NurbsCurve3D.createNonRational(cp,3,kn,False)
    bot=cu([cps[i*NV] for i in range(NU)],U); top=cu([cps[i*NV+NV-1] for i in range(NU)],U)
    lef=cu([cps[j] for j in range(NV)],V); rig=cu([cps[(NU-1)*NV+j] for j in range(NV)],V)
    v00=bd.createVertexDefinition(cps[0]); v10=bd.createVertexDefinition(cps[(NU-1)*NV]); v11=bd.createVertexDefinition(cps[NU*NV-1]); v01=bd.createVertexDefinition(cps[NV-1])
    eb=bd.createEdgeDefinitionByCurve(v00,v10,bot); er=bd.createEdgeDefinitionByCurve(v10,v11,rig); et=bd.createEdgeDefinitionByCurve(v01,v11,top); el=bd.createEdgeDefinitionByCurve(v00,v01,lef)
    for e,opp in ((eb,False),(er,False),(et,True),(el,True)): loop.bRepCoEdgeDefinitions.add(e,opp)
    body=bd.createBody()
    for o in r.bRepBodies: o.isLightBulbOn=False
    bf=r.features.baseFeatures.add(); bf.startEdit()
    sb=r.bRepBodies.add(body,bf); sb.name='SUPERFICIE_v4'; bf.finishEdit()
    sb=r.bRepBodies.itemByName('SUPERFICIE_v4'); sb.isLightBulbOn=True
    # bordo: quota massima per fasce, mediana, ricampionamento a passo H, leggera lisciatura
    NB=156
    bins={}
    for u,z,res in J['d']:
        if res<3:
            k=min(int(u*NB),NB-1); bins[k]=max(bins.get(k,0),z)
    ks=sorted(bins); zz=[bins[k] for k in ks]
    med=[sorted(zz[max(0,i-1):i+2])[1] if 0<i<len(zz)-1 else zz[i] for i in range(len(zz))]
    line=[((k+0.5)/NB*SPAN,z) for k,z in zip(ks,med)]
    line=[(0.0,line[0][1])]+line+[(SPAN,line[-1][1])]
    acc=[0.0]
    for i in range(1,len(line)): acc.append(acc[-1]+math.dist(line[i-1],line[i]))
    m=int(acc[-1]/H)+1; res_=[]; j=0
    for k in range(m+1):
        d=acc[-1]*k/m
        while j<len(line)-2 and acc[j+1]<d: j+=1
        f=(d-acc[j])/((acc[j+1]-acc[j]) or 1)
        res_.append((line[j][0]+f*(line[j+1][0]-line[j][0]), line[j][1]+f*(line[j+1][1]-line[j][1])))
    sm=[res_[0]]+[((res_[i-1][0]+2*res_[i][0]+res_[i+1][0])/4,(res_[i-1][1]+2*res_[i][1]+res_[i+1][1])/4) for i in range(1,len(res_)-1)]+[res_[-1]]
    ev=sb.faces.item(0).evaluator
    rg=ev.parametricRange()
    u0,v0,u1,v1=rg.minPoint.x,rg.minPoint.y,rg.maxPoint.x,rg.maxPoint.y
    pts=[]
    for a,z in sm:
        pr=adsk.core.Point2D.create(u0+(u1-u0)*min(max(a/SPAN,0),1), v0+(v1-v0)*min(max(z/ZMAX,0),1))
        _,p=ev.getPointAtParameter(pr); _,n=ev.getNormalAtParameter(pr); n.normalize()
        pts.append((p,n))
    def ext(i,j):
        p,n=pts[i]; q=pts[j][0]
        v=q.vectorTo(p); v.normalize(); v.scaleBy(0.8)
        e=p.copy(); e.translateBy(v); return (e,n)
    pts=[ext(0,3)]+pts+[ext(-1,-4)]
    A=[];B=[]
    for p,n in pts:
        for L,s in ((A,0.6),(B,-0.6)):
            o=n.copy(); o.scaleBy(s); q=p.copy(); q.translateBy(o); L.append(q)
    # utensile: superficie rigata tra due spline, +-6 mm lungo la normale
    K=knots(len(A))
    tbm=adsk.fusion.TemporaryBRepManager.get()
    wa,_=tbm.createWireFromCurves([cu(A,K)]); wb,_=tbm.createWireFromCurves([cu(B,K)])
    tool=tbm.createRuledSurface(wa.wires.item(0),wb.wires.item(0))
    bf=r.features.baseFeatures.add(); bf.startEdit()
    tb=r.bRepBodies.add(tool,bf); tb.name='UTENSILE_BORDO_v4'; bf.finishEdit()
    tb=r.bRepBodies.itemByName('UTENSILE_BORDO_v4')
    ti=r.features.trimFeatures.createInput(tb)
    cells=[]
    for i in range(ti.bRepCells.count):
        cell=ti.bRepCells.item(i); bb=cell.cellBody.boundingBox
        cells.append((i,round(bb.minPoint.z*10,1),round(bb.maxPoint.z*10,1),round(cell.cellBody.area)))
    print('punti curva',len(A),'celle',cells)
    n=0
    for i,zmin,zmax,a in cells:
        if zmax>145.9: ti.bRepCells.item(i).isSelected=True; n+=1
    if not n or n==len(cells): ti.cancel(); raise Exception('taglio non riuscito')
    r.features.trimFeatures.add(ti); tb.isLightBulbOn=False
    vis=[b for b in r.bRepBodies if not b.isSolid and b.isLightBulbOn]
    print('superfici',[(b.name,round(b.area),b.faces.count) for b in vis])
    sb=max(vis,key=lambda b:b.area)
    face=sb.faces.item(0); ev=face.evaluator; rg=ev.parametricRange()
    pr=adsk.core.Point2D.create((rg.minPoint.x+rg.maxPoint.x)/2, rg.minPoint.y+0.1*(rg.maxPoint.y-rg.minPoint.y))
    _,p=ev.getPointAtParameter(pr); _,nv=ev.getNormalAtParameter(pr)
    th='-3 mm' if nv.x*(72.6-p.x)+nv.y*(4.5-p.y)>0 else '3 mm'   # spessore verso l'esterno
    col=adsk.core.ObjectCollection.create(); col.add(sb)
    inp=r.features.thickenFeatures.createInput(col,adsk.core.ValueInput.createByString(th),False,adsk.fusion.FeatureOperations.NewBodyFeatureOperation,False)
    body=r.features.thickenFeatures.add(inp).bodies.item(0); body.name='PARETE_LISCIA_v4'; sb.isLightBulbOn=False
    # base piana a 0.4 mm
    sk=r.sketches.add(r.xYConstructionPlane)
    sk.sketchCurves.sketchLines.addTwoPointRectangle(adsk.core.Point3D.create(40,-30,0),adsk.core.Point3D.create(100,30,0))
    ei=r.features.extrudeFeatures.createInput(sk.profiles.item(0),adsk.fusion.FeatureOperations.CutFeatureOperation)
    ei.startExtent=adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-1.0))
    ei.setDistanceExtent(False,adsk.core.ValueInput.createByReal(1.04))
    ei.participantBodies=[body]
    r.features.extrudeFeatures.add(ei); sk.isLightBulbOn=False
    bb=body.boundingBox
    print(th,'solido',body.isSolid,'pezzi',body.lumps.count,'facce',body.faces.count,'z',round(bb.minPoint.z*10,2),round(bb.maxPoint.z*10,1),'vol',round(body.volume,1))
    app.activeViewport.fit()
