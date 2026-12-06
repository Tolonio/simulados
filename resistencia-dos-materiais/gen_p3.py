"""Banco de questões P3 - CIV107. Todas as respostas são calculadas aqui."""
import json, math
pi = math.pi

def f(x, d=2):
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def T(_s, **kw):
    for k, v in kw.items():
        _s = _s.replace("@" + k + "@", v if isinstance(v, str) else f(v))
    return _s

Q = []
def add(**q):
    q.setdefault("fig", None)
    for p in q["parts"]:
        p.setdefault("tol", 0.02)
    Q.append(q)

# ======================= FLEXÃO =======================
b, h, M = 60, 120, 8e6
I = b*h**3/12; c = h/2; s = M*c/I; W = I/c
add(id="FL1", topic="flexao", title="Tensão máxima em seção retangular",
    text=T(r"Uma viga de seção retangular \(b = 60\) mm (largura) e \(h = 120\) mm (altura) está sujeita a um momento fletor \(M = 8\) kN·m no plano vertical. Determine a tensão normal máxima de flexão.", ),
    fig={"t": "rect", "b": b, "h": h},
    hint=[r"\(\sigma_{máx} = \dfrac{M\,c}{I} = \dfrac{M}{W}\)", r"\(I = \dfrac{b h^3}{12}\), \(c = h/2\)", r"Unidades: kN·m → N·mm multiplicando por \(10^6\); N/mm² = MPa"],
    parts=[{"lab": "σ máx", "unit": "MPa", "v": s}],
    steps=[T(r"Momento em N·mm: \(M = 8\ \text{kN·m} = 8\times10^6\) N·mm."),
           T(r"\(I = \dfrac{60\cdot 120^3}{12} = @I@\times10^6\ \text{mm}^4\) e \(c = 60\) mm.", I=f(I/1e6, 2)),
           T(r"\(\sigma_{máx} = \dfrac{M c}{I} = \dfrac{8\times10^6 \cdot 60}{@I@\times10^6} = \mathbf{@s@\ MPa}\).", I=f(I/1e6, 2), s=f(s, 2)),
           T(r"Equivalente pelo módulo resistente: \(W = I/c = @W@\times10^3\) mm³ e \(\sigma = M/W\).", W=f(W/1e3, 1))],
    interp="Com momento positivo (sorriso), a fibra de cima fica comprimida (−55,6 MPa) e a de baixo tracionada (+55,6 MPa). A linha neutra (centroide) tem tensão zero e a tensão varia linearmente entre elas.")

# FL2 seção vazada
B, H, bi, hi, M = 80, 120, 40, 80, 15e6
I = (B*H**3 - bi*hi**3)/12
sA = -M*40/I; sB = M*60/I
add(id="FL2", topic="flexao", title="Seção retangular vazada (pontos A e B)",
    text=r"Uma barra tem seção retangular externa \(80 \times 120\) mm (largura × altura) com um furo retangular centrado de \(40 \times 80\) mm. Um momento \(M = 15\) kN·m atua no plano vertical, comprimindo a parte de cima. Determine a tensão (a) no ponto A, na borda superior do furo, e (b) no ponto B, no canto inferior externo. Use sinal: tração +, compressão −.",
    fig={"t": "hollow", "B": B, "H": H, "bi": bi, "hi": hi},
    hint=[r"\(\sigma = -\dfrac{M\,y}{I}\) (y medido a partir da linha neutra, para cima +)",
          r"Seção vazada: \(I = \dfrac{B H^3}{12} - \dfrac{b_i h_i^3}{12}\) (subtrai o furo)",
          r"Simetria: o centroide fica no centro, \(y_A = +40\) mm, \(y_B = -60\) mm"],
    parts=[{"lab": "(a) σ_A", "unit": "MPa", "v": sA}, {"lab": "(b) σ_B", "unit": "MPa", "v": sB}],
    steps=[T(r"\(I = \dfrac{80\cdot120^3}{12} - \dfrac{40\cdot 80^3}{12} = @a@\times10^6 - @b@\times10^6 = @I@\times10^6\ \text{mm}^4\)", a=f(B*H**3/12/1e6, 3), b=f(bi*hi**3/12/1e6, 3), I=f(I/1e6, 3)),
           T(r"Ponto A: \(y_A = 80/2 = 40\) mm acima da LN → \(\sigma_A = -\dfrac{15\times10^6\cdot 40}{@I@\times10^6} = \mathbf{@sA@\ MPa}\) (compressão)", I=f(I/1e6, 3), sA=f(sA, 1)),
           T(r"Ponto B: \(y_B = -60\) mm → \(\sigma_B = +\dfrac{15\times10^6\cdot 60}{@I@\times10^6} = \mathbf{+@sB@\ MPa}\) (tração)", I=f(I/1e6, 3), sB=f(sB, 1))],
    interp="O furo perto da linha neutra tira pouca rigidez: o material longe da LN é o que mais contribui para I (y² no integrando). Por isso perfis I e caixões são eficientes.")

# FL3 momento admissível com FS
b, h = 40, 80; sR, FS = 450, 3
sadm = sR/FS
Iz = b*h**3/12; Mz = sadm*Iz/(h/2)
Iy = h*b**3/12; My = sadm*Iy/(b/2)
add(id="FL3", topic="flexao", title="Momento admissível com coeficiente de segurança",
    text=r"Uma barra de alumínio com seção retangular de 40 mm de largura e 80 mm de altura tem \(\sigma_R = 450\) MPa. Com coeficiente de segurança 3,0, determine o maior momento fletor admissível quando a flexão é (a) em torno do eixo horizontal z (altura de 80 mm resistindo) e (b) em torno do eixo vertical y.",
    fig={"t": "rect", "b": b, "h": h},
    hint=[r"\(\sigma_{adm} = \dfrac{\sigma_R}{FS}\)", r"\(M_{adm} = \dfrac{\sigma_{adm}\, I}{c}\)", r"Em torno de z: \(I_z = \dfrac{b h^3}{12}\), \(c = h/2\). Em torno de y: \(I_y = \dfrac{h b^3}{12}\), \(c = b/2\)"],
    parts=[{"lab": "(a) M_z", "unit": "kN·m", "v": Mz/1e6}, {"lab": "(b) M_y", "unit": "kN·m", "v": My/1e6}],
    steps=[T(r"\(\sigma_{adm} = 450/3 = 150\) MPa."),
           T(r"(a) \(I_z = 40\cdot80^3/12 = @I@\times10^6\) mm⁴, \(c = 40\) mm → \(M_z = 150\cdot @I@\times10^6/40 = \mathbf{@M@\ kN·m}\)", I=f(Iz/1e6, 3), M=f(Mz/1e6, 2)),
           T(r"(b) \(I_y = 80\cdot40^3/12 = @I@\times10^6\) mm⁴, \(c = 20\) mm → \(M_y = 150\cdot @I@\times10^6/20 = \mathbf{@M@\ kN·m}\)", I=f(Iy/1e6, 4), M=f(My/1e6, 2))],
    interp="Deitar a viga (flexão em torno do eixo fraco) reduz a capacidade pela metade aqui: M é proporcional a b·h², e o h² é quem manda. Sempre coloque a maior dimensão na direção da flexão.")

# FL4 excêntrica
P, e = 6000, 15; bx, by = 50, 30
A = bx*by; Iy = by*bx**3/12; Mm = P*e
sN = -P/A; sf = Mm*(bx/2)/Iy
sA = sN - sf; sB = sN + sf
add(id="FL4", topic="flexao", title="Carga axial excêntrica",
    text=r"Um bloco curto de seção retangular \(50 \times 30\) mm recebe uma força de compressão \(P = 6\) kN aplicada a \(e = 15\) mm do centroide, na direção da dimensão de 50 mm. Determine a tensão normal (a) no ponto A, na face do lado da carga, e (b) no ponto B, na face oposta.",
    fig={"t": "ecc", "bx": bx, "by": by, "e": e},
    hint=[r"Carga excêntrica = força centrada + momento \(M = P\,e\)", r"\(\sigma = -\dfrac{P}{A} \mp \dfrac{M\,c}{I}\) (superposição)", r"\(I = \dfrac{30\cdot 50^3}{12}\) (a flexão acontece na direção dos 50 mm), \(c = 25\) mm"],
    parts=[{"lab": "(a) σ_A", "unit": "MPa", "v": sA}, {"lab": "(b) σ_B", "unit": "MPa", "v": sB}],
    steps=[T(r"Parcela axial: \(\sigma_N = -P/A = -6000/1500 = @a@\) MPa", a=f(sN, 2)),
           T(r"Momento: \(M = P e = 6000\cdot15 = 90\,000\) N·mm; \(I = 30\cdot50^3/12 = @I@\) mm⁴", I=f(Iy, 0)),
           T(r"Parcela de flexão: \(\sigma_M = M c/I = 90\,000\cdot25/@I@ = @s@\) MPa", I=f(Iy, 0), s=f(sf, 2)),
           T(r"A (lado da carga, mais comprimido): \(\sigma_A = -4 - 7{,}2 = \mathbf{@a@\ MPa}\)", a=f(sA, 1)),
           T(r"B (lado oposto): \(\sigma_B = -4 + 7{,}2 = \mathbf{+@b@\ MPa}\) (tração!)", b=f(sB, 1))],
    interp="Mesmo sendo uma força de compressão, a face oposta fica tracionada porque a excentricidade (15 mm) é maior que o núcleo central da seção (e < h/6 = 8,3 mm para não haver tração). Isso importa para materiais frágeis como concreto.")

