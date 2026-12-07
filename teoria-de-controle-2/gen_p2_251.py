"""Questões da P2 CAT183 2025/1 (prova antiga disponibilizada pelo professor). Acrescenta ids Q5* em p2.json e src.json."""
import json, math, sys, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'shared'))
from qhelp import f, T, mk
Q, add = mk()

add(id="Q51", topic="ee", title="Verdadeiro ou falso: conceitos de espaço de estados",
    text=r"Julgue cada afirmativa como verdadeira ou falsa. (a) A representação em espaço de estados é única, mas a função de transferência muda com as variáveis de estado escolhidas. (b) Controlabilidade completa é necessária e suficiente para alocar arbitrariamente os polos de malha fechada por realimentação de todos os estados. (c) Pelo princípio da separação, K e \(K_e\) podem ser projetados de forma independente, e os polos do sistema combinado são a união dos dois conjuntos. (d) Na discretização por ZOH, G e H dependem de T, enquanto C e D não mudam. (e) Os polos do observador devem ser mais lentos que os do controlador para não interferir na malha fechada.",
    hint=[r"Pense no que muda quando se troca a base: \(\bar x = Px\)", r"Observador lento = estado estimado errado por muito tempo"],
    parts=[{"lab": "(a)", "mc": ["Verdadeira", "Falsa"], "v": 1}, {"lab": "(b)", "mc": ["Verdadeira", "Falsa"], "v": 0}, {"lab": "(c)", "mc": ["Verdadeira", "Falsa"], "v": 0},
           {"lab": "(d)", "mc": ["Verdadeira", "Falsa"], "v": 0}, {"lab": "(e)", "mc": ["Verdadeira", "Falsa"], "v": 1}],
    steps=[r"(a) \(\mathbf{Falsa}\): é o contrário. A FT é única; a representação em estados não (qualquer \(\bar x = Px\) com P invertível serve, e todas dão a mesma \(C(zI - G)^{-1}H + D\)).",
           r"(b) \(\mathbf{Verdadeira}\): é o teorema da alocação de polos.",
           r"(c) \(\mathbf{Verdadeira}\): a matriz do sistema combinado é bloco-triangular, com autovalores de \(G - HK\) e de \(G - K_eC\).",
           r"(d) \(\mathbf{Verdadeira}\): \(G = e^{AT}\), \(H = \int_0^T e^{A\tau}d\tau\,B\); C e D vêm da equação de saída, que é algébrica.",
           r"(e) \(\mathbf{Falsa}\): o observador deve ser mais rápido (2 a 5 vezes) para que o erro de estimação suma antes de afetar o controle."],
    interp="V ou F com justificativa: a pegadinha costuma estar em inverter a frase certa (a e e). Para as falsas, escreva a versão correta.")

G = np.array([[0, 1], [-0.5, -1.2]]); H = np.array([[0], [1.]]); C = np.array([[1, 0.]])
Mc = np.hstack([H, G @ H]); k1, k2 = 0.3 - 0.5, -1.1 - 1.2
add(id="Q52", topic="realim", title="Controlabilidade e alocação de polos em z = 0,5 e 0,6",
    text=r"Para \(x(k+1) = \begin{bmatrix}0 & 1\\-0{,}5 & -1{,}2\end{bmatrix}x(k) + \begin{bmatrix}0\\1\end{bmatrix}u(k)\), \(y = [1\ \ 0]x\), determine (a) det da matriz de controlabilidade \([H\ \ GH]\) e o ganho \(K = [k_1\ \ k_2]\) de \(u = -Kx\) que coloca os polos de malha fechada em \(z_1 = 0{,}5\) e \(z_2 = 0{,}6\): (b) \(k_1\) e (c) \(k_2\).",
    hint=[r"\(GH = \begin{bmatrix}1\\-1{,}2\end{bmatrix}\)", r"G já está na forma canônica controlável: \(\det(zI - G + HK) = z^2 + (1{,}2 + k_2)z + (0{,}5 + k_1)\)", r"Desejado: \((z - 0{,}5)(z - 0{,}6) = z^2 - 1{,}1z + 0{,}3\)"],
    parts=[{"lab": "(a) det M_c", "unit": "", "v": float(np.linalg.det(Mc))}, {"lab": "(b) k₁", "unit": "", "v": k1}, {"lab": "(c) k₂", "unit": "", "v": k2}],
    steps=[r"(a) \(M_c = \begin{bmatrix}0 & 1\\1 & -1{,}2\end{bmatrix}\), \(\det = \mathbf{-1} \neq 0\): controlável, então dá para pôr os polos onde quiser",
           r"Comparando \(z^2 + (1{,}2 + k_2)z + (0{,}5 + k_1)\) com \(z^2 - 1{,}1z + 0{,}3\):",
           r"(b) \(0{,}5 + k_1 = 0{,}3 \Rightarrow k_1 = \mathbf{-0{,}2}\); (c) \(1{,}2 + k_2 = -1{,}1 \Rightarrow k_2 = \mathbf{-2{,}3}\)"],
    interp="Ganhos negativos não são erro: os polos da planta (−0,6 ± j0,37) estão no semiplano esquerdo do plano z (oscilam a cada amostra), e os desejados estão em 0,5 e 0,6, então o controle precisa 'inverter' a dinâmica.")

