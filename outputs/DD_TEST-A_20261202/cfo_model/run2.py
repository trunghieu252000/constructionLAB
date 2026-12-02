import copy
from model import *
from np_shim import brentq
for n in SCEN:
    r = run(scen(n))
    print('\n==', n)
    for k in ['value','npv_at_offer','irr','peak','peak_m','cum2','cum6','cum12','cum24','profit_undisc','tot_in','tot_out','gdv_total','hard_all','infra_rem','rework','land_rem','refund','late_pen','cit','bank_int','hold','ga','sales','contractor','hidden_tax','noxh','bank_pen','C','H']:
        v=r[k]
        print(f"  {k:14s}", (f"{vnd(v):,d}" if isinstance(v,float) and k not in ('irr',) else v))
    # undiscounted net before price & time cost
    net = r['tot_in']-r['tot_out']
    print('  net_undisc_before_price', f"{vnd(net):,d}", ' time_risk_cost', f"{vnd(net-r['value']):,d}")
print('\n-- Gia tri von gop theo gia ban (trieu/m2) x kich ban nghia vu (hurdle mac dinh)')
for pr in [30,35,40,45,50,55,60]:
    row=[]
    for n in SCEN:
        row.append(f"{vnd(run(scen(n, price=pr))['value']):>20,d}")
    print(pr, *row)
print('\n-- value theo hurdle (CO_SO)')
for h in [0.12,0.15,0.18,0.20,0.22]:
    print(h, f"{vnd(run(scen('CO_SO', hurdle=h))['value']):,d}")
# IRR sens
print('\n-- IRR @350 sens')
sens = [('Co so', {}), ('Gia -10', dict(price_adj=-0.10)), ('Gia -20', dict(price_adj=-0.20)),('Gia -30', dict(price_adj=-0.30)),
 ('CP +15', dict(cost_up=0.15)),('CP +30', dict(cost_up=0.30)),('PL +12', dict(legal_add=12)),('PL +24', dict(legal_add=24)),
 ('LS +2', dict(rate_add=0.02)),('LS +4', dict(rate_add=0.04)),('Ban cham 50%', dict(absorb_mult=2.0))]
for lab,ex in sens:
    p=copy.deepcopy(BASE); p.update(ex); r=run(p)
    print(f"{lab:14s} value={vnd(r['value']):>18,d} npv350={vnd(r['npv_at_offer']):>19,d} irr={r['irr']*100:6.1f}% peak={vnd(r['peak']):>19,d} m{r['peak_m']} profit350={vnd(r['profit_undisc']):>19,d}")
# Gia toi da de dat IRR = hurdle khi gia tri = value; also price at which undisc profit = 0
for n in SCEN:
    r=run(scen(n)); print(n,'gia hoa von khong chiet khau (lai=0):', f"{vnd(r['tot_in']-r['tot_out']):,d}")
# Combined double: price -20 & legal +12 in base
