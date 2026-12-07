"""CAT183 Teoria de Controle II (controle digital). Respostas calculadas aqui."""
import json, math, sys, os
import numpy as np, scipy.linalg as la
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))
from qhelp import f, T, mk
e = math.exp

# ============================== P1 ==============================
P1, add = mk()

xs = [10*(1-0.6**k) for k in range(4)]
add(id="TZ1", topic="tz", title="Transformada z inversa por frações parciais",
    text=r"Obtenha a sequência \(x(k)\) cuja transformada é \(X(z) = \dfrac{4z}{(z-1)(z-0{,}6)}\) e determine (a) x(1), (b) x(2), (c) x(3) e (d) o valor final.",
    hint=[r"Expanda \(X(z)/z\) em frações parciais (assim sobra um z no numerador de cada termo)", r"\(\mathcal Z^{-1}\left\{\dfrac{z}{z-a}\right\} = a^k\)", r"Valor final: \(\lim_{z\to1}(z-1)X(z)\)"],
    parts=[{"lab": "(a) x(1)", "unit": "", "v": xs[1]}, {"lab": "(b) x(2)", "unit": "", "v": xs[2]}, {"lab": "(c) x(3)", "unit": "", "v": xs[3]}, {"lab": "(d) x(∞)", "unit": "", "v": 10}],
    steps=[r"\(\dfrac{X}{z} = \dfrac{4}{(z-1)(z-0{,}6)} = \dfrac{c_1}{z-1} + \dfrac{c_2}{z-0{,}6}\): \(c_1 = 4/0{,}4 = 10\), \(c_2 = 4/(-0{,}4) = -10\)",
           r"\(X = \dfrac{10z}{z-1} - \dfrac{10z}{z-0{,}6}\) → \(x(k) = 10\,(1 - 0{,}6^k)\)",
           r"(a) \(x(1) = \mathbf{4}\); (b) \(x(2) = \mathbf{6{,}4}\); (c) \(x(3) = \mathbf{7{,}84}\)", r"(d) \(\lim_{z\to1}(z-1)X = 4/0{,}4 = \mathbf{10}\)"],
    interp="O polo em z = 1 vira um degrau (parte constante) e o polo em 0,6 vira uma exponencial que decai. Polos dentro do círculo unitário = termos que morrem.")

add(id="TZ2", topic="tz", title="Amostragem de uma exponencial",
    text=r"O sinal \(x(t) = e^{-2t}\) é amostrado com \(T = 0{,}1\) s. Determine (a) o polo de \(X(z)\) e (b) o valor de x(3).",
    hint=[r"\(x(kT) = e^{-2kT} = (e^{-2T})^k\)", r"\(\mathcal Z\{a^k\} = \dfrac{z}{z-a}\)", r"Mapeamento: polo s = −2 vira \(z = e^{sT}\)"],
    parts=[{"lab": "(a) polo", "unit": "", "v": e(-0.2)}, {"lab": "(b) x(3)", "unit": "", "v": e(-0.6)}],
    steps=[T(r"(a) \(a = e^{-0{,}2} = \mathbf{@a@}\) → \(X(z) = \dfrac{z}{z - @a@}\)", a=f(e(-0.2), 4)), T(r"(b) \(x(3) = e^{-0{,}6} = \mathbf{@b@}\)", b=f(e(-0.6), 4))],
    interp="É a relação fundamental z = e^{sT}: o polo contínuo em −2 vira o polo discreto e^{−2T}. Quanto menor T, mais perto de 1 ficam os polos.")

