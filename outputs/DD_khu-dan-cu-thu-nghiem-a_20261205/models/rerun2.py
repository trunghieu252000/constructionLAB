import sys, io, contextlib
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import run_all as R
from dcf_model import summary
from dataclasses import replace
c2c0 = summary(R.base)['meta']['c2c_total']; k = lambda x: x / c2c0
rb = replace(R.base, cost_mult=k(822.1), delay_q=4)
clean = lambda a: replace(a, debt=0.0, land_fee_unpaid_share=0.0, th_locked=0, th_locked_paid=0.0, contractor_debt=0.0)
for n, a in [("clean CFO base", clean(R.base)), ("clean QC639 no delay", clean(replace(R.base, cost_mult=k(639.0)))),
             ("clean realistic (QC822,+12m)", clean(rb))]:
    print(n, "FV=%.1f" % R.S(a)['residual'])
for target, a, lab in [(1200, rb, "realistic"), (200, rb, "realistic")]:
    lo, hi = 0.3, 4.0
    for _ in range(60):
        mid = (lo+hi)/2
        if R.S(replace(a, price_mult=mid))['residual'] < target: lo = mid
        else: hi = mid
    print(lab, "LK price for FV=%d -> %.2f ty/can (x%.2f)" % (target, 15*mid, mid))
for o in (0, 100, 150, 200):
    s = R.S(replace(rb, offer=o)); print("realistic base @%d NPV=%.1f peak=%.1f" % (o, s['npv'], s['peak']))
w = replace(R.worst, cost_mult=k(1108.3))
for o in (0, 150, 200):
    s = R.S(replace(w, offer=o)); print("worst+QC1108 @%d NPV=%.1f peak=%.1f" % (o, s['npv'], s['peak']))
# peak timing realistic base @200
s = R.S(replace(rb, offer=200)); cum = s['cum']; q = cum.index(min(cum)); print("peak quarter realistic@200:", q)
s = R.S(replace(w, offer=200)); cum = s['cum']; q = cum.index(min(cum)); print("peak quarter worst@200:", q)