Rt, Ct, Ts = 0.5, 10, 2
a = -1/(Rt*Ct); b = 1/Ct; Gt = math.exp(a*Ts); Ht = (Gt - 1)/a*b
add(id="Q53", topic="ee", title="Forno: modelo contínuo e discretização com ZOH",
    text=r"Um forno simplificado obedece \(C_{th}\dfrac{d\theta}{dt} = u - \dfrac{\theta}{R_{th}}\), com \(C_{th} = 10\) J/K e \(R_{th} = 0{,}5\) K/W (u: potência, θ: temperatura, ambos como desvios). Com u como entrada e θ como saída, determine (a) A e (b) B do modelo contínuo e, discretizando com ZOH e \(T = 2\) s, (c) G e (d) H.",
    hint=[r"\(\dot\theta = -\dfrac{1}{R_{th}C_{th}}\theta + \dfrac{1}{C_{th}}u\)", r"\(G = e^{AT}\), \(H = \left(\int_0^T e^{A\tau}d\tau\right)B = \dfrac{e^{AT} - 1}{A}B\)"],
    parts=[{"lab": "(a) A", "unit": "", "v": a}, {"lab": "(b) B", "unit": "", "v": b}, {"lab": "(c) G", "unit": "", "v": Gt}, {"lab": "(d) H", "unit": "", "v": Ht}],
    steps=[r"(a) \(A = -1/(0{,}5\cdot10) = \mathbf{-0{,}2}\); (b) \(B = 1/10 = \mathbf{0{,}1}\); C = 1, D = 0",
           T(r"(c) \(G = e^{-0{,}2\cdot2} = e^{-0{,}4} = \mathbf{@g@}\)", g=f(Gt, 4)),
           T(r"(d) \(H = \dfrac{e^{-0{,}4} - 1}{-0{,}2}\cdot0{,}1 = 0{,}5(1 - e^{-0{,}4}) = \mathbf{@h@}\)", h=f(Ht, 4))],
    interp="Mesma estrutura do tanque da outra P2 (é o mesmo modelo de 1ª ordem com outro nome). Em regime, H/(1 − G) = 0,5 = R_th: 1 W a mais aquece 0,5 K, igual ao ganho do modelo contínuo.")

HK = Gt; Kx = HK/Ht; Ki = 0.25/Ht
Aa = np.array([[Gt - Ht*Kx, Ht*Ki], [-1, 1]])
add(id="Q54", topic="realim", title="Forno: realimentação de estados com integrador",
    text=r"Para o forno discretizado da questão anterior (\(G = 0{,}6703\), \(H = 0{,}1648\), \(C = 1\)), acrescenta-se \(v(k) = v(k-1) + r(k) - y(k)\) e a lei \(u(k) = -Kx(k) + K_iv(k)\). Escolhendo os dois polos de malha fechada em \(z = 0{,}5\) (duplo), determine (a) K e (b) \(K_i\).",
    hint=[r"Sistema aumentado: \(\begin{bmatrix}G - HK & HK_i\\-C & 1\end{bmatrix}\)", r"\(\det = z^2 + (HK - G - 1)z + (G - HK + HK_i)\)", r"Desejado: \((z - 0{,}5)^2 = z^2 - z + 0{,}25\)"],
    parts=[{"lab": "(a) K", "unit": "", "v": Kx}, {"lab": "(b) K_i", "unit": "", "v": Ki}],
    steps=[r"\(HK - G - 1 = -1 \Rightarrow HK = G\)", T(r"(a) \(K = G/H = @g@/@h@ = \mathbf{@k@}\)", g=f(Gt, 4), h=f(Ht, 4), k=f(Kx, 3)),
           T(r"\(G - HK + HK_i = 0{,}25 \Rightarrow HK_i = 0{,}25\) → (b) \(K_i = \mathbf{@i@}\)", i=f(Ki, 3)),
           r"A prova deixa os polos livres: justifique (ex.: 0,5 dá resposta rápida sem ganho exagerado; dead-beat em z = 0 exigiria K ≈ 10)."],
    interp="O integrador garante erro nulo ao degrau mesmo com perturbação constante. A escolha dos polos é um compromisso: mais perto de 0 = mais rápido, mas com mais esforço (potência do aquecedor).")

