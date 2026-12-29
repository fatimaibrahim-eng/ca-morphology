import json, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from ca_project import *
S=json.load(open("outputs/stats.json"))
# trace run
a=np.zeros((7,7),bool); a[1:6,1:6]=1; a[0,6]=1
e=erosion_step(a); o=dilation_step(e)
print("trace", a.sum(), e.sum(), o.sum())
# extreme conditions
z=np.zeros((48,64),bool); f=~z
for n,se in [("sq",SQUARE),("cr",CROSS)]:
    print(n,"empty",opening(z,se).sum(),life_step(z).sum(),"full",f.sum(),erosion_step(f,se).sum(),dilation_step(f,se).sum(),opening(f,se).sum())
print("full life",[int(g.sum()) for g in simulate(f,3)])
# replications with 95% CI
rng=np.random.default_rng(1)
for d in (0.1,0.3,0.5):
    v=np.array([100*simulate(rng.random((48,64))<d)[-1].mean() for _ in range(20)])
    print("ci",d,round(v.mean(),1),round(2.093*v.std(ddof=1)/20**.5,1))
def box(ax,x,y,t,c):
    ax.add_patch(FancyBboxPatch((x,y),2.2,1,boxstyle="round,pad=0.05",fill=False,ec=c,lw=2)); ax.text(x+1.1,y+.5,t,ha="center",va="center",fontsize=11,color=c,fontweight="bold")
fig,ax=plt.subplots(figsize=(9,3.2))
items=["Image input","Pre-processing\n(binary grid)","Morphology\nCA rules","Game of Life\nsimulation","Verification &\nvalidation","Results &\nvisualization"]
pos=[(0,1.8),(3,1.8),(6,1.8),(6,0),(3,0),(0,0)]
for t,(x,y),c in zip(items,pos,["#1c1440","#7b3fa0","#2471a3","#b03a2e","#1e8449","#566573"]): box(ax,x,y,t,c)
for s,t in [((2.3,2.3),(2.9,2.3)),((5.3,2.3),(5.9,2.3)),((7.1,1.7),(7.1,1.1)),((5.9,.5),(5.3,.5)),((2.9,.5),(2.3,.5))]:
    ax.annotate("",t,s,arrowprops=dict(arrowstyle="->",lw=1.5))
ax.set_xlim(-.2,8.4); ax.set_ylim(-.2,3); ax.axis("off"); fig.savefig("outputs/model.png",dpi=160,bbox_inches="tight")
plt.figure(figsize=(7,3.8)); k=["input","erosion","dilation","opening"]
b=plt.bar(k,[S["pixels"][i] for i in k],color="#2a7fb8"); plt.bar_label(b); plt.ylabel("White pixels (count)"); plt.ylim(0,1650); plt.savefig("outputs/bars.png",dpi=160,bbox_inches="tight")
plt.figure(figsize=(7,3.8))
for n in ["square","cross"]: plt.plot([1,2,3],[S["sensitivity"][n+str(i)]["pixels"] for i in (1,2,3)],"o-",label=n)
plt.xticks([1,2,3]); plt.xlabel("Iterations (n)"); plt.ylabel("White pixels after opening"); plt.legend(); plt.savefig("outputs/sens.png",dpi=160,bbox_inches="tight")