a = e(-0.5); b = 1-a
add(id="ZH1", topic="zoh", title="Discretização com ZOH e malha fechada (como na P1)",
    text=r"A planta \(G_p(s) = \dfrac{1}{s+1}\) é controlada por um computador com controlador proporcional \(K_p\), D/A com segurador de ordem zero e \(T = 0{,}5\) s, realimentação unitária. Determine (a) o polo de G(z), (b) o ganho do numerador de G(z), (c) o maior \(K_p\) estável e (d) o erro ao degrau para \(K_p = 2\).",
    hint=[r"\(G(z) = (1 - z^{-1})\,\mathcal Z\left\{\dfrac{G_p(s)}{s}\right\} = \dfrac{1 - e^{-T}}{z - e^{-T}}\)", r"Malha fechada: polo em \(z = e^{-T} - K_p(1 - e^{-T})\); estável se \(|z| < 1\)", r"\(K_p^{pos} = \lim_{z\to1}K_pG(z)\), \(e = \dfrac{1}{1+K_p^{pos}}\)"],
    parts=[{"lab": "(a) polo", "unit": "", "v": a}, {"lab": "(b) numerador", "unit": "", "v": b}, {"lab": "(c) K_p máx", "unit": "", "v": (1+a)/b}, {"lab": "(d) e(∞)", "unit": "", "v": 1/3}],
    steps=[T(r"\(\dfrac{1}{s(s+1)} = \dfrac1s - \dfrac{1}{s+1}\) → \(\mathcal Z = \dfrac{z}{z-1} - \dfrac{z}{z-e^{-T}}\) → \(G(z) = \dfrac{1-e^{-T}}{z - e^{-T}} = \dfrac{@b@}{z - @a@}\)", a=f(a, 4), b=f(b, 4)),
           T(r"(a) \(\mathbf{@a@}\); (b) \(\mathbf{@b@}\)", a=f(a, 4), b=f(b, 4)),
           T(r"Malha fechada: \(\dfrac{K_p\,@b@}{z - @a@ + @b@K_p}\); polo \(z = @a@ - @b@K_p > -1\) → (c) \(K_p < \dfrac{1 + @a@}{@b@} = \mathbf{@k@}\)", a=f(a, 4), b=f(b, 4), k=f((1+a)/b, 3)),
           r"(d) \(G(1) = 1\) → \(K_p^{pos} = 2\) → \(e = \mathbf{1/3}\)"],
    interp="No contínuo, um controlador P numa planta de 1ª ordem nunca instabiliza. No digital, o atraso de amostragem cria um limite de ganho: polo da malha fechada pode sair pelo lado negativo do círculo (oscilação alternada).")

aa = e(-1)
b1 = 1 - 1 + aa  # T - 1 + e^-T com T = 1
b0 = 1 - aa - 1*aa
Kmax = (1 - aa)/b0
add(id="ZH2", topic="estz", title="ZOH de planta com integrador e critério de Jury",
    text=r"Para \(G_p(s) = \dfrac{1}{s(s+1)}\) com ZOH e \(T = 1\) s, \(G(z) = \dfrac{b_1z + b_0}{(z-1)(z - e^{-1})}\). Com controlador K e realimentação unitária, determine (a) \(b_1\), (b) \(b_0\) e (c) o maior K estável.",
    hint=[r"\(b_1 = T - 1 + e^{-T}\), \(b_0 = 1 - e^{-T} - Te^{-T}\)", r"Eq. característica: \(z^2 + a_1z + a_0 = 0\)", r"Jury (2ª ordem): \(|a_0| < 1\), \(P(1) > 0\), \(P(-1) > 0\)"],
    parts=[{"lab": "(a) b₁", "unit": "", "v": b1}, {"lab": "(b) b₀", "unit": "", "v": b0}, {"lab": "(c) K máx", "unit": "", "v": Kmax}],
    steps=[T(r"(a) \(b_1 = e^{-1} = \mathbf{@a@}\); (b) \(b_0 = 1 - 2e^{-1} = \mathbf{@b@}\)", a=f(b1, 4), b=f(b0, 4)),
           T(r"\(P(z) = z^2 + (@a@K - 1{,}3679)z + (0{,}3679 + @b@K)\)", a=f(b1, 4), b=f(b0, 4)),
           T(r"\(|a_0| < 1\): \(0{,}3679 + @b@K < 1\) → (c) \(K < \mathbf{@k@}\) (P(1) = 0,632K > 0 e P(−1) > 0 até K = 26,4)", b=f(b0, 4), k=f(Kmax, 3))],
    interp="Em 2ª ordem discreta, a condição |a₀| < 1 quer dizer 'produto dos polos menor que 1': os polos complexos saem pelo círculo unitário. É o equivalente do K crítico de Routh.")

