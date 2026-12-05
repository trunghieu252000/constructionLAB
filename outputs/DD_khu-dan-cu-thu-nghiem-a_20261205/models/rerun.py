import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_all as R  # prints CFO originals; we ignore
from dcf_model import A, summary
from dataclasses import replace
base, bad, worst = R.base, R.bad, R.worst
c2c0 = summary(base)['meta']['c2c_total']
print("\n\n######## PD RERUN ########  CFO base C2C =", round(c2c0,1))
def k(x): return x / c2c0
def row(n, a, offers=(1200, 400, 350)):
    s = R.S(a)
    out = [n, "C2C=%.1f" % s['meta']['c2c_total'], "FV=%.1f" % s['residual']]
    for o in offers:
        t = R.S(replace(a, offer=o))
        out.append("@%d NPV=%.1f peak=%.1f" % (o, t['npv'], t['peak']))
    print(" | ".join(out))
row("CFO base", base)
row("Base + QC base 639", replace(base, cost_mult=k(639.0)))
row("Base + QC xau 822", replace(base, cost_mult=k(822.1)))
row("Base + QC xau 822 + delay 12m", replace(base, cost_mult=k(822.1), delay_q=4))
row("Base + QC xau 822 + delay 18m", replace(base, cost_mult=k(822.1), delay_q=6))
row("Bad (CFO) + QC xau 822", replace(bad, cost_mult=k(822.1)))
row("Worst (CFO) + QC worst 1108", replace(worst, cost_mult=k(1108.3)))
row("Worst + QC1108 + NOXH 75", replace(worst, cost_mult=k(1108.3), noxh_cash=75.0))
# delay 24m peak at 400 on realistic base
row("Base+QC822+delay24m", replace(base, cost_mult=k(822.1), delay_q=8))
# price LK needed for FV=400 under realistic base
rb = replace(base, cost_mult=k(822.1), delay_q=4)
for target in (400, 350):
    lo, hi = 0.5, 3.0
    for _ in range(60):
        mid = (lo+hi)/2
        if R.S(replace(rb, price_mult=mid))['residual'] < target: lo = mid
        else: hi = mid
    print("realistic base: LK price for FV=%d -> %.2f ty/can" % (target, 15*mid))
# land fee paid scenario (Seller truthful 70%) vs unpaid on realistic base
row("RB + land 100% unpaid", replace(rb, land_fee_unpaid_share=1.0))
row("RB + land 100% unpaid + coc", replace(rb, land_fee_unpaid_share=1.0, coc_accelerate=True, debt_accrued=33.0))
