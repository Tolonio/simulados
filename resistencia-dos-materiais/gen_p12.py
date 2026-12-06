"""Bancos P1 e P2 - CIV107. Respostas calculadas aqui."""
import json, math
import numpy as np
from gen_p3 import f, T  # reaproveita helpers (gen_p3 roda e salva p3.json ao importar)
pi = math.pi

def mk():
    L = []
    def add(**q):
        q.setdefault("fig", None)
        for p in q["parts"]: p.setdefault("tol", 0.02)
        L.append(q)
    return L, add

def truss(nodes, members, sup, loads):
    """nodes {n:(x,y)}, members [(a,b)], sup {n:'pin'|'roller'}, loads {n:(Fx,Fy)} -> forças (T+), reações"""
    names = list(nodes); idx = {n: i for i, n in enumerate(names)}
    cols = []; lab = []
    for a, b in members:
        (xa, ya), (xb, yb) = nodes[a], nodes[b]; Lm = math.hypot(xb-xa, yb-ya)
        c = np.zeros(2*len(names)); ux, uy = (xb-xa)/Lm, (yb-ya)/Lm
        c[2*idx[a]] += ux; c[2*idx[a]+1] += uy; c[2*idx[b]] -= ux; c[2*idx[b]+1] -= uy
        cols.append(c); lab.append(a+b)
    for n, t in sup.items():
        if t == 'pin':
            c = np.zeros(2*len(names)); c[2*idx[n]] = 1; cols.append(c); lab.append('R'+n+'x')
        c = np.zeros(2*len(names)); c[2*idx[n]+1] = 1; cols.append(c); lab.append('R'+n+'y')
    A = np.array(cols).T; bvec = np.zeros(2*len(names))
    for n, (fx, fy) in loads.items(): bvec[2*idx[n]] -= fx; bvec[2*idx[n]+1] -= fy
    x = np.linalg.solve(A, bvec)
    return dict(zip(lab, x))

# =============================== P1 ===============================
P1, add = mk()

add(id="RE1", topic="estatica", title="Reações em viga biapoiada",
    text=r"Uma viga biapoiada (articulação fixa em A, x = 0, e apoio móvel em B, x = 4 m) recebe uma força de 8 kN para baixo em x = 2 m e uma de 12 kN para baixo em x = 3 m. Determine as reações verticais (a) em A e (b) em B.",
    fig={"t": "gbeam", "L": 4, "sup": [[0, "pin", "A"], [4, "rol", "B"]], "loads": [["P", 2, "8 kN"], ["P", 3, "12 kN"]]},
    hint=[r"\(\sum F_x = 0,\ \sum F_y = 0,\ \sum M = 0\)", r"Some momentos em relação a um apoio para eliminar a reação dele", r"Anti-horário positivo (escolha e mantenha)"],
    parts=[{"lab": "(a) A_y", "unit": "kN", "v": 7}, {"lab": "(b) B_y", "unit": "kN", "v": 13}],
    steps=[r"\(\sum M_A = 0:\ B_y\cdot4 - 8\cdot2 - 12\cdot3 = 0 \Rightarrow B_y = 52/4 = \mathbf{13\ kN}\)",
           r"\(\sum F_y = 0:\ A_y + 13 - 8 - 12 = 0 \Rightarrow A_y = \mathbf{7\ kN}\)",
           r"Sem forças horizontais, \(A_x = 0\)."],
    interp="O apoio mais perto das cargas recebe mais: B está a 1–2 m das cargas e leva 13 dos 20 kN. Confira sempre com ΣF_y = 0.")

add(id="RE2", topic="estatica", title="Viga com momentos aplicados",
    text=r"Uma viga tem articulação fixa em A (x = 0) e apoio móvel em B (x = 4 m), com balanço até x = 6 m. Atuam um binário de 15 kN·m anti-horário em x = 2 m e um binário de 20 kN·m horário na ponta (x = 6 m). Determine as reações verticais (a) em A e (b) em B (positivo para cima).",
    fig={"t": "gbeam", "L": 6, "sup": [[0, "pin", "A"], [4, "rol", "B"]], "loads": [["M", 2, "15 kN·m", 1], ["M", 6, "20 kN·m", -1]]},
    hint=[r"Binário não entra em \(\sum F\), só em \(\sum M\) (e vale o mesmo em relação a qualquer ponto)", r"\(\sum M_A = 0\) com anti-horário +"],
    parts=[{"lab": "(a) A_y", "unit": "kN", "v": -1.25}, {"lab": "(b) B_y", "unit": "kN", "v": 1.25}],
    steps=[r"\(\sum M_A = 0:\ B_y\cdot4 + 15 - 20 = 0 \Rightarrow B_y = \mathbf{1{,}25\ kN}\) (para cima)",
           r"\(\sum F_y = 0:\ A_y + 1{,}25 = 0 \Rightarrow A_y = \mathbf{-1{,}25\ kN}\) (para baixo)"],
    interp="Binários só podem ser equilibrados por outro binário: aqui as duas reações formam um binário de 1,25 × 4 = 5 kN·m que equilibra a diferença 20 − 15. Reação negativa só quer dizer que o sentido real é o oposto do arbitrado.")