zabs = e(-1); zang = math.degrees(0.5)
add(id="MZ1", topic="estz", title="Mapeamento do plano s no plano z",
    text=r"Com \(T = 1\) s, um polo contínuo está em \(s = -1 + j0{,}5\). Determine (a) o módulo e (b) o ângulo (em graus) do polo correspondente no plano z. (c) A reta vertical σ = −1 do plano s vira que curva no plano z?",
    hint=[r"\(z = e^{sT} = e^{\sigma T}\angle\,\omega T\)", r"Reta vertical (σ fixo) → raio fixo \(e^{\sigma T}\)", r"Reta horizontal (ω fixo) → ângulo fixo ωT"],
    parts=[{"lab": "(a) |z|", "unit": "", "v": zabs}, {"lab": "(b) ∠z", "unit": "°", "v": zang}, {"lab": "(c) curva", "mc": ["Reta vertical", "Círculo de raio e⁻¹", "Espiral", "Reta pela origem"], "v": 1}],
    steps=[T(r"(a) \(|z| = e^{-1} = \mathbf{@a@}\)", a=f(zabs, 4)), T(r"(b) \(\angle z = 0{,}5\) rad \(= \mathbf{@g@°}\)", g=f(zang, 2)), r"(c) σ = −1 fixo → \(|z| = e^{-1}\) constante: \(\mathbf{círculo\ de\ raio\ 0{,}368}\)"],
    interp="Semiplano esquerdo → interior do círculo unitário. Tempo de acomodação fixo → círculo; frequência fixa → raio; ζ fixo → espiral logarítmica.")

z_ = e(-0.2); th = 2*math.sqrt(3)*0.1
add(id="MZ2", topic="estz", title="Especificações → polos desejados em z",
    text=r"Deseja-se \(\zeta = 0{,}5\) e \(\omega_n = 2\) rad/s num controle digital com \(T = 0{,}2\) s. Determine os polos desejados no plano z: (a) módulo, (b) parte real e (c) parte imaginária.",
    hint=[r"\(s = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}\)", r"\(z = e^{-\zeta\omega_nT}\angle\,\omega_dT\)"],
    parts=[{"lab": "(a) |z|", "unit": "", "v": z_}, {"lab": "(b) Re", "unit": "", "v": z_*math.cos(th)}, {"lab": "(c) Im", "unit": "", "v": z_*math.sin(th)}],
    steps=[r"\(s = -1 \pm j1{,}732\)", T(r"(a) \(|z| = e^{-0{,}2} = \mathbf{@a@}\); ângulo \(1{,}732\cdot0{,}2 = @t@\) rad", a=f(z_, 4), t=f(th, 4)),
           T(r"(b) \(\mathbf{@r@}\); (c) \(\mathbf{@i@}\)", r=f(z_*math.cos(th), 4), i=f(z_*math.sin(th), 4))],
    interp="Projetar no digital é igual ao contínuo, só que o 'alvo' é transportado para o plano z por z = e^{sT}.")

Kp, Ti, Ts = 2, 0.5, 0.1
add(id="PD1", topic="projz", title="Discretização de um PI (Euler para trás)",
    text=r"O PI \(C(s) = K_p\left(1 + \dfrac{1}{T_is}\right)\) com \(K_p = 2\) e \(T_i = 0{,}5\) s será implementado com \(T = 0{,}1\) s usando \(s \approx \dfrac{1 - z^{-1}}{T}\). Escrevendo \(u(k) = u(k-1) + q_0e(k) + q_1e(k-1)\), determine (a) \(q_0\) e (b) \(q_1\).",
    hint=[r"Substitua s e multiplique por \(1 - z^{-1}\)", r"\(U(1 - z^{-1}) = K_p\left[(1 - z^{-1}) + \dfrac{T}{T_i}\right]E\)", r"\(q_0 = K_p(1 + T/T_i)\), \(q_1 = -K_p\)"],
    parts=[{"lab": "(a) q₀", "unit": "", "v": Kp*(1+Ts/Ti)}, {"lab": "(b) q₁", "unit": "", "v": -Kp}],
    steps=[r"\(C(z) = K_p\left[1 + \dfrac{T}{T_i(1 - z^{-1})}\right]\)", r"\((1 - z^{-1})U = K_p\left[(1 + T/T_i) - z^{-1}\right]E\)", r"(a) \(q_0 = 2(1 + 0{,}2) = \mathbf{2{,}4}\); (b) \(q_1 = \mathbf{-2}\)", r"No Arduino: u = u_ant + 2,4·e − 2·e_ant"],
    interp="É exatamente a lei que roda dentro de um microcontrolador: uma equação de diferenças com memória do valor anterior. T pequeno em relação à dinâmica mantém o comportamento parecido com o contínuo.")