# FL5 seção T
bf, tf, tw, hw, M = 100, 20, 20, 80, 3e6
A1, y1 = bf*tf, hw+tf/2; A2, y2 = tw*hw, hw/2
yb = (A1*y1+A2*y2)/(A1+A2)
I = bf*tf**3/12 + A1*(y1-yb)**2 + tw*hw**3/12 + A2*(y2-yb)**2
st = -M*(hw+tf-yb)/I; sb = M*yb/I
add(id="FL5", topic="flexao", title="Seção T: centroide, inércia e tensões",
    text=r"Uma viga tem seção T: mesa \(100 \times 20\) mm (em cima) e alma \(20 \times 80\) mm (embaixo), altura total 100 mm. Sob momento positivo \(M = 3\) kN·m (comprime em cima), determine (a) a posição do centroide medida a partir da base, (b) o momento de inércia em relação à LN, (c) a tensão no topo e (d) na base.",
    fig={"t": "T", "bf": bf, "tf": tf, "tw": tw, "hw": hw},
    hint=[r"\(\bar y = \dfrac{\sum A_i\,\bar y_i}{\sum A_i}\)", r"Steiner: \(I = \sum\left(\dfrac{b_i h_i^3}{12} + A_i\,d_i^2\right)\), \(d_i = \bar y_i - \bar y\)", r"\(\sigma = -\dfrac{M y}{I}\), com y do topo e da base até a LN"],
    parts=[{"lab": "(a) ȳ", "unit": "mm", "v": yb}, {"lab": "(b) I", "unit": "×10⁶ mm⁴", "v": I/1e6}, {"lab": "(c) σ topo", "unit": "MPa", "v": st}, {"lab": "(d) σ base", "unit": "MPa", "v": sb}],
    steps=[T(r"Mesa: \(A_1 = 2000\) mm², \(\bar y_1 = 90\) mm. Alma: \(A_2 = 1600\) mm², \(\bar y_2 = 40\) mm."),
           T(r"\(\bar y = \dfrac{2000\cdot90 + 1600\cdot40}{3600} = \mathbf{@y@\ mm}\) (da base)", y=f(yb, 2)),
           T(r"\(I = \tfrac{100\cdot20^3}{12} + 2000(90-@y@)^2 + \tfrac{20\cdot80^3}{12} + 1600(40-@y@)^2 = \mathbf{@I@\times10^6\ mm^4}\)", y=f(yb, 2), I=f(I/1e6, 3)),
           T(r"Topo: \(y = 100 - @y@ = @d@\) mm → \(\sigma = -\dfrac{3\times10^6\cdot @d@}{@I@\times10^6} = \mathbf{@s@\ MPa}\)", y=f(yb, 2), d=f(100-yb, 2), I=f(I/1e6, 3), s=f(st, 2)),
           T(r"Base: \(y = -@y@\) mm → \(\sigma = \mathbf{+@s@\ MPa}\)", y=f(yb, 2), s=f(sb, 2))],
    interp="Em seções não simétricas a LN não fica no meio: ela sobe em direção à mesa. A fibra mais distante (aqui a base) tem a maior tensão em módulo. Sempre teste os dois extremos.")

# ======================= CISALHAMENTO EM VIGAS =======================
b, h, V = 100, 200, 30000
A = b*h; I = b*h**3/12
tmax = 1.5*V/A
y = 50; Qy = b*(h/2-y)*((h/2+y)/2); t50 = V*Qy/(I*b)
add(id="CV1", topic="cisalhamento", title="Distribuição de τ numa seção retangular",
    text=r"Uma viga de seção retangular \(100 \times 200\) mm (b × h) está sujeita a uma força cortante \(V = 30\) kN. Determine (a) a tensão de cisalhamento máxima e (b) a tensão de cisalhamento num ponto a 50 mm acima da linha neutra.",
    fig={"t": "rect", "b": b, "h": h},
    hint=[r"\(\tau = \dfrac{V\,Q}{I\,t}\)", r"Q = momento estático da área ACIMA do ponto: \(Q = A'\,\bar y'\)", r"Retângulo: \(\tau_{máx} = \dfrac{3}{2}\dfrac{V}{A}\) (na LN)"],
    parts=[{"lab": "(a) τ máx", "unit": "MPa", "v": tmax}, {"lab": "(b) τ (y=50)", "unit": "MPa", "v": t50}],
    steps=[T(r"(a) \(\tau_{máx} = 1{,}5\cdot 30\,000/(100\cdot200) = \mathbf{@t@\ MPa}\)", t=f(tmax, 2)),
           T(r"(b) Área acima de y = 50: \(A' = 100\cdot 50 = 5000\) mm², centroide a \(\bar y' = 75\) mm da LN → \(Q = 375\,000\) mm³"),
           T(r"\(I = 100\cdot200^3/12 = @I@\times10^6\) mm⁴; \(\tau = \dfrac{30\,000\cdot375\,000}{@I@\times10^6\cdot100} = \mathbf{@t@\ MPa}\)", I=f(I/1e6, 2), t=f(t50, 3))],
    interp="τ é parabólica na altura: zero nas bordas (Q = 0) e máxima na linha neutra. Em y = h/4 ela vale 75% do máximo.")

# CV2 pregos
bf, tf, tw, hw = 150, 50, 50, 100
H = hw + 2*tf
I = bf*H**3/12 - (bf-tw)*hw**3/12
Qf = bf*tf*(hw/2+tf/2)
F, s = 700, 75
q = F/s; V = q*I/Qf
add(id="CV2", topic="cisalhamento", title="Viga de tábuas pregadas (fluxo de cisalhamento)",
    text=r"Três tábuas são pregadas formando uma seção I: mesas de \(150 \times 50\) mm (em cima e embaixo) e alma de \(50 \times 100\) mm. Cada prego resiste a 700 N e o espaçamento entre pregos é \(s = 75\) mm. Determine a maior força cortante vertical V admissível.",
    fig={"t": "I", "bf": bf, "tf": tf, "tw": tw, "hw": hw},
    hint=[r"Fluxo de cisalhamento: \(q = \dfrac{V\,Q}{I}\) (N/mm)", r"Cada prego carrega \(F = q\,s\) → \(q_{adm} = F_{adm}/s\)", r"Q = momento estático da mesa que os pregos seguram: \(Q = A_{mesa}\cdot d\)"],
    parts=[{"lab": "V adm", "unit": "kN", "v": V/1000}],
    steps=[T(r"\(I = \dfrac{150\cdot200^3}{12} - \dfrac{100\cdot100^3}{12} = @I@\times10^6\) mm⁴", I=f(I/1e6, 2)),
           T(r"Mesa: \(A = 150\cdot50 = 7500\) mm², distância à LN \(d = 75\) mm → \(Q = @Q@\) mm³", Q=f(Qf, 0)),
           T(r"\(q_{adm} = 700/75 = @q@\) N/mm", q=f(q, 3)),
           T(r"\(V = \dfrac{q\,I}{Q} = \dfrac{@q@\cdot @I@\times10^6}{@Q@} = \mathbf{@V@\ kN}\)", q=f(q, 3), I=f(I/1e6, 2), Q=f(Qf, 0), V=f(V/1000, 2))],
    interp="Os pregos impedem que a mesa escorregue sobre a alma (o mesmo efeito de um baralho que, flexionado, desliza carta sobre carta). Espaçamento menor → mais pregos por metro → V maior.")

