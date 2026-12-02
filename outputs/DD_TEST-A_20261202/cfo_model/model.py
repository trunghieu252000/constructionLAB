"""Mo hinh dong tien thang - TEST-A. Don vi noi bo: ty VND (float) -> xuat so nguyen VND.
TOAN BO tham so la GIA DINH CFO (Data Room trong), xem BASE."""
import copy, json, sys
import np_shim as npf
import np_shim as np

TY = 1_000_000_000
BASE = dict(
    # San pham (GIA DINH CFO)
    gfa=60000, nsa=40000, presold_nsa=8400, presold_value=252.0, presold_collected=90.0,
    price=35.0,           # trieu VND/m2 NSA, gia giao dich thuc gia dinh, chua VAT & phi bao tri
    price_adj=0.0,
    # Chi phi xay dung (GIA DINH CFO)
    hard_unit=12.0,       # trieu/m2 GFA (ket cau+MEP+hoan thien+ham)
    tho_share=0.45, tho_done=0.70,
    infra_total=100.0, infra_done=0.80,
    cost_up=0.0, remob=0.05, soft_pct=0.06, conting=0.05,
    rework_pct=0.05, kiem_dinh=3.0,
    holding_pm=0.3, ga_pm=0.5, sales_pct=0.03,
    # Thoi gian (thang ke tu closing)
    restart=6, cons=24, legal=12, legal_add=0, absorb=24, absorb_mult=1.0,
    # Tien SDD (GIA DINH CFO)
    land_total0=200.0, land_paid_pct=0.60, land_mult=1.2, land_surch=0.054, land_years=3, land_m=6,
    noxh=0.0,
    # No
    bank=150.0, bank_rate=0.10, bank_accel=False, bank_penalty=0.0,
    contractor=80.0, contractor_m=1,
    refund_share=0.0, refund_int=0.10, refund_years=3, late_pen=0.05,
    hidden_tax=10.0,
    # Thue TNDN
    cit=0.20, hist_cost=497.0,
    # Von
    hurdle=0.18, rate_add=0.0,
    price_offer=350.0, dep_pct=0.30, bal_m=2,
)