add(id="PD2", topic="projz", title="Controlador dead-beat",
    text=r"A planta discretizada é \(G(z) = \dfrac{0{,}5}{z - 0{,}5}\). Projete \(D(z) = K\dfrac{z - a}{z - 1}\) para que a malha fechada seja \(T(z) = z^{-1}\) (saída igual à referência atrasada uma amostra). Determine (a) K e (b) a.",
    hint=[r"\(T = \dfrac{DG}{1 + DG}\) → \(D = \dfrac{1}{G}\dfrac{T}{1 - T}\)", r"\(\dfrac{z^{-1}}{1 - z^{-1}} = \dfrac{1}{z-1}\)"],
    parts=[{"lab": "(a) K", "unit": "", "v": 2}, {"lab": "(b) a", "unit": "", "v": 0.5}],
    steps=[r"\(D = \dfrac{z - 0{,}5}{0{,}5}\cdot\dfrac{1}{z-1} = 2\dfrac{z - 0{,}5}{z - 1}\)", r"(a) \(K = \mathbf{2}\); (b) \(a = \mathbf{0{,}5}\) (o zero cancela o polo da planta)"],
    interp="Dead-beat zera o erro em um número finito de amostras: algo impossível no contínuo. O preço é um sinal de controle grande e sensibilidade a erro de modelo.")

# ============================== P2 ==============================
P2, add = mk()

Gt = e(-1); Ht = (1-e(-1))*2
add(id="EE1", topic="ee", title="Tanque: espaço de estados contínuo e discreto (P2, questão 4)",
    text=r"Um tanque obedece \(C\dfrac{dh}{dt} = q_i - \dfrac{h}{R}\) com \(R = 2\) s·m⁻² e \(C = 0{,}5\) m². Com \(q_i\) como entrada e h como saída, determine (a) A, (b) B e, discretizando com ZOH e T = 1 s, (c) G e (d) H.",
    hint=[r"\(\dot h = -\dfrac{1}{RC}h + \dfrac1C q_i\)", r"\(G = e^{AT}\)", r"\(H = \left(\displaystyle\int_0^T e^{A\lambda}d\lambda\right)B = \dfrac{e^{AT} - 1}{A}B\) (escalar)"],
    parts=[{"lab": "(a) A", "unit": "", "v": -1}, {"lab": "(b) B", "unit": "", "v": 2}, {"lab": "(c) G", "unit": "", "v": Gt}, {"lab": "(d) H", "unit": "", "v": Ht}],
    steps=[r"(a) \(A = -1/(2\cdot0{,}5) = \mathbf{-1}\); (b) \(B = 1/0{,}5 = \mathbf{2}\); C = 1, D = 0",
           T(r"(c) \(G = e^{-1\cdot1} = \mathbf{@g@}\)", g=f(Gt, 4)),
           T(r"(d) \(H = \displaystyle\int_0^1 e^{-\lambda}d\lambda\cdot2 = (1 - e^{-1})\cdot2 = \mathbf{@h@}\)", h=f(Ht, 4)),
           r"Atenção ao sinal: com A = −1 fica \(e^{-T} = 0{,}3679\), não \(e^{+1} = 2{,}7183\). G > 1 indicaria um tanque instável, o que não faz sentido físico."],
    interp="G é quanto do nível 'sobra' de uma amostra para a outra sem entrada (0,37: o tanque esvazia); H é quanto nível a vazão constante durante um período acrescenta.")