# CV3 madeira h mínimo
w, L, b, sadm, tadm = 10, 5000, 120, 12, 0.9
Mmax = w*L**2/8; Vmax = w*L/2
hs = math.sqrt(6*Mmax/(b*sadm)); ht = 1.5*Vmax/(b*tadm)
add(id="CV3", topic="cisalhamento", title="Dimensionar a altura de uma viga de madeira",
    text=r"Uma viga de madeira biapoiada com vão de 5 m recebe carga uniforme \(w = 10\) kN/m. A largura é \(b = 120\) mm. Para a madeira, \(\sigma_{adm} = 12\) MPa e \(\tau_{adm} = 0{,}9\) MPa. Determine a altura mínima h necessária (a) pela flexão, (b) pelo cisalhamento e (c) a altura de projeto.",
    fig={"t": "beam", "kind": "simp-w"},
    hint=[r"Biapoiada com w: \(M_{máx} = \dfrac{wL^2}{8}\), \(V_{máx} = \dfrac{wL}{2}\)", r"Flexão: \(\sigma = \dfrac{6M}{b h^2}\le\sigma_{adm}\)", r"Cisalhamento: \(\tau = \dfrac{3V}{2bh}\le\tau_{adm}\)", r"kN/m = N/mm"],
    parts=[{"lab": "(a) h flexão", "unit": "mm", "v": hs}, {"lab": "(b) h cisalh.", "unit": "mm", "v": ht}, {"lab": "(c) h projeto", "unit": "mm", "v": max(hs, ht)}],
    steps=[T(r"\(M_{máx} = 10\cdot5000^2/8 = @M@\times10^6\) N·mm; \(V_{máx} = 10\cdot5000/2 = 25\,000\) N", M=f(Mmax/1e6, 2)),
           T(r"(a) \(h = \sqrt{\dfrac{6M}{b\,\sigma_{adm}}} = \sqrt{\dfrac{6\cdot @M@\times10^6}{120\cdot12}} = \mathbf{@h@\ mm}\)", M=f(Mmax/1e6, 2), h=f(hs, 1)),
           T(r"(b) \(h = \dfrac{3V}{2b\,\tau_{adm}} = \dfrac{3\cdot25\,000}{2\cdot120\cdot0{,}9} = \mathbf{@h@\ mm}\)", h=f(ht, 1)),
           T(r"(c) Vale o maior: \(h = \mathbf{@h@\ mm}\) (governa a flexão)", h=f(max(hs, ht), 1))],
    interp="Em vãos longos a flexão governa; em vigas curtas e muito carregadas (ou madeira, que tem τ_adm baixo) o cisalhamento pode governar. Sempre calcule os dois e fique com o maior h.")

# CV4 perfil W
L, d, tw, Wx, sa, ta = 3000, 363, 13.0, 2010e3, 160, 100
Ps = 4*sa*Wx/L; Pt = 2*ta*d*tw
add(id="CV4", topic="cisalhamento", title="Perfil W: força máxima por σ e τ (aprox. da alma)",
    text=r"Uma viga biapoiada de vão 3 m, perfil W360 × 122 (\(d = 363\) mm, \(t_w = 13{,}0\) mm, \(W_x = 2010\times10^3\) mm³), recebe uma força P no meio do vão. Sabendo que \(\sigma_{máx} = 160\) MPa e que, pela aproximação \(\tau = V/A_{alma}\), \(\tau_{máx} = 100\) MPa, determine P (a) pela flexão, (b) pelo cisalhamento e (c) o valor admissível.",
    fig={"t": "beam", "kind": "simp-P"},
    hint=[r"Biapoiada com P no meio: \(M_{máx} = PL/4\), \(V = P/2\)", r"\(\sigma = M/W_x\)", r"\(\tau \approx \dfrac{V}{A_{alma}}\), \(A_{alma} = d\,t_w\)"],
    parts=[{"lab": "(a) P flexão", "unit": "kN", "v": Ps/1000}, {"lab": "(b) P cisalh.", "unit": "kN", "v": Pt/1000}, {"lab": "(c) P adm", "unit": "kN", "v": min(Ps, Pt)/1000}],
    steps=[T(r"(a) \(\dfrac{PL/4}{W_x} = 160\) → \(P = \dfrac{4\cdot160\cdot2010\times10^3}{3000} = \mathbf{@P@\ kN}\)", P=f(Ps/1000, 1)),
           T(r"(b) \(A_{alma} = 363\cdot13 = @A@\) mm²; \(\dfrac{P/2}{A_{alma}} = 100\) → \(P = \mathbf{@P@\ kN}\)", A=f(d*tw, 0), P=f(Pt/1000, 1)),
           T(r"(c) O menor: \(P_{adm} = \mathbf{@P@\ kN}\)", P=f(min(Ps, Pt)/1000, 1))],
    interp="Em perfis I a alma carrega quase toda a cortante e as mesas quase todo o momento. Por isso a aproximação τ = V/A_alma funciona bem.")

# ======================= DEFLEXÃO =======================
M0, L, E, I = 2e6, 2000, 200e3, 5e6
EI = E*I
y = M0*L**2/(2*EI); th = M0*L/EI
add(id="DF1", topic="deflexao", title="Balanço com momento na extremidade",
    text=r"Uma viga em balanço de comprimento \(L = 2\) m recebe um momento \(M_0 = 2\) kN·m na extremidade livre. Com \(E = 200\) GPa e \(I = 5\times10^6\) mm⁴, determine (a) a deflexão e (b) a inclinação na extremidade livre (em módulo).",
    fig={"t": "beam", "kind": "cant-M"},
    hint=[r"\(EI\dfrac{d^2y}{dx^2} = M(x)\)", r"Aqui \(M(x) = M_0\) constante. Engaste: \(y = 0\) e \(\theta = 0\)", r"Resultado: \(y = \dfrac{M_0 L^2}{2EI}\), \(\theta = \dfrac{M_0 L}{EI}\)"],
    parts=[{"lab": "(a) y", "unit": "mm", "v": y}, {"lab": "(b) θ", "unit": "rad", "v": th}],
    steps=[T(r"Com origem no engaste: \(EI\,y'' = M_0\) → \(EI\,y' = M_0 x + C_1\) → \(EI\,y = M_0x^2/2 + C_1x + C_2\)"),
           T(r"Engaste em x = 0: \(\theta = 0 \Rightarrow C_1 = 0\); \(y = 0 \Rightarrow C_2 = 0\)"),
           T(r"\(EI = 200\,000\cdot5\times10^6 = 10^{12}\) N·mm²"),
           T(r"(a) \(y = \dfrac{2\times10^6\cdot 2000^2}{2\cdot10^{12}} = \mathbf{@y@\ mm}\)", y=f(y, 2)),
           T(r"(b) \(\theta = \dfrac{2\times10^6\cdot2000}{10^{12}} = \mathbf{@t@\ rad}\) (≈ @g@°)", t=f(th, 4), g=f(math.degrees(th), 3))],
    interp="Momento constante → curvatura constante → a viga vira um arco de círculo. A inclinação cresce linearmente com x e a flecha com x².")

w, L, E, I = 3, 2500, 200e3, 8e6
y = w*L**4/(8*E*I); th = w*L**3/(6*E*I)
add(id="DF2", topic="deflexao", title="Balanço com carga distribuída",
    text=r"Uma viga em balanço com \(L = 2{,}5\) m suporta carga uniforme \(w = 3\) kN/m. Com \(E = 200\) GPa e \(I = 8\times10^6\) mm⁴, determine (a) a flecha e (b) a inclinação na extremidade livre (em módulo).",
    fig={"t": "beam", "kind": "cant-w"},
    hint=[r"Com origem na ponta livre: \(M(x) = -\dfrac{w x^2}{2}\)", r"Condições no engaste (x = L): \(\theta = 0\), \(y = 0\)", r"Resultado: \(y = \dfrac{wL^4}{8EI}\), \(\theta = \dfrac{wL^3}{6EI}\)"],
    parts=[{"lab": "(a) y", "unit": "mm", "v": y}, {"lab": "(b) θ", "unit": "rad", "v": th}],
    steps=[T(r"\(EI y'' = -wx^2/2\) → \(EI y' = -wx^3/6 + C_1\) → \(EI y = -wx^4/24 + C_1x + C_2\)"),
           T(r"Em x = L, θ = 0: \(C_1 = wL^3/6\). Em x = L, y = 0: \(C_2 = -3wL^4/24\)"),
           T(r"Na ponta (x = 0): \(y = -\dfrac{wL^4}{8EI}\), \(\theta = \dfrac{wL^3}{6EI}\)"),
           T(r"\(EI = 1{,}6\times10^{12}\) N·mm²; w = 3 N/mm"),
           T(r"(a) \(y = \dfrac{3\cdot2500^4}{8\cdot1{,}6\times10^{12}} = \mathbf{@y@\ mm}\) (para baixo)", y=f(y, 2)),
           T(r"(b) \(\theta = \dfrac{3\cdot2500^3}{6\cdot1{,}6\times10^{12}} = \mathbf{@t@\ rad}\)", t=f(th, 5))],
    interp="A flecha depende de L⁴: dobrar o vão multiplica a flecha por 16. É por isso que balanços longos precisam de inércia bem maior.")

