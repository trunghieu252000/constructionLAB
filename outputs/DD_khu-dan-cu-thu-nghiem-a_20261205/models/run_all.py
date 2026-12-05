import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dcf_model as M
from dcf_model import A, summary, vnd
from dataclasses import replace

def irr_grid(flows):
    f = lambda r: sum(c / (1 + r) ** i for i, c in enumerate(flows))
    grid = [-0.30 + i * 0.0005 for i in range(int(1.30 / 0.0005))]
    prev = f(grid[0])
    for r0, r1 in zip(grid, grid[1:]):
        v = f(r1)
        if prev * v <= 0:
            lo, hi = r0, r1
            for _ in range(80):
                mid = (lo + hi) / 2
                if f(lo) * f(mid) <= 0: hi = mid
                else: lo = mid
            return (1 + (lo + hi) / 2) ** 4 - 1
        prev = v
    return float('nan')

def S(a):
    s = summary(a); s['irr'] = irr_grid(s['eq']); return s

def fmt(x): return f"{vnd(x):,}"
base = A()
# Kich ban
bad = replace(base, price_mult=0.90, cost_mult=1.15, delay_q=4, rate_shift=0.02,
              land_fee_unpaid_share=1.0, contractor_debt=53.0, debt_accrued=16.5)
worst = replace(base, price_mult=0.80, cost_mult=1.30, delay_q=8, rate_shift=0.04, sales_speed=0.5,
                land_fee_unpaid_share=1.0, land_fee_redeterm=1.30, land_late_interest_pct=0.219,
                noxh_cash=60.0, coc_accelerate=True, debt_accrued=33.0, contractor_debt=80.0,
                tax_history=30.0, extra_locked_units=10, locked_ratio=0.70, late_penalty_rate=0.12,
                hist_cost_basis=400.0)
print("=== 3 KICH BAN ===")
for n, a in [("Co so", base), ("Xau", bad), ("Xau nhat", worst)]:
    s = S(a); m = s['meta']
    print(n, "| NPV@1200:", fmt(s['npv']), "| IRR:", round(s['irr']*100, 1) if s['irr']==s['irr'] else 'n/a',
          "| Gia tri hop ly (residual):", fmt(s['residual']), "| Peak funding:", fmt(s['peak']),
          "| LN chua chiet khau sau gia mua:", fmt(s['undisc_after_price']), "| payback_q:", s['payback_q'])
    print("   GDV:", fmt(m['total_rev']), "C2C:", fmt(m['c2c_total']), "Dat+NOXH:", fmt(m['land_due']),
          "Thue TNDN:", fmt(m['tax']), "totals:", {k: round(v,1) for k,v in s['totals'].items()})
print("\n=== DO NHAY 1 BIEN (tu Co so) ===")
sens = [("Gia ban -10%", dict(price_mult=0.9)), ("Gia ban -20%", dict(price_mult=0.8)), ("Gia ban -30%", dict(price_mult=0.7)),
        ("Chi phi XD +15%", dict(cost_mult=1.15)), ("Chi phi XD +30%", dict(cost_mult=1.30)),
        ("Phap ly +12 thang", dict(delay_q=4)), ("Phap ly +24 thang", dict(delay_q=8)),
        ("Lai suat +2 diem", dict(rate_shift=0.02)), ("Lai suat +4 diem", dict(rate_shift=0.04)),
        ("Toc do ban cham 50%", dict(sales_speed=0.5))]
b = S(base)
print("Co so | residual", fmt(b['residual']), "| NPV", fmt(b['npv']))
for n, kw in sens:
    s = S(replace(base, **kw))
    print(n, "| residual", fmt(s['residual']), "| d_residual", fmt(s['residual']-b['residual']),
          "| NPV@1200", fmt(s['npv']), "| IRR", round(s['irr']*100,1) if s['irr']==s['irr'] else 'n/a', "| peak", fmt(s['peak']))
print("\n=== BRIDGE tuan tu: Co so -> Xau nhat ===")
steps = [("Tien SDD: 100% chua co chung tu (thay vi 30%)", dict(land_fee_unpaid_share=1.0)),
         ("Tien SDD: xac dinh lai gia dat +30%", dict(land_fee_redeterm=1.30)),
         ("Tien cham nop tien SDD ~21,9% (0,03%/ngay x 730 ngay)", dict(land_late_interest_pct=0.219)),
         ("Nghia vu NOXH nop bang tien", dict(noxh_cash=60.0)),
         ("Ngan hang doi no truoc han (change of control) + lai treo", dict(coc_accelerate=True, debt_accrued=33.0)),
         ("No nha thau worst (80 ty thay vi 30 ty)", dict(contractor_debt=80.0)),
         ("Thue truy thu + phat lich su", dict(tax_history=30.0)),
         ("HD gop von: +10 HD chua cong bo, gia khoa 70%, phat cham ban giao 12%/nam", dict(extra_locked_units=10, locked_ratio=0.70, late_penalty_rate=0.12)),
         ("Co so tinh thue thap hon (chi phi lich su khong chung tu)", dict(hist_cost_basis=400.0)),
         ("Chi phi xay dung +30%", dict(cost_mult=1.30)),
         ("Gia ban -20%", dict(price_mult=0.80)),
         ("Phap ly cham +24 thang", dict(delay_q=8)),
         ("Lai suat/chi phi von +4 diem", dict(rate_shift=0.04)),
         ("Toc do ban cham 50%", dict(sales_speed=0.5))]
cur = base; prev = S(cur)['residual']
print("Gia chao:", fmt(1200)); print("Chenh lech dinh gia co so (gia chao - DCF co so):", fmt(-(1200-prev)), "-> Gia tri co so", fmt(prev))
for n, kw in steps:
    cur = replace(cur, **kw); r = S(cur)['residual']
    print(f"{n} | {fmt(r-prev)} | luy ke {fmt(r)}"); prev = r
print("Kiem tra = worst:", fmt(S(worst)['residual']))
print("\n=== HOA VON: gia lien ke can thiet de residual = 1.200 ty (Co so) ===")
lo, hi = 0.5, 3.0
for _ in range(60):
    mid = (lo+hi)/2
    if S(replace(base, price_mult=mid))['residual'] < 1200: lo = mid
    else: hi = mid
print("price_mult can:", round(mid,4), "=> LK", round(15*mid,2), "ty/can; TM", round(50*mid,1), "tr/m2; GDV", fmt(S(replace(base,price_mult=mid))['meta']['total_rev']))
print("\n=== BANG 2 CHIEU residual: gia LK (ty/can) x chi phi XD ===")
for p in [9, 12, 15, 18, 21]:
    row = [fmt(S(replace(base, price_mult=p/15, cost_mult=c))['residual']) for c in [1.0, 1.15, 1.30]]
    print(p, row)
print("\n=== Do nhay mo rong cho Xau nhat: gia -30% ===")
s = S(replace(worst, price_mult=0.70)); print("residual", fmt(s['residual']), "peak", fmt(s['peak']))
# Escrow sizing: tong nghia vu an worst (danh nghia)
hidden = dict(land=345*1.3*1.0 + 345*0.219 - 345*0.30, noxh=60, coc_accrued=33, contractor=80-30, tax=30,
              extra_contracts=10*90/35, penalty=S(worst)['meta']['penalty'])
print("\n=== Nghia vu an worst (danh nghia, tang them so voi co so) ===")
for k,v in hidden.items(): print(k, fmt(v))
print("tong", fmt(sum(hidden.values())))
