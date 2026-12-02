# Thay the toi thieu numpy/numpy_financial/scipy bang Python thuan (moi truong khong co numpy)
class Arr(list):
    def _op(self, o, f):
        if isinstance(o, list): return Arr(f(a, b) for a, b in zip(self, o))
        return Arr(f(a, o) for a in self)
    def __add__(self, o): return self._op(o, lambda a, b: a + b)
    __radd__ = __add__
    def __sub__(self, o): return self._op(o, lambda a, b: a - b)
    def __rsub__(self, o): return Arr(o - a for a in self) if not isinstance(o, list) else Arr(b - a for a, b in zip(self, o))
    def __mul__(self, o): return self._op(o, lambda a, b: a * b)
    def sum(self): return float(sum(list.__iter__(self)))
    def min(self): return min(list.__iter__(self))
    def argmin(self): l = list(self); return l.index(min(l))
def zeros(n): return Arr([0.0] * n)
def array(x): return Arr(x)
def cumsum(x):
    s, o = 0.0, []
    for v in x: s += v; o.append(s)
    return Arr(o)
def isnan(x): return x != x
def irr(cf):
    def npv(r): return sum(v / (1 + r) ** t for t, v in enumerate(cf))
    grid = [-0.2 + i * 0.001 for i in range(401)]
    lo = hi = None
    for a, b in zip(grid, grid[1:]):
        if npv(a) * npv(b) <= 0: lo, hi = a, b; break
    if lo is None: return float('nan')
    flo = npv(lo)
    for _ in range(200):
        mid = (lo + hi) / 2; fm = npv(mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return (lo + hi) / 2
def brentq(f, a, b):
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2; fm = f(m)
        if fa * fm <= 0: b = m
        else: a, fa = m, fm
    return (a + b) / 2