w, L, E, I = 30, 6000, 200e3, 333e6
y = 5*w*L**4/(384*E*I)
add(id="DF3", topic="deflexao", title="Biapoiada com carga uniforme (perfil W460×74)",
    text=r"Uma viga biapoiada de vão 6 m, perfil W460 × 74 (\(I = 333\times10^6\) mm⁴, \(E = 200\) GPa), recebe carga uniforme \(w = 30\) kN/m. Determine a deflexão máxima.",
    fig={"t": "beam", "kind": "simp-w"},
    hint=[r"\(y_{máx} = \dfrac{5wL^4}{384EI}\) (no meio do vão)", r"Origem no apoio: \(M(x) = \dfrac{wL}{2}x - \dfrac{wx^2}{2}\); y(0) = y(L) = 0"],
    parts=[{"lab": "y máx", "unit": "mm", "v": y}],
    steps=[T(r"Integrando \(EIy'' = \tfrac{wL}{2}x - \tfrac{w}{2}x^2\) com y(0) = y(L) = 0 chega-se a \(y_{máx} = \dfrac{5wL^4}{384EI}\) em x = L/2"),
           T(r"\(y_{máx} = \dfrac{5\cdot30\cdot6000^4}{384\cdot200\,000\cdot333\times10^6} = \mathbf{@y@\ mm}\)", y=f(y, 2))],
    interp="Compare com um limite típico de projeto, L/360 = 16,7 mm: a viga passa folgada. Simetria indica onde está o máximo (meio do vão, onde θ = 0).")

P, L, E, b, h = 5000, 1500, 70e3, 50, 100
I = b*h**3/12
y = P*L**3/(3*E*I); th = P*L**2/(2*E*I)
add(id="DF4", topic="deflexao", title="Balanço de alumínio com carga na ponta",
    text=r"Uma viga em balanço de alumínio (\(E = 70\) GPa), seção retangular de 50 mm de largura por 100 mm de altura, comprimento 1,5 m, recebe \(P = 5\) kN na extremidade livre. Determine (a) a flecha e (b) a inclinação na ponta.",
    fig={"t": "beam", "kind": "cant-P"},
    hint=[r"\(y = \dfrac{PL^3}{3EI}\), \(\theta = \dfrac{PL^2}{2EI}\)", r"\(I = \dfrac{b h^3}{12}\)", r"Origem na ponta: \(M(x) = -Px\)"],
    parts=[{"lab": "(a) y", "unit": "mm", "v": y}, {"lab": "(b) θ", "unit": "rad", "v": th}],
    steps=[T(r"\(I = 50\cdot100^3/12 = @I@\times10^6\) mm⁴; \(EI = @EI@\times10^{11}\) N·mm²", I=f(I/1e6, 3), EI=f(E*I/1e11, 3)),
           T(r"(a) \(y = \dfrac{5000\cdot1500^3}{3\cdot @EI@\times10^{11}} = \mathbf{@y@\ mm}\)", EI=f(E*I/1e11, 3), y=f(y, 2)),
           T(r"(b) \(\theta = \dfrac{5000\cdot1500^2}{2\cdot @EI@\times10^{11}} = \mathbf{@t@\ rad}\)", EI=f(E*I/1e11, 3), t=f(th, 5))],
    interp="E do alumínio é ~1/3 do aço: a mesma viga em aço deflete 3× menos. Rigidez à flexão EI combina material (E) e geometria (I).")

w, L = 15, 3
R = 3*w*L/8; Me = w*L**2/8
add(id="DF5", topic="deflexao", title="Viga hiperestática: engastada e apoiada",
    text=r"Uma viga engastada em A e com apoio móvel em B (vão \(L = 3\) m) suporta carga uniforme \(w = 15\) kN/m. Use a equação da linha elástica para determinar (a) a reação no apoio móvel B e (b) o momento no engaste (em módulo).",
    fig={"t": "beam", "kind": "prop-w"},
    hint=[r"Incógnita extra: chame a reação em B de \(R_B\) e escreva M(x) com ela", r"3 condições de contorno: no engaste \(y = 0\), \(\theta = 0\); no apoio \(y = 0\)", r"Resultado clássico: \(R_B = \dfrac{3wL}{8}\), \(M_A = \dfrac{wL^2}{8}\)"],
    parts=[{"lab": "(a) R_B", "unit": "kN", "v": R}, {"lab": "(b) M_A", "unit": "kN·m", "v": Me}],
    steps=[T(r"Origem em B: \(M(x) = R_B x - \dfrac{w x^2}{2}\)"),
           T(r"\(EI y' = R_B\dfrac{x^2}{2} - \dfrac{wx^3}{6} + C_1\); \(EI y = R_B\dfrac{x^3}{6} - \dfrac{wx^4}{24} + C_1x + C_2\)"),
           T(r"y(0) = 0 → C₂ = 0. Em x = L: θ = 0 e y = 0 → resolvendo, \(R_B = \dfrac{3wL}{8}\)"),
           T(r"(a) \(R_B = 3\cdot15\cdot3/8 = \mathbf{@R@\ kN}\)", R=f(R, 3)),
           T(r"(b) \(M_A = R_B L - wL^2/2 = @R@\cdot3 - 67{,}5 = -@M@\) → \(|M_A| = \mathbf{@M@\ kN·m}\)", R=f(R, 3), M=f(Me, 3))],
    interp="Sem o apoio B o engaste teria wL²/2 = 67,5 kN·m; com ele cai para wL²/8. A linha elástica dá a equação extra que a estática sozinha não dá.")

P, L, E, I = 20000, 2000, 200e3, 8.8e6
y = P*L**3/(48*E*I); th = P*L**2/(16*E*I)
add(id="DF6", topic="deflexao", title="Biapoiada com carga no meio (dois trechos)",
    text=r"Uma viga biapoiada W130 × 23,8 (\(I = 8{,}8\times10^6\) mm⁴, \(E = 200\) GPa) com vão de 2 m recebe \(P = 20\) kN no meio. Determine (a) a flecha no meio e (b) a inclinação no apoio.",
    fig={"t": "beam", "kind": "simp-P"},
    hint=[r"Dois trechos → 4 constantes; continuidade de y e θ no ponto da carga", r"Por simetria basta \(0 \le x \le L/2\) com \(M = Px/2\) e θ(L/2) = 0", r"\(y = \dfrac{PL^3}{48EI}\), \(\theta_A = \dfrac{PL^2}{16EI}\)"],
    parts=[{"lab": "(a) y meio", "unit": "mm", "v": y}, {"lab": "(b) θ apoio", "unit": "rad", "v": th}],
    steps=[T(r"Trecho 1: \(EIy'' = Px/2\) → \(EIy' = Px^2/4 + C_1\); simetria θ(L/2) = 0 → \(C_1 = -PL^2/16\)"),
           T(r"\(EIy = Px^3/12 - PL^2x/16\) (C₂ = 0 pois y(0) = 0); em x = L/2: \(y = -PL^3/48EI\)"),
           T(r"(a) \(y = \dfrac{20\,000\cdot2000^3}{48\cdot200\,000\cdot8{,}8\times10^6} = \mathbf{@y@\ mm}\)", y=f(y, 3)),
           T(r"(b) \(\theta_A = \dfrac{20\,000\cdot2000^2}{16\cdot200\,000\cdot8{,}8\times10^6} = \mathbf{@t@\ rad}\)", t=f(th, 5))],
    interp="Usar simetria corta metade do trabalho: no meio de uma viga simétrica a inclinação é zero, e essa vira a condição de contorno.")

# ======================= TORÇÃO =======================
c, ta = 25, 70
J = pi*c**4/2; Tq = ta*J/c
add(id="TO1", topic="torcao", title="Torque para uma tensão máxima",
    text=r"Determine o torque T que provoca tensão de cisalhamento máxima de 70 MPa num eixo de aço maciço de raio 25 mm.",
    fig={"t": "shaft", "solid": True},
    hint=[r"\(\tau_{máx} = \dfrac{T\,c}{J}\)", r"Eixo maciço: \(J = \dfrac{\pi c^4}{2} = \dfrac{\pi d^4}{32}\)", r"Atalho: \(T = \dfrac{\pi c^3}{2}\tau\)"],
    parts=[{"lab": "T", "unit": "N·m", "v": Tq/1000}],
    steps=[T(r"\(J = \pi\cdot25^4/2 = @J@\times10^3\) mm⁴", J=f(J/1e3, 1)),
           T(r"\(T = \dfrac{\tau J}{c} = \dfrac{70\cdot @J@\times10^3}{25} = @T@\times10^6\) N·mm \(= \mathbf{@Tm@\ N·m}\)", J=f(J/1e3, 1), T=f(Tq/1e6, 4), Tm=f(Tq/1000, 1))],
    interp="τ cresce linearmente do centro (zero) até a superfície (máxima). O miolo do eixo maciço trabalha pouco, e é por isso que eixos vazados são mais eficientes por kg.")

