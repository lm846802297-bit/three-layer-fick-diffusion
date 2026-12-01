"""Rebuild the two vector figures from the same layer data as the certificates."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, MaxNLocator
from mpmath import mp, iv
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "research"))
from spectral import spectrum
from certify_prescribed_example import geometry
from manuscript_modes import full_modes

INK = "#164f69"
STEADY = "#984e25"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "font.size": 9, "mathtext.fontset": "stix",
    "axes.linewidth": .65, "axes.spines.top": False, "axes.spines.right": False,
    "axes.labelsize": 11, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "xtick.major.width": .6, "ytick.major.width": .6, "pdf.fonttype": 42,
})


def base_axis(ax):
    ax.axhline(0, color="#454848", linewidth=.75, zorder=1)
    ax.set_xlabel(r"$t$")
    ax.grid(axis="y", linewidth=.4, color="#d5dadc", zorder=0)


def root_markers(ax, xs):
    ax.plot(xs, np.zeros(len(xs)), "o", color=INK, markerfacecolor="white",
            markersize=4, markeredgewidth=1, zorder=5)


def fixed_example(out):
    d = -9009/106259009
    lam, coeff = spectrum(120)
    def delta(ts):
        return d - coeff @ np.exp(-np.outer(lam, ts))
    roots = [.013569415, .0837375085, .5967649475]
    fig, (ax, zoom) = plt.subplots(1, 2, figsize=(6.15, 2.4),
                                   gridspec_kw={"width_ratios": [1.7, 1]})
    fig.subplots_adjust(left=.095, right=.984, bottom=.23, top=.93, wspace=.36)
    for target in (ax, zoom):
        base_axis(target)
    t = np.geomspace(.006, 2, 850)
    ax.plot(t, 1e3*delta(t), color=INK, linewidth=1.65)
    ax.axhline(1e3*d, color=STEADY, linestyle=(0,(4,3)), linewidth=1)
    ax.set_xscale("log")
    ax.set_xlim(.006,2)
    ax.set_xticks([.01,.03,.1,.3,1])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}"))
    ax.set_ylabel(r"$10^3\,\Delta(t)$")
    ax.yaxis.set_major_locator(MaxNLocator(5))
    root_markers(ax, roots)
    t = np.linspace(.005,.015,400)
    zoom.plot(t, 1e6*delta(t), color=INK, linewidth=1.65)
    zoom.set_xlim(.005, .015)
    zoom.set_xticks([.006,.010,.014])
    zoom.set_ylabel(r"$10^6\,\Delta(t)$")
    root_markers(zoom, roots[:1])
    fig.savefig(out / "fixed-capture.pdf", metadata={"Title":"Fixed three-crossing benchmark"})
    plt.close(fig)


def late_example(out):
    mp.dps, iv.dps = 80, 68
    kappa, layers = geometry(mp)
    rl = 1/kappa+sum(w*u*u for w,u in layers[:2])
    rr = 1/kappa+mp.mpf(1)/2
    d = (rr-rl)/(rr+rl)
    modes = full_modes(geometry, 16)
    lam = [mp.mpf(l.mid) for l,_,_,_ in modes]
    c = [mp.mpf((iv.mpf(str(kappa))*s*(1-v)/(l*n)).mid) for l,s,v,n in modes]
    def val(t):
        return float(mp.mpf("1e29")*(d-mp.fsum(b*mp.exp(-l*t) for l,b in zip(lam,c))))
    fig, ax = plt.subplots(figsize=(5.2,2.18))
    fig.subplots_adjust(left=.125,right=.98,bottom=.24,top=.94)
    base_axis(ax)
    ts = np.linspace(1.0155,1.066,460)
    ax.plot(ts, [val(mp.mpf(str(t))) for t in ts], color=INK, linewidth=1.8)
    ax.set_xlim(ts[0], ts[-1])
    ax.xaxis.set_major_locator(FixedLocator([1.02,1.03,1.04,1.05,1.06]))
    ax.yaxis.set_major_locator(MaxNLocator(5))
    ax.set_ylabel(r"$10^{29}\,\Delta(t)$")
    root_markers(ax, [1.02,1.04,1.06])
    ax.plot([1.03], [val(mp.mpf("1.03"))], marker="s", color=STEADY, markersize=4)
    fig.savefig(out / "late-capture.pdf", metadata={"Title":"A fixed rational late-crossing sample"})
    plt.close(fig)


if __name__ == "__main__":
    out = HERE / "figures"
    out.mkdir(exist_ok=True)
    fixed_example(out)
    late_example(out)