w, Lb, F, ang = 5, 4, 10, 60
Ay = w*Lb + F*math.sin(math.radians(ang)); Ax = -F*math.cos(math.radians(ang)); MA = w*Lb*Lb/2 + F*math.sin(math.radians(ang))*Lb
add(id="RE3", topic="estatica", title="Balanço com carga distribuída e força inclinada",
    text=r"Uma viga em balanço engastada em A, com 4 m, recebe carga uniforme de 5 kN/m em todo o comprimento e, na ponta livre, uma força de 10 kN inclinada 60° com a horizontal, apontando para baixo e para a direita. Determine (a) \(A_x\) (positivo para a direita), (b) \(A_y\) e (c) o módulo do momento no engaste.",
    fig={"t": "gbeam", "L": 4, "sup": [[0, "fix", "A"]], "loads": [["w", 0, 4, "5 kN/m"], ["Pa", 4, "10 kN", 60]]},
    hint=[r"Carga distribuída → resultante \(R = w\,L\) no centroide (meio do trecho)", r"Decomponha a força: \(F_x = F\cos60°\), \(F_y = F\sin60°\)", r"Engaste tem 3 reações: \(A_x, A_y, M_A\)"],
    parts=[{"lab": "(a) A_x", "unit": "kN", "v": Ax}, {"lab": "(b) A_y", "unit": "kN", "v": Ay}, {"lab": "(c) |M_A|", "unit": "kN·m", "v": MA}],
    steps=[r"Resultante da distribuída: \(R = 5\cdot4 = 20\) kN a 2 m de A.",
           r"Força: \(F_x = 10\cos60° = 5\) kN (→), \(F_y = 10\sin60° = 8{,}66\) kN (↓).",
           r"(a) \(A_x + 5 = 0 \Rightarrow A_x = \mathbf{-5\ kN}\) (para a esquerda)",
           T(r"(b) \(A_y = 20 + 8{,}66 = \mathbf{@a@\ kN}\)", a=f(Ay, 2)),
           T(r"(c) \(M_A = 20\cdot2 + 8{,}66\cdot4 = \mathbf{@m@\ kN·m}\) (anti-horário)", m=f(MA, 2))],
    interp="No engaste, M_A é o 'momento que segura a viga': igual à soma dos momentos de todas as cargas em relação a A.")

RB = (15*2 + 5*6)/5; RA = 40 + 15 + 5 - RB
add(id="RE4", topic="estatica", title="Viga com balanços e carga distribuída",
    text=r"Uma viga de 8 m tem apoio fixo A em x = 2 m e apoio móvel B em x = 7 m. Atua carga uniforme de 10 kN/m de x = 0 a x = 4 m, força de 15 kN para baixo em x = 4 m e força de 5 kN para baixo na ponta x = 8 m. Determine as reações (a) em A e (b) em B.",
    fig={"t": "gbeam", "L": 8, "sup": [[2, "pin", "A"], [7, "rol", "B"]], "loads": [["w", 0, 4, "10 kN/m"], ["P", 4, "15 kN"], ["P", 8, "5 kN"]]},
    hint=[r"Resultante da distribuída: 40 kN em x = 2 m (bem em cima de A!)", r"\(\sum M_A = 0\) → B; depois \(\sum F_y = 0\) → A"],
    parts=[{"lab": "(a) A_y", "unit": "kN", "v": RA}, {"lab": "(b) B_y", "unit": "kN", "v": RB}],
    steps=[r"Resultante: \(10\cdot4 = 40\) kN em x = 2 m → braço zero em relação a A.",
           r"\(\sum M_A = 0:\ B_y\cdot5 - 15\cdot2 - 5\cdot6 = 0 \Rightarrow B_y = \mathbf{12\ kN}\)",
           r"\(\sum F_y = 0:\ A_y = 40 + 15 + 5 - 12 = \mathbf{48\ kN}\)"],
    interp="Escolher o ponto de momento certo zera incógnitas e cargas: aqui a distribuída sumiu da equação de momento.")

add(id="RE5", topic="estatica", title="Carga triangular",
    text=r"Uma viga biapoiada de 6 m (A à esquerda, B à direita) recebe carga distribuída triangular que vale zero em A e 12 kN/m em B. Determine (a) a resultante, (b) sua posição a partir de A, (c) a reação em A e (d) a reação em B.",
    fig={"t": "gbeam", "L": 6, "sup": [[0, "pin", "A"], [6, "rol", "B"]], "loads": [["tri", 0, 6, "12 kN/m"]]},
    hint=[r"Triângulo: \(R = \dfrac{w_{máx}\,L}{2}\)", r"Fica no centroide: a \(2L/3\) do vértice zero (L/3 do lado maior)"],
    parts=[{"lab": "(a) R", "unit": "kN", "v": 36}, {"lab": "(b) x_R", "unit": "m", "v": 4}, {"lab": "(c) A_y", "unit": "kN", "v": 12}, {"lab": "(d) B_y", "unit": "kN", "v": 24}],
    steps=[r"(a) \(R = 12\cdot6/2 = \mathbf{36\ kN}\); (b) em \(x = 2\cdot6/3 = \mathbf{4\ m}\)",
           r"(d) \(\sum M_A:\ B_y\cdot6 = 36\cdot4 \Rightarrow B_y = \mathbf{24\ kN}\)",
           r"(c) \(A_y = 36 - 24 = \mathbf{12\ kN}\)"],
    interp="A resultante cai no centroide da 'área' do carregamento. Trapézio = retângulo + triângulo.")

# Vigas
add(id="VG1", topic="vigas", title="Biapoiada com carga uniforme",
    text=r"Uma viga biapoiada de 5 m recebe carga uniforme \(w = 20\) kN/m. Determine (a) a cortante máxima, (b) o momento fletor máximo e (c) onde ele ocorre (x a partir de A).",
    fig={"t": "gbeam", "L": 5, "sup": [[0, "pin", "A"], [5, "rol", "B"]], "loads": [["w", 0, 5, "20 kN/m"]]},
    hint=[r"\(V(x) = R_A - wx\), \(M(x) = R_Ax - \dfrac{wx^2}{2}\)", r"\(\dfrac{dM}{dx} = V\): M é máximo onde V = 0", r"Resultado clássico: \(M_{máx} = wL^2/8\)"],
    parts=[{"lab": "(a) V máx", "unit": "kN", "v": 50}, {"lab": "(b) M máx", "unit": "kN·m", "v": 62.5}, {"lab": "(c) x", "unit": "m", "v": 2.5}],
    steps=[r"Reações por simetria: \(R_A = R_B = 20\cdot5/2 = 50\) kN → (a) \(V_{máx} = \mathbf{50\ kN}\) nos apoios",
           r"\(V(x) = 50 - 20x = 0 \Rightarrow x = \mathbf{2{,}5\ m}\)",
           r"(b) \(M(2{,}5) = 50\cdot2{,}5 - 20\cdot2{,}5^2/2 = \mathbf{62{,}5\ kN·m}\) \(= wL^2/8\)"],
    interp="Diagrama de V: reta inclinada (de +50 a −50). Diagrama de M: parábola com máximo no meio. Carga uniforme → V de 1º grau → M de 2º grau.")