Tq, d, rho = 4e6, 70, 20
c = d/2; J = pi*d**4/32
tm = Tq*c/J; tr = Tq*rho/J
add(id="TO2", topic="torcao", title="Tensão máxima e num ponto interno",
    text=r"Um torque \(T = 4\) kN·m é aplicado a um eixo maciço de 70 mm de diâmetro. Determine (a) a tensão de cisalhamento máxima e (b) a tensão num ponto a 20 mm do centro.",
    fig={"t": "shaft", "solid": True},
    hint=[r"\(\tau = \dfrac{T\rho}{J}\)", r"\(J = \dfrac{\pi d^4}{32}\)", r"Proporção: \(\tau(\rho) = \dfrac{\rho}{c}\tau_{máx}\)"],
    parts=[{"lab": "(a) τ máx", "unit": "MPa", "v": tm}, {"lab": "(b) τ (ρ=20)", "unit": "MPa", "v": tr}],
    steps=[T(r"\(J = \pi\cdot70^4/32 = @J@\times10^6\) mm⁴", J=f(J/1e6, 3)),
           T(r"(a) \(\tau_{máx} = \dfrac{4\times10^6\cdot35}{@J@\times10^6} = \mathbf{@t@\ MPa}\)", J=f(J/1e6, 3), t=f(tm, 2)),
           T(r"(b) \(\tau = \dfrac{20}{35}\cdot @t@ = \mathbf{@r@\ MPa}\)", t=f(tm, 2), r=f(tr, 2))],
    interp="Basta uma regra de três: a tensão é proporcional à distância ao centro.")

di, de, L, ta, G = 40, 60, 1500, 120, 77e3
J = pi*(de**4-di**4)/32; Tm = ta*J/(de/2)
phi = Tm*L/(G*J)
add(id="TO3", topic="torcao", title="Eixo vazado: torque máximo e ângulo de torção",
    text=r"Uma barra circular vazada de aço (\(G = 77\) GPa), com 1,5 m de comprimento e diâmetros interno 40 mm e externo 60 mm, não pode passar de \(\tau = 120\) MPa. Determine (a) o maior torque e (b) o ângulo de torção correspondente, em graus.",
    fig={"t": "shaft", "solid": False},
    hint=[r"Vazado: \(J = \dfrac{\pi}{32}(d_e^4 - d_i^4)\)", r"\(\tau_{máx}\) ocorre no raio externo: \(T = \tau J / c_e\)", r"\(\phi = \dfrac{T L}{G J}\) (rad) → × 180/π"],
    parts=[{"lab": "(a) T", "unit": "kN·m", "v": Tm/1e6}, {"lab": "(b) φ", "unit": "°", "v": math.degrees(phi), "tol": 0.03}],
    steps=[T(r"\(J = \tfrac{\pi}{32}(60^4 - 40^4) = @J@\times10^6\) mm⁴", J=f(J/1e6, 4)),
           T(r"(a) \(T = \dfrac{120\cdot @J@\times10^6}{30} = \mathbf{@T@\ kN·m}\)", J=f(J/1e6, 4), T=f(Tm/1e6, 3)),
           T(r"(b) \(\phi = \dfrac{@T@\times10^6\cdot1500}{77\,000\cdot @J@\times10^6} = @p@\) rad = \(\mathbf{@g@°}\)", T=f(Tm/1e6, 3), J=f(J/1e6, 4), p=f(phi, 5), g=f(math.degrees(phi), 2)),
           T(r"Atalho: \(\phi = \dfrac{\tau L}{G c} = \dfrac{120\cdot1500}{77\,000\cdot30}\) (dá o mesmo)")],
    interp="Se você já sabe τ, o ângulo sai direto de φ = τL/(Gc), sem calcular T. O ângulo é sempre em radianos na fórmula.")

Pw, n, ta = 5000, 200, 90
fq = n/60; Tq = Pw/(2*pi*fq)
dd = (16*Tq*1000/(pi*ta))**(1/3)
add(id="TO4", topic="torcao", title="Dimensionar eixo pela potência",
    text=r"Um eixo maciço deve transmitir 5 kW a 200 rpm. Com \(\tau_{adm} = 90\) MPa, determine (a) o torque e (b) o diâmetro mínimo.",
    fig={"t": "shaft", "solid": True},
    hint=[r"\(P = T\omega = 2\pi f T\)", r"rpm → Hz: \(f = n/60\)", r"Maciço: \(\tau = \dfrac{16T}{\pi d^3}\) → \(d = \sqrt[3]{\dfrac{16T}{\pi\tau_{adm}}}\)"],
    parts=[{"lab": "(a) T", "unit": "N·m", "v": Tq}, {"lab": "(b) d", "unit": "mm", "v": dd}],
    steps=[T(r"\(f = 200/60 = @f@\) Hz", f=f(fq, 3)),
           T(r"(a) \(T = \dfrac{5000}{2\pi\cdot @f@} = \mathbf{@T@\ N·m}\)", f=f(fq, 3), T=f(Tq, 1)),
           T(r"(b) \(d = \sqrt[3]{\dfrac{16\cdot @T@\times10^3}{\pi\cdot90}} = \mathbf{@d@\ mm}\) → adotar um valor comercial acima", T=f(Tq, 1), d=f(dd, 1))],
    interp="Para a mesma potência, girar mais rápido exige menos torque, e o eixo pode ser mais fino. Por isso motores rápidos usam redutores apenas onde precisam de torque.")

TA, TB, dAB, dBC = 300e3, 500e3, 30, 46
TAB, TBC = TA, TA+TB
tAB = 16*TAB/(pi*dAB**3); tBC = 16*TBC/(pi*dBC**3)
add(id="TO5", topic="torcao", title="Eixo com duas polias (torque interno)",
    text=r"Um eixo vertical está engastado em C. Na polia A (topo) atua \(T_A = 300\) N·m e na polia B atua \(T_B = 500\) N·m, no mesmo sentido. O trecho AB é maciço com 30 mm de diâmetro e o trecho BC é maciço com 46 mm. Determine τ máx (a) em AB e (b) em BC.",
    fig={"t": "pulleys"},
    hint=[r"Corte cada trecho e faça equilíbrio do pedaço livre: \(T_{AB} = T_A\), \(T_{BC} = T_A + T_B\)", r"\(\tau_{máx} = \dfrac{16T}{\pi d^3}\)"],
    parts=[{"lab": "(a) τ AB", "unit": "MPa", "v": tAB}, {"lab": "(b) τ BC", "unit": "MPa", "v": tBC}],
    steps=[T(r"Torques internos: \(T_{AB} = 300\) N·m e \(T_{BC} = 300 + 500 = 800\) N·m"),
           T(r"(a) \(\tau_{AB} = \dfrac{16\cdot300\times10^3}{\pi\cdot30^3} = \mathbf{@a@\ MPa}\)", a=f(tAB, 1)),
           T(r"(b) \(\tau_{BC} = \dfrac{16\cdot800\times10^3}{\pi\cdot46^3} = \mathbf{@b@\ MPa}\)", b=f(tBC, 1))],
    interp="O torque interno é o que importa, não o aplicado. Se os torques fossem opostos, T_BC = 500 − 300 = 200 N·m. Leia o sentido no desenho!")

TA, TB, LAB, LBC, dAB, dBC, G = 400e3, 600e3, 600, 900, 30, 40, 77e3
JAB = pi*dAB**4/32; JBC = pi*dBC**4/32
pAB = TA*LAB/(G*JAB); pBC = (TA+TB)*LBC/(G*JBC)
ph = pAB + pBC
add(id="TO6", topic="torcao", title="Ângulo de torção em eixo escalonado",
    text=r"Um eixo de aço (\(G = 77\) GPa) engastado em C tem trecho AB (maciço, d = 30 mm, L = 0,6 m) e trecho BC (maciço, d = 40 mm, L = 0,9 m). Atuam 400 N·m em A e 600 N·m em B, no mesmo sentido. Determine o ângulo de torção na extremidade A em graus.",
    fig={"t": "shaft", "solid": True},
    hint=[r"\(\phi_A = \sum \dfrac{T_i L_i}{G_i J_i}\)", r"Torques internos: \(T_{AB} = 400\), \(T_{BC} = 1000\) N·m", r"\(J = \pi d^4/32\)"],
    parts=[{"lab": "φ_A", "unit": "°", "v": math.degrees(ph), "tol": 0.03}],
    steps=[T(r"\(J_{AB} = @a@\times10^3\) mm⁴; \(J_{BC} = @b@\times10^3\) mm⁴", a=f(JAB/1e3, 2), b=f(JBC/1e3, 2)),
           T(r"\(\phi_{AB} = \dfrac{400\times10^3\cdot600}{77\,000\cdot @a@\times10^3} = @p@\) rad", a=f(JAB/1e3, 2), p=f(pAB, 5)),
           T(r"\(\phi_{BC} = \dfrac{1000\times10^3\cdot900}{77\,000\cdot @b@\times10^3} = @p@\) rad", b=f(JBC/1e3, 2), p=f(pBC, 5)),
           T(r"\(\phi_A = @p@\) rad = \(\mathbf{@g@°}\)", p=f(ph, 5), g=f(math.degrees(ph), 2))],
    interp="Os ângulos de cada trecho se somam como molas em série. O engaste é a referência (φ = 0).")

