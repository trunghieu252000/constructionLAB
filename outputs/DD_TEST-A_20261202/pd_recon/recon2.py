import sys
sys.path.insert(0, '/home/user/constructionLAB/outputs/DD_TEST-A_20261202/cfo_model')
from recon import *
for n in QC:
    hu=solve(n); r=run(scen(n, hard_unit=hu)); r0=run(scen(n, hard_unit=hu, price_offer=0.0))
    print(n, 'value', vnd(r['value']), 'npv350', vnd(r['npv_at_offer']), 'peak', vnd(r['peak']), r['peak_m'], 'loss', vnd(r['profit_undisc']), 'cum2', vnd(r['cum2']), 'cum12', vnd(r['cum12']), 'peak@0', vnd(r0['peak']))
