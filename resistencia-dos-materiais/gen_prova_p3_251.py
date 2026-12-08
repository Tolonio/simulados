"""Questões da P3 CIV107 2025/1 (prova antiga com resolução). Acrescenta ids PA* em p3.json e src.json."""
import json, math, sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'shared'))
from qhelp import f, T, mk
pi = math.pi
Q, add = mk()

sy, Iz, Iy = 250, 1.41e6, 0.72e6
Mz, My = sy*Iz/40/1e6, sy*Iy/24/1e6
add(id="PA1", topic="flexao", title="Seção em H de alumínio: momento máximo em z e em y",
    text=r"Uma viga com seção em H (altura 80 mm; largura total 48 mm = três faixas de 16 mm; rasgos de 24 mm em cima e embaixo) é extrudada de uma liga de alumínio com \(\sigma_y = 250\) MPa. Dados \(I_z = 1{,}41\times10^6\) mm⁴ e \(I_y = 0{,}72\times10^6\) mm⁴, determine o maior momento fletor que pode ser aplicado quando a viga é flexionada (a) em torno do eixo z e (b) em torno do eixo y.",
    hint=[r"\(M = \dfrac{\sigma\,I}{c}\)", r"Em z, c é meia altura: 80/2 = 40 mm", r"Em y, c é meia largura: 48/2 = 24 mm"],
    parts=[{"lab": "(a) M_z", "unit": "kN·m", "v": Mz}, {"lab": "(b) M_y", "unit": "kN·m", "v": My}],
    steps=[T(r"(a) \(M_z = \dfrac{250\cdot1{,}41\times10^6}{40} = @a@\times10^6\) N·mm \(= \mathbf{@a@\ kN·m}\)", a=f(Mz, 2)),
           T(r"(b) \(M_y = \dfrac{250\cdot0{,}72\times10^6}{24} = \mathbf{@b@\ kN·m}\)", b=f(My, 2))],
    interp="Mesma seção do exercício 11 da Lista P3 (1). O c muda com o eixo: a fibra mais distante da LN em z está a 40 mm, em y a 24 mm. Resposta em kN·m (momento), não em kN.")

P, a_, h_, w_ = 5e3, 50, 22, 30
A = h_*w_; M = P*(a_ + h_/2); I = w_*h_**3/12
sN = -P/A; sM = M*(h_/2)/I
add(id="PA2", topic="flexao", title="Peça com carga excêntrica: tensões em A e B",
    text=r"Uma peça em forma de gancho tem coluna de seção retangular 22 mm × 30 mm (30 = 15 + 15 mm). A força vertical P = 5 kN atua a 50 mm da face da coluna, na direção da dimensão de 22 mm. Determine a tensão normal (a) no ponto A (face mais afastada da carga) e (b) no ponto B (face do lado da carga).",
    hint=[r"Leve P ao centroide da seção: N = −P e \(M = P\,(50 + 11)\)", r"\(I = \dfrac{30\cdot22^3}{12}\), c = 11 mm", r"\(\sigma = -\dfrac{P}{A} \pm \dfrac{M c}{I}\): o lado longe da carga traciona"],
    parts=[{"lab": "(a) σ_A", "unit": "MPa", "v": sN + sM}, {"lab": "(b) σ_B", "unit": "MPa", "v": sN - sM}],
    steps=[T(r"\(A = 22\cdot30 = 660\) mm²; \(M = 5000\cdot61 = @m@\) N·mm; \(I = @i@\) mm⁴", m=f(M, 0), i=f(I, 0)),
           T(r"\(\sigma_N = -5000/660 = @n@\) MPa; \(\sigma_M = \dfrac{@m@\cdot11}{@i@} = @s@\) MPa", n=f(sN, 2), m=f(M, 0), i=f(I, 0), s=f(sM, 2)),
           T(r"(a) \(\sigma_A = @n@ + @s@ = \mathbf{@a@\ MPa}\) (tração)", n=f(sN, 2), s=f(sM, 2), a=f(sN+sM, 2)),
           T(r"(b) \(\sigma_B = @n@ - @s@ = \mathbf{@b@\ MPa}\) (compressão)", n=f(sN, 2), s=f(sM, 2), b=f(sN-sM, 2))],
    interp="Mesmo problema do exercício 12 da Lista P3 (1), com P = 5 kN. O braço do momento vai até o centroide da coluna (50 + 11 = 61 mm), não só até a face. A parcela de flexão é 17 vezes maior que a axial.")