A = np.array([[0, 1], [-3, -4.]]); Gm = la.expm(A); x = np.array([1, 1.]); ys = []
for k in range(4): ys.append(x[0]); x = Gm @ x
add(id="EE2", topic="ee", title="Discretização matricial e resposta livre (P2, questão 3)",
    text=r"Para \(\dot x = \begin{bmatrix}0 & 1\\-3 & -4\end{bmatrix}x\), \(y = [1\ \ 0]x\), discretize com T = 1 s e calcule, a partir de \(x(0) = (1, 1)\): (a) \(g_{11}\), (b) \(g_{12}\), (c) y(1), (d) y(2) e (e) y(3).",
    hint=[r"Autovalores −1 e −3 → \(e^{At}\) é combinação de \(e^{-t}\) e \(e^{-3t}\)", r"\(e^{At} = \mathcal L^{-1}\{(sI - A)^{-1}\}\)", r"\(x(k) = G^kx(0)\), \(y(k) = Cx(k)\)"],
    parts=[{"lab": "(a) g₁₁", "unit": "", "v": Gm[0, 0]}, {"lab": "(b) g₁₂", "unit": "", "v": Gm[0, 1]}, {"lab": "(c) y(1)", "unit": "", "v": ys[1]}, {"lab": "(d) y(2)", "unit": "", "v": ys[2]}, {"lab": "(e) y(3)", "unit": "", "v": ys[3]}],
    steps=[r"\((sI-A)^{-1} = \dfrac{1}{(s+1)(s+3)}\begin{bmatrix}s+4 & 1\\-3 & s\end{bmatrix}\)",
           r"\(e^{AT} = \begin{bmatrix}\tfrac{3e^{-T} - e^{-3T}}{2} & \tfrac{e^{-T} - e^{-3T}}{2}\\[2pt] \tfrac{-3e^{-T} + 3e^{-3T}}{2} & \tfrac{-e^{-T} + 3e^{-3T}}{2}\end{bmatrix}\)",
           T(r"Em T = 1: (a) \(g_{11} = \mathbf{@a@}\), (b) \(g_{12} = \mathbf{@b@}\), \(g_{21} = @c@\), \(g_{22} = @d@\)", a=f(Gm[0, 0], 4), b=f(Gm[0, 1], 4), c=f(Gm[1, 0], 4), d=f(Gm[1, 1], 4)),
           T(r"(c) \(y(1) = @a@ + @b@ = \mathbf{@y@}\)", a=f(Gm[0, 0], 4), b=f(Gm[0, 1], 4), y=f(ys[1], 4)),
           T(r"(d) \(y(2) = \mathbf{@y2@}\); (e) \(y(3) = \mathbf{@y3@}\)", y2=f(ys[2], 4), y3=f(ys[3], 4))],
    interp="O sistema é homogêneo (sem entrada): a saída só decai a partir da condição inicial. Os autovalores de G são e^{−1} e e^{−3}, ambos dentro do círculo unitário.")

G2 = np.array([[0, 1], [0.2, 0.3]]); H2 = np.array([[0], [1.]]); C2 = np.array([[1, 0.]])
add(id="RE1", topic="realim", title="Regulador dead-beat por realimentação de estados (P2, questão 1)",
    text=r"Para \(x(k+1) = \begin{bmatrix}0 & 1\\0{,}2 & 0{,}3\end{bmatrix}x(k) + \begin{bmatrix}0\\1\end{bmatrix}u(k)\), com \(u = -Kx\), determine \(K = [k_1\ \ k_2]\) para que a resposta seja estável e sem sobressinal, com os dois polos em z = 0 (dead-beat): (a) \(k_1\) e (b) \(k_2\).",
    hint=[r"\(G - HK = \begin{bmatrix}0 & 1\\0{,}2 - k_1 & 0{,}3 - k_2\end{bmatrix}\)", r"\(\det(zI - G + HK) = z^2 - (0{,}3 - k_2)z - (0{,}2 - k_1)\)", r"Desejado: \(z^2\) (polos reais em 0: sem oscilação)"],
    parts=[{"lab": "(a) k₁", "unit": "", "v": 0.2}, {"lab": "(b) k₂", "unit": "", "v": 0.3}],
    steps=[r"Igualando a \(z^2\): \(0{,}3 - k_2 = 0\) e \(0{,}2 - k_1 = 0\)", r"(a) \(k_1 = \mathbf{0{,}2}\); (b) \(k_2 = \mathbf{0{,}3}\)", r"Confira: \(G - HK = \begin{bmatrix}0 & 1\\0 & 0\end{bmatrix}\), nilpotente: \((G-HK)^2 = 0\), o estado zera em 2 amostras"],
    interp="Polos em z = 0 são o 'mais rápido possível' no discreto. Como são reais, não há oscilação (sem sobressinal). Pela forma canônica controlável, K é só a última linha de G.")