add(id="VG2", topic="vigas", title="Biapoiada com carga concentrada fora do meio",
    text=r"Uma viga biapoiada de 5 m recebe \(P = 30\) kN a 2 m do apoio A. Determine (a) \(R_A\), (b) \(R_B\) e (c) o momento fletor máximo.",
    fig={"t": "gbeam", "L": 5, "sup": [[0, "pin", "A"], [5, "rol", "B"]], "loads": [["P", 2, "30 kN"]]},
    hint=[r"\(R_A = P\,b/L\), \(R_B = P\,a/L\)", r"\(M_{máx} = \dfrac{P\,a\,b}{L}\), sob a carga"],
    parts=[{"lab": "(a) R_A", "unit": "kN", "v": 18}, {"lab": "(b) R_B", "unit": "kN", "v": 12}, {"lab": "(c) M máx", "unit": "kN·m", "v": 36}],
    steps=[r"(a) \(R_A = 30\cdot3/5 = \mathbf{18\ kN}\); (b) \(R_B = 30\cdot2/5 = \mathbf{12\ kN}\)",
           r"V vale +18 até x = 2 e −12 depois (salto de 30 na carga)",
           r"(c) \(M(2) = 18\cdot2 = \mathbf{36\ kN·m}\) (= área do diagrama de V até ali)"],
    interp="Carga concentrada → salto em V e 'bico' em M. O momento é a área acumulada do diagrama de cortante.")

add(id="VG3", topic="vigas", title="Balanço com carga parcial",
    text=r"Uma viga em balanço engastada em A tem 5 m. Uma carga uniforme de 60 kN/m atua de x = 2 m a x = 5 m (ponta). Determine, no engaste, (a) a cortante, (b) o módulo do momento e (c) o módulo do momento em x = 2 m.",
    fig={"t": "gbeam", "L": 5, "sup": [[0, "fix", "A"]], "loads": [["w", 2, 5, "60 kN/m"]]},
    hint=[r"Corte e olhe para o lado da ponta livre (sem reações)", r"Resultante: \(60\cdot3 = 180\) kN no meio do trecho carregado"],
    parts=[{"lab": "(a) V_A", "unit": "kN", "v": 180}, {"lab": "(b) |M_A|", "unit": "kN·m", "v": 630}, {"lab": "(c) |M(2)|", "unit": "kN·m", "v": 270}],
    steps=[r"(a) \(V_A = 180\) kN", r"(b) Resultante em x = 3,5 m → \(|M_A| = 180\cdot3{,}5 = \mathbf{630\ kN·m}\)",
           r"(c) Em x = 2 m a resultante está a 1,5 m → \(|M| = 180\cdot1{,}5 = \mathbf{270\ kN·m}\)",
           r"Entre 0 e 2 m não há carga: V constante e M linear (de −630 a −270)."],
    interp="Em balanço, momento negativo (traciona em cima). Trecho sem carga: V constante, M reta.")

RB = (160*2 + 20*5)/4; RA = 180 - RB; xm = RA/40; Mm = RA*xm - 20*xm**2
add(id="VG4", topic="vigas", title="Viga com balanço: momento positivo e negativo",
    text=r"Uma viga tem apoios em A (x = 0) e B (x = 4 m) e balanço até x = 5 m. Carga uniforme de 40 kN/m atua entre A e B e uma força de 20 kN para baixo na ponta. Determine (a) \(R_A\), (b) \(R_B\), (c) o máximo momento positivo e (d) o momento sobre B.",
    fig={"t": "gbeam", "L": 5, "sup": [[0, "pin", "A"], [4, "rol", "B"]], "loads": [["w", 0, 4, "40 kN/m"], ["P", 5, "20 kN"]]},
    hint=[r"\(\sum M_A = 0\) para achar \(R_B\)", r"No trecho AB: \(V = R_A - 40x\); \(M_{máx}\) onde V = 0", r"Sobre B, olhe o balanço: \(M_B = -20\cdot1\)"],
    parts=[{"lab": "(a) R_A", "unit": "kN", "v": RA}, {"lab": "(b) R_B", "unit": "kN", "v": RB}, {"lab": "(c) M máx +", "unit": "kN·m", "v": Mm}, {"lab": "(d) M_B", "unit": "kN·m", "v": -20}],
    steps=[r"(b) \(R_B\cdot4 = 160\cdot2 + 20\cdot5 \Rightarrow R_B = \mathbf{105\ kN}\); (a) \(R_A = 180 - 105 = \mathbf{75\ kN}\)",
           T(r"\(V = 75 - 40x = 0 \Rightarrow x = @x@\) m", x=f(xm, 3)),
           T(r"(c) \(M = 75\cdot @x@ - 20\cdot @x@^2 = \mathbf{@m@\ kN·m}\)", x=f(xm, 3), m=f(Mm, 2)),
           r"(d) \(M_B = -20\cdot1 = \mathbf{-20\ kN·m}\)"],
    interp="Balanços criam momento negativo sobre o apoio. Entre os dois há um ponto de momento nulo (inflexão da linha elástica).")

