"""MH370 flight-path estimate from the public Inmarsat logs (BTO/BFO). SMC, constant-ish track & ground speed after 19:41."""
import numpy as np, sys
C=299792.458; FU=1646.6525e6; FD=3615.1525e6; BTOB=-495679.0
a=6378.137; e2=0.00669437999014
def ecef(lat,lon,h):
    la,lo=np.radians(lat),np.radians(lon); s=np.sin(la); N=a/np.sqrt(1-e2*s*s)
    return np.stack([(N+h)*np.cos(la)*np.cos(lo),(N+h)*np.cos(la)*np.sin(lo),(N*(1-e2)+h)*s],-1)
def vel(lat,lon,trk,kt,fpm=0):
    la,lo,t=map(np.radians,(lat,lon,trk)); v=kt*1.852/3600; e=v*np.sin(t); n=v*np.cos(t); u=fpm*0.3048/60/1000
    return np.stack([-np.sin(lo)*e-np.sin(la)*np.cos(lo)*n+np.cos(la)*np.cos(lo)*u,
       np.cos(lo)*e-np.sin(la)*np.sin(lo)*n+np.cos(la)*np.sin(lo)*u, np.cos(la)*n+np.sin(la)*u],-1)
GES=ecef(-31.8047,115.8872,0.02)
S0=ecef(0.,64.5,35786.0)
# hours after 00 UTC 7 Mar; Ashton et al Table 4 ephemeris, Table 9 sat+AFC, Table 6 BTO/BFO
eph=np.array([[16.5,18122.9,38080.0,828.5,.00216,-.00107,.06390],[17+5/60,18127.3,38077.6,952.5,.00206,-.00120,.05395],
[18+25/60,18136.7,38071.8,1148.5,.00188,-.00117,.02690],[19+40/60,18145.1,38067.0,1206.3,.00189,-.00092,-.00148],
[20+40/60,18152.1,38064.0,1159.7,.002,-.00077,-.02422],[21+40/60,18159.5,38061.3,1033.8,.00212,-.00076,-.04531],
[22+40/60,18167.2,38058.3,837.2,.00211,-.00096,-.06331],[24+10/60,18177.5,38051.7,440.0,.0016,-.00151,-.08188],[24+20/60,18178.4,38050.8,390.5,.0015,-.00158,-.08321]])
from scipy.interpolate import CubicHermiteSpline
def sat(t):
    # z from Hermite spline (velocity known); x,y linear
    z=CubicHermiteSpline(eph[:,0],eph[:,3],eph[:,6]*3600)(t)
    return np.array([np.interp(t,eph[:,0],eph[:,1]),np.interp(t,eph[:,0],eph[:,2]),z]), np.array([np.interp(t,eph[:,0],eph[:,k]) for k in (4,5,6)])
def rng(bto,t): p,_=sat(t); return C*1e-6*(bto-BTOB)/2-np.linalg.norm(p-GES)
def bto(P,t):
    p,_=sat(t); return 2*(np.linalg.norm(P-p,axis=-1)+np.linalg.norm(p-GES))/(C*1e-6)+BTOB
def dop(F,dv,dp): return F/C*(dv*dp).sum(-1)/np.linalg.norm(dp,axis=-1)
def bfo(lat,lon,trk,kt,t,sa,bias=150.,h=10.7,fpm=0):
    p,v=sat(t); P=ecef(lat,lon,h); V=vel(lat,lon,trk,kt,fpm)
    up=dop(FU,v-V,P-p); down=-FD/C*np.dot(v,p-GES)/np.linalg.norm(p-GES)
    P0=ecef(lat,lon,0.); V0=vel(lat,lon,trk,kt); comp=dop(FU,V0,P0-S0)
    return up+down+comp+sa+bias
def step(lat,lon,trk,km):
    d=km/6371.0; la,lo,t=map(np.radians,(lat,lon,trk))
    l2=np.arcsin(np.sin(la)*np.cos(d)+np.cos(la)*np.sin(d)*np.cos(t)); o2=lo+np.arctan2(np.sin(t)*np.sin(d)*np.cos(la),np.cos(d)-np.sin(la)*np.sin(l2))
    b=np.arctan2(np.sin(lo-o2)*np.cos(la),np.cos(l2)*np.sin(la)-np.sin(l2)*np.cos(la)*np.cos(lo-o2)) # back bearing
    return np.degrees(l2),np.degrees(o2),(np.degrees(b)+180)%360
