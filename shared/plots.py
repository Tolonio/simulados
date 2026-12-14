"""Gráficos em SVG (sem dependência de navegador) para as questões e a teoria.
Cores: currentColor para eixos e texto (segue o tema claro/escuro), var(--acc) para o LGR, vermelho para o ponto desejado."""
import math
import numpy as np

RED = "#c8371e"
BLUE = "#2f6fd0"
ACC = "var(--acc)"


def _n(x, d=2):
    s = f"{x:.{d}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",").replace("-", "−")


class Plane:
    """Plano s: x = σ (parte real), y = jω (parte imaginária)."""

    def __init__(self, xlim, ylim, W=380, H=None, title=None, grid=1):
        self.x0, self.x1 = xlim
        self.y0, self.y1 = ylim
        self.W = W
        sx = (W - 50) / (self.x1 - self.x0)
        self.H = H or int(min(360, max(200, sx * (self.y1 - self.y0) + 40)))
        self.L, self.R, self.T, self.B = 30, W - 20, 18 if not title else 34, self.H - 22
        self.items = []
        self.title = title
        self.grid = grid
        self._axes()

    def X(self, x):
        return self.L + (x - self.x0) / (self.x1 - self.x0) * (self.R - self.L)

    def Y(self, y):
        return self.B - (y - self.y0) / (self.y1 - self.y0) * (self.B - self.T)

    def add(self, s):
        self.items.append(s)
        return self

    def _axes(self):
        a = []
        g = self.grid
        k = math.ceil(self.x0 / g)
        while k * g <= self.x1 + 1e-9:
            x = self.X(k * g)
            a.append(f'<line x1="{x:.1f}" y1="{self.T}" x2="{x:.1f}" y2="{self.B}" stroke="currentColor" stroke-opacity=".08"/>')
            if abs(k * g) > 1e-9 and self.y0 <= 0 <= self.y1:
                a.append(f'<text x="{x:.1f}" y="{self.Y(0) + 14:.1f}" font-size="11" fill="currentColor" fill-opacity=".7" text-anchor="middle">{_n(k * g)}</text>')
            k += 1
        k = math.ceil(self.y0 / g)
        while k * g <= self.y1 + 1e-9:
            y = self.Y(k * g)
            a.append(f'<line x1="{self.L}" y1="{y:.1f}" x2="{self.R}" y2="{y:.1f}" stroke="currentColor" stroke-opacity=".08"/>')
            if abs(k * g) > 1e-9 and self.x0 <= 0 <= self.x1:
                a.append(f'<text x="{self.X(0) + 5:.1f}" y="{y + 4:.1f}" font-size="11" fill="currentColor" fill-opacity=".7">{_n(k * g)}j</text>')
            k += 1
        if self.y0 <= 0 <= self.y1:
            a.append(f'<line x1="{self.L}" y1="{self.Y(0):.1f}" x2="{self.R}" y2="{self.Y(0):.1f}" stroke="currentColor" stroke-opacity=".55" stroke-width="1.2"/>')
            a.append(f'<text x="{self.R - 2}" y="{self.Y(0) - 6:.1f}" font-size="12" fill="currentColor" text-anchor="end">σ</text>')
        if self.x0 <= 0 <= self.x1:
            a.append(f'<line x1="{self.X(0):.1f}" y1="{self.T}" x2="{self.X(0):.1f}" y2="{self.B}" stroke="currentColor" stroke-opacity=".55" stroke-width="1.2"/>')
            a.append(f'<text x="{self.X(0) + 6:.1f}" y="{self.T + 10}" font-size="12" fill="currentColor">jω</text>')
        self.items.extend(a)

    def pole(self, z, label=None, color="currentColor"):
        x, y = self.X(z.real), self.Y(z.imag)
        self.add(f'<path d="M{x-6:.1f} {y-6:.1f}L{x+6:.1f} {y+6:.1f}M{x-6:.1f} {y+6:.1f}L{x+6:.1f} {y-6:.1f}" stroke="{color}" stroke-width="2.6" stroke-linecap="round"/>')
        if label:
            self.text(z, label, dy=-12)
        return self

    def zero(self, z, label=None, color="currentColor"):
        x, y = self.X(z.real), self.Y(z.imag)
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{color}" stroke-width="2.4"/>')
        if label:
            self.text(z, label, dy=-12)
        return self

    def point(self, z, label=None, color=RED, r=5.5, dx=8, dy=-8, anchor="start"):
        self.add(f'<circle cx="{self.X(z.real):.1f}" cy="{self.Y(z.imag):.1f}" r="{r}" fill="{color}"/>')
        if label:
            self.text(z, label, dx=dx, dy=dy, color=color, anchor=anchor, weight=700)
        return self

    def text(self, z, t, dx=0, dy=0, color="currentColor", anchor="middle", size=12, weight=400):
        self.add(f'<text x="{self.X(z.real) + dx:.1f}" y="{self.Y(z.imag) + dy:.1f}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{t}</text>')
        return self

    def line(self, a, b, color="currentColor", w=1.5, dash=None, op=1):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{self.X(a.real):.1f}" y1="{self.Y(a.imag):.1f}" x2="{self.X(b.real):.1f}" y2="{self.Y(b.imag):.1f}" stroke="{color}" stroke-width="{w}" stroke-opacity="{op}"{d} stroke-linecap="round"/>')
        return self

    def vector(self, frm, to, color=BLUE, label=None, arc=True, arc_r=22, lab_at=0.5, lab_dx=0, lab_dy=0):
        """Vetor de um polo/zero até o ponto, com o arco do ângulo medido a partir do eixo real positivo."""
        x1, y1, x2, y2 = self.X(frm.real), self.Y(frm.imag), self.X(to.real), self.Y(to.imag)
        ang = math.atan2(-(y2 - y1), x2 - x1)
        hx, hy = x2 - 9 * math.cos(ang), y2 + 9 * math.sin(ang)
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{color}" stroke-width="2"/>')
        p = [(x2, y2), (hx - 4 * math.sin(ang), hy - 4 * math.cos(ang)), (hx + 4 * math.sin(ang), hy + 4 * math.cos(ang))]
        self.add(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}L{p[2][0]:.1f} {p[2][1]:.1f}Z" fill="{color}"/>')
        if arc and abs(ang) > 0.02:
            r = arc_r
            ex, ey = x1 + r * math.cos(ang), y1 - r * math.sin(ang)
            large = 1 if abs(ang) > math.pi else 0
            sweep = 0 if ang > 0 else 1
            self.add(f'<path d="M{x1 + r:.1f} {y1:.1f}A{r} {r} 0 {large} {sweep} {ex:.1f} {ey:.1f}" fill="none" stroke="{color}" stroke-width="1.4"/>')
            self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x1 + r + 8:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="1" stroke-dasharray="3 3"/>')
        if label:
            mx, my = x1 + (x2 - x1) * lab_at, y1 + (y2 - y1) * lab_at
            self.add(f'<text x="{mx + lab_dx + 6:.1f}" y="{my + lab_dy:.1f}" font-size="12" font-weight="600" fill="{color}">{label}</text>')
        return self

    def locus(self, num, den, kmax=1e4, color=ACC, n=900):
        """Desenha o LGR de 1 + K·num/den = 0 (num, den: coeficientes em potências decrescentes de s)."""
        num, den = np.array(num, float), np.array(den, float)
        num = np.concatenate([np.zeros(len(den) - len(num)), num])
        ks = np.concatenate([[0], np.logspace(-4, math.log10(kmax), n)])
        prev = np.roots(den)
        br = [[r] for r in prev]
        for k in ks[1:]:
            r = np.roots(den + k * num)
            if len(r) < len(prev):
                r = np.concatenate([r, [complex(1e6, 0)] * (len(prev) - len(r))])
            used, nxt = set(), []
            for p in prev:
                d = [abs(p - q) if i not in used else 1e18 for i, q in enumerate(r)]
                i = int(np.argmin(d)); used.add(i); nxt.append(r[i])
            for b, q in zip(br, nxt):
                b.append(q)
            prev = np.array(nxt)
        for b in br:
            pts = [(self.X(z.real), self.Y(z.imag)) for z in b if abs(z) < 1e5]
            seg, segs = [], []
            for (x, y) in pts:
                inside = -50 < x < self.W + 50 and -50 < y < self.H + 50
                if inside:
                    seg.append((x, y))
                elif seg:
                    segs.append(seg); seg = []
            if seg:
                segs.append(seg)
            for sg in segs:
                if len(sg) > 1:
                    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in sg)
                    self.add(f'<path d="{d}" fill="none" style="stroke:{color}" stroke-width="2.6" stroke-linejoin="round"/>')
        return self

    def svg(self, aria="Plano s"):
        clip = f'<clipPath id="c{id(self)}"><rect x="{self.L}" y="{self.T}" width="{self.R - self.L}" height="{self.B - self.T}"/></clipPath>'
        head = f'<text x="{self.L}" y="16" font-size="13" font-weight="700" fill="currentColor">{self.title}</text>' if self.title else ""
        body = "".join(self.items)
        return f'<svg viewBox="0 0 {self.W} {self.H}" role="img" aria-label="{aria}"><defs>{clip}</defs>{head}<g clip-path="url(#c{id(self)})">{body}</g></svg>'