Mc = np.hstack([H2, G2 @ H2]); Mo = np.vstack([C2, C2 @ G2])
add(id="RE2", topic="realim", title="Controlabilidade, observabilidade e a prática (P2, questão 1b)",
    text=r"Para o mesmo sistema (\(G = \begin{bmatrix}0 & 1\\0{,}2 & 0{,}3\end{bmatrix}\), \(H = [0\ \ 1]^T\), \(C = [1\ \ 0]\)), determine (a) det da matriz de controlabilidade \([H\ \ GH]\), (b) det da matriz de observabilidade \([C;\ CG]\) e (c) se a realimentação \(u = -Kx\) pode ser feita diretamente na prática.",
    hint=[r"Controlável ⟺ posto pleno de \([H\ \ GH]\)", r"Observável ⟺ posto pleno de \([C;\ CG]\)", r"Olhe para C: quais estados o sensor mede?"],
    parts=[{"lab": "(a) det M_c", "unit": "", "v": float(np.linalg.det(Mc))}, {"lab": "(b) det M_o", "unit": "", "v": float(np.linalg.det(Mo))},
           {"lab": "(c) na prática", "mc": ["Sim, todos os estados são medidos", "Não diretamente: só x₁ é medido; precisa de um observador", "Não, o sistema não é controlável", "Não, o sistema é instável"], "v": 1}],
    steps=[r"(a) \([H\ \ GH] = \begin{bmatrix}0 & 1\\1 & 0{,}3\end{bmatrix}\), det \(= \mathbf{-1} \neq 0\): controlável",
           r"(b) \([C;\ CG] = \begin{bmatrix}1 & 0\\0 & 1\end{bmatrix}\), det \(= \mathbf{1}\): observável",
           r"(c) C = [1 0]: só \(x_1\) chega ao sensor. \(u = -k_1x_1 - k_2x_2\) precisa de \(x_2\), então é preciso \(\mathbf{estimar\ x_2\ com\ um\ observador}\) (que é possível porque o sistema é observável)"],
    interp="Controlabilidade diz se dá para levar os estados aonde quiser; observabilidade diz se dá para descobrir os estados a partir da saída. A pergunta 'é possível na prática?' se responde olhando C, não a matriz de controlabilidade. Lembre: posto é das linhas/colunas serem independentes, não 'a matriz ser independente'.")

ke = np.array([0.3, 0.29])
add(id="OB1", topic="obs", title="Observador de estados dead-beat (P2, questão 2)",
    text=r"Para o mesmo sistema da questão anterior, projete um observador de ordem completa \(\hat x(k+1) = G\hat x + Hu + K_e(y - C\hat x)\) com os dois polos do erro de estimação em z = 0. Determine (a) \(k_{e1}\) e (b) \(k_{e2}\).",
    hint=[r"Dinâmica do erro: \(e(k+1) = (G - K_eC)e(k)\)", r"\(G - K_eC = \begin{bmatrix}-k_{e1} & 1\\0{,}2 - k_{e2} & 0{,}3\end{bmatrix}\)", r"\(\det(zI - G + K_eC) = z^2\)"],
    parts=[{"lab": "(a) k_e1", "unit": "", "v": ke[0]}, {"lab": "(b) k_e2", "unit": "", "v": ke[1]}],
    steps=[r"\(\det = (z + k_{e1})(z - 0{,}3) - (0{,}2 - k_{e2}) = z^2 + (k_{e1} - 0{,}3)z - 0{,}3k_{e1} - 0{,}2 + k_{e2}\)",
           r"(a) \(k_{e1} - 0{,}3 = 0 \Rightarrow k_{e1} = \mathbf{0{,}3}\)", r"(b) \(-0{,}09 - 0{,}2 + k_{e2} = 0 \Rightarrow k_{e2} = \mathbf{0{,}29}\)",
           r"Por que polos em 0? O observador deve ser mais rápido que o regulador (ou pelo menos tão rápido): o erro de estimação some em 2 amostras. Na prática, polos muito rápidos amplificam ruído do sensor."],
    interp="Princípio da separação: os polos do regulador (G − HK) e do observador (G − K_eC) podem ser escolhidos independentemente. A malha completa tem os dois conjuntos de polos.")

