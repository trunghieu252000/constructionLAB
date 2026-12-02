from model import *
b = run(scen('CO_SO')); w = run(scen('XAU_NHAT'))
print('CTC incr worst-base', vnd((w['hard_all']+w['rework']) - (b['hard_all']+b['rework'])))
l24 = run(dict(BASE, legal_add=24)); l12 = run(dict(BASE, legal_add=12))
print('legal +24 value drop', vnd(b['value']-l24['value']), ' +12', vnd(b['value']-l12['value']))
print('margin base %', b['profit_undisc']/1400*100)
print('step-up: book eq assumed', 497-150-80-90, 'tax on premium', vnd((350-(497-150-80-90))*0.20))
clean = run(dict(BASE, bank=0, contractor=0, land_total0=0, hidden_tax=0))
print('value clean company (Seller tra NH, nha thau, SDD, thue truoc closing)', vnd(clean['value']))
for pr in [5, 57.6]:
    r = run(dict(BASE, price_offer=pr)); print('price', pr, 'peak', vnd(r['peak']), 'm', r['peak_m'], 'irr', r['irr'], 'cum2', vnd(r['cum2']))
for n in SCEN:
    r = run(scen(n, price_offer=5)); print(n, 'peak@5', vnd(r['peak']), r['peak_m'])
# combined sensitivity: price -20 & legal +12
for lab, ex in [('Gia-20 & PL+12', dict(price_adj=-0.2, legal_add=12)), ('CP+15 & ban cham', dict(cost_up=0.15, absorb_mult=2.0))]:
    r = run(dict(BASE, **ex)); print(lab, vnd(r['value']))
# timeline
print('base C,H', b['C'], b['H'], 'worst H', w['H'])
print('base margin on cost')