de, di, L, phi, G, n = 60, 25, 5000, math.radians(3), 77.2e3, 180
J = pi*(de**4-di**4)/32
Tq = phi*G*J/L; tm = Tq*(de/2)/J; Pw = 2*pi*(n/60)*Tq/1000
add(id="TO7", topic="torcao", title="Potência a partir do ângulo medido",
    text=r"Um eixo vazado de aço (\(d_e = 60\) mm, \(d_i = 25\) mm, L = 5 m, \(G = 77{,}2\) GPa) gira a 180 rpm e uma medição estroboscópica indica ângulo de torção de 3°. Determine (a) a potência transmitida e (b) a tensão de cisalhamento máxima.",
    fig={"t": "shaft", "solid": False},
    hint=[r"\(T = \dfrac{\phi\,G\,J}{L}\) (φ em rad!)", r"\(P = 2\pi f T\), \(f = n/60\)", r"\(\tau_{máx} = T c/J\) ou \(\tau = G c\phi/L\)"],
    parts=[{"lab": "(a) P", "unit": "kW", "v": Pw/1000}, {"lab": "(b) τ máx", "unit": "MPa", "v": tm}],
    steps=[T(r"\(\phi = 3° = @p@\) rad; \(J = \tfrac{\pi}{32}(60^4 - 25^4) = @J@\times10^6\) mm⁴", p=f(phi, 5), J=f(J/1e6, 4)),
           T(r"\(T = \dfrac{@p@\cdot77\,200\cdot @J@\times10^6}{5000} = @T@\) N·m", p=f(phi, 5), J=f(J/1e6, 4), T=f(Tq/1000, 1)),
           T(r"(a) \(P = 2\pi\cdot3\cdot @T@ = \mathbf{@P@\ kW}\)", T=f(Tq/1000, 1), P=f(Pw/1000, 2)),
           T(r"(b) \(\tau = \dfrac{G c\phi}{L} = \dfrac{77\,200\cdot30\cdot @p@}{5000} = \mathbf{@t@\ MPa}\)", p=f(phi, 5), t=f(tm, 2))],
    interp="O ângulo de torção funciona como um 'torquímetro': medindo φ você descobre o torque e a potência sem sensor de força.")

# ======================= FLAMBAGEM =======================
L, b, t, E = 1000, 25, 6, 12e3
I = b*t**3/12; Pcr = pi**2*E*I/L**2
add(id="FB1", topic="flambagem", title="Carga crítica de uma régua",
    text=r"Determine a carga crítica de uma régua de madeira de 1 m, biarticulada, com seção retangular \(6 \times 25\) mm. Use \(E = 12\) GPa.",
    fig={"t": "rect", "b": 25, "h": 6},
    hint=[r"\(P_{cr} = \dfrac{\pi^2 E I}{L_e^2}\)", r"Use o MENOR I (a barra flamba para o lado mais fraco)", r"\(I_{mín} = \dfrac{25\cdot6^3}{12}\)"],
    parts=[{"lab": "P cr", "unit": "N", "v": Pcr}],
    steps=[T(r"\(I_{mín} = 25\cdot6^3/12 = @I@\) mm⁴ (o outro seria \(6\cdot25^3/12 = 7812{,}5\) mm⁴)", I=f(I, 1)),
           T(r"\(P_{cr} = \dfrac{\pi^2\cdot12\,000\cdot @I@}{1000^2} = \mathbf{@P@\ N}\)", I=f(I, 1), P=f(Pcr, 1))],
    interp="Pouco mais de 5 kgf faz a régua flambar. A flambagem não tem nada a ver com resistência do material: é instabilidade geométrica governada por E e I.")

d, L, E = 40, 1500, 200e3
I = pi*d**4/64; A = pi*d**2/4; Le = 2*L
Pcr = pi**2*E*I/Le**2; r = math.sqrt(I/A); lam = Le/r; scr = Pcr/A
add(id="FB2", topic="flambagem", title="Coluna engastada-livre",
    text=r"Uma coluna de aço (\(E = 200\) GPa) de seção circular maciça d = 40 mm e comprimento 1,5 m é engastada na base e livre no topo. Determine (a) o índice de esbeltez, (b) a carga crítica e (c) a tensão crítica.",
    fig={"t": "col", "k": "fixed-free"},
    hint=[r"Engastada-livre: \(L_e = 2L\)", r"\(r = \sqrt{I/A}\); círculo: \(r = d/4\)", r"\(\lambda = L_e/r\), \(\sigma_{cr} = \dfrac{\pi^2 E}{\lambda^2}\)"],
    parts=[{"lab": "(a) λ", "unit": "", "v": lam}, {"lab": "(b) P cr", "unit": "kN", "v": Pcr/1000}, {"lab": "(c) σ cr", "unit": "MPa", "v": scr}],
    steps=[T(r"\(L_e = 2\cdot1500 = 3000\) mm; \(r = d/4 = 10\) mm"),
           T(r"(a) \(\lambda = 3000/10 = \mathbf{@l@}\)", l=f(lam, 0)),
           T(r"\(I = \pi\cdot40^4/64 = @I@\) mm⁴", I=f(I, 0)),
           T(r"(b) \(P_{cr} = \dfrac{\pi^2\cdot200\,000\cdot @I@}{3000^2} = \mathbf{@P@\ kN}\)", I=f(I, 0), P=f(Pcr/1000, 2)),
           T(r"(c) \(\sigma_{cr} = \pi^2\cdot200\,000/300^2 = \mathbf{@s@\ MPa}\) (bem abaixo do escoamento → Euler vale)", s=f(scr, 2))],
    interp="Engastar em cima também (Le = 0,5L) multiplicaria a carga por 16 em relação a este caso. Condição de apoio é decisiva.")

b, h, L, E, FS = 25, 40, 2000, 70e3, 2.5
I1 = b*h**3/12; P1 = pi**2*E*I1/L**2
I2 = h*b**3/12; P2 = pi**2*E*I2/(0.5*L)**2
Pa = min(P1, P2)/FS
add(id="FB3", topic="flambagem", title="Condições de apoio diferentes em cada plano",
    text=r"Uma barra de alumínio (\(E = 70\) GPa) de 2 m tem seção \(25 \times 40\) mm. No plano em que a flexão usa a dimensão de 40 mm (\(I = 25\cdot40^3/12\)) as extremidades são articuladas (\(L_e = L\)). No outro plano (dimensão de 25 mm) as rotações estão impedidas nos dois extremos (\(L_e = 0{,}5L\)). Com FS = 2,5, determine (a) Pcr no plano articulado, (b) Pcr no plano engastado e (c) a carga admissível.",
    fig={"t": "rect", "b": 25, "h": 40},
    hint=[r"Calcule \(P_{cr}\) nos DOIS planos, cada um com seu I e seu \(L_e\)", r"Vale o menor, dividido pelo FS", r"Biengastada: \(L_e = 0{,}5L\)"],
    parts=[{"lab": "(a) Pcr art.", "unit": "kN", "v": P1/1000}, {"lab": "(b) Pcr eng.", "unit": "kN", "v": P2/1000}, {"lab": "(c) P adm", "unit": "kN", "v": Pa/1000}],
    steps=[T(r"(a) \(I = 25\cdot40^3/12 = @I@\) mm⁴ → \(P_{cr} = \pi^2\cdot70\,000\cdot @I@/2000^2 = \mathbf{@P@\ kN}\)", I=f(I1, 0), P=f(P1/1000, 2)),
           T(r"(b) \(I = 40\cdot25^3/12 = @I@\) mm⁴, \(L_e = 1000\) mm → \(P_{cr} = \mathbf{@P@\ kN}\)", I=f(I2, 0), P=f(P2/1000, 2)),
           T(r"(c) \(P_{adm} = @m@/2{,}5 = \mathbf{@P@\ kN}\)", m=f(min(P1, P2)/1000, 2), P=f(Pa/1000, 2))],
    interp="Nem sempre o eixo de menor I governa: aqui a restrição de rotação compensa o I menor. Compare sempre I/Le² nos dois planos.")