Ib, Qp, F, s_ = 91.67e6, 50*150*75, 500, 70
q = F/s_; V = q*Ib/Qp
add(id="PA3", topic="cisalhamento", title="Viga de três tábuas pregadas: V admissível",
    text=r"Três tábuas de 50 mm de espessura são pregadas formando uma viga em I (mesas de 150 mm × 50 mm e alma de 50 mm × 100 mm; altura total 200 mm). A força admissível em cada prego é 500 N e o espaçamento entre pregos é 70 mm. Com \(I_x = 91{,}67\times10^6\) mm⁴, determine (a) o Q da mesa em relação à LN, (b) o fluxo de cisalhamento admissível e (c) a força cortante admissível V.",
    hint=[r"\(q = \dfrac{F_{prego}}{s}\) e \(q = \dfrac{VQ}{I}\)", r"Q da mesa: \(A\,\bar y = (150\cdot50)\cdot75\) (centro da mesa a 75 mm da LN)"],
    parts=[{"lab": "(a) Q", "unit": "×10³ mm³", "v": Qp/1e3}, {"lab": "(b) q", "unit": "N/mm", "v": q}, {"lab": "(c) V", "unit": "N", "v": V}],
    steps=[T(r"(a) \(Q = 7500\cdot75 = \mathbf{@q@\times10^3\ mm^3}\)", q=f(Qp/1e3, 1)),
           T(r"(b) \(q = 500/70 = \mathbf{@f@\ N/mm}\)", f=f(q, 3)),
           T(r"(c) \(V = \dfrac{q\,I}{Q} = \dfrac{@f@\cdot91{,}67\times10^6}{562\,500} = \mathbf{@v@\ N}\)", f=f(q, 3), v=f(V, 0))],
    interp="Os pregos seguram o fluxo de cisalhamento entre mesa e alma. Mais pregos (s menor) → q admissível maior → a viga aguenta mais cortante. Atenção às unidades: com N/mm e mm, V sai em N.")

Pd, L, E, Iw = 5e3, 4, 200e9, 333e-6
y = Pd*L**3/(3*E*Iw)
add(id="PA4", topic="deflexao", title="Balanço W460×74 com carga na ponta",
    text=r"Uma viga em balanço (engastada em A, livre em B) é um perfil W460×74 (\(I = 333\times10^{-6}\) m⁴), com P = 5 kN na ponta livre, L = 4 m e E = 200 GPa. Adotando x a partir da ponta livre, com \(M(x) = -Px\), obtenha a linha elástica e determine (a) a deflexão máxima (em mm, módulo) e (b) a expressão dela.",
    fig={"t": "beam", "kind": "cant-P"},
    hint=[r"\(EI\,y'' = -Px\) → integre duas vezes", r"No engaste (x = L): \(y' = 0\) e \(y = 0\)", r"A deflexão máxima fica na ponta (x = 0)"],
    parts=[{"lab": "(a) |y máx|", "unit": "mm", "v": y*1e3}, {"lab": "(b) expressão", "mc": ["PL³/(3EI)", "PL³/(8EI)", "PL²/(2EI)", "PL³/(48EI)"], "v": 0}],
    steps=[r"\(EI\,y' = -\dfrac{Px^2}{2} + C_1\); \(y'(L) = 0 \Rightarrow C_1 = \dfrac{PL^2}{2}\)",
           r"\(EI\,y = -\dfrac{Px^3}{6} + \dfrac{PL^2}{2}x + C_2\); \(y(L) = 0 \Rightarrow C_2 = -\dfrac{PL^3}{3}\)",
           r"(b) \(y(0) = -\dfrac{PL^3}{3EI}\) → \(\mathbf{PL^3/(3EI)}\)",
           T(r"(a) \(\dfrac{5000\cdot4^3}{3\cdot200\times10^9\cdot333\times10^{-6}} = @m@\times10^{-3}\) m \(= \mathbf{@m@\ mm}\)", m=f(y*1e3, 3))],
    interp="Mesmo perfil do exemplo dos slides 7 (questão DF3). Para balanço com carga na ponta, decore: PL³/3EI na deflexão e PL²/2EI na rotação.")

b = 40; Ie = 2*b*b**3/12; Pcr = pi**2*60e3*Ie/1000**2
add(id="PA5", topic="flambagem", title="Barra b × 2b biarticulada: carga máxima",
    text=r"Uma barra com comprimento de flambagem de 1000 mm, apoiada por pinos nas extremidades, tem seção retangular b × 2b com b = 40 mm e é feita de uma liga com E = 60 GPa. Determine (a) o momento de inércia que governa a flambagem e (b) a maior carga P sem flambagem.",
    fig={"t": "col", "k": "pin"},
    hint=[r"Flamba em torno do eixo de menor I: \(I_{mín} = \dfrac{(2b)\,b^3}{12}\)", r"\(P_{cr} = \dfrac{\pi^2EI}{L_e^2}\), \(L_e = 1000\) mm"],
    parts=[{"lab": "(a) I mín", "unit": "×10³ mm⁴", "v": Ie/1e3}, {"lab": "(b) P_cr", "unit": "kN", "v": Pcr/1e3}],
    steps=[T(r"(a) \(I = \dfrac{80\cdot40^3}{12} = \mathbf{@i@\times10^3\ mm^4}\) (o outro eixo dá 4 vezes mais)", i=f(Ie/1e3, 2)),
           T(r"(b) \(P_{cr} = \dfrac{\pi^2\cdot60\,000\cdot@i@\times10^3}{1000^2} = \mathbf{@p@\ kN}\)", i=f(Ie/1e3, 2), p=f(Pcr/1e3, 2))],
    interp="A barra sempre flamba para o lado 'fino'. O erro clássico é usar b·h³/12 com h = 80 (o eixo forte), que dá 4 vezes a carga real.")

