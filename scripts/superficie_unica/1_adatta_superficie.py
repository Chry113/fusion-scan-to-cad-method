# Passo 1: adatta una superficie B-spline bicubica alla faccia INTERNA di una parete scansionata.
# Legge la prima mesh del componente radice e salva il risultato in un file temporaneo (non modifica il disegno).
# GUIDE, NU, NV, ZMAX, l'origine X (600 mm) e le soglie valgono per il pezzo del caso reale: vanno adattati.
import adsk.core, adsk.fusion, math, json, os, tempfile
GUIDE=[(31,118),(30,70),(30,45),(32,20),(36,8),(45,-2),(60,-9),(90,-12),(130,-13),(180,-13),(202,-10),(214,-3),(220,10),(222,30),(223,60),(223,118)]
NU,NV,ZMAX=46,14,146.0
LS,LZ=0.3,0.8

def knots(n): return [0.0]*3+[i/(n-3) for i in range(n-2)]+[1.0]*3

def basis(U,n,t):
    t=min(max(t,0.0),1.0)
    k=3
    while k<n-1 and t>=U[k+1]: k+=1
    N=[1.0,0,0,0]; L=[0.0]*4; R=[0.0]*4
    for j in range(1,4):
        L[j]=t-U[k+1-j]; R[j]=U[k+j]-t; s=0.0
        for r in range(j):
            tm=N[r]/(R[r+1]+L[j-r]); N[r]=s+R[r+1]*tm; s=L[j-r]*tm
        N[j]=s
    return k-3,N

# minimi quadrati con penalita' sulle differenze seconde, Cholesky a banda
def solve(rows,pts,axis):
    n=NU*NV; bw=3*NV+3
    A=[[0.0]*(bw+1) for _ in range(n)]; b=[0.0]*n
    def add(ix,w,rhs,wt=1.0):
        for a,i in enumerate(ix):
            b[i]+=wt*w[a]*rhs
            for c,j in enumerate(ix):
                if j<=i: A[i][i-j]+=wt*w[a]*w[c]
    for (ix,w),p in zip(rows,pts): add(ix,w,p[axis])
    for i in range(1,NU-1):
        for j in range(NV): add([(i-1)*NV+j,i*NV+j,(i+1)*NV+j],[1,-2,1],0,LS)
    for i in range(NU):
        for j in range(1,NV-1): add([i*NV+j-1,i*NV+j,i*NV+j+1],[1,-2,1],0,LZ)
    for i in range(n): A[i][0]+=1e-9
    for i in range(n):
        for j in range(max(0,i-bw),i+1):
            s=A[i][i-j]
            for k in range(max(0,i-bw,j-bw),j): s-=A[i][i-k]*A[j][j-k]
            A[i][i-j]=math.sqrt(s) if i==j else s/A[j][0]
    y=[0.0]*n
    for i in range(n):
        s=b[i]
        for k in range(max(0,i-bw),i): s-=A[i][i-k]*y[k]
        y[i]=s/A[i][0]
    x=[0.0]*n
    for i in range(n-1,-1,-1):
        s=y[i]
        for k in range(i+1,min(n,i+bw+1)): s-=A[k][k-i]*x[k]
        x[i]=s/A[i][0]
    return x

