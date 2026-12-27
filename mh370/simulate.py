"""Simulate MH370 paths, then remove seabed already searched. Needs coverage.npz (run fetch_data.py first)."""
import numpy as np, model as m, json
z=np.load('coverage.npz'); S,W=float(z['south_edge_deg']),float(z['west_edge_deg'])
def cov(k,la,lo):
    i=((la-S)/.01).astype(int); j=((lo-W)/.01).astype(int); g=z[k]; ok=(i>=0)&(i<g.shape[0])&(j>=0)&(j<g.shape[1]); o=np.zeros(la.size); o[ok]=g[i[ok],j[ok]]/100.; return o
def q(x,w,p): k=np.argsort(x); c=np.cumsum(w[k]); return [round(float(v),2) for v in np.interp(p,c/c[-1],x[k])]
def summ(n,la,w):
    h,e=np.histogram(la,bins=np.arange(-46,30,.5),weights=w); print(n,'2.5/16/50/84/97.5%',q(la,w,[.025,.16,.5,.84,.975]),'mode',e[h.argmax()]+.25)
res={}
for name,kw in {'base':{},'tight BFO 4.3':dict(sb=4.3),'loose BFO 10':dict(sb=10.),'steadier':dict(trk_sd=.7,kt_sd=3.,pturn=.005),'looser':dict(trk_sd=5.,kt_sd=20.,pturn=.1)}.items():
    parts=[m.run(4000000,s,**kw) for s in((1,2,3) if name=='base' else (1,))]
    la,lo,tk,kt,w=[np.concatenate(x) for x in zip(*parts)]; w=w/w.sum()
    if name=='base':
        for p in parts: summ('  seed',p[0],p[4])
    print(name,'P(south)',w[la<0].sum()); summ(name,la,w)
    r=np.random.default_rng(9)
    for sig in((12,25,46) if name=='base' else (25,)):  # km scatter arc->impact
        k=r.choice(la.size,600000,p=w); d=r.normal(0,sig,(2,k.size)); y=la[k]+d[0]/111.2; x=lo[k]+d[1]/111.2/np.cos(np.radians(y))
        a=cov('atsb_phase2_percent',y,x); b=cov('ocean_infinity_2018_percent',y,x); c=cov('ocean_infinity_2025_26_percent',y,x)
        l=(1-.95*a)*(1-.95*b)*(1-.95*c); print('  scatter',sig,'searched share',round(1-l.mean(),3),'ATSB only',round((.95*a).mean(),3)); summ('   after search',y,l)
        dr=np.exp(-.5*((y+35)/1.5)**2); summ('   after search+drift',y,l*dr)
        print('   residual in 33-36S',round(l[(y<-33)&(y>-36)].sum()/l.sum(),3),' <-36S',round(l[y<-36].sum()/l.sum(),3),' >-33S',round(l[y>-33].sum()/l.sum(),3))
        if name=='base' and sig==25: np.savez('base.npz',y=y,x=x,l=l,dr=dr)
