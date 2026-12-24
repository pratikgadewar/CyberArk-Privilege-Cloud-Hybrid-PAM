"""Render conceptual hybrid architecture and offline planning diagram."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig,ax=plt.subplots(figsize=(14.5,8.5),dpi=150)
fig.patch.set_facecolor('#F4F7FA');ax.set_facecolor('#F4F7FA')
ax.set_xlim(0,14.5);ax.set_ylim(0,8.5);ax.axis('off')
navy='#153D52';teal='#176A70';grey='#526979';amber='#956529';border='#B7CDD7'
def box(x,y,w,h,title,body,fc='#FFFFFF',ec=border,tc=navy,ts=12.5,bs=10):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.025,rounding_size=.13',fc=fc,ec=ec,lw=1.35))
    ax.text(x+.20,y+h-.25,title,fontsize=ts,color=tc,fontweight='bold',va='top')
    ax.text(x+.20,y+h-.74,body,fontsize=bs,color=tc,va='top',linespacing=1.4)
def arrow(a,b,c,d,color=grey,ls='-'):
    ax.add_patch(FancyArrowPatch((a,b),(c,d),arrowstyle='-|>',mutation_scale=13,lw=1.5,color=color,linestyle=ls,shrinkA=0,shrinkB=0))
ax.text(.45,8.12,'Privilege Cloud | Hybrid PAM reference',fontsize=23,fontweight='bold',color=navy,va='top')
ax.text(.47,7.61,'Conceptual service boundaries and independent migration planning model',fontsize=11,color=grey,va='top')
ax.text(.48,7.04,'LOGICAL SERVICE RELATIONSHIPS',fontsize=10.5,fontweight='bold',color=teal)
box(.5,5.16,3.7,1.65,'Identity & users','Enterprise identity provider\nSSO / MFA and lifecycle')
box(5.0,5.16,4.5,1.65,'Privilege Cloud service','Tenant access and policy controls\nSupported PAM workflows',fc='#153D52',ec='#153D52',tc='white')
box(10.3,5.16,3.7,1.65,'Customer integration','Approved connectors / paths\nCustomer dependency owners')
arrow(4.2,5.96,5.0,5.96,teal)
arrow(9.5,5.96,10.3,5.96,teal)
box(10.3,3.56,3.7,1.13,'Protected workloads','Hybrid targets and applications',fc='#FFFFFF',ts=11.9,bs=9.1)
arrow(12.15,5.16,12.15,4.69)
box(.5,3.56,9.0,1.13,'Shared responsibility review','Service agreement · identity governance · audit · integration health · business continuity',fc='#E6F1F1',ec='#9DC4C2',tc=teal,ts=11.9,bs=9.3)
ax.plot([.5,14.0],[3.19,3.19],color=border,lw=1)
ax.text(.48,2.96,'OFFLINE WAVE PLANNER  |  SYNTHETIC METADATA ONLY',fontsize=10.5,fontweight='bold',color=teal)
box(.5,1.06,3.1,1.55,'Readiness inputs','Tenant / identity / audit\nConnector & account reviews')
box(4.0,1.06,3.1,1.55,'Atomic groups','Preserve dependencies\nCheck capacity & pilot',fc='#E6F1F1',ec='#9DC4C2',tc=teal)
box(7.5,1.06,3.1,1.55,'Proposed waves','Pilot first · later waves\nHuman review required',fc='#153D52',ec='#153D52',tc='white')
box(11.0,1.06,3.0,1.55,'HOLD if blocked','Missing evidence /\ndependency / capacity',fc='#FFF4E6',ec='#DBB47E',tc=amber)
arrow(3.6,1.85,4.0,1.85,teal);arrow(7.1,1.85,7.5,1.85,teal)
ax.text(.5,.55,'No live tenant, network connections or migration actions. Exact supported topology depends on the service and tenant.',fontsize=9.3,color=grey)
fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
fig.savefig(Path(__file__).with_name('hybrid-reference.png'),facecolor=fig.get_facecolor())
