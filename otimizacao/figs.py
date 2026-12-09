import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
plt.rcParams.update({'font.size':11})
def ax0(xl,yl):
    fig,ax=plt.subplots(figsize=(5,4.2),dpi=130); ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axhline(0,c='k',lw=.8); ax.axvline(0,c='k',lw=.8)
    ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$'); ax.grid(alpha=.3); return fig,ax
def save(fig,n): fig.tight_layout(); fig.savefig(f'img/{n}.png'); plt.close(fig)
x=np.linspace(-1,10,400)
# MD1 dieta
fig,ax=ax0((0,8),(0,10)); ax.add_patch(Polygon([[0,8],[2,4],[6,0],[8,0],[8,10],[0,10]],fc='#b4530922',ec='none'))
ax.plot(x,(32-8*x)/4,label='$8x_1+4x_2=32$'); ax.plot(x,6-x,label='$6x_1+6x_2=36$')
for c in [16,20]: ax.plot(x,(c-3*x)/2.5,'--',c='gray',lw=1)
ax.legend(loc='upper right',fontsize=9); ax.set_title('Dieta: região viável (ilimitada)'); save(fig,'md1')
# GF1
fig,ax=ax0((0,5),(0,4)); ax.add_patch(Polygon([[0,0],[4,0],[2,2],[0,8/3]],fc='#b4530933',ec='#b45309'))
ax.plot(x,(8-x)/3,label='$x_1+3x_2=8$'); ax.plot(x,4-x,label='$x_1+x_2=4$')
for c in [2,4,6]: ax.plot(x,(c-x)/2,'--',c='gray',lw=1)
ax.annotate('',(0.6,1.2),(0.1,0.2),arrowprops=dict(arrowstyle='->',color='green',lw=2)); ax.text(0.15,0.75,'∇z',color='green')
ax.legend(fontsize=9); ax.set_title('max $x_1+2x_2$'); save(fig,'gf1')
# KT1
fig,ax=ax0((-0.5,3.6),(-0.5,3.6)); ax.add_patch(Polygon([[0,0],[2,0],[2,1],[0,3]],fc='#b4530933',ec='#b45309'))
for r in [1,2,np.sqrt(5),3]: ax.add_patch(Circle((0,0),r,fill=False,ls='--',ec='gray'))
ax.set_aspect('equal'); ax.set_title('min $-x_1^2-x_2^2$: curvas de nível são círculos'); save(fig,'kt1')
# KT2
fig,ax=ax0((-2.6,2.6),(-2.6,2.6)); t=np.linspace(0,2*np.pi,300)
xs,ys=2*np.cos(t),2*np.sin(t); m=xs+ys<=0; ax.fill(np.r_[xs[m]],np.r_[ys[m]],fc='#b4530933',ec='#b45309')
ax.plot(x-5,-(x-5),c='C0',label='$x_1+x_2=0$'); ax.add_patch(Circle((0,0),2,fill=False,ec='C1',label='$x_1^2+x_2^2=4$'))
ax.set_aspect('equal'); ax.legend(fontsize=8,loc='upper right'); ax.set_title('min $5x_1^2$: região viável'); save(fig,'kt2')
# BB1
fig,ax=ax0((0,5.5),(0,5.5)); ax.add_patch(Polygon([[0,0],[4.5,0],[3.75,1.25],[0,5]],fc='#b4530922',ec='#b45309'))
ax.plot(x,5-x,label='$x_1+x_2=5$'); ax.plot(x,(45-10*x)/6,label='$10x_1+6x_2=45$')
I=[(a,b) for a in range(6) for b in range(6) if a+b<=5 and 10*a+6*b<=45]; ax.plot(*zip(*I),'k.',ms=5)
ax.legend(fontsize=8,loc='lower left'); ax.set_title('Região viável e pontos inteiros'); save(fig,'bb1')
# GR1 contour
fig,ax=plt.subplots(figsize=(5,4.2),dpi=130); X,Y=np.meshgrid(np.linspace(-2.3,2.3,300),np.linspace(-1.3,1.3,300)); Z=(X**2-1)**2+25*Y**2
ax.contour(X,Y,Z,levels=[0.2,1,3,8,15,25,34,50],cmap='viridis'); ax.plot([2],[1],'o',c='#b45309'); ax.annotate('$x_0$',(2,1),(2.05,1.08))
ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$'); ax.set_title('Curvas de nível de f e o ponto inicial'); save(fig,'gr1')