def run(_context: str):
    app=adsk.core.Application.get()
    r=adsk.fusion.Design.cast(app.activeProduct).rootComponent
    pm=r.meshBodies.item(0).mesh
    c=list(pm.nodeCoordinatesAsDouble); t=list(pm.triangleNodeIndices)
    P=[(c[i]*10-600,c[i+1]*10,c[i+2]*10) for i in range(0,len(c),3)]
    Nn=[[0.0,0.0,0.0] for _ in P]; vol=0.0
    for k in range(0,len(t),3):
        a,b,d=P[t[k]],P[t[k+1]],P[t[k+2]]
        u=[b[i]-a[i] for i in range(3)]; v=[d[i]-a[i] for i in range(3)]
        n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        vol+=a[0]*n[0]+a[1]*n[1]+a[2]*n[2]
        for q in (t[k],t[k+1],t[k+2]):
            for i in range(3): Nn[q][i]+=n[i]
    sg=1.0 if vol>0 else -1.0
    G=[]; S=[]; acc=0.0
    for i in range(len(GUIDE)-1):
        A,B=GUIDE[i],GUIDE[i+1]; L=math.dist(A,B); m=int(L)+1
        for j in range(m):
            G.append((A[0]+(B[0]-A[0])*j/m,A[1]+(B[1]-A[1])*j/m)); S.append(acc+L*j/m)
        acc+=L
    NI=[]
    for i in range(len(G)):
        a=G[max(0,i-6)]; b=G[min(len(G)-1,i+6)]
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); NI.append((-dy/L,dx/L))
    # solo i nodi della faccia interna (normale rivolta verso l'interno della guida)
    data=[]
    for q,p in enumerate(P):
        best=1e9; bi=0
        for i in range(len(G)):
            d=(p[0]-G[i][0])**2+(p[1]-G[i][1])**2
            if d<best: best=d; bi=i
        n=Nn[q]; L=math.sqrt(sum(v*v for v in n)) or 1.0
        inw=sg*(n[0]*NI[bi][0]+n[1]*NI[bi][1])/L
        off=-((p[0]-G[bi][0])*NI[bi][0]+(p[1]-G[bi][1])*NI[bi][1])
        if inw>0.6 and -10<off<45 and best<48**2 and 2<=bi<len(G)-2: data.append((S[bi],p[2],p[0],p[1]))
    s0=min(d[0] for d in data); s1=max(d[0] for d in data)
    U,V=knots(NU),knots(NV)
    uu=[(d[0]-s0)/(s1-s0) for d in data]
    vb=[basis(V,NV,d[1]/ZMAX) for d in data]
    def row(i):
        iu,bu=basis(U,NU,uu[i]); iv,bv=vb[i]
        return ([(iu+a)*NV+iv+b for a in range(4) for b in range(4)],[bu[a]*bv[b] for a in range(4) for b in range(4)])
    keep=list(range(len(data)))
    # a ogni giro: adatta, ricalcola il parametro u di ogni punto sulla superficie, scarta gli anomali
    for it,thr in enumerate((12.0,8.0,6.0,4.0,3.0,3.0,None)):
        rows=[row(i) for i in keep]; dd=[data[i] for i in keep]
        X=solve(rows,dd,2); Y=solve(rows,dd,3)
        res=[]
        for i,d in enumerate(data):
            iv,bv=vb[i]
            def dist(u):
                iu,bu=basis(U,NU,u); x=y=0.0
                for a in range(4):
                    base=(iu+a)*NV+iv
                    for b in range(4):
                        w=bu[a]*bv[b]; x+=w*X[base+b]; y+=w*Y[base+b]
                return math.hypot(x-d[2],y-d[3])
            u=uu[i]; best=dist(u)
            for step in (0.02,0.008,0.003,0.001,0.0004):
                for _ in range(4):
                    moved=False
                    for cand in (u-step,u+step):
                        if 0<=cand<=1:
                            e=dist(cand)
                            if e<best: best=e; u=cand; moved=True; break
                    if not moved: break
            if thr is not None: uu[i]=u
            res.append(best)
        if thr: keep=[i for i in range(len(data)) if res[i]<thr]
        sr=sorted(res)
        print('giro',it,'usati',len(keep),'mediana',round(sr[len(sr)//2],3),'p90',round(sr[int(.9*len(sr))],2))
    json.dump({'X':X,'Y':Y,'s0':s0,'s1':s1,'d':[(uu[i],data[i][1],res[i]) for i in range(len(data))]},open(os.path.join(tempfile.gettempdir(),'copri_fit.json'),'w'))
    print('salvato')
