"""Draw the probability map. Needs coverage.npz (fetch_data.py) and base.npz (simulate.py)."""
import numpy as np, model as m, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, ListedColormap
from matplotlib.lines import Line2D; from matplotlib.patches import Patch
z=np.load('coverage.npz'); S,W=float(z['south_edge_deg']),float(z['west_edge_deg'])
lat=S+.01*(np.arange(1570)+.5); ar=(1.112*1.112*np.cos(np.radians(lat)))[:,None]
for k in('atsb_phase2_percent','ocean_infinity_2018_percent','ocean_infinity_2025_26_percent'):
    g=z[k]/100.; r=np.where(g.any(1))[0]; print(k,'km2',round((g*ar).sum()),'lat',lat[r[0]].round(1),lat[r[-1]].round(1))
b=np.load('base.npz'); y,x,l,dr=b['y'],b['x'],b['l'],b['dr']
for n,w in(('sat',np.ones(y.size)),('sat+search',l),('sat+search+drift',l*dr)): print(n,{r:round(w[(y>r[0])&(y<r[1])].sum()/w.sum(),2) for r in((-42,-36),(-36,-33),(-33,-30),(-30,-20))})
# distance from arc of residual in 33-36S, and effect of searched-area for each lat
ink,sec,sf='#191919','#666666','#ffffff'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':ink,'axes.labelcolor':sec,'xtick.color':sec,'ytick.color':sec})
f,(a,c)=plt.subplots(1,2,figsize=(9,11),dpi=150,gridspec_kw=dict(width_ratios=[2.6,1],wspace=.05),sharey=True,facecolor=sf)
ex=[W,W+18,S,S+15.7]; u=np.ma.masked_less(z['union_percent'],20)
a.imshow(u>0,origin='lower',extent=ex,cmap=ListedColormap(['#cfcfcf']),aspect='auto',interpolation='nearest',zorder=1)
H,ye,xe=np.histogram2d(y,x,bins=[np.arange(-41.5,-23.9,.1),np.arange(84,103,.1)],weights=l)
from scipy.ndimage import gaussian_filter
H=gaussian_filter(H,1.); cm=LinearSegmentedColormap.from_list('b',[(.15,.49,.88,0),(.15,.49,.88,.75),(.03,.2,.45,1)])
a.imshow(H,origin='lower',extent=[84,xe[-1],-41.5,ye[-1]],cmap=cm,aspect='auto',zorder=2,vmax=np.quantile(H[H>0],.995))
L=np.linspace(-41.5,-24,200); a.plot(m.arc_lon(L,m.rng(18400,m.T7),m.T7,0.),L,color=ink,lw=1.3,zorder=3)
a.plot(92.8,-35.6,'D',ms=9,color='#f47230',mec=sf,mew=2,zorder=5); a.annotate('CSIRO drift estimate\n35.6°S 92.8°E',(92.8,-35.6),(95.2,-37.2),arrowprops=dict(arrowstyle='-',color=sec),fontsize=10.5)
a.annotate('7th arc\n(last signal)',(97.25,-31),(98.2,-33.2),fontsize=10.5,arrowprops=dict(arrowstyle='-',color=sec))
a.set_xlim(84,102.5); a.set_ylim(-41.5,-24); a.set_xlabel('Longitude °E'); a.set_xticks(range(86,102,3)); a.set_yticks(range(-40,-23,2)); a.set_yticklabels([f'{-v}°S' for v in range(-40,-23,2)])
a.legend(handles=[Patch(color='#cfcfcf',label='Seabed already scanned'),Patch(color='#257de0',label='Remaining probability'),],loc='upper left',frameon=False,fontsize=10.5)
bn=np.arange(-41.5,-23.9,.25); mid=(bn[1:]+bn[:-1])/2; h0=np.histogram(y,bn)[0]/y.size*400; h1=np.histogram(y,bn,weights=l)[0]/y.size*400
c.plot(h0,mid,color='#f47230',lw=2); c.plot(h1,mid,color='#257de0',lw=2); c.fill_betweenx(mid,0,h1,color='#257de0',alpha=.15,lw=0)
c.legend(handles=[Line2D([],[],color='#f47230',lw=2,label='Satellite data only'),Line2D([],[],color='#257de0',lw=2,label='Left after scans')],loc='upper right',frameon=False,fontsize=9.5)
c.set_xlim(0,h0.max()*1.15); c.set_xlabel('Probability (% per degree)')
for q in(a,c):
    q.grid(color='#ececec',lw=.8,zorder=0); q.set_axisbelow(True); q.tick_params(length=0)
    for s in q.spines.values(): s.set_visible(False)
f.text(.08,.955,'Most of the likely crash zone has been scanned',fontsize=16,weight='bold'); f.text(.08,.93,'What the satellite data allows, before and after removing searched seabed',fontsize=11.5,color=sec)
f.text(.08,.012,'Own simplified simulation from Inmarsat BTO/BFO logs; no fuel, wind or drift limits; 25 km scatter from arc; 95% detection assumed.\nATSB coverage is official geometry (Geoscience Australia). Ocean Infinity coverage is inferred, not official: community tracing.',fontsize=8.5,color=sec)
f.subplots_adjust(left=.08,right=.97,top=.915,bottom=.09); f.savefig('mh370-remaining-probability-map.png',facecolor=sf)