add(id="VG5", topic="vigas", title="Binário aplicado: salto no diagrama de momento",
    text=r"Uma viga biapoiada de 6 m (A em x = 0, B em x = 6 m) recebe apenas um binário horário de 30 kN·m em x = 2 m. Determine (a) \(R_B\) (para cima +), (b) o momento logo à esquerda de x = 2 m e (c) logo à direita.",
    fig={"t": "gbeam", "L": 6, "sup": [[0, "pin", "A"], [6, "rol", "B"]], "loads": [["M", 2, "30 kN·m", -1]]},
    hint=[r"\(\sum M_A = 0\), horário negativo", r"Binário horário → M dá um salto de +M₀ (indo da esquerda para a direita)", r"V é constante (não há forças entre os apoios)"],
    parts=[{"lab": "(a) R_B", "unit": "kN", "v": 5}, {"lab": "(b) M esq.", "unit": "kN·m", "v": -10}, {"lab": "(c) M dir.", "unit": "kN·m", "v": 20}],
    steps=[r"(a) \(R_B\cdot6 - 30 = 0 \Rightarrow R_B = \mathbf{5\ kN}\) e \(R_A = -5\) kN (para baixo)",
           r"(b) \(M(2^-) = R_A\cdot2 = \mathbf{-10\ kN·m}\)", r"(c) \(M(2^+) = -10 + 30 = \mathbf{+20\ kN·m}\); depois cai linearmente até 0 em B"],
    interp="Binário concentrado não altera V, mas faz M 'pular' pelo valor do binário.")

def addtruss(id, title, text, nodes, members, sup, loads, ask, fig_loads):
    r = truss(nodes, members, sup, loads)
    parts = [{"lab": "F_" + m, "unit": "kN", "v": r[m]} for m in ask]
    return r, parts

nodes = {"A": (0, 0), "B": (2, 2), "C": (4, 0)}; mem = [("A", "B"), ("B", "C"), ("A", "C")]
r = truss(nodes, mem, {"A": "pin", "C": "roller"}, {"B": (0, -20)})
add(id="TR1", topic="trelicas", title="Treliça triangular: método dos nós",
    text=r"Uma treliça triangular tem nós A (0; 0), B (2; 2) e C (4; 0) em metros, articulação fixa em A e apoio móvel em C. Uma carga de 20 kN para baixo atua em B. Determine as forças em AB e AC (tração +, compressão −).",
    fig={"t": "truss", "nodes": nodes, "mem": mem, "sup": {"A": "pin", "C": "rol"}, "loads": [["B", 0, -1, "20 kN"]]},
    hint=[r"Reações primeiro (aqui, simetria: 10 kN em cada apoio)", r"Nó com no máximo 2 incógnitas: \(\sum F_x = 0\), \(\sum F_y = 0\)", r"Arbitre as barras saindo do nó (tração); resultado negativo = compressão"],
    parts=[{"lab": "F_AB", "unit": "kN", "v": r["AB"]}, {"lab": "F_AC", "unit": "kN", "v": r["AC"]}],
    steps=[r"\(A_y = C_y = 10\) kN", T(r"Nó A, ΣF_y: \(10 + F_{AB}\sin45° = 0 \Rightarrow F_{AB} = \mathbf{@a@\ kN}\) (compressão)", a=f(r["AB"], 2)),
           T(r"Nó A, ΣF_x: \(F_{AC} + F_{AB}\cos45° = 0 \Rightarrow F_{AC} = \mathbf{+@c@\ kN}\) (tração)", c=f(r["AC"], 2))],
    interp="Treliça de telhado: as barras inclinadas comprimem e a barra de baixo (tirante) trabalha à tração, segurando os apoios para não abrirem.")

nodes = {"A": (0, 0), "B": (0, 4), "C": (3, 0)}; mem = [("A", "B"), ("B", "C"), ("A", "C")]
r = truss(nodes, mem, {"A": "pin", "C": "roller"}, {"B": (12, 0)})
add(id="TR2", topic="trelicas", title="Treliça com carga horizontal",
    text=r"Nós A (0; 0), B (0; 4) e C (3; 0) em metros; articulação fixa em A, apoio móvel (vertical) em C. Uma força horizontal de 12 kN para a direita atua em B. Determine as forças em (a) AB, (b) BC e (c) AC.",
    fig={"t": "truss", "nodes": nodes, "mem": mem, "sup": {"A": "pin", "C": "rol"}, "loads": [["B", 1, 0, "12 kN"]]},
    hint=[r"\(\sum M_A = 0\): \(C_y\cdot3 - 12\cdot4 = 0\)", r"BC é a hipotenusa 3-4-5: \(\sin = 4/5\), \(\cos = 3/5\)", r"Comece pelo nó C (2 incógnitas)"],
    parts=[{"lab": "(a) F_AB", "unit": "kN", "v": r["AB"]}, {"lab": "(b) F_BC", "unit": "kN", "v": r["BC"]}, {"lab": "(c) F_AC", "unit": "kN", "v": r["AC"]}],
    steps=[r"\(C_y = 16\) kN (↑), \(A_y = -16\) kN (↓), \(A_x = -12\) kN (←)",
           r"Nó C, ΣF_y: \(16 + F_{BC}\cdot\tfrac45 = 0 \Rightarrow F_{BC} = \mathbf{-20\ kN}\) (C)",
           r"Nó C, ΣF_x: \(-F_{AC} - F_{BC}\cdot\tfrac35 = 0 \Rightarrow F_{AC} = \mathbf{+12\ kN}\) (T)",
           r"Nó A, ΣF_y: \(-16 + F_{AB} = 0 \Rightarrow F_{AB} = \mathbf{+16\ kN}\) (T)"],
    interp="Triângulos 3-4-5 são comuns em prova: use as proporções e evite trigonometria.")

# Pratt 4 painéis
nodes = {"L0": (0, 0), "L1": (3, 0), "L2": (6, 0), "L3": (9, 0), "L4": (12, 0), "U1": (3, 3), "U2": (6, 3), "U3": (9, 3)}
mem = [("L0", "L1"), ("L1", "L2"), ("L2", "L3"), ("L3", "L4"), ("U1", "U2"), ("U2", "U3"), ("L0", "U1"), ("U3", "L4"),
       ("L1", "U1"), ("L2", "U2"), ("L3", "U3"), ("U1", "L2"), ("U3", "L2")]