aS, ES, EA, L = 12, 200e3, 70e3, 1200
IS = aS**4/12; PS = pi**2*ES*IS/L**2
dA = aS*(ES/EA)**0.25
add(id="FB4", topic="flambagem", title="Mesma carga crítica para dois materiais",
    text=r"Duas escoras biarticuladas de 1,2 m têm seção quadrada. A de aço (\(E = 200\) GPa) tem lado 12 mm. A de alumínio (\(E = 70\) GPa) tem lado d. Determine (a) a carga crítica da escora de aço e (b) o lado d para que as duas tenham a mesma carga crítica.",
    fig={"t": "col", "k": "pin-pin"},
    hint=[r"Quadrado: \(I = a^4/12\)", r"Iguale \(E_{aço} I_{aço} = E_{al} I_{al}\) (mesmo L)", r"\(d = a\,\sqrt[4]{E_{aço}/E_{al}}\)"],
    parts=[{"lab": "(a) P cr aço", "unit": "kN", "v": PS/1000}, {"lab": "(b) d", "unit": "mm", "v": dA}],
    steps=[T(r"(a) \(I = 12^4/12 = 1728\) mm⁴ → \(P_{cr} = \dfrac{\pi^2\cdot200\,000\cdot1728}{1200^2} = \mathbf{@P@\ kN}\)", P=f(PS/1000, 3)),
           T(r"(b) \(200\,000\cdot12^4 = 70\,000\cdot d^4\) → \(d = 12\,(200/70)^{1/4} = \mathbf{@d@\ mm}\)", d=f(dA, 2))],
    interp="Como I varia com a⁴, basta aumentar o lado ~30% para compensar um material ~3 vezes menos rígido.")

A, Imin, Le, E, sy = 2850, 3.0e6, 2500, 200e3, 250
r = math.sqrt(Imin/A); lam = Le/r; scr = pi**2*E/lam**2; Pcr = scr*A; Pmax = min(scr, sy)*A
lam_lim = pi*math.sqrt(E/sy)
add(id="FB5", topic="flambagem", title="Validade da fórmula de Euler",
    text=r"Uma coluna biarticulada de aço (\(E = 200\) GPa, \(\sigma_y = 250\) MPa) tem \(L_e = 2{,}5\) m, \(A = 2850\) mm² e \(I_{mín} = 3{,}0\times10^6\) mm⁴. Determine (a) o índice de esbeltez, (b) a tensão crítica de Euler e (c) a maior carga que a coluna suporta (sem flambar e sem escoar).",
    fig={"t": "col", "k": "pin-pin"},
    hint=[r"\(r = \sqrt{I/A}\), \(\lambda = L_e/r\)", r"\(\sigma_{cr} = \pi^2 E/\lambda^2\)", r"Se \(\sigma_{cr} > \sigma_y\), Euler não vale: a coluna escoa antes, \(P = \sigma_y A\)", r"Esbeltez limite: \(\lambda_{lim} = \pi\sqrt{E/\sigma_y}\)"],
    parts=[{"lab": "(a) λ", "unit": "", "v": lam}, {"lab": "(b) σ cr", "unit": "MPa", "v": scr}, {"lab": "(c) P máx", "unit": "kN", "v": Pmax/1000}],
    steps=[T(r"\(r = \sqrt{3\times10^6/2850} = @r@\) mm", r=f(r, 2)),
           T(r"(a) \(\lambda = 2500/@r@ = \mathbf{@l@}\)", r=f(r, 2), l=f(lam, 1)),
           T(r"(b) \(\sigma_{cr} = \pi^2\cdot200\,000/@l@^2 = \mathbf{@s@\ MPa}\)", l=f(lam, 1), s=f(scr, 1)),
           T(r"Como 332 MPa > σ_y = 250 MPa (ou λ = @l@ < λ_lim = @ll@), a coluna escoa antes de flambar.", l=f(lam, 1), ll=f(lam_lim, 1)),
           T(r"(c) \(P_{máx} = \sigma_y A = 250\cdot2850 = \mathbf{@P@\ kN}\)", P=f(Pmax/1000, 1))],
    interp="Euler só vale para colunas esbeltas (regime elástico). Colunas curtas falham por esmagamento/escoamento. Sempre confira se σ_cr < σ_y.")

# ======================= ESTADO PLANO DE TENSÕES =======================
def mohr(sx, sy, txy):
    sm = (sx+sy)/2; R = math.hypot((sx-sy)/2, txy)
    thp = 0.5*math.degrees(math.atan2(txy, (sx-sy)/2)) if sx != sy else 45
    ths = 0.5*math.degrees(math.atan(-((sx-sy)/2)/txy))
    return sm, R, thp, ths

sx, sy, txy = 50, -30, 30
sm, R, thp, _ = mohr(sx, sy, txy)
thp = 0.5*math.degrees(math.atan(txy/((sx-sy)/2)))
add(id="ET1", topic="tensoes", title="Tensões e planos principais",
    text=r"Para o estado plano de tensão \(\sigma_x = 50\) MPa, \(\sigma_y = -30\) MPa e \(\tau_{xy} = 30\) MPa, determine (a) o ângulo \(\theta_p\) dos planos principais, (b) \(\sigma_{máx}\) e (c) \(\sigma_{mín}\).",
    fig={"t": "elem", "sx": sx, "sy": sy, "txy": txy},
    hint=[r"\(\sigma_{méd} = \dfrac{\sigma_x + \sigma_y}{2}\)", r"\(R = \sqrt{\left(\dfrac{\sigma_x-\sigma_y}{2}\right)^2 + \tau_{xy}^2}\)", r"\(\sigma_{máx,mín} = \sigma_{méd} \pm R\)", r"\(\tan 2\theta_p = \dfrac{\tau_{xy}}{(\sigma_x - \sigma_y)/2}\)"],
    parts=[{"lab": "(a) θp", "unit": "°", "v": thp, "tol": 0.03}, {"lab": "(b) σ máx", "unit": "MPa", "v": sm+R}, {"lab": "(c) σ mín", "unit": "MPa", "v": sm-R}],
    steps=[T(r"\(\sigma_{méd} = (50 - 30)/2 = 10\) MPa"),
           T(r"\(R = \sqrt{40^2 + 30^2} = 50\) MPa"),
           T(r"(a) \(\tan 2\theta_p = 30/40 = 0{,}75\) → \(2\theta_p = 36{,}87°\) → \(\theta_p = \mathbf{@t@°}\) (anti-horário)", t=f(thp, 2)),
           T(r"(b) \(\sigma_{máx} = 10 + 50 = \mathbf{60\ MPa}\); (c) \(\sigma_{mín} = 10 - 50 = \mathbf{-40\ MPa}\)"),
           T(r"Confirme: \(\sigma_{x'}(\theta = 18{,}43°) = 10 + 40\cos36{,}87° + 30\sin36{,}87° = 60\) ✓")],
    interp="Girando o elemento 18,4° anti-horário, o cisalhamento some e só restam tensões normais: 60 MPa (tração) e −40 MPa (compressão). Esses são os valores extremos de σ no ponto.")

sx, sy, txy = -60, -40, 25
sm = (sx+sy)/2; R = math.hypot((sx-sy)/2, txy)
ths = 0.5*math.degrees(math.atan(-((sx-sy)/2)/txy))
add(id="ET2", topic="tensoes", title="Cisalhamento máximo no plano",
    text=r"Para \(\sigma_x = -60\) MPa, \(\sigma_y = -40\) MPa e \(\tau_{xy} = 25\) MPa, determine (a) a orientação \(\theta_s\) do plano de τ máxima, (b) \(\tau_{máx}\) no plano e (c) a tensão normal correspondente.",
    fig={"t": "elem", "sx": sx, "sy": sy, "txy": txy},
    hint=[r"\(\tau_{máx} = R = \sqrt{\left(\dfrac{\sigma_x-\sigma_y}{2}\right)^2 + \tau_{xy}^2}\)", r"\(\tan 2\theta_s = -\dfrac{(\sigma_x-\sigma_y)/2}{\tau_{xy}}\)", r"Nos planos de τ máx atua \(\sigma' = \sigma_{méd}\)"],
    parts=[{"lab": "(a) θs", "unit": "°", "v": ths, "tol": 0.03}, {"lab": "(b) τ máx", "unit": "MPa", "v": R}, {"lab": "(c) σ'", "unit": "MPa", "v": sm}],
    steps=[T(r"\((\sigma_x-\sigma_y)/2 = (-60+40)/2 = -10\) MPa"),
           T(r"(a) \(\tan 2\theta_s = -(-10)/25 = 0{,}4\) → \(\theta_s = \mathbf{@t@°}\)", t=f(ths, 2)),
           T(r"(b) \(\tau_{máx} = \sqrt{10^2 + 25^2} = \mathbf{@R@\ MPa}\)", R=f(R, 2)),
           T(r"(c) \(\sigma' = \sigma_{méd} = (-60-40)/2 = \mathbf{-50\ MPa}\)")],
    interp="Os planos de τ máx ficam sempre a 45° dos principais (θs = θp ± 45°), e neles a tensão normal não é zero: é a média σ_méd.")

