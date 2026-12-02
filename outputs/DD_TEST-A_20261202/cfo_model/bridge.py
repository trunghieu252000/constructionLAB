from model import *
rows = {}
for n in SCEN:
    p = scen(n); r = run(p)
    pr = r['price']; rs = p['refund_share']; keep = 1-rs
    cust_mkt = p['presold_nsa']*keep*pr/1000
    cust_remaining = (p['presold_value']-p['presold_collected'])*keep
    cust = r['refund'] + (cust_mkt - cust_remaining) + r['late_pen']
    items = [
     ('Gia chao 100% von gop', 350.0),
     ('Du no vay NH (loi ke)', p['bank']),
     ('Lai vay + lai phat qua han NH', r['bank_int']),
     ('Tien SDD 40% con lai + thu bo sung', r['land_rem']),
     ('Nghia vu NOXH bang tien', r['noxh']),
     ('No nha thau + khieu nai ngung viec', r['contractor']),
     ('Nghia vu 120 KH gop von (kinh te)', cust),
     ('No thue an + phat + cham nop', r['hidden_tax']),
     ('Kiem dinh + gia co phan tho', r['rework']),
    ]
    ev = sum(v for _, v in items)
    ctc = [('XD con lai (hard+remob+soft+du phong)', r['hard_all']), ('Ha tang con lai', r['infra_rem']),
           ('Giu cong truong + G&A', r['hold']+r['ga']), ('Ban hang/marketing 3%', r['sales']), ('TNDN du an', r['cit'])]
    ctc_t = sum(v for _, v in ctc)
    gdv_mkt = p['nsa']*pr/1000
    rows[n] = dict(items=items, ev=ev, ctc=ctc, ctc_t=ctc_t, total=ev+ctc_t, gdv_mkt=gdv_mkt,
                   profit=gdv_mkt-(ev+ctc_t), time=(r['tot_in']-r['tot_out'])-r['value'], value=r['value'], chk=r['profit_undisc'])
for n, d in rows.items():
    print('\n==', n)
    for k, v in d['items']: print(f"  {k:42s}{vnd(v):>22,d}")
    print(f"  {'= TONG GIA MUA THUC (EV dieu chinh)':42s}{vnd(d['ev']):>22,d}")
    for k, v in d['ctc']: print(f"  {k:42s}{vnd(v):>22,d}")
    print(f"  {'= TONG VON PHAI BO RA':42s}{vnd(d['total']):>22,d}")
    print(f"  {'GDV gia thi truong 40000m2':42s}{vnd(d['gdv_mkt']):>22,d}")
    print(f"  {'Loi nhuan khong chiet khau @350':42s}{vnd(d['profit']):>22,d}  check {vnd(d['chk']):,d}")
    print(f"  {'Chi phi von thoi gian + bu rui ro':42s}{vnd(d['time']):>22,d}")
    print(f"  {'Gia tri 100% von gop (gia toi da)':42s}{vnd(d['value']):>22,d}  chenh vs 350: {vnd(d['value']-350):,d}")
# earn-out slope
a = run(scen('CO_SO', price=35))['value']; b = run(scen('CO_SO', price=45))['value']
print('slope ty per trieu/m2', (b-a)/10)
print('deposit 30%', vnd(105), ' 70%', vnd(245))