r = truss(nodes, mem, {"L0": "pin", "L4": "roller"}, {"L1": (0, -20), "L2": (0, -20), "L3": (0, -20)})
add(id="TR3", topic="trelicas", title="Método das seções (treliça Pratt)",
    text=r"Uma treliça Pratt tem banzo inferior L0–L1–L2–L3–L4 (x = 0, 3, 6, 9, 12 m; y = 0) e banzo superior U1–U2–U3 (x = 3, 6, 9 m; y = 3 m). Há montantes Li–Ui, diagonais de extremidade L0–U1 e U3–L4 e diagonais internas U1–L2 e U3–L2. Apoio fixo em L0, móvel em L4; cargas de 20 kN para baixo em L1, L2 e L3. Com uma seção que corta U1U2, U1L2 e L1L2, determine as forças em (a) U1U2, (b) U1L2 e (c) L1L2.",
    fig={"t": "truss", "nodes": nodes, "mem": mem, "sup": {"L0": "pin", "L4": "rol"}, "loads": [["L1", 0, -1, "20"], ["L2", 0, -1, "20"], ["L3", 0, -1, "20"]]},
    hint=[r"Reações: 30 kN em cada apoio (simetria)", r"Corte 3 barras e use o lado esquerdo: \(\sum M_{L2} = 0\) dá U1U2; \(\sum M_{U1} = 0\) dá L1L2; \(\sum F_y = 0\) dá a diagonal", r"Diagonal a 45°: componente vertical \(F\sin45°\)"],
    parts=[{"lab": "(a) F_U1U2", "unit": "kN", "v": r["U1U2"]}, {"lab": "(b) F_U1L2", "unit": "kN", "v": r["U1L2"]}, {"lab": "(c) F_L1L2", "unit": "kN", "v": r["L1L2"]}],
    steps=[r"Lado esquerdo: reação 30 kN em L0 e carga 20 kN em L1.",
           T(r"(a) \(\sum M_{L2} = 0:\ -30\cdot6 + 20\cdot3 - F_{U1U2}\cdot3 = 0 \Rightarrow F_{U1U2} = \mathbf{@a@\ kN}\) (C)", a=f(r["U1U2"], 1)),
           T(r"(c) \(\sum M_{U1} = 0:\ -30\cdot3 + F_{L1L2}\cdot3 = 0 \Rightarrow F_{L1L2} = \mathbf{+@c@\ kN}\) (T)", c=f(r["L1L2"], 1)),
           T(r"(b) \(\sum F_y = 0:\ 30 - 20 - F_{U1L2}\sin45° = 0 \Rightarrow F_{U1L2} = \mathbf{+@b@\ kN}\) (T)", b=f(r["U1L2"], 2))],
    interp="Banzo superior comprime e inferior traciona, como uma viga (momento positivo). As diagonais levam a cortante.")

nodes = {"A": (0, 0), "B": (4, 0), "C": (8, 0), "D": (4, 3)}
mem = [("A", "B"), ("B", "C"), ("A", "D"), ("D", "C"), ("B", "D")]
r = truss(nodes, mem, {"A": "pin", "C": "roller"}, {"D": (0, -30)})
add(id="TR4", topic="trelicas", title="Barra de força zero",
    text=r"Treliça com nós A (0; 0), B (4; 0), C (8; 0) e D (4; 3) m; barras AB, BC, AD, DC e BD. Apoio fixo em A, móvel em C, carga de 30 kN para baixo em D. Determine (a) a força em BD, (b) em AD e (c) em AB.",
    fig={"t": "truss", "nodes": nodes, "mem": mem, "sup": {"A": "pin", "C": "rol"}, "loads": [["D", 0, -1, "30 kN"]]},
    hint=[r"Nó B: duas barras colineares (AB, BC) + uma terceira (BD) e nenhuma carga → BD = 0", r"AD é 3-4-5: \(\sin = 3/5\), \(\cos = 4/5\)"],
    parts=[{"lab": "(a) F_BD", "unit": "kN", "v": 0.0, "tol": 0}, {"lab": "(b) F_AD", "unit": "kN", "v": r["AD"]}, {"lab": "(c) F_AB", "unit": "kN", "v": r["AB"]}],
    steps=[r"(a) Nó B sem carga, AB e BC alinhadas → \(F_{BD} = \mathbf{0}\) (barra de força zero)",
           r"Reações: \(A_y = C_y = 15\) kN", r"Nó A, ΣF_y: \(15 + F_{AD}\cdot\tfrac35 = 0 \Rightarrow F_{AD} = \mathbf{-25\ kN}\) (C)",
           r"Nó A, ΣF_x: \(F_{AB} + F_{AD}\cdot\tfrac45 = 0 \Rightarrow F_{AB} = \mathbf{+20\ kN}\) (T)"],
    interp="Identificar barras de força zero antes de calcular economiza tempo na prova. Elas existem para travar a geometria ou para outras combinações de carga.")

json.dump(P1, open("p1.json", "w"), ensure_ascii=False)

# =============================== P2 ===============================
P2, add = mk()
d1, d2, PA, PB = 30, 50, 40e3, 100e3
A1, A2 = pi*d1**2/4, pi*d2**2/4; NAB, NBC = PA, PA - PB
add(id="AX1", topic="axial", title="Tensão normal média em barras soldadas",
    text=r"Duas barras cilíndricas maciças AB (d = 30 mm) e BC (d = 50 mm) são soldadas em B, com C engastado. Em A atua uma força de tração de 40 kN e em B uma força de 100 kN no sentido de comprimir a barra BC. Determine a tensão normal média (a) em AB e (b) em BC (tração +).",
    fig={"t": "bar", "segs": [["AB", "d = 30"], ["BC", "d = 50"]]},
    hint=[r"\(\sigma = \dfrac{N}{A}\), com N o esforço normal INTERNO do trecho", r"Corte cada trecho e faça equilíbrio do pedaço livre", r"\(A = \pi d^2/4\)"],
    parts=[{"lab": "(a) σ_AB", "unit": "MPa", "v": NAB/A1}, {"lab": "(b) σ_BC", "unit": "MPa", "v": NBC/A2}],
    steps=[r"Trecho AB: \(N = +40\) kN; trecho BC: \(N = 40 - 100 = -60\) kN",
           T(r"(a) \(\sigma_{AB} = 40\,000/@a@ = \mathbf{@s@\ MPa}\)", a=f(A1, 1), s=f(NAB/A1, 1)),
           T(r"(b) \(\sigma_{BC} = -60\,000/@a@ = \mathbf{@s@\ MPa}\)", a=f(A2, 1), s=f(NBC/A2, 1))],
    interp="A barra mais grossa pode ter a menor tensão mesmo com o maior esforço. O que importa é N/A.")

