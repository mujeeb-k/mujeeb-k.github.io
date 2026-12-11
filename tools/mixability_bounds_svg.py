#!/usr/bin/env python3
"""Inline SVG: L/δ³, V_P/δ³ (eq. VP) and V_EP/δ³ (Appendix A) on 0 < δ ≤ 1/26.

Each normalized bound is evaluated from its rational expression with the δ³
factor already divided out, in exact arithmetic, so nothing cancels near 0.
"""
from fractions import Fraction as F
import sys


def L(d):   # eq. (1) divided by δ³
    return F(144) * (5 - 82 * d) / (125 * (1 - 4 * d))


def VP(d):  # eq. (3) divided by δ³
    return F(36) * (1792*d**5 - 7296*d**4 + 7504*d**3 - 1560*d**2 + 119*d - 4) / (
        25 * (4*d - 1)**3 * (8*d**2 - 12*d + 1))


def VEP(d):  # Appendix A, V_EP divided by δ³
    return F(6) * (512*d**5 - 1920*d**4 + 1888*d**3 - 392*d**2 + 30*d - 1) / (
        (4*d - 1)**3 * (8*d**2 - 12*d + 1))


DMAX = F(1, 26)
W, H = 640, 340
ml, mr, mt, mb = 64, 150, 14, 52
pw, ph = W - ml - mr, H - mt - mb
YMIN, YMAX = 2.4, 6.15


def X(d):
    return ml + float(d / DMAX) * pw


def Y(v):
    return mt + (YMAX - float(v)) / (YMAX - YMIN) * ph


N = 240
ds = [DMAX * F(i, N) for i in range(1, N + 1)]


def path(f, d0=None):
    pts = []
    if d0 is not None:  # limit value at δ = 0 (open end, not a plotted value of V)
        pts.append((X(0), Y(d0)))
    pts += [(X(d), Y(f(d))) for d in ds]
    return "M" + " L".join("%.2f %.2f" % p for p in pts)


assert all(L(d) <= VP(d) < F(144, 25) for d in ds)
assert all(VP(d) <= VEP(d) for d in ds)

o = []
o.append('<svg class="bounds-svg" viewBox="0 0 %d %d" role="img" aria-labelledby="mx-bounds-t">' % (W, H))
o.append('<title id="mx-bounds-t">Lower bound L(δ)/δ³, upper bound V_P(δ)/δ³ and equal-partner value V_EP(δ)/δ³ for 0 &lt; δ ≤ 1/26</title>')
# axes and grid
for v in (3, 4, 5):
    o.append('<line class="g" x1="%d" x2="%d" y1="%.2f" y2="%.2f"/>' % (ml, ml + pw, Y(v), Y(v)))
    o.append('<text class="t" x="%d" y="%.2f" text-anchor="end" dy=".35em">%d</text>' % (ml - 8, Y(v), v))
o.append('<line class="ax" x1="%d" x2="%d" y1="%d" y2="%d"/>' % (ml, ml + pw, mt + ph, mt + ph))
o.append('<line class="ax" x1="%d" x2="%d" y1="%d" y2="%d"/>' % (ml, ml, mt, mt + ph))
for d, lab in ((F(0), "0"), (F(1, 100), "0.01"), (F(2, 100), "0.02"), (F(3, 100), "0.03"), (DMAX, "1/26")):
    o.append('<line class="ax" x1="%.2f" x2="%.2f" y1="%d" y2="%d"/>' % (X(d), X(d), mt + ph, mt + ph + 5))
    o.append('<text class="t" x="%.2f" y="%d" text-anchor="middle">%s</text>' % (X(d), mt + ph + 19, lab))
o.append('<text class="t ax-l" x="%.2f" y="%d" text-anchor="middle">δ</text>' % (ml + pw / 2, H - 6))
o.append('<text class="t ax-l" transform="translate(16 %.2f) rotate(-90)" text-anchor="middle">bound / δ³</text>' % (mt + ph / 2))
# reference level 144/25
o.append('<line class="ref" x1="%d" x2="%d" y1="%.2f" y2="%.2f"/>' % (ml, ml + pw, Y(F(144, 25)), Y(F(144, 25))))
# curves
o.append('<path class="c-ep" d="%s"/>' % path(VEP, 6))
o.append('<path class="c-up" d="%s"/>' % path(VP, F(144, 25)))
o.append('<path class="c-lo" d="%s"/>' % path(L, F(144, 25)))
# labels at the right end
lx = ml + pw + 10
o.append('<text class="t lab" x="%d" y="%.2f" dy=".35em">equal-partner, V<tspan class="sub" dy="3">EP</tspan></text>' % (lx, Y(VEP(DMAX)) - 9))
o.append('<text class="t lab" x="%d" y="%.2f" dy=".35em">upper bound, V<tspan class="sub" dy="3">P</tspan></text>' % (lx, Y(VP(DMAX)) + 9))
o.append('<text class="t lab" x="%d" y="%.2f" dy=".35em">lower bound, L</text>' % (lx, Y(L(DMAX))))
o.append('<text class="t" x="%d" y="%.2f" text-anchor="end" dy=".35em">144/25</text>' % (ml - 8, Y(F(144, 25))))
o.append('</svg>')
sys.stdout.write("\n".join(o))