def run(p):
    p = copy.deepcopy(p)
    rate = p['bank_rate'] + p['rate_add']; hurdle = p['hurdle'] + p['rate_add']
    price = p['price'] * (1 + p['price_adj'])
    legal = p['legal'] + p['legal_add']
    absorb = int(round(p['absorb'] * p['absorb_mult']))
    C = p['restart'] + p['cons']; H = max(C + 3, legal + 3); G = H + 6
    T = max(G, legal + absorb + 8) + 13
    cf = {k: np.zeros(T + 1) for k in ['rev', 'presold', 'refund', 'hard', 'infra', 'rework', 'hold', 'ga', 'sales', 'land', 'noxh', 'bank_int', 'bank_prin', 'contractor', 'tax_hidden', 'late_pen', 'cit']}
    # --- Doanh thu ban moi
    r = p['refund_share']
    nsa_new = p['nsa'] - p['presold_nsa'] * (1 - r)
    per_m = nsa_new / absorb
    gdv_new = nsa_new * price / 1000.0  # ty
    for s in range(legal, legal + absorb):
        v = per_m * price / 1000.0
        cf['sales'][s] += v * p['sales_pct']
        if s < C:
            cf['rev'][s] += 0.30 * v
            ms = list(range(s + 1, C + 1)) or [C]
            for m in ms: cf['rev'][m] += 0.40 * v / len(ms)
            cf['rev'][H] += 0.25 * v; cf['rev'][G] += 0.05 * v
        elif s < H:
            cf['rev'][H] += 0.95 * v; cf['rev'][G] += 0.05 * v
        else:
            cf['rev'][s] += 0.95 * v; cf['rev'][min(s + 6, T)] += 0.05 * v
    # --- Khach hang gop von cu
    keep = 1 - r
    pv_val = p['presold_value'] * keep; coll = p['presold_collected'] * keep
    prog = max(0.70 * pv_val - coll, 0)
    ms = list(range(p['restart'] + 1, C + 1))
    for m in ms: cf['presold'][m] += prog / len(ms)
    cf['presold'][H] += 0.25 * pv_val; cf['presold'][G] += 0.05 * pv_val
    cf['late_pen'][H] += p['late_pen'] * pv_val
    refund_amt = p['presold_collected'] * r * (1 + p['refund_int'] * p['refund_years'])
    cf['refund'][3] += refund_amt
    # --- Chi phi
    hard_total = p['gfa'] * p['hard_unit'] / 1000.0
    hard_rem = hard_total * (1 - p['tho_share'] * p['tho_done'])
    hard_rem_adj = hard_rem * (1 + p['cost_up']) * (1 + p['remob'])
    hard_all = hard_rem_adj * (1 + p['soft_pct'] + p['conting'])
    for m in range(p['restart'] + 1, C + 1): cf['hard'][m] += hard_all / p['cons']
    infra_rem = p['infra_total'] * (1 - p['infra_done']) * (1 + p['cost_up'])
    for m in range(p['restart'] + 1, p['restart'] + 13): cf['infra'][m] += infra_rem / 12
    tho_done_val = hard_total * p['tho_share'] * p['tho_done']
    rework = (tho_done_val * p['rework_pct']) * (1 + p['cost_up']) + p['kiem_dinh']
    for m in range(3, 7): cf['rework'][m] += rework / 4
    for m in range(1, p['restart'] + 1): cf['hold'][m] += p['holding_pm']
    for m in range(1, G + 1): cf['ga'][m] += p['ga_pm']
    land_rem0 = p['land_total0'] * (1 - p['land_paid_pct'])
    land_rem = land_rem0 * p['land_mult'] * (1 + p['land_surch'] * p['land_years'])
    cf['land'][p['land_m']] += land_rem
    cf['noxh'][12] += p['noxh']
    cf['contractor'][p['contractor_m']] += p['contractor']
    cf['tax_hidden'][6] += p['hidden_tax']
    # --- Ngan hang
    bal = p['bank']
    if p['bank_accel']:
        cf['bank_prin'][1] += bal; cf['bank_int'][1] += p['bank_penalty'] + bal * rate / 12; bal = 0
    else:
        for m in range(1, T + 1):
            cf['bank_int'][m] += bal * rate / 12
            if legal <= m < legal + 12:
                pay = p['bank'] / 12; cf['bank_prin'][m] += pay; bal -= pay
    # --- TNDN (khoan tien mua 350 ty KHONG duoc tru o cap cong ty du an)
    revenue_tax = gdv_new + p['presold_value'] * keep
    ded = (p['hist_cost'] + land_rem + p['noxh'] + hard_all + infra_rem + rework + sum(cf['hold']) + sum(cf['ga'])
           + sum(cf['sales']) + sum(cf['bank_int']) + sum(cf['late_pen']) + (refund_amt - p['presold_collected'] * r))
    taxable = revenue_tax - ded
    cit = max(taxable, 0) * p['cit']
    cf['cit'][G + 6 if G + 6 <= T else T] += cit
    inflow = cf['rev'] + cf["presold"]
    outflow = np.zeros(T+1) + [sum(cf[k][i] for k in cf if k not in ('rev','presold')) for i in range(T+1)]
    net = inflow - outflow
    mr = (1 + hurdle) ** (1 / 12) - 1
    disc = np.array([(1 + mr) ** -t for t in range(T + 1)])
    value = float(sum(a*b for a,b in zip(net,disc)))   # gia tri 100% von gop tai closing = gia toi da
    pay = np.zeros(T + 1); pay[0] = p['price_offer'] * p['dep_pct']; pay[p['bal_m']] = p['price_offer'] * (1 - p['dep_pct'])
    eq = net - pay
    cum = np.cumsum(eq)
    irr_m = npf.irr(eq)
    irr = (1 + irr_m) ** 12 - 1 if irr_m is not None and not np.isnan(irr_m) else float('nan')
    npv350 = float(sum(a*b for a,b in zip(eq,disc)))
    tot_in = float(sum(inflow)); tot_out = float(sum(outflow))
    return dict(cum2=cum[2], cum6=cum[6], cum12=cum[12], cum24=cum[24], value=value, npv_at_offer=npv350, irr=irr, peak=float(min(cum)), peak_m=int(list(cum).index(min(cum))),
                profit_undisc=float(sum(eq)), tot_in=tot_in, tot_out=tot_out,
                gdv_total=gdv_new + p['presold_value'] * keep, gdv_new=gdv_new,
                hard_all=hard_all, infra_rem=infra_rem, rework=rework, land_rem=land_rem, refund=refund_amt,
                cit=cit, taxable=taxable, C=C, H=H, T=T, bank_int=float(sum(cf['bank_int'])),
                late_pen=float(sum(cf['late_pen'])), hold=float(sum(cf['hold'])), ga=float(sum(cf['ga'])),
                sales=float(sum(cf['sales'])), contractor=p['contractor'], hidden_tax=p['hidden_tax'], noxh=p['noxh'],
                bank_pen=p['bank_penalty'], hurdle=hurdle, price=price)