sa = 150
add(id="AX2", topic="axial", title="Dimensionar diâmetros por tensão admissível",
    text=r"Para as mesmas barras e cargas da questão anterior (AB com N = 40 kN e BC com |N| = 60 kN), determine os menores diâmetros (a) \(d_1\) de AB e (b) \(d_2\) de BC se a tensão normal média não pode passar de 150 MPa.",
    fig={"t": "bar", "segs": [["AB", "d₁ ?"], ["BC", "d₂ ?"]]},
    hint=[r"\(A_{mín} = \dfrac{|N|}{\sigma_{adm}}\)", r"\(d = \sqrt{4A/\pi}\)"],
    parts=[{"lab": "(a) d₁", "unit": "mm", "v": math.sqrt(4*40e3/(pi*sa))}, {"lab": "(b) d₂", "unit": "mm", "v": math.sqrt(4*60e3/(pi*sa))}],
    steps=[T(r"(a) \(A = 40\,000/150 = 266{,}7\) mm² → \(d_1 = \sqrt{4\cdot266{,}7/\pi} = \mathbf{@d@\ mm}\)", d=f(math.sqrt(4*40e3/(pi*sa)), 2)),
           T(r"(b) \(A = 60\,000/150 = 400\) mm² → \(d_2 = \mathbf{@d@\ mm}\)", d=f(math.sqrt(4*60e3/(pi*sa)), 2))],
    interp="Em compressão a tensão admissível é usada em módulo. Na prática, arredonde para cima para um diâmetro comercial.")

su, FS, P = 400, 2.5, 50e3
Am = P/(su/FS); dm = math.sqrt(4*Am/pi)
add(id="AX3", topic="axial", title="Coeficiente de segurança",
    text=r"Um tirante de aço com tensão de ruptura \(\sigma_u = 400\) MPa deve suportar 50 kN com coeficiente de segurança 2,5. Determine (a) a tensão admissível, (b) a área mínima e (c) o diâmetro mínimo.",
    hint=[r"\(FS = \dfrac{\sigma_u}{\sigma_{adm}} = \dfrac{P_u}{P_{adm}}\)", r"\(A = P/\sigma_{adm}\)"],
    parts=[{"lab": "(a) σ adm", "unit": "MPa", "v": su/FS}, {"lab": "(b) A mín", "unit": "mm²", "v": Am}, {"lab": "(c) d mín", "unit": "mm", "v": dm}],
    steps=[r"(a) \(\sigma_{adm} = 400/2{,}5 = \mathbf{160\ MPa}\)", T(r"(b) \(A = 50\,000/160 = \mathbf{@a@\ mm^2}\)", a=f(Am, 1)), T(r"(c) \(d = \sqrt{4\cdot @a@/\pi} = \mathbf{@d@\ mm}\)", a=f(Am, 1), d=f(dm, 2))],
    interp="FS cobre incertezas de carga, material e cálculo. FS = 2,5 quer dizer que a peça só rompe com 2,5 vezes a carga de serviço.")

d, t, P = 25, 4, 60e3
add(id="CI1", topic="cisal", title="Punção de chapa (cisalhamento médio)",
    text=r"Uma força P = 60 kN é necessária para puncionar um furo de 25 mm de diâmetro numa chapa de 4 mm de espessura. Determine a tensão de cisalhamento média na chapa no momento da ruptura.",
    hint=[r"\(\tau_{méd} = \dfrac{V}{A}\)", r"Área cisalhada = superfície lateral do cilindro: \(A = \pi d\,t\)"],
    parts=[{"lab": "τ méd", "unit": "MPa", "v": P/(pi*d*t)}],
    steps=[T(r"\(A = \pi\cdot25\cdot4 = @a@\) mm²", a=f(pi*d*t, 1)), T(r"\(\tau = 60\,000/@a@ = \mathbf{@t@\ MPa}\)", a=f(pi*d*t, 1), t=f(P/(pi*d*t), 1))],
    interp="A área que resiste ao cisalhamento é a que desliza, aqui a 'parede' do furo, e não a área do círculo.")

P, dp, tp = 30e3, 12, 15
add(id="CI2", topic="cisal", title="Pino em cisalhamento duplo e esmagamento",
    text=r"Um pino de 12 mm liga um garfo (duas chapas externas) a uma chapa central de 15 mm de espessura, transmitindo P = 30 kN. Determine (a) a tensão de cisalhamento média no pino e (b) a tensão de esmagamento na chapa central.",
    fig={"t": "pin"},
    hint=[r"Cisalhamento duplo: \(\tau = \dfrac{P}{2A}\), \(A = \pi d^2/4\)", r"Esmagamento: \(\sigma_b = \dfrac{P}{t\,d}\) (área projetada)"],
    parts=[{"lab": "(a) τ", "unit": "MPa", "v": P/(2*pi*dp**2/4)}, {"lab": "(b) σ_b", "unit": "MPa", "v": P/(tp*dp)}],
    steps=[T(r"(a) \(A = \pi\cdot12^2/4 = @a@\) mm² → \(\tau = 30\,000/(2\cdot@a@) = \mathbf{@t@\ MPa}\)", a=f(pi*dp**2/4, 1), t=f(P/(2*pi*dp**2/4), 1)),
           T(r"(b) \(\sigma_b = 30\,000/(15\cdot12) = \mathbf{@s@\ MPa}\)", s=f(P/(tp*dp), 1))],
    interp="Com dois planos de corte o pino divide a carga entre duas seções: τ cai pela metade em relação ao corte simples.")

