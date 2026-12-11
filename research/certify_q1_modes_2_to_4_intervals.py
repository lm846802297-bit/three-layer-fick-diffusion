#!/usr/bin/env python3
"""Continuous-Q1 interval enclosures for characteristic roots near modes 2--4."""
import json, platform, sys
import mpmath as mp
iv=mp.iv; iv.dps=60; mp.mp.dps=80; I=iv.mpf
rel=I(['-1e-10','1e-10'])
D1=I(25)*(1+rel); D2=I('0.25')*(1+rel); D3=I(1)*(1+rel)
z=I(25)/66*(1+rel); h1=z; h2=I('.5')-z; h3=I('.5')
kL=I(4)*(1+rel); kR=I(['3.9999999931','4.0000000069'])
def mm(A,B): return [[sum(A[i][q]*B[q][j] for q in range(2)) for j in range(2)] for i in range(2)]
def add(A,B): return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def layer(k,h,D):
 sd=iv.sqrt(D); q=k*h/sd; s=iv.sin(q); c=iv.cos(q); qk=h/sd
 T=[[c,s/(sd*k)],[-sd*k*s,c]]
 Tk=[[-s*qk,(c*qk*k-s)/(sd*k*k)],[-sd*(s+k*c*qk),-s*qk]]
 return T,Tk
def F(k):
 T1,K1=layer(k,h1,D1); T2,K2=layer(k,h2,D2); T3,K3=layer(k,h3,D3)
 A=mm(T2,T1); Ak=add(mm(K2,T1),mm(T2,K1))
 M=mm(T3,A); Mk=add(mm(K3,A),mm(T3,Ak))
 y=M[0][0]+M[0][1]*kL; p=M[1][0]+M[1][1]*kL
 yk=Mk[0][0]+Mk[0][1]*kL; pk=Mk[1][0]+Mk[1][1]*kL
 return kR*y+p,kR*yk+pk
def fmt(x): return [mp.nstr(mp.mpf(x.a),55),mp.nstr(mp.mpf(x.b),55)]
brackets={'root_near_mode_2':('3.9748','3.9754'),'root_near_mode_3':('7.2952','7.2965'),'root_near_mode_4':('11.575','11.5775')}
out={}
for name,(aa,bb) in brackets.items():
 L,R=I(aa),I(bb); fL,_=F(L); fR,_=F(R); _,fp=F(I([aa,bb]))
 assert ((fL.b<0 and fR.a>0 and fp.a>0) or (fL.a>0 and fR.b<0 and fp.b<0))
 X=I([aa,bb]); steps=[]
 for j in range(8):
  c=(X.a+X.b)/2; fc,_=F(c); _,fx=F(X)
  Y=c-fc/fx; lo=max(X.a,Y.a); hi=min(X.b,Y.b); assert lo<=hi
  X=I([lo,hi]); steps.append(fmt(X))
 lam=X*X
 out[name]={'initial_bracket':[aa,bb],'F_left':fmt(fL),'F_right':fmt(fR),'F_k':fmt(fp),'newton_steps':steps,'k_interval':fmt(X),'lambda_interval':fmt(lam)}
print(json.dumps({'artifact':'Q1 continuous-box characteristic-root enclosures near benchmark modes 2-4','arithmetic':'mpmath.iv outward interval arithmetic','precision_decimal_digits':iv.dps,'roots':out},indent=2))