def hav(la1,lo1,la2,lo2):
    a1,b1,a2,b2=map(np.radians,(la1,lo1,la2,lo2)); return 6371*2*np.arcsin(np.sqrt(np.sin((a2-a1)/2)**2+np.cos(a1)*np.cos(a2)*np.sin((b2-b1)/2)**2))
def arc_lon(lat,R,t,h=10.7):
    lo=np.full(np.shape(lat),66.0); hi=np.full(np.shape(lat),140.0); p,_=sat(t)
    for _ in range(40):
        m=(lo+hi)/2; f=np.linalg.norm(ecef(lat,m,h)-p,axis=-1)<R; lo=np.where(f,m,lo); hi=np.where(f,hi,m)
    return (lo+hi)/2
E_=[(19+41.05/60,11500,111,-1),(20+41.08/60,11740,141,-1),(21+41.45/60,12780,168,-18),(22+41.37/60,14540,204,-29),(23+14.05/60,None,217,-33),(24+11/60,18040,252,-38)]
T7=24+19.49/60
def run(N,seed,sb=7.,trk_sd=2.,kt_sd=8.,pturn=.03,keep=300000):
    r=np.random.default_rng(seed); t0=E_[0][0]
    lat=r.uniform(-9,17,N); lon=arc_lon(lat,rng(E_[0][1]+r.normal(0,29,N),t0),t0)
    kt=r.uniform(380,520,N); trk=r.uniform(0,360,N); bias=150+r.normal(0,3,N)
    ok=hav(6.578,96.34,lat,lon)<510*1.852*(t0-18.37); lat,lon,kt,trk,bias=[x[ok] for x in(lat,lon,kt,trk,bias)]
    lw=0; tp=t0
    for i,(t,b,f,sa) in enumerate(E_):
        if i:
            big=r.random(lat.size)<pturn*(t-tp); trk=np.where(big,r.uniform(0,360,lat.size),trk+r.normal(0,trk_sd,lat.size)*np.sqrt(t-tp))%360
            kt=np.clip(kt+r.normal(0,kt_sd,lat.size),360,530); lat,lon,trk=step(lat,lon,trk,kt*1.852*(t-tp))
        w=-.5*((bfo(lat,lon,trk,kt,t,sa,bias)-f)/sb)**2
        if b and i: w+=-.5*((bto(ecef(lat,lon,10.7),t)-b)/29)**2
        lw=lw+w; W=np.exp(lw-lw.max()); ess=W.sum()**2/(W**2).sum(); W/=W.sum()
        n=max(keep, lat.size if i==0 else keep*8 if i<5 else keep)
        k=np.searchsorted(np.cumsum(W),(r.random()+np.arange(n))/n).clip(0,lat.size-1)
        lat,lon,kt,trk,bias=[x[k] for x in(lat,lon,kt,trk,bias)]; lw=0; tp=t
        print(f'  {t:.2f} ESS {ess:.0f}',file=sys.stderr)
    # to 7th arc: aircraft slowing/descending after fuel exhaustion; altitude 0-10 km
    s=r.uniform(.6,1,lat.size); la,lo,tk=step(lat,lon,trk+r.normal(0,10,lat.size),kt*s*1.852*(T7-tp)); h=r.uniform(0,10,lat.size)
    w=np.exp(-.5*((bto(ecef(la,lo,h),T7)-18400)/43)**2); w/=w.sum()
    return la,lo,tk,kt,w
if __name__=='__main__':
    print('check vs Ashton Table 9 (published 88 105 125 130 | 108 143 170 203 222 252 256)')
    for x in [(2.7,101.7,0,0,16.5,29),(2.8,101.7,333,435/1.852,16+42.5/60,27),(5.3,102.8,25,867/1.852,17+7.3/60,24),(0,93.7,186,800/1.852,E_[0][0],-1),(-7.5,92.9,182,829/1.852,E_[1][0],-1),(-15,92.7,180,829/1.852,E_[2][0],-18),(-22.5,92.9,179,829/1.852,E_[3][0],-29),(-26.6,93,179,829/1.852,E_[4][0],-33),(-33.7,93,180,829/1.852,E_[5][0],-38),(-34.7,93,180,829/1.852,T7,-38)]:
        print(x[:2],round(float(bfo(*x)),1))
    print('7th arc sea-level lon at lat:',[(L,round(float(arc_lon(np.array(float(L)),rng(18400,T7),T7,0.)),2)) for L in(-28,-30,-32,-33,-34,-35,-36,-37,-38,-39)])
    b0=float(bfo(-35.6,92.8,180,0,T7,-38)); print('BFO per 1000fpm descent @7th arc',float(bfo(-35.6,92.8,180,0,T7,-38,fpm=-1000))-b0)