b, P, tg = 100, 6e3, 0.8
add(id="CI3", topic="cisal", title="Comprimento de uma junta colada",
    text=r"Duas pranchas de 100 mm de largura são sobrepostas e coladas ao longo de um comprimento d. A cola rompe quando a tensão de cisalhamento média chega a 0,8 MPa. Determine o menor d para transmitir P = 6 kN.",
    hint=[r"\(\tau = \dfrac{P}{A_{cola}}\), \(A_{cola} = b\,d\)"],
    parts=[{"lab": "d", "unit": "mm", "v": P/(b*tg)}],
    steps=[r"\(d = \dfrac{P}{b\,\tau} = \dfrac{6000}{100\cdot0{,}8} = \mathbf{75\ mm}\)"],
    interp="Dobrar o comprimento de sobreposição dobra a área colada e a carga suportada (na tensão média).")

E = 70e3
L1, Ar1, N1 = 400, 800, -20e3; L2, Ar2, N2 = 300, 500, 30e3
dl = N1*L1/(E*Ar1) + N2*L2/(E*Ar2)
add(id="DE1", topic="deform", title="Deslocamento numa barra escalonada",
    text=r"Uma barra de alumínio (E = 70 GPa) está engastada em A. O trecho AB tem 400 mm e área 800 mm²; o trecho BC tem 300 mm e área 500 mm². Em C atua 30 kN de tração (puxando para fora) e em B atua 50 kN no sentido oposto. Determine (a) o alongamento de AB, (b) o de BC e (c) o deslocamento de C.",
    fig={"t": "bar", "segs": [["AB", "A = 800"], ["BC", "A = 500"]]},
    hint=[r"\(\delta = \dfrac{N L}{E A}\) para cada trecho", r"Deslocamento da ponta: \(\delta_C = \sum \dfrac{N_i L_i}{E A_i}\)", r"N interno: BC = +30 kN, AB = 30 − 50 = −20 kN"],
    parts=[{"lab": "(a) δ_AB", "unit": "mm", "v": N1*L1/(E*Ar1)}, {"lab": "(b) δ_BC", "unit": "mm", "v": N2*L2/(E*Ar2)}, {"lab": "(c) δ_C", "unit": "mm", "v": dl}],
    steps=[T(r"(a) \(\delta_{AB} = \dfrac{-20\,000\cdot400}{70\,000\cdot800} = \mathbf{@a@\ mm}\) (encurta)", a=f(N1*L1/(E*Ar1), 4)),
           T(r"(b) \(\delta_{BC} = \dfrac{30\,000\cdot300}{70\,000\cdot500} = \mathbf{@b@\ mm}\)", b=f(N2*L2/(E*Ar2), 4)),
           T(r"(c) \(\delta_C = @a@ + @b@ = \mathbf{@c@\ mm}\)", a=f(N1*L1/(E*Ar1), 4), b=f(N2*L2/(E*Ar2), 4), c=f(dl, 4))],
    interp="Trechos comprimidos encurtam e tracionados alongam; o deslocamento de um ponto é a soma das deformações entre ele e o engaste.")

d, L0, dL, P = 12, 250, 0.18, 6000
A = pi*d**2/4; E = P*L0/(A*dL)
add(id="DE2", topic="deform", title="Módulo de elasticidade a partir de um ensaio",
    text=r"Duas marcas estão a 250 mm uma da outra numa barra de alumínio de 12 mm de diâmetro. Com uma força de 6000 N, a distância passa a 250,18 mm. Determine (a) a deformação específica e (b) o módulo de elasticidade.",
    hint=[r"\(\varepsilon = \delta/L_0\)", r"\(E = \dfrac{\sigma}{\varepsilon} = \dfrac{P L}{A\,\delta}\)"],
    parts=[{"lab": "(a) ε", "unit": "", "v": dL/L0}, {"lab": "(b) E", "unit": "GPa", "v": E/1000}],
    steps=[r"(a) \(\varepsilon = 0{,}18/250 = \mathbf{7{,}2\times10^{-4}}\)", T(r"\(\sigma = 6000/@a@ = @s@\) MPa", a=f(A, 2), s=f(P/A, 2)),
           T(r"(b) \(E = @s@/7{,}2\times10^{-4} = \mathbf{@E@\ GPa}\)", s=f(P/A, 2), E=f(E/1000, 2))],
    interp="E é a inclinação do trecho reto do diagrama tensão-deformação. Alumínio fica perto de 70 GPa.")

P, t, b, L0, E, nu = 2750, 1.6, 12, 50, 200e3, 0.3
s = P/(t*b); ex = s/E
add(id="DE3", topic="deform", title="Coeficiente de Poisson",
    text=r"Um corpo de prova de chapa de aço (E = 200 GPa, ν = 0,30) tem 1,6 mm de espessura e 12 mm de largura e recebe 2,75 kN de tração. Determine (a) a variação do comprimento de referência de 50 mm, (b) a variação da largura e (c) a variação da espessura.",
    hint=[r"\(\varepsilon_x = \sigma/E\)", r"\(\varepsilon_y = \varepsilon_z = -\nu\,\varepsilon_x\)", r"\(\Delta = \varepsilon\cdot\text{dimensão}\)"],
    parts=[{"lab": "(a) δ_L", "unit": "mm", "v": ex*L0}, {"lab": "(b) Δb", "unit": "mm", "v": -nu*ex*b}, {"lab": "(c) Δt", "unit": "mm", "v": -nu*ex*t}],
    steps=[T(r"\(\sigma = 2750/(1{,}6\cdot12) = @s@\) MPa → \(\varepsilon_x = @e@\times10^{-4}\)", s=f(s, 2), e=f(ex*1e4, 3)),
           T(r"(a) \(\delta = @e@\times10^{-4}\cdot50 = \mathbf{@d@\ mm}\)", e=f(ex*1e4, 3), d=f(ex*L0, 4)),
           T(r"(b) \(\Delta b = -0{,}3\cdot @e@\times10^{-4}\cdot12 = \mathbf{@d@\ mm}\)", e=f(ex*1e4, 3), d=f(-nu*ex*b, 5)),
           T(r"(c) \(\Delta t = -0{,}3\cdot @e@\times10^{-4}\cdot1{,}6 = \mathbf{@d@\ mm}\)", e=f(ex*1e4, 3), d=f(-nu*ex*t, 6))],
    interp="Ao esticar, a peça afina nas outras direções. O sinal negativo indica contração.")

