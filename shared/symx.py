import re
SKIP = set(r'\dfrac \frac \tfrac \left \right \cdot \times \pm \mp \le \ge \leq \geq \neq \approx \sqrt \sin \cos \tan \arctan \arcsin \log \ln \exp \lim \sum \prod \int \infty \quad \qquad \Rightarrow \rightarrow \to \iff \Leftrightarrow \implies \mathbf \boldsymbol \big \Big \bigg \ldots \cdots \dots \begin \end \bmatrix \partial \circ \otimes \ddot \dot \hat \bar \tilde \vec \pi \angle \cup \cap \in \det \max \min \operatorname \displaystyle \ \, \; \! \% \lvert \rvert \lVert \rVert \mid \langle \rangle \star \ast \prime \sim \propto \text \mathrm \textrm'.split())
UNITS = r'(kN·m|N·mm|N·m|kN/m|N/mm|kN|MPa|GPa|kPa|mm⁴|mm³|mm²|mm|cm|rad/s|rad|rpm|Hz|kHz|dB|déc|kW|hp|Ω|mH|µF|μF|°|ms)'
def math_parts(s, clean=True):
    parts = re.findall(r'\\\((.*?)\\\)', s, re.S)
    if parts: return parts
    if '\\' not in s and '=' not in s: return []
    if not clean: return [s]
    # texto corrido com fórmula solta: tira as palavras para não virarem símbolos ("Número" -> m)
    t = re.sub(r'<[^<>]*>', ' ', s)
    t = re.sub(r'(?<![\\A-Za-z])(?:[^\W\d_]*[^\x00-\x7f][^\W\d_]*|[A-Za-z]{3,}|de|da|do|em|se|no|na|os|as|um|ao|ou|e|é|a|o)(?![A-Za-z{_])', ' ', t)
    return [t]
def symbols(latex):
    t = re.sub(r'\\(text|mathrm|textrm|operatorname)\{[^{}]*\}', ' ', latex)
    t = re.sub(r'\\begin\{[a-z]*\}|\\end\{[a-z]*\}', ' ', t)
    t = re.sub(UNITS, ' ', t)
    t = re.sub(r'\^\{?T\}?', ' ', t)
    t = re.sub(r'(?<![A-Za-z\\])d(?=\s*[xytsθ])|(?<![A-Za-z\\])d\^\{?2\}?(?=\s*[xy])', ' ', t)
    out = []
    for m in re.finditer(r'(\\[A-Za-z]+|[A-Za-z])(?:_\{([^{}]*)\}|_(\\?[A-Za-z0-9]+))?', t):
        base, sub = m.group(1), m.group(2) or m.group(3) or ''
        if base in SKIP or (base.startswith('\\') and base[1:] in ('d','mathbf')): continue
        sub = re.sub(r'\\(text|mathrm)\{([^{}]*)\}', r'\2', sub).replace('\\,', '').replace(' ', '')
        out.append((base, sub))
    return out
