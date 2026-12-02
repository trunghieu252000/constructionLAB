import sys, copy
sys.path.insert(0, '/home/user/constructionLAB/outputs/DD_TEST-A_20261202/cfo_model')
from model import *
QC = {'CO_SO':712.0, 'XAU':988.0, 'XAU_NHAT':1318.0}
def ctc(r): return r['hard_all']+r['infra_rem']+r['rework']
def solve(n, nsa=40000, **ex):
    lo, hi = 5.0, 60.0
    for _ in range(80):
        mid=(lo+hi)/2
        r=run(scen(n, hard_unit=mid, nsa=nsa, **ex))
        if ctc(r) < QC[n]: lo=mid
        else: hi=mid
    return mid
for n in QC:
    r0=run(scen(n))
    print(f"\n== {n}: CFO ctc={ctc(r0):.1f} (hard {r0['hard_all']:.1f} infra {r0['infra_rem']:.1f} rework {r0['rework']:.1f}) value={r0['value']:.1f} peak={r0['peak']:.1f} m{r0['peak_m']} profit@350={r0['profit_undisc']:.1f}")
    for nsa in (40000, 43333):
        hu=solve(n, nsa=nsa)
        r=run(scen(n, hard_unit=hu, nsa=nsa))
        print(f"  QC-ctc nsa={nsa}: hard_unit_eq={hu:.2f} ctc={ctc(r):.1f} value={r['value']:.1f} npv@350={r['npv_at_offer']:.1f} peak={r['peak']:.1f} m{r['peak_m']} profit@350={r['profit_undisc']:.1f} cum2={r['cum2']:.1f} cum12={r['cum12']:.1f}")
        r5=run(scen(n, hard_unit=hu, nsa=nsa, price_offer=0.0))
        print(f"     price=0: peak={r5['peak']:.1f} m{r5['peak_m']} value={r5['value']:.1f}")
# base with QC ctc, contractor at QC level 30
hu=solve('CO_SO'); r=run(scen('CO_SO', hard_unit=hu, contractor=30.0)); print('\nCO_SO QC ctc + contractor 30:', round(r['value'],1))
# base with QC ctc + legal +12 (realistic timeline: du dieu kien ban T18-24)
for la in (6,12):
    r=run(scen('CO_SO', hard_unit=hu, legal_add=la)); print('CO_SO QC ctc legal+',la, 'value', round(r['value'],1), 'peak', round(r['peak'],1), r['peak_m'])
r=run(scen('CO_SO', hard_unit=hu, legal_add=12, restart=12)); print('CO_SO QC ctc legal+12 restart12', round(r['value'],1), 'peak', round(r['peak'],1), r['peak_m'])
# break-even price base QC ctc
from np_shim import brentq
print('BE price QC base', brentq(lambda pr: run(scen('CO_SO', hard_unit=hu, price=pr))['value']-350, 10, 300))
print('BE price QC base value=0', brentq(lambda pr: run(scen('CO_SO', hard_unit=hu, price=pr))['value'], 10, 300))
hu2=solve('CO_SO', nsa=43333)
print('BE price QC base nsa43333 value=0', brentq(lambda pr: run(scen('CO_SO', hard_unit=hu2, nsa=43333, price=pr))['value'], 10, 300))
print('BE price QC base nsa43333 value=350', brentq(lambda pr: run(scen('CO_SO', hard_unit=hu2, nsa=43333, price=pr))['value']-350, 10, 300))