Lt, a, dT, E = 2000, 11.7e-6, 40, 200e3
add(id="TE1", topic="termica", title="Dilatação livre e impedida",
    text=r"Uma barra de aço (E = 200 GPa, α = 11,7 × 10⁻⁶ /°C) de 2 m sofre aumento de temperatura de 40 °C. Determine (a) o alongamento se a barra estiver livre e (b) a tensão se ela estiver presa entre dois apoios rígidos.",
    hint=[r"\(\delta_T = \alpha\,\Delta T\,L\)", r"Presa: \(\delta_T + \delta_P = 0\) → \(\sigma = -E\,\alpha\,\Delta T\)"],
    parts=[{"lab": "(a) δ_T", "unit": "mm", "v": a*dT*Lt}, {"lab": "(b) σ", "unit": "MPa", "v": -E*a*dT}],
    steps=[r"(a) \(\delta_T = 11{,}7\times10^{-6}\cdot40\cdot2000 = \mathbf{0{,}936\ mm}\)",
           r"(b) Os apoios empurram de volta: \(\dfrac{\sigma L}{E} = -\alpha\Delta T L \Rightarrow \sigma = -200\,000\cdot11{,}7\times10^{-6}\cdot40 = \mathbf{-93{,}6\ MPa}\)"],
    interp="A tensão térmica não depende do comprimento nem da área, só de E, α e ΔT. Por isso trilhos e pontes têm juntas de dilatação.")

Ls, ds, Es, als = 250, 30, 200e3, 11.7e-6
Lb, db, Eb, alb = 300, 50, 105e3, 20.9e-6
As, Ab = pi*ds**2/4, pi*db**2/4; dT = 50
dTt = als*dT*Ls + alb*dT*Lb; flex = Ls/(Es*As) + Lb/(Eb*Ab); Pc = dTt/flex
add(id="TE2", topic="termica", title="Barra composta presa nas duas pontas",
    text=r"Uma barra é formada por AB de aço (L = 250 mm, d = 30 mm, E = 200 GPa, α = 11,7 × 10⁻⁶ /°C) e BC de latão (L = 300 mm, d = 50 mm, E = 105 GPa, α = 20,9 × 10⁻⁶ /°C), presa em A e C sem tensão inicial. A temperatura sobe 50 °C. Determine (a) o alongamento térmico livre total, (b) a força de compressão induzida e (c) a tensão no aço.",
    fig={"t": "bar", "segs": [["AB aço", "d = 30"], ["BC latão", "d = 50"]], "fixed2": True},
    hint=[r"Compatibilidade: \(\delta_T + \delta_P = 0\)", r"\(\delta_T = \sum \alpha_i\,\Delta T\,L_i\)", r"\(\delta_P = -P\sum \dfrac{L_i}{E_i A_i}\) (mesma força P nos dois trechos)"],
    parts=[{"lab": "(a) δ_T", "unit": "mm", "v": dTt}, {"lab": "(b) P", "unit": "kN", "v": Pc/1000}, {"lab": "(c) σ aço", "unit": "MPa", "v": -Pc/As}],
    steps=[T(r"(a) \(\delta_T = 11{,}7\times10^{-6}\cdot50\cdot250 + 20{,}9\times10^{-6}\cdot50\cdot300 = \mathbf{@d@\ mm}\)", d=f(dTt, 4)),
           T(r"Flexibilidade: \(\dfrac{250}{200\,000\cdot@a@} + \dfrac{300}{105\,000\cdot@b@} = @fl@\times10^{-6}\) mm/N", a=f(As, 1), b=f(Ab, 1), fl=f(flex*1e6, 4)),
           T(r"(b) \(P = @d@ / @fl@\times10^{-6} = \mathbf{@P@\ kN}\)", d=f(dTt, 4), fl=f(flex*1e6, 4), P=f(Pc/1000, 1)),
           T(r"(c) \(\sigma_{aço} = -@P@\times10^3/@a@ = \mathbf{@s@\ MPa}\)", P=f(Pc/1000, 1), a=f(As, 1), s=f(-Pc/As, 1))],
    interp="Problema hiperestático: a estática dá só que a força é a mesma nos dois trechos; a equação extra vem de 'o comprimento total não muda'.")

P, L, a = 60, 900, 300
RA = P*(L-a)/L; RB = P*a/L
add(id="HI1", topic="termica", title="Barra biengastada com carga intermediária",
    text=r"Uma barra prismática de 900 mm está engastada nas duas pontas (A e B). Uma força axial de 60 kN atua no ponto C, a 300 mm de A, apontando para B. Determine (a) a reação em A e (b) a reação em B, em módulo.",
    fig={"t": "bar", "segs": [["AC", "300 mm"], ["CB", "600 mm"]], "fixed2": True},
    hint=[r"Equilíbrio: \(R_A + R_B = P\)", r"Compatibilidade: \(\delta_{AC} + \delta_{CB} = 0\) → \(R_A\,a = R_B\,b\)", r"\(R_A = P\,b/L\), \(R_B = P\,a/L\)"],
    parts=[{"lab": "(a) R_A", "unit": "kN", "v": RA}, {"lab": "(b) R_B", "unit": "kN", "v": RB}],
    steps=[r"AC fica tracionado com \(R_A\) e CB comprimido com \(R_B\)", r"\(\dfrac{R_A\cdot300}{EA} = \dfrac{R_B\cdot600}{EA} \Rightarrow R_A = 2R_B\)",
           r"\(3R_B = 60 \Rightarrow R_B = \mathbf{20\ kN}\), \(R_A = \mathbf{40\ kN}\)"],
    interp="O trecho mais curto é mais rígido e 'pega' mais carga, como duas molas em paralelo.")

json.dump(P2, open("p2.json", "w"), ensure_ascii=False)
print(len(P1), len(P2))
for q in P1+P2:
    print(q["id"], [(p["lab"], round(p["v"], 5), p["unit"]) for p in q["parts"]])