O = np.vstack([C, C @ G]); ke1 = -1.2; ke2 = -(1.2*ke1 + 0.5)
Ke = np.array([[ke1], [ke2]])
add(id="Q55", topic="obs", title="Observabilidade e observador dead-beat",
    text=r"Para o mesmo sistema da questão Q52 (\(G = \begin{bmatrix}0 & 1\\-0{,}5 & -1{,}2\end{bmatrix}\), \(C = [1\ \ 0]\)), só y(k) é medido. Determine (a) det da matriz de observabilidade \([C;\ CG]\) e o ganho \(K_e = [k_{e1};\ k_{e2}]\) do observador de ordem completa com os dois polos em z = 0: (b) \(k_{e1}\) e (c) \(k_{e2}\).",
    hint=[r"\(CG = [0\ \ 1]\)", r"\(G - K_eC = \begin{bmatrix}-k_{e1} & 1\\-0{,}5 - k_{e2} & -1{,}2\end{bmatrix}\)", r"\(\det(zI - G + K_eC) = z^2 + (k_{e1} + 1{,}2)z + 1{,}2k_{e1} + 0{,}5 + k_{e2} = z^2\)"],
    parts=[{"lab": "(a) det O", "unit": "", "v": float(np.linalg.det(O))}, {"lab": "(b) k_e1", "unit": "", "v": ke1}, {"lab": "(c) k_e2", "unit": "", "v": ke2}],
    steps=[r"(a) \(O = \begin{bmatrix}1 & 0\\0 & 1\end{bmatrix}\), \(\det = \mathbf{1}\): observável, dá para estimar os dois estados",
           r"(b) \(k_{e1} + 1{,}2 = 0 \Rightarrow k_{e1} = \mathbf{-1{,}2}\)",
           r"(c) \(1{,}2(-1{,}2) + 0{,}5 + k_{e2} = 0 \Rightarrow k_{e2} = \mathbf{0{,}94}\)",
           r"Confere: \(G - K_eC = \begin{bmatrix}1{,}2 & 1\\-1{,}44 & -1{,}2\end{bmatrix}\) tem traço 0 e determinante 0 → \(z^2\)"],
    interp="Dead-beat no observador: o erro de estimação zera em no máximo n = 2 amostras. Com ruído de medição isso amplifica o ruído; na prática se usam polos pequenos mas não nulos.")

assert np.allclose(np.sort(np.linalg.eigvals(G - H @ np.array([[k1, k2]]))), [0.5, 0.6])
assert np.allclose(np.linalg.eigvals(G - Ke @ C), 0, atol=1e-6)
assert np.allclose(np.linalg.eigvals(Aa), 0.5, atol=1e-4)
p = os.path.join(here, 'p2.json')
cur = [q for q in json.load(open(p)) if not q['id'].startswith('Q5')]
json.dump(cur + Q, open(p, 'w'), ensure_ascii=False)
sp = os.path.join(here, 'src.json'); src = json.load(open(sp))
for i in range(1, 6): src[f'Q5{i}'] = {"k": "L", "t": f"Prova antiga P2 (2025/1), questão {i}"}
src['Q54'] = {"k": "A", "t": "Prova antiga P2 (2025/1), questão 4 (polos escolhidos aqui em 0,5)"}
for k in ['EE1', 'EE2', 'RE1', 'RE2', 'OB1', 'IN1']:
    src[k]['t'] = src[k]['t'].replace('sua Prova 2', 'Prova antiga P2 (2024/2), igual à sua Prova 2')
json.dump(src, open(sp, 'w'), ensure_ascii=False, indent=0)
for q in Q: print(q['id'], [(x['lab'], round(float(x['v']), 4) if not x.get('mc') else x['v']) for x in q['parts']])
