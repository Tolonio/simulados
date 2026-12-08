import re
SKIP = set(r'\dfrac \frac \tfrac \left \right \cdot \times \pm \mp \le \ge \leq \geq \neq \approx \sqrt \sin \cos \tan \arctan \arcsin \log \ln \exp \lim \sum \prod \int \infty \quad \qquad \Rightarrow \rightarrow \to \iff \Leftrightarrow \implies \mathbf \boldsymbol \big \Big \bigg \ldots \cdots \dots \begin \end \bmatrix \partial \circ \otimes \ddot \dot \hat \bar \tilde \vec \pi \angle \cup \cap \in \det \max \min \operatorname \displaystyle \ \, \; \! \% \lvert \rvert \lVert \rVert \mid \langle \rangle \star \ast \prime \sim \propto \text \mathrm \textrm'.split())
UNITS = r'(kN·m|N·mm|N·m|kN/m|N/mm|kN|MPa|GPa|kPa|mm⁴|mm³|mm²|mm|cm|rad/s|rad|rpm|Hz|kHz|dB|déc|kW|hp|Ω|mH|µF|μF|°|ms)'
def math_parts(s):
    parts = re.findall(r'\\\((.*?)\\\)', s, re.S)
    return parts if parts else ([s] if '\\' in s or '=' in s else [])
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