add(id="RE3", topic="realim", title="Alocação de polos complexos",
    text=r"Para o mesmo \(G = \begin{bmatrix}0 & 1\\0{,}2 & 0{,}3\end{bmatrix}\), \(H = [0\ \ 1]^T\), determine K para colocar os polos de malha fechada em \(z = 0{,}5 \pm j0{,}5\): (a) \(k_1\) e (b) \(k_2\).",
    hint=[r"Polinômio desejado: \((z - 0{,}5)^2 + 0{,}25 = z^2 - z + 0{,}5\)", r"Malha fechada: \(z^2 - (0{,}3 - k_2)z - (0{,}2 - k_1)\)"],
    parts=[{"lab": "(a) k₁", "unit": "", "v": 0.7}, {"lab": "(b) k₂", "unit": "", "v": -0.7}],
    steps=[r"\(-(0{,}3 - k_2) = -1 \Rightarrow k_2 = \mathbf{-0{,}7}\)", r"\(-(0{,}2 - k_1) = 0{,}5 \Rightarrow k_1 = \mathbf{0{,}7}\)"],
    interp="Polos complexos em z dão resposta oscilatória amortecida; |z| = 0,707 diz quanto decai por amostra e o ângulo de 45° diz a frequência (8 amostras por ciclo).")

Kx = (1+Gt)/Ht; Ki = 1/Ht
add(id="IN1", topic="realim", title="Seguidor de referência com integrador: tanque (P2, questão 5)",
    text=r"Para o tanque discretizado (G = 0,3679, H = 1,2642, C = 1), acrescenta-se um integrador \(v(k+1) = v(k) + r(k) - y(k)\) e a lei \(u(k) = -Kx(k) + K_iv(k)\). Escolhendo os dois polos de malha fechada em z = 0 (dead-beat), determine (a) K e (b) \(K_i\).",
    hint=[r"Sistema aumentado: \(\begin{bmatrix}x\\v\end{bmatrix}(k+1) = \begin{bmatrix}G - HK & HK_i\\-C & 1\end{bmatrix}\begin{bmatrix}x\\v\end{bmatrix} + \begin{bmatrix}0\\1\end{bmatrix}r\)", r"\(\det = (z - G + HK)(z - 1) + HK_i\)", r"Iguale a \(z^2\)"],
    parts=[{"lab": "(a) K", "unit": "", "v": Kx}, {"lab": "(b) K_i", "unit": "", "v": Ki}],
    steps=[r"\(z^2 + (HK - G - 1)z + (G - HK + HK_i) = z^2\)",
           T(r"(a) \(HK = 1 + G\) → \(K = 1{,}3679/1{,}2642 = \mathbf{@k@}\)", k=f(Kx, 4)),
           T(r"(b) \(HK_i = HK - G = 1\) → \(K_i = 1/1{,}2642 = \mathbf{@i@}\)", i=f(Ki, 4)),
           r"Em regime, v para de mudar ⟹ r − y = 0: erro nulo mesmo com perturbação constante."],
    interp="O integrador é o mesmo truque do PI: um estado que acumula o erro e só fica parado quando o erro é zero. Por isso a questão fala em seguir degrau 'na presença de perturbações'.")

json.dump(P1, open("p1.json", "w"), ensure_ascii=False); json.dump(P2, open("p2.json", "w"), ensure_ascii=False)
# conferências
Ke = ke.reshape(2, 1); print('obs eig', np.linalg.eigvals(G2 - Ke @ C2)); print('RE3 eig', np.linalg.eigvals(G2 - H2 @ np.array([[0.7, -0.7]])))
Aa = np.array([[Gt - Ht*Kx, Ht*Ki], [-1, 1]]); print('IN1 eig', np.linalg.eigvals(Aa))
print('ZH2 roots K=Kmax', np.roots([1, b1*Kmax - 1 - aa, aa + b0*Kmax]))
print(len(P1), len(P2))
for q in P1+P2:
    print(q["id"], [(p["lab"], round(p["v"], 5) if not p.get("mc") else p["v"]) for p in q["parts"]])