TA, TB = 800e3, 1600e3
J = lambda d, di=0: pi*(d**4 - di**4)/32
tAB = TA*18/J(36); tBC = (TA+TB)*30/J(60); tCD = (TA+TB)*30/J(60, 40)
add(id="PA6", topic="torcao", title="Barra de alumínio e latão com trecho vazado: τ máx",
    text=r"A barra de alumínio AB (d = 36 mm, 400 mm) está ligada à barra de latão BD (d = 60 mm), engastada em D. O trecho BC tem 375 mm e o trecho CD (250 mm) é vazado com diâmetro interno de 40 mm. Atuam \(T_A = 800\) N·m em A e \(T_B = 1600\) N·m em B, no mesmo sentido. Determine a tensão de cisalhamento (a) em AB, (b) em BC, (c) em CD e (d) a máxima na barra.",
    hint=[r"Torque interno: AB = 800 N·m; BC e CD = 800 + 1600 = 2400 N·m", r"\(\tau = \dfrac{T\,c}{J}\), \(J = \dfrac{\pi d^4}{32}\) (vazado: \(\dfrac{\pi(d_e^4 - d_i^4)}{32}\))", r"G não entra no cálculo de τ (só no ângulo de torção)"],
    parts=[{"lab": "(a) τ_AB", "unit": "MPa", "v": tAB}, {"lab": "(b) τ_BC", "unit": "MPa", "v": tBC}, {"lab": "(c) τ_CD", "unit": "MPa", "v": tCD}, {"lab": "(d) τ máx", "unit": "MPa", "v": max(tAB, tBC, tCD)}],
    steps=[T(r"\(J_{AB} = @a@\times10^3\), \(J_{BC} = @b@\times10^3\), \(J_{CD} = @c@\times10^3\) mm⁴", a=f(J(36)/1e3, 2), b=f(J(60)/1e3, 2), c=f(J(60, 40)/1e3, 2)),
           T(r"(a) \(\tau_{AB} = \dfrac{800\times10^3\cdot18}{J_{AB}} = \mathbf{@x@\ MPa}\)", x=f(tAB, 2)),
           T(r"(b) \(\tau_{BC} = \dfrac{2400\times10^3\cdot30}{J_{BC}} = \mathbf{@y@\ MPa}\)", y=f(tBC, 2)),
           T(r"(c) \(\tau_{CD} = \dfrac{2400\times10^3\cdot30}{J_{CD}} = \mathbf{@z@\ MPa}\)", z=f(tCD, 2)),
           T(r"(d) A maior é em AB: \(\mathbf{@x@\ MPa}\), mesmo com o menor torque, porque o diâmetro é bem menor", x=f(tAB, 2))],
    interp="Monte primeiro o diagrama de torque interno (800 → 2400 N·m). A tensão depende de T/J·c: o trecho fino AB, com 1/3 do torque, ainda é o mais solicitado. O vazado CD perde pouco J porque o material retirado está perto do centro.")

IMG = ['PA1', 'PA2', 'PA3', 'PA4', 'PA5', 'PA6']
for q in Q:
    if q['id'] in IMG: q['fig'] = {'t': 'img', 'src': 'img/res/' + q['id'].lower() + '.jpg', 'cap': 'Figura da prova P3 2025/1', 'alt': 'Figura da questão ' + q['id']}
p = os.path.join(here, 'p3.json')
cur = [q for q in json.load(open(p)) if not q['id'].startswith('PA')]
json.dump(cur + Q, open(p, 'w'), ensure_ascii=False)
sp = os.path.join(here, 'src.json'); src = json.load(open(sp))
for i in range(1, 7): src[f'PA{i}'] = {"k": "L", "t": f"Prova antiga P3 2025/1, questão {i}"}
json.dump(src, open(sp, 'w'), ensure_ascii=False, indent=0)
for q in Q: print(q['id'], [(x['lab'], round(x['v'], 4) if not x.get('mc') else x['v']) for x in q['parts']])
