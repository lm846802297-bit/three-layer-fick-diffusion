"""Outward enclosures of the frozen first-edge five-moment projection."""
from concurrent.futures import ProcessPoolExecutor
import json
import os
from pathlib import Path

from flint import acb, arb
from certify_first_edge_continuation import EDGE_RATE, THETA_ONE_BRACKET
from certify_interpolation import (B, C, DELTA, DX, ERROR, GROUND, NODES, ONE, ZERO,
                                   box, dec, jets, levy_log, rat, segment)

EDGE = segment(*THETA_ONE_BRACKET)
CUT = dec(".0015")
WIDTH = EDGE-2*CUT
INPUT = Path(__file__).with_name("robin_first_edge_polynomial_variance_projection_input.json")
PARAM = json.loads(INPUT.read_text(encoding="utf-8"))["test_polynomial"]["coefficients_ascending_powers"]
POLY = [dec(x) for x in PARAM]
COUNT = 16384

def density(t, channel):
    combined = channel!="Z"
    theta = ZERO if channel=="X" else ONE
    d = DX+theta*DELTA if combined else DELTA
    u=d/(2*t.sqrt())
    assert dec(".65")<u<dec("4.2")
    moments,_=jets(theta,u,combined)
    j,j1,j2=moments[:3]
    assert j>0
    f=(C*t-u*u).exp()*(u/t.sqrt())**(2 if combined else 1)*j/(arb.pi()*t).sqrt()
    q=(C*t+u*u+j1/j)/t
    curvature=((j1/j)**2-j2/j)/(t*t)
    return f,q,curvature

def gamma_at_edge(ft, qt):
    beta=EDGE.sqrt()
    u=(DX+DELTA)/(2*beta)
    integral=ONE
    for y,weight in NODES:
        lz,h,h2,n,v2,v3=levy_log(acb(u,y),beta,(u/beta).lower())
        ng=n*(1+v2/3)*(1-(rat(1,3)+v2)/(1+v2/3)*v3)
        # X(Q) B(Q)/(1+c/Q^2); the factor 1+c/Q^2 cancels exactly.
        transform=(1+GROUND*h2)*(1+v3)*lz.exp()/((1+rat(4,5)*h)*(1+B*h2)*ng)
        integral+=weight*(transform.real-1)
    cdf=(C*EDGE-u*u).exp()*(integral+ERROR)/(arb.pi()*EDGE).sqrt()
    hazard=ft/cdf
    return (hazard-qt)*(hazard+(EDGE_RATE-hazard)*(hazard-qt)/(EDGE_RATE+hazard))

def compact_chunk(start):
    sums=[ZERO]*6
    for i in range(start,start+64):
        v=CUT+WIDTH*box(rat(i,COUNT),rat(i+1,COUNT))
        x=(v-dec(".0108"))/dec(".005")
        p=ZERO
        for coef in reversed(POLY):
            p=p*x+coef
        fx,q,cx=density(v,"X")
        fz=density(EDGE-v,"Z")[0]
        for k,item in enumerate((ONE,p,p*p,q,q*p,cx)):
            sums[k]+=fx*fz*item
    # Dyadic endpoints preserve outward enclosures across worker processes.
    return [tuple(tuple(int(k) for k in end.man_exp()) for end in (v.lower(),v.upper()))
            for v in sums]

def certify():
    ft,qt,_=density(EDGE,"T")
    gamma=gamma_at_edge(ft,qt)
    with ProcessPoolExecutor(max_workers=min(8,os.cpu_count() or 1)) as pool:
        chunks=list(pool.map(compact_chunk,range(0,COUNT,64)))
    vals=[sum((arb(a).union(arb(b)) for a,b in column),ZERO)*WIDTH/(COUNT*ft)
          for column in zip(*chunks)]
    m0,mp,mp2,mq,mqp,ix=vals
    den=m0*mp2-mp*mp
    assert den>0
    proj=(m0*mqp-mq*mp)**2/den
    fx,_,cx=density(CUT,"X")
    left=CUT*fx*cx*density(EDGE-CUT,"Z")[0]/ft
    # The full delay density increases up to CUT, since its score is
    # decreasing there and positive at CUT. Hence F_Z(CUT) <= CUT*f_Z(CUT).
    fz,qz,_=density(CUT,"Z")
    assert qz>0
    right_peak=ZERO
    for i in range(64):
        v=EDGE-CUT+CUT*box(rat(i,64),rat(i+1,64))
        fx,_,cx=density(v,"X")
        right_peak=right_peak.max((fx*cx).upper())
    right=CUT*fz*right_peak/ft
    margin=proj-ix-left-right+gamma
    print("Full-transfer projection, edge", EDGE,"compact cut",CUT,"cells",COUNT)
    print("Moments m0, mP, mP2, mq, mqP",*vals[:5])
    print("Projection, compact curvature integral",proj,ix)
    print("Left/right endpoint upper bounds and Gamma",left.upper(),right.upper(),gamma)
    print("Full first-edge projection margin, lower and upper",margin.lower(),margin.upper(),flush=True)
    assert margin>0 and left>0 and right>0

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    certify()