SCEN = {
 'CO_SO': {},
 'XAU': dict(price_adj=-0.10, cost_up=0.15, legal_add=12, rate_add=0.02, land_mult=1.5, contractor=110.0,
             refund_share=0.5, hidden_tax=20.0, noxh=30.0, bank_accel=True, bank_penalty=10.0, rework_pct=0.10),
 'XAU_NHAT': dict(price_adj=-0.20, cost_up=0.30, legal_add=24, rate_add=0.04, absorb_mult=2.0, land_mult=2.0,
                  land_surch=0.1095, land_years=4, contractor=150.0, refund_share=1.0, hidden_tax=35.0, noxh=60.0,
                  bank_accel=True, bank_penalty=15.0, rework_pct=0.15, kiem_dinh=5.0),
}
def scen(name, **extra):
    p = copy.deepcopy(BASE); p.update(SCEN[name]); p.update(extra); return p

def vnd(x): return int(round(x * TY))

if __name__ == '__main__':
    out = {}
    for n in SCEN:
        r = run(scen(n)); out[n] = r
        print(n, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})
    print('\n--- SENSITIVITY (tu CO_SO, moi lan 1 bien) ---')
    sens = [('Co so', {}), ('Gia ban -10%', dict(price_adj=-0.10)), ('Gia ban -20%', dict(price_adj=-0.20)),
            ('Gia ban -30%', dict(price_adj=-0.30)), ('Chi phi XD +15%', dict(cost_up=0.15)),
            ('Chi phi XD +30%', dict(cost_up=0.30)), ('Phap ly +12 th', dict(legal_add=12)),
            ('Phap ly +24 th', dict(legal_add=24)), ('Lai suat +2 diem', dict(rate_add=0.02)),
            ('Lai suat +4 diem', dict(rate_add=0.04)), ('Toc do ban cham 50%', dict(absorb_mult=2.0)),
            ('Tien SDD x1.5 (con lai)', dict(land_mult=1.5)), ('Tien SDD x2.0 + 0.03%/ngay 4 nam', dict(land_mult=2.0, land_surch=0.1095, land_years=4)),
            ('Hoan tra 100% KH gop von', dict(refund_share=1.0)), ('NH doi no truoc han', dict(bank_accel=True, bank_penalty=15.0))]
    for lab, ex in sens:
        p = copy.deepcopy(BASE); p.update(ex); r = run(p)
        irr = r['irr']
        print(f"{lab:38s} value={vnd(r['value']):>20,d} npv@350={vnd(r['npv_at_offer']):>20,d} irr={irr*100 if irr==irr else float('nan'):7.1f}% peak={vnd(r['peak']):>20,d} m{r['peak_m']} profit={vnd(r['profit_undisc']):>20,d}")
    # Gia hoa von
    from np_shim import brentq
    f = lambda pr: run(dict(BASE, price=pr))['value'] - 350
    print('\nBreak-even price (trieu/m2) de value=350 @hurdle CO_SO:', brentq(f, 10, 200))
    f2 = lambda pr: run(dict(BASE, price=pr, hurdle=0.12))['value'] - 350
    print('Break-even price @hurdle 12%:', brentq(f2, 10, 200))
    for n in SCEN:
        g = lambda pr: run(scen(n, price=pr))['value'] - 350
        try: print('Break-even price', n, brentq(g, 10, 300))
        except Exception as e: print(n, e)
    # hurdle 12% values
    for n in SCEN:
        print('value @hurdle-6pt', n, vnd(run(scen(n, hurdle=0.12))['value']))
