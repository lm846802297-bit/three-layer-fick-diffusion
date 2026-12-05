"""Outward spectral brackets and modal traces for the manuscript's two new certificates."""
from math import floor

from mpmath import iv, mp


def unique_floor(x):
    integer = floor(mp.mpf(x.a))
    assert integer < x < integer + 1, x
    return integer


def propagate(k, ctx, geometry, *, nodes=False):
    """Return the right Robin residual, midpoint and wall values, norm, and node count.

    A layer is specified by (width, 1/sqrt(D)). The second layer ends at the source.
    The branch of atan2 need not agree across layers: only phase increments are used.
    """
    kappa, layers = geometry(ctx)
    y, p, norm = ctx.mpf(1), kappa/k, ctx.mpf(0)
    count = 0
    for layer, (width, inv_speed) in enumerate(layers):
        a, b, angle = y, inv_speed*p, k*width*inv_speed
        cs, sn = ctx.cos(angle), ctx.sin(angle)
        if nodes:
            first = -ctx.atan2(b, a)/ctx.pi - ctx.mpf(1)/2
            count += unique_floor(first + angle/ctx.pi) - unique_floor(first)
        norm += (a*a+b*b)*width/2 + ((a*a-b*b)*sn*cs/2 + a*b*sn*sn)/(k*inv_speed)
        y, p = a*cs+b*sn, (b*cs-a*sn)/inv_speed
        if layer == 1:
            midpoint = y
    return k*p + kappa*y, midpoint, y, norm, count


def root_box(fun, guess):
    root = mp.findroot(lambda x: fun(x, mp), guess)
    lo, hi = [mp.nstr(root + sign*mp.mpf("1e-54"), 80) for sign in (-1, 1)]
    assert fun(iv.mpf(lo), iv)*fun(iv.mpf(hi), iv) < 0
    return iv.mpf([lo, hi])


def full_modes(geometry, count):
    """Use a scan only to propose roots. Every accepted bracket has the requested Sturm index."""
    def residual(k, ctx):
        return propagate(k, ctx, geometry)[0]
    k0 = mp.mpf("0.01")
    previous = residual(k0, mp)
    modes = []
    for j in range(1, 30*count):
        k1 = mp.mpf(j)/5
        current = residual(k1, mp)
        if previous*current < 0:
            k = root_box(residual, (k0, k1))
            _, midpoint, wall, norm, nodes = propagate(k, iv, geometry, nodes=True)
            assert norm > 0 and nodes == len(modes)
            assert not modes or k*k > modes[-1][0]
            modes.append((k*k, midpoint, wall, norm))
            if len(modes) == count:
                return modes
        previous, k0 = current, k1
    raise ArithmeticError("Full Sturm prefix incomplete")
