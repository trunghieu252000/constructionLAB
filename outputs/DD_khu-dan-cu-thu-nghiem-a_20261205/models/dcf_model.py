"""DCF theo quy cho thuong vu mua 100% von gop - Khu dan cu Thu Nghiem A.
Don vi noi bo: ty VND (float). MOI THONG SO LA GIA DINH (Data Room trong, worst_case_ordered)."""
from dataclasses import dataclass

BN = 1_000_000_000
KEYS = ["sales", "cost", "land", "debt", "liab", "ga", "tax", "sm"]

@dataclass(frozen=True)
class A:
    offer: float = 1200.0
    pay_sign: float = 0.30
    pay_transfer_q: int = 1
    th_total: int = 120
    th_locked: int = 35
    th_locked_paid: float = 90.0
    th_price: float = 15.0
    locked_ratio: float = 0.80
    cm_nsa: float = 12600.0
    cm_price: float = 0.050
    th_unit_cost: float = 2.56
    th_rough_share: float = 0.65
    th_rough_done: int = 40
    cm_cost_total: float = 270.0
    cm_done: float = 0.30
    infra_total: float = 75.0
    infra_done: float = 0.40
    cost_mult: float = 1.0
    soft_pct: float = 0.08
    contingency_pct: float = 0.10
    sm_pct: float = 0.03
    ga_q: float = 3.0
    land_fee_est: float = 345.0
    land_fee_unpaid_share: float = 0.30
    land_fee_redeterm: float = 1.0
    land_late_interest_pct: float = 0.0
    land_pay_q: int = 1
    noxh_cash: float = 0.0
    debt: float = 300.0
    debt_rate: float = 0.11
    debt_accrued: float = 0.0
    coc_accelerate: bool = False
    contractor_debt: float = 30.0
    tax_history: float = 0.0
    extra_locked_units: int = 0
    extra_locked_paid_per_unit: float = 90.0 / 35
    late_penalty_rate: float = 0.0
    hist_cost_basis: float = 549.0
    cit: float = 0.20
    build_start: int = 2
    th_build_q: int = 6
    cm_build_q: int = 8
    infra_build_q: int = 4
    sale_start: int = 4
    th_sale_q: int = 8
    cm_sale_offset: int = 2
    cm_sale_q: int = 12
    sale_deposit: float = 0.30
    hurdle: float = 0.15
    rate_shift: float = 0.0
    price_mult: float = 1.0
    sales_speed: float = 1.0
    delay_q: int = 0
    horizon: int = 60

def _z(h): return [0.0] * h