def fig(svg, cap=None):
    return {"t": "svg", "svg": svg, "cap": cap}


def response(series, tmax, ylim=None, W=380, H=220, title=None, hlines=(), vlines=(), labels=None):
    """series: lista de (t, y, cor, nome). Gráfico de resposta no tempo."""
    L, R, T, B = 40, W - 14, 30 if title else 14, H - 26
    ys = np.concatenate([s[1] for s in series])
    y0, y1 = ylim or (min(0, ys.min()), ys.max() * 1.1)
    X = lambda t: L + t / tmax * (R - L)
    Y = lambda y: B - (y - y0) / (y1 - y0) * (B - T)
    a = [f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="currentColor" stroke-opacity=".55"/>', f'<line x1="{L}" y1="{T}" x2="{L}" y2="{B}" stroke="currentColor" stroke-opacity=".55"/>']
    for k in range(5):
        t = tmax * k / 4
        a.append(f'<text x="{X(t):.1f}" y="{B + 15}" font-size="11" fill="currentColor" fill-opacity=".7" text-anchor="middle">{_n(t, 1)}</text>')
    for k in range(5):
        y = y0 + (y1 - y0) * k / 4
        a.append(f'<line x1="{L}" y1="{Y(y):.1f}" x2="{R}" y2="{Y(y):.1f}" stroke="currentColor" stroke-opacity=".08"/><text x="{L - 4}" y="{Y(y) + 4:.1f}" font-size="11" fill="currentColor" fill-opacity=".7" text-anchor="end">{_n(y, 2)}</text>')
    a.append(f'<text x="{R}" y="{B - 5}" font-size="11" fill="currentColor" text-anchor="end">t (s)</text>')
    for (y, c, lab) in hlines:
        a.append(f'<line x1="{L}" y1="{Y(y):.1f}" x2="{R}" y2="{Y(y):.1f}" stroke="{c}" stroke-dasharray="4 4" stroke-width="1.2"/>')
        if lab:
            a.append(f'<text x="{R - 4}" y="{Y(y) - 4:.1f}" font-size="11" fill="{c}" text-anchor="end">{lab}</text>')
    for (t, c, lab) in vlines:
        a.append(f'<line x1="{X(t):.1f}" y1="{T}" x2="{X(t):.1f}" y2="{B}" stroke="{c}" stroke-dasharray="4 4" stroke-width="1.2"/>')
        if lab:
            a.append(f'<text x="{X(t) + 4:.1f}" y="{T + 12}" font-size="11" fill="{c}">{lab}</text>')
    for i, (t, y, c, nm) in enumerate(series):
        d = "M" + "L".join(f"{X(tt):.1f} {Y(min(max(yy, y0), y1)):.1f}" for tt, yy in zip(t, y))
        a.append(f'<path d="{d}" fill="none" style="stroke:{c}" stroke-width="2.4"/>')
        if nm:
            a.append(f'<text x="{L + 8}" y="{T + 14 + 15 * i}" font-size="12" font-weight="600" style="fill:{c}">{nm}</text>')
    if labels:
        a.extend(labels(X, Y))
    head = f'<text x="{L}" y="16" font-size="13" font-weight="700" fill="currentColor">{title}</text>' if title else ""
    return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{title or "Resposta no tempo"}">{head}{"".join(a)}</svg>'


def step(num, den, tmax, n=400):
    from scipy import signal
    t = np.linspace(0, tmax, n)
    _, y = signal.step((num, den), T=t)
    return t, y
