import math
def f(x, d=2):
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")
def T(_s, **kw):
    for k, v in kw.items():
        _s = _s.replace("@" + k + "@", v if isinstance(v, str) else f(v))
    return _s
def mk():
    L = []
    def add(**q):
        q.setdefault("fig", None)
        for p in q["parts"]:
            p.setdefault("tol", 0.02)
        L.append(q)
    return L, add