def cashflows(a):
    H = a.horizon
    cf = {k: _z(H) for k in KEYS}
    d = a.delay_q
    bs, ss = a.build_start + d, a.sale_start + d
    th_rem = (a.th_rough_done * (1 - a.th_rough_share) + (a.th_total - a.th_rough_done)) * a.th_unit_cost
    cm_rem = a.cm_cost_total * (1 - a.cm_done)
    inf_rem = a.infra_total * (1 - a.infra_done)
    m = a.cost_mult * (1 + a.soft_pct + a.contingency_pct)
    for tot, n in [(th_rem, a.th_build_q), (cm_rem, a.cm_build_q), (inf_rem, a.infra_build_q)]:
        for q in range(bs, bs + n): cf["cost"][q] -= tot * m / n
    th_done_q, cm_done_q = bs + a.th_build_q, bs + a.cm_build_q
    p = a.th_price * a.price_mult
    free_units = a.th_total - a.th_locked - a.extra_locked_units
    nq = int(round(a.th_sale_q / a.sales_speed))
    rev_th_free = free_units * p
    for i in range(nq):
        q = ss + i; v = rev_th_free / nq
        cf["sales"][q] += v * a.sale_deposit
        cf["sales"][max(q + 1, th_done_q)] += v * (1 - a.sale_deposit)
        cf["sm"][q] -= v * a.sm_pct
    locked_units = a.th_locked + a.extra_locked_units
    locked_paid = a.th_locked_paid + a.extra_locked_units * a.extra_locked_paid_per_unit
    locked_val = locked_units * a.th_price * a.locked_ratio  # gia da khoa trong HD
    cf["sales"][th_done_q] += locked_val - locked_paid
    cms = ss + a.cm_sale_offset
    nq2 = int(round(a.cm_sale_q / a.sales_speed))
    rev_cm = a.cm_nsa * a.cm_price * a.price_mult
    for i in range(nq2):
        q = cms + i; v = rev_cm / nq2
        cf["sales"][q] += v * a.sale_deposit
        cf["sales"][max(q + 1, cm_done_q)] += v * (1 - a.sale_deposit)
        cf["sm"][q] -= v * a.sm_pct
    land_due = a.land_fee_est * a.land_fee_redeterm * a.land_fee_unpaid_share \
        + a.land_fee_est * a.land_late_interest_pct
    cf["land"][a.land_pay_q] -= land_due + a.noxh_cash
    r = (a.debt_rate + a.rate_shift) / 4
    interest_total = 0.0
    if a.coc_accelerate:
        cf["debt"][1] -= a.debt + a.debt_accrued + a.debt * r  # 1 quy lai + goc + lai treo
        interest_total = a.debt_accrued + a.debt * r
    else:
        bal = a.debt
        cf["debt"][0] -= a.debt_accrued; interest_total += a.debt_accrued
        rep = {ss: 0.5 * a.debt, ss + 4: 0.5 * a.debt}
        for q in range(H):
            if bal <= 1e-9: break
            cf["debt"][q] -= bal * r; interest_total += bal * r
            if q in rep: cf["debt"][q] -= rep[q]; bal -= rep[q]
    cf["liab"][0] -= a.contractor_debt * 0.5
    cf["liab"][1] -= a.contractor_debt * 0.5 + a.tax_history
    penalty = locked_paid * a.late_penalty_rate * th_done_q / 4
    cf["liab"][th_done_q] -= penalty
    last = max(cms + nq2, ss + nq) + 2
    for q in range(last): cf["ga"][q] -= a.ga_q
    total_rev = rev_th_free + locked_val + rev_cm
    # Gia mua von gop KHONG duoc tinh vao chi phi cua cong ty du an (khong step-up co so thue)
    deductible = (a.hist_cost_basis - sum(cf["cost"]) - sum(cf["land"]) - sum(cf["sm"])
                  - sum(cf["ga"]) + interest_total + penalty + a.contractor_debt * 0 )
    tax = max(0.0, total_rev - deductible) * a.cit
    s = sum(cf["sales"])
    for q in range(H): cf["tax"][q] -= tax * cf["sales"][q] / s
    meta = dict(total_rev=total_rev, tax=tax, th_rem=th_rem, cm_rem=cm_rem, inf_rem=inf_rem,
                hard_rem=th_rem + cm_rem + inf_rem, c2c_total=(th_rem + cm_rem + inf_rem) * m,
                land_due=land_due + a.noxh_cash, last_q=last, penalty=penalty,
                rev_th_free=rev_th_free, locked_val=locked_val, rev_cm=rev_cm, locked_paid=locked_paid)
    return cf, meta

def irr(flows, lo=-0.99, hi=5.0):
    f = lambda r: sum(c / (1 + r) ** i for i, c in enumerate(flows))
    flo, fhi = f(lo + 1e-9), f(hi)
    if flo * fhi > 0: return float("nan")
    a_, b_ = lo + 1e-9, hi
    for _ in range(200):
        mid = (a_ + b_) / 2
        if f(a_) * f(mid) <= 0: b_ = mid
        else: a_ = mid
    return (a_ + b_) / 2

def summary(a):
    cf, meta = cashflows(a)
    H = a.horizon
    proj = [sum(cf[k][q] for k in KEYS) for q in range(H)]
    qr = (1 + a.hurdle + a.rate_shift) ** 0.25 - 1
    disc = [(1 + qr) ** -i for i in range(H)]
    pv_proj = sum(p * d for p, d in zip(proj, disc))
    pay = _z(H); pay[0] -= a.offer * a.pay_sign; pay[a.pay_transfer_q] -= a.offer * (1 - a.pay_sign)
    pay_factor = a.pay_sign + (1 - a.pay_sign) * disc[a.pay_transfer_q]
    eq = [p + y for p, y in zip(proj, pay)]
    npv = sum(e * d for e, d in zip(eq, disc))
    iq = irr(eq)
    cum, c = [], 0.0
    for e in eq: c += e; cum.append(c)
    payback = next((i for i in range(1, H) if cum[i] >= 0 and cum[i - 1] < 0), None)
    return dict(npv=npv, irr=(1 + iq) ** 4 - 1 if iq == iq else float("nan"),
                residual=pv_proj / pay_factor, peak=min(cum), payback_q=payback,
                undisc_pre_price=sum(proj), undisc_after_price=sum(eq),
                totals={k: sum(cf[k]) for k in KEYS}, meta=meta, eq=eq, cum=cum)

def vnd(x): return int(round(x * BN))