sx, sy, txy, th = 50, -10, 20, 25
c2, s2 = math.cos(math.radians(2*th)), math.sin(math.radians(2*th))
sxp = (sx+sy)/2 + (sx-sy)/2*c2 + txy*s2
syp = (sx+sy)/2 - (sx-sy)/2*c2 - txy*s2
tp = -(sx-sy)/2*s2 + txy*c2
add(id="ET3", topic="tensoes", title="Transformação para um elemento girado",
    text=r"Para \(\sigma_x = 50\) MPa, \(\sigma_y = -10\) MPa e \(\tau_{xy} = 20\) MPa, determine as tensões num elemento girado \(\theta = 25°\) no sentido anti-horário: (a) \(\sigma_{x'}\), (b) \(\sigma_{y'}\) e (c) \(\tau_{x'y'}\).",
    fig={"t": "elem", "sx": sx, "sy": sy, "txy": txy},
    hint=[r"\(\sigma_{x'} = \dfrac{\sigma_x+\sigma_y}{2} + \dfrac{\sigma_x-\sigma_y}{2}\cos2\theta + \tau_{xy}\sin2\theta\)",
          r"\(\sigma_{y'} = \dfrac{\sigma_x+\sigma_y}{2} - \dfrac{\sigma_x-\sigma_y}{2}\cos2\theta - \tau_{xy}\sin2\theta\)",
          r"\(\tau_{x'y'} = -\dfrac{\sigma_x-\sigma_y}{2}\sin2\theta + \tau_{xy}\cos2\theta\)", r"θ anti-horário positivo; confira: \(\sigma_{x'}+\sigma_{y'} = \sigma_x+\sigma_y\)"],
    parts=[{"lab": "(a) σx'", "unit": "MPa", "v": sxp}, {"lab": "(b) σy'", "unit": "MPa", "v": syp}, {"lab": "(c) τx'y'", "unit": "MPa", "v": tp}],
    steps=[T(r"\(2\theta = 50°\): \(\cos50° = @c@\), \(\sin50° = @s@\); \(\sigma_{méd} = 20\), \((\sigma_x-\sigma_y)/2 = 30\)", c=f(c2, 4), s=f(s2, 4)),
           T(r"(a) \(\sigma_{x'} = 20 + 30\cdot @c@ + 20\cdot @s@ = \mathbf{@v@\ MPa}\)", c=f(c2, 4), s=f(s2, 4), v=f(sxp, 2)),
           T(r"(b) \(\sigma_{y'} = 20 - 30\cdot @c@ - 20\cdot @s@ = \mathbf{@v@\ MPa}\)", c=f(c2, 4), s=f(s2, 4), v=f(syp, 2)),
           T(r"(c) \(\tau_{x'y'} = -30\cdot @s@ + 20\cdot @c@ = \mathbf{@v@\ MPa}\)", c=f(c2, 4), s=f(s2, 4), v=f(tp, 2)),
           T(r"Verificação: \(@a@ + (@b@) = 40 = 50 + (-10)\) ✓", a=f(sxp, 2), b=f(syp, 2))],
    interp="A soma σx + σy é invariante: não muda com a rotação. Use isso para conferir as contas na prova.")

b, h, N, V, x, yA = 60, 150, 120e3, 50e3, 500, 25
A = b*h; I = b*h**3/12
Mm = V*x
sx = -N/A + Mm*yA/I
Qa = b*(h/2-yA)*((h/2+yA)/2)
tau = V*Qa/(I*b)
sm = sx/2; R = math.hypot(sx/2, tau)
add(id="ET4", topic="tensoes", title="Viga com força axial e cortante: tensões principais num ponto",
    text=r"Uma viga em balanço de seção retangular \(60 \times 150\) mm (b × h) recebe na extremidade livre uma força axial de compressão de 120 kN e uma força vertical de 50 kN para baixo. No ponto A, numa seção a 0,5 m da extremidade livre e 25 mm acima da linha neutra, determine (a) \(\sigma_x\), (b) \(|\tau_{xy}|\), (c) \(\sigma_{máx}\) e (d) \(\sigma_{mín}\).",
    fig={"t": "beam", "kind": "cant-NV"},
    hint=[r"Esforços na seção: \(N = -120\) kN, \(V = 50\) kN, \(|M| = 50\cdot0{,}5 = 25\) kN·m (traciona em cima, viga em balanço)", r"\(\sigma_x = \dfrac{N}{A} + \dfrac{M y}{I}\) (some as parcelas com sinal)", r"\(\tau = \dfrac{VQ}{It}\), Q da área acima de A", r"\(\sigma_y = 0\) → \(\sigma_{máx,mín} = \dfrac{\sigma_x}{2} \pm \sqrt{(\sigma_x/2)^2 + \tau^2}\)"],
    parts=[{"lab": "(a) σx", "unit": "MPa", "v": sx}, {"lab": "(b) |τ|", "unit": "MPa", "v": tau}, {"lab": "(c) σ máx", "unit": "MPa", "v": sm+R}, {"lab": "(d) σ mín", "unit": "MPa", "v": sm-R}],
    steps=[T(r"\(A = 9000\) mm², \(I = 60\cdot150^3/12 = @I@\times10^6\) mm⁴", I=f(I/1e6, 3)),
           T(r"Normal: \(-120\,000/9000 = -13{,}33\) MPa. Flexão (balanço → fibras de cima tracionadas): \(+\dfrac{25\times10^6\cdot25}{@I@\times10^6} = +@f@\) MPa", I=f(I/1e6, 3), f=f(Mm*yA/I, 2)),
           T(r"(a) \(\sigma_x = -13{,}33 + @f@ = \mathbf{@s@\ MPa}\)", f=f(Mm*yA/I, 2), s=f(sx, 2)),
           T(r"(b) Área acima de A: \(60\cdot50 = 3000\) mm² a 50 mm da LN → \(Q = 150\,000\) mm³; \(\tau = \dfrac{50\,000\cdot150\,000}{@I@\times10^6\cdot60} = \mathbf{@t@\ MPa}\)", I=f(I/1e6, 3), t=f(tau, 2)),
           T(r"\(\sigma_{méd} = @m@\), \(R = \sqrt{@m@^2 + @t@^2} = @R@\) MPa", m=f(sm, 2), t=f(tau, 2), R=f(R, 2)),
           T(r"(c) \(\sigma_{máx} = \mathbf{@a@\ MPa}\); (d) \(\sigma_{mín} = \mathbf{@b@\ MPa}\)", a=f(sm+R, 2), b=f(sm-R, 2))],
    interp="Esta é a questão que junta tudo da P3: esforços internos → σ (axial + flexão) e τ (cortante) num ponto → tensões principais. O sinal de τ só muda a direção θp, não os valores principais.")

P, A, th = 40000, 400, 30
s0 = P/A
sn = s0*math.cos(math.radians(th))**2; tn = s0*math.sin(math.radians(th))*math.cos(math.radians(th))
add(id="ET5", topic="tensoes", title="Plano oblíquo numa barra tracionada",
    text=r"Uma barra com área de 400 mm² é tracionada por 40 kN. Determine (a) a tensão normal e (b) a tensão de cisalhamento num plano inclinado 30° em relação à seção transversal, e (c) a maior tensão de cisalhamento na barra.",
    fig=None,
    hint=[r"\(\sigma_\theta = \dfrac{P}{A_0}\cos^2\theta\)", r"\(\tau_\theta = \dfrac{P}{A_0}\sin\theta\cos\theta\)", r"\(\tau_{máx} = \dfrac{P}{2A_0}\) em θ = 45°"],
    parts=[{"lab": "(a) σ", "unit": "MPa", "v": sn}, {"lab": "(b) τ", "unit": "MPa", "v": tn}, {"lab": "(c) τ máx", "unit": "MPa", "v": s0/2}],
    steps=[T(r"\(P/A_0 = 40\,000/400 = 100\) MPa"),
           T(r"(a) \(\sigma = 100\cos^2 30° = \mathbf{@s@\ MPa}\)", s=f(sn, 1)),
           T(r"(b) \(\tau = 100\sin30°\cos30° = \mathbf{@t@\ MPa}\)", t=f(tn, 2)),
           T(r"(c) \(\tau_{máx} = 100/2 = \mathbf{50\ MPa}\), a 45°")],
    interp="Mesmo em tração pura há cisalhamento nos planos inclinados. Materiais dúcteis (aço) rompem a 45° por causa disso; frágeis rompem no plano de σ máx.")

json.dump(Q, open("/home/claude/quiz/p3.json", "w"), ensure_ascii=False)
print(len(Q))
for q in Q:
    print(q["id"], [(p["lab"], round(p["v"], 4), p["unit"]) for p in q["parts"]])
