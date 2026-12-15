"""Questões da Prova 2 CAT183 (prova antiga enviada em foto pelo João, dez/2026). Acrescenta ids Q6* em p2.json e src.json.
Rodar depois de gen_tc2.py / gen_p2_251.py / steps_tc2.py (ele só mexe nos ids Q6*)."""
import json, math, sys, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'shared'))
from qhelp import f, T, mk
from plots import Plane, fig, response, RED, BLUE, ACC
Q, add = mk()


def zplane(p):
    """Troca os rótulos do plano s pelos do plano z e desenha o círculo unitário."""
    cx, cy = p.X(0), p.Y(0)
    rx, ry = p.X(1) - cx, cy - p.Y(1)
    p.items.insert(0, f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="currentColor" stroke-opacity=".45" stroke-dasharray="5 4"/>')
    return p.svg("Plano z").replace('>σ<', '>Re z<').replace('>jω<', '>Im z<')


# ---------------- Questão 1: LGR discreto ----------------
a, b = 0.4, 0.9
xi = 0.7
r = math.sqrt(a * b)                      # raio do círculo do LGR (centro no zero z = 0)
th = -math.log(r) * math.sqrt(1 - xi**2) / xi   # ângulo do polo com |z| = r e ξ = 0,7
zd = r * complex(math.cos(th), math.sin(th))
d1, d2, d0 = abs(zd - a), abs(zd - b), abs(zd)
Kp = d1 * d2 / (5 * d0)
Kmax = (1 + a) * (1 + b) / 5               # LGR cruza o círculo unitário em z = −1
# confere pelo polinômio característico z² + (5Kp − 1,3)z + 0,36
assert abs(np.roots([1, 5 * Kp - (a + b), a * b])[0] - zd) < 1e-9 or abs(np.roots([1, 5 * Kp - (a + b), a * b])[1] - zd) < 1e-9
assert max(abs(np.roots([1, 5 * Kmax - (a + b), a * b]))) - 1 < 1e-9

p = Plane((-1.3, 1.3), (-1.1, 1.1), W=380, grid=0.5)
p.locus([5, 0], [1, -(a + b), a * b], kmax=3, n=6000)
p.pole(complex(a, 0)).pole(complex(b, 0)).zero(0j)
for q in (a, b, 0):
    p.line(complex(q, 0), zd, color=BLUE, w=1.2, dash="4 3")
p.point(zd, "z_d").point(zd.conjugate(), color=RED)
p.point(-1 + 0j, "K_p = 0,532", color=BLUE, dx=-4, dy=-12, anchor="start")
fig1 = fig(zplane(p), "Polos em 0,4 e 0,9 e zero em 0. Os ramos se encontram em √0,36 = 0,6, fazem um círculo de raio 0,6 em torno do zero, voltam ao eixo em −0,6 e seguem para a esquerda, saindo do círculo unitário em z = −1.")

add(id="Q61", topic="projz", title="LGR discreto: achar G(z), K_p para ξ = 0,7 e faixa estável (P2, questão 1)",
    text=r"O LGR de \(G(z) = \dfrac{5z}{(z - a)(z - b)}\) (malha fechada com ganho \(K_p\) e realimentação unitária) tem dois polos reais no intervalo (0, 1), um zero na origem e um trecho circular. No polo desejado com \(\xi = 0{,}7\), as distâncias marcadas na figura da prova são 0,32 e 0,48 (até os polos) e 0,60 (até o zero). Determine (a) a (o polo menor), (b) b, (c) \(K_p\) para ξ = 0,7 e (d) o maior \(K_p\) para o qual a malha fechada é estável.",
    hint=[r"Com 2 polos e 1 zero, a parte complexa do LGR é um círculo centrado no zero, de raio \(\sqrt{ab}\)",
          r"Condição de módulo: \(5K_p = \dfrac{\prod |z_d - p_i|}{\prod |z_d - z_i|}\)",
          r"Estabilidade: o ramo do eixo real à esquerda de −0,6 sai do círculo unitário em z = −1"],
    parts=[{"lab": "(a) a", "unit": "", "v": a}, {"lab": "(b) b", "unit": "", "v": b},
           {"lab": "(c) K_p", "unit": "", "v": Kp, "tol": 0.06}, {"lab": "(d) K_p máx", "unit": "", "v": Kmax}],
    steps=[r"\(\textbf{1) Ler o gráfico.}\) Polos (×) no eixo real entre 0 e 1, zero (○) na origem. O trecho complexo é um círculo em volta do zero.",
           r"\(\textit{Por quê um círculo?}\) Para 2 polos reais e 1 zero real, os pontos do LGR fora do eixo satisfazem \(|z - z_0|^2 = (p_1 - z_0)(p_2 - z_0)\): é um círculo centrado no zero, de raio \(\sqrt{(p_1 - z_0)(p_2 - z_0)}\). Com zero em 0: raio \(= \sqrt{ab}\).",
           r"\(\textbf{2) O polo desejado está no círculo}\), então sua distância ao zero é o raio: \(\sqrt{ab} = 0{,}60 \Rightarrow ab = 0{,}36\).",
           T(r"\(\textbf{3) Onde fica } z_d\): polo com amortecimento ξ tem \(|z| = e^{-\xi\omega_nT}\) e \(\angle z = \omega_dT\), logo \(|z| = e^{-\frac{\xi}{\sqrt{1 - \xi^2}}\angle z}\). Com \(|z| = 0{,}6\): \(\angle z = -\ln 0{,}6\cdot\dfrac{\sqrt{1 - 0{,}49}}{0{,}7} = @t@\) rad (@g@°) → \(z_d = @x@ + j@y@\)", t=f(th, 4), g=f(math.degrees(th), 1), x=f(zd.real, 4), y=f(zd.imag, 4)),
           T(r"\(\textbf{4) Achar a e b}\): \(ab = 0{,}36\) e \(|z_d - a| = 0{,}32\). Testando: a = 0,4 dá \(|z_d - 0{,}4| = @p@\) ✓ e b = 0,36/0,4 = 0,9 dá \(|z_d - 0{,}9| = @q@\) ✓. Então (a) \(a = \mathbf{0{,}4}\), (b) \(b = \mathbf{0{,}9}\): \(G(z) = \dfrac{5z}{(z - 0{,}4)(z - 0{,}9)}\)", p=f(d1, 3), q=f(d2, 3)),
           r"\(\textit{Atalho:}\) o ponto de saída do eixo real fica em \(+\sqrt{ab}\) e o de chegada em \(-\sqrt{ab}\) (simétricos em relação ao zero). Na figura o círculo corta o eixo em ±0,6.",
           T(r"\(\textbf{5) Condição de módulo}\): \(|K_pG(z_d)| = 1 \Rightarrow 5K_p = \dfrac{|z_d - 0{,}4|\,|z_d - 0{,}9|}{|z_d - 0|} = \dfrac{0{,}32\cdot0{,}48}{0{,}60} = 0{,}256\) → (c) \(K_p = \mathbf{@k@}\)", k=f(Kp, 4)),
           T(r"Confere pelo polinômio: \(1 + K_pG = 0 \Rightarrow z^2 + (5K_p - 1{,}3)z + 0{,}36 = 0\). As raízes \(z_d, \bar z_d\) somam \(2\cdot@x@ = @s@\), então \(1{,}3 - 5K_p = @s@\) → \(K_p = @k@\) ✓", x=f(zd.real, 4), s=f(2 * zd.real, 4), k=f(Kp, 4)),
           r"\(\textbf{6) Faixa estável}\): o LGR só sai do círculo unitário pelo ramo da esquerda, em z = −1. Ganho lá: \(5K_p = \dfrac{|-1 - 0{,}4|\,|-1 - 0{,}9|}{|-1|} = 1{,}4\cdot1{,}9 = 2{,}66\) → (d) \(K_p < \mathbf{0{,}532}\)",
           r"Confere por Jury: \(P(z) = z^2 + (5K_p - 1{,}3)z + 0{,}36\). \(|0{,}36| < 1\) ✓; \(P(1) = 5K_p + 0{,}06 > 0\) ✓ sempre; \(P(-1) = 2{,}66 - 5K_p > 0 \Rightarrow K_p < 0{,}532\). Faixa: \(\mathbf{0 < K_p < 0{,}532}\)"],
    fig=fig1,
    interp="Para K_p pequeno os polos ficam reais (lento, sem sobressinal); no círculo o sistema oscila com ξ que diminui conforme sobe; acima de 0,532 um polo passa de −1 e a saída troca de sinal a cada amostra crescendo. Dica de prova: quando o enunciado dá as distâncias, a condição de módulo é só multiplicar e dividir.")

# ---------------- Questão 2: alocação de polos ----------------
G2 = np.array([[0, 1], [-0.75, 2]]); H2 = np.array([[0], [1.]])
ev = np.sort(np.linalg.eigvals(G2).real)
Mc = np.hstack([H2, G2 @ H2])
k1, k2 = 0.08 - 0.75, -0.6 + 2
K2 = np.array([[k1, k2]])
assert np.allclose(np.sort(np.linalg.eigvals(G2 - H2 @ K2).real), [0.2, 0.4])
phi = G2 @ G2 - 0.6 * G2 + 0.08 * np.eye(2)
Kack = np.array([[0, 1]]) @ np.linalg.inv(Mc) @ phi
assert np.allclose(Kack, K2)

p = Plane((-1.2, 1.7), (-1.1, 1.1), W=380, grid=0.5)
p.pole(complex(0.5, 0), "0,5").pole(complex(1.5, 0), "1,5", color=RED)
p.point(complex(0.2, 0), "0,2", color=BLUE, dy=20).point(complex(0.4, 0), "0,4", color=BLUE, dy=20)
fig2 = fig(zplane(p), "× = polos de malha aberta (1,5 fora do círculo: instável). Pontos azuis = polos desejados 0,2 e 0,4, dentro do círculo.")

add(id="Q62", topic="realim", title="Polos, controlabilidade e alocação em 0,4 e 0,2 (P2, questão 2)",
    text=r"Para \(x(k+1) = \begin{bmatrix}0 & 1\\-0{,}75 & 2\end{bmatrix}x(k) + \begin{bmatrix}0\\1\end{bmatrix}u(k)\), \(y = [1\ \ 0]x\): (a) maior polo de malha aberta (o sistema é estável?), (b) det de \([H\ \ GH]\), e o ganho \(K = [k_1\ \ k_2]\) de \(u = -Kx\) com polos de malha fechada em 0,4 e 0,2: (c) \(k_1\) e (d) \(k_2\). (e) O método vale para qualquer sistema?",
    hint=[r"\(\det(zI - G) = z^2 - 2z + 0{,}75\)", r"G está na forma canônica controlável: a última linha é \([-a_2\ \ -a_1]\)",
          r"\(\det(zI - G + HK) = z^2 + (k_2 - 2)z + (0{,}75 + k_1)\); desejado \((z - 0{,}4)(z - 0{,}2) = z^2 - 0{,}6z + 0{,}08\)"],
    parts=[{"lab": "(a) maior polo", "unit": "", "v": float(ev[-1])}, {"lab": "(b) det M_c", "unit": "", "v": float(np.linalg.det(Mc))},
           {"lab": "(c) k₁", "unit": "", "v": k1}, {"lab": "(d) k₂", "unit": "", "v": k2},
           {"lab": "(e) vale sempre?", "mc": ["Sim, para qualquer sistema", "Só se for controlável (e com os estados medidos)"], "v": 1}],
    steps=[r"\(\textbf{(a)}\) \(\det(zI - G) = \begin{vmatrix}z & -1\\0{,}75 & z - 2\end{vmatrix} = z^2 - 2z + 0{,}75 = (z - 0{,}5)(z - 1{,}5)\)",
           r"Polos 0,5 e \(\mathbf{1{,}5}\). No plano z a condição de estabilidade é \(|z| < 1\) (o círculo unitário é a imagem do eixo jω por \(z = e^{sT}\)). \(|1{,}5| > 1\) → \(\mathbf{instável}\): esse modo cresce como \(1{,}5^k\).",
           r"\(\textbf{(b)}\) \(GH = \begin{bmatrix}0 & 1\\-0{,}75 & 2\end{bmatrix}\begin{bmatrix}0\\1\end{bmatrix} = \begin{bmatrix}1\\2\end{bmatrix}\), \(M_c = [H\ \ GH] = \begin{bmatrix}0 & 1\\1 & 2\end{bmatrix}\), \(\det M_c = \mathbf{-1} \neq 0\)",
           r"Posto 2 = n → \(\mathbf{completamente\ controlável}\). Implicação: com \(u = -Kx\) dá para colocar os polos de malha fechada em qualquer lugar, inclusive tirar o 1,5 de fora do círculo.",
           r"\(\textit{Por quê?}\) \(x(n) = G^nx(0) + [H\ \ GH\ \cdots\ G^{n-1}H]\,[u(n-1)\ \cdots\ u(0)]^T\). Se essa matriz tem posto n, dá para levar o estado a qualquer ponto; se não, há uma direção que a entrada nunca alcança e aquele polo fica preso.",
           r"\(\textbf{(c, d)}\) \(G - HK = \begin{bmatrix}0 & 1\\-0{,}75 - k_1 & 2 - k_2\end{bmatrix}\) → \(\det(zI - G + HK) = z^2 + (k_2 - 2)z + (0{,}75 + k_1)\)",
           r"Desejado: \((z - 0{,}4)(z - 0{,}2) = z^2 - 0{,}6z + 0{,}08\). Iguale coeficiente a coeficiente:",
           r"\(0{,}75 + k_1 = 0{,}08 \Rightarrow k_1 = \mathbf{-0{,}67}\); \(k_2 - 2 = -0{,}6 \Rightarrow k_2 = \mathbf{1{,}4}\). \(K = [-0{,}67\ \ 1{,}4]\)",
           r"Confere: \(G - HK = \begin{bmatrix}0 & 1\\-0{,}08 & 0{,}6\end{bmatrix}\): traço 0,6 = 0,4 + 0,2 e det 0,08 = 0,4·0,2 ✓",
           r"Pelo formulário (Ackermann): \(K = [0\ \ 1]\,U^{-1}\varphi(G)\), \(\varphi(G) = G^2 - 0{,}6G + 0{,}08I = \begin{bmatrix}-0{,}67 & 1{,}4\\-1{,}05 & 2{,}13\end{bmatrix}\), \(U^{-1} = \begin{bmatrix}-2 & 1\\1 & 0\end{bmatrix}\) → \([0\ \ 1]U^{-1} = [1\ \ 0]\) → K = primeira linha de φ(G) = \([-0{,}67\ \ 1{,}4]\) ✓",
           r"\(\textbf{(e)}\) Não vale para qualquer sistema. Precisa: (1) ser \(\mathbf{completamente\ controlável}\) (senão algum polo não se move; se esse polo já for estável o sistema é só estabilizável); (2) \(\mathbf{todos\ os\ estados\ medidos}\) (senão precisa de observador); (3) igualar coeficientes direto só funciona porque G já está na forma canônica controlável; em outra forma use Ackermann ou transforme antes; (4) com mais de uma entrada K não é único (Ackermann é para uma entrada)."],
    fig=fig2,
    interp="k₁ negativo não é erro: ele está 'desfazendo' parte da dinâmica da planta. A ideia que cai em prova: controlável ⇒ polos onde quiser; observável ⇒ dá para estimar os estados. Polos em 0,2 e 0,4 são reais e positivos: resposta sem oscilação e rápida (o modo 0,2ᵏ some em ~3 amostras).")

# ---------------- Questão 3: ZOH de sistema diagonal ----------------
T3 = 0.2
A3 = np.diag([-2., -5.]); B3 = np.array([[2.], [5.]]); C3 = np.array([[1., -2.]])
g1, g2 = math.exp(-2 * T3), math.exp(-5 * T3)
h1, h2 = (1 - g1) / 2 * 2, (1 - g2) / 5 * 5
from scipy.linalg import expm
M = expm(np.block([[A3, B3], [np.zeros((1, 3))]]) * T3)
assert np.allclose(M[:2, :2], np.diag([g1, g2])) and np.allclose(M[:2, 2], [h1, h2])
n1 = h1 - 2 * h2; n0 = -h1 * g2 + 2 * h2 * g1
den1, den0 = -(g1 + g2), g1 * g2
Fz1 = (n1 + n0) / (1 + den1 + den0)
assert abs(Fz1 - (-1)) < 1e-9

add(id="Q63", topic="ee", title="ZOH de um sistema diagonal e F(z) (P2, questão 3)",
    text=r"Para \(\dot x = \begin{bmatrix}-2 & 0\\0 & -5\end{bmatrix}x + \begin{bmatrix}2\\5\end{bmatrix}u\), \(y = [1\ \ -2]x\), discretize com ZOH e T = 0,2 s: (a) \(g_{11}\), (b) \(g_{22}\), (c) \(h_1\), (d) \(h_2\). Na função de transferência \(F(z) = \dfrac{b_1z + b_0}{z^2 + a_1z + a_0}\): (e) \(b_1\), (f) \(b_0\), (g) \(a_1\), (h) \(a_0\).",
    hint=[r"A é diagonal → \(e^{AT} = \mathrm{diag}(e^{-2T}, e^{-5T})\): cada estado é um sistema de 1ª ordem separado",
          r"\(h_i = \displaystyle\int_0^T e^{\lambda_i\tau}d\tau\,b_i = \dfrac{1 - e^{\lambda_iT}}{-\lambda_i}\,b_i\)",
          r"\(F(z) = C(zI - G)^{-1}H + D = \dfrac{h_1}{z - g_{11}} - \dfrac{2h_2}{z - g_{22}}\)"],
    parts=[{"lab": "(a) g₁₁", "unit": "", "v": g1}, {"lab": "(b) g₂₂", "unit": "", "v": g2}, {"lab": "(c) h₁", "unit": "", "v": h1}, {"lab": "(d) h₂", "unit": "", "v": h2},
           {"lab": "(e) b₁", "unit": "", "v": n1}, {"lab": "(f) b₀", "unit": "", "v": n0}, {"lab": "(g) a₁", "unit": "", "v": den1}, {"lab": "(h) a₀", "unit": "", "v": den0}],
    steps=[r"\(\textbf{Por trás do ZOH:}\) o segurador mantém \(u\) constante entre amostras. Resolvendo \(\dot x = Ax + Bu\) de kT a (k+1)T com u constante: \(x(k+1) = \underbrace{e^{AT}}_{G}x(k) + \underbrace{\left(\int_0^Te^{A\lambda}d\lambda\right)B}_{H}u(k)\). C e D não mudam (a saída é algébrica).",
           T(r"A diagonal: \(e^{AT} = \begin{bmatrix}e^{-2T} & 0\\0 & e^{-5T}\end{bmatrix}\) → (a) \(g_{11} = e^{-0{,}4} = \mathbf{@a@}\), (b) \(g_{22} = e^{-1} = \mathbf{@b@}\)", a=f(g1, 4), b=f(g2, 4)),
           T(r"(c) \(h_1 = \dfrac{1 - e^{-0{,}4}}{2}\cdot2 = 1 - e^{-0{,}4} = \mathbf{@c@}\); (d) \(h_2 = \dfrac{1 - e^{-1}}{5}\cdot5 = 1 - e^{-1} = \mathbf{@d@}\)", c=f(h1, 4), d=f(h2, 4)),
           T(r"Resposta: \(G = \begin{bmatrix}@a@ & 0\\0 & @b@\end{bmatrix}\), \(H = \begin{bmatrix}@c@\\@d@\end{bmatrix}\), \(C = [1\ \ -2]\), \(D = 0\)", a=f(g1, 4), b=f(g2, 4), c=f(h1, 4), d=f(h2, 4)),
           T(r"\(\textbf{F(z)}\): \((zI - G)^{-1}\) também é diagonal → \(F(z) = \dfrac{1\cdot @c@}{z - @a@} + \dfrac{(-2)\cdot @d@}{z - @b@}\)", a=f(g1, 4), b=f(g2, 4), c=f(h1, 4), d=f(h2, 4)),
           T(r"Mesmo denominador: numerador \(= @c@(z - @b@) - @e@(z - @a@) = \mathbf{@n1@}z + \mathbf{@n0@}\)", a=f(g1, 4), b=f(g2, 4), c=f(h1, 4), e=f(2 * h2, 4), n1=f(n1, 4), n0=f(n0, 4)),
           T(r"Denominador \(= (z - @a@)(z - @b@) = z^2 \mathbf{@d1@}z + \mathbf{@d0@}\) (note que \(a_0 = e^{-0{,}4}e^{-1} = e^{-1{,}4}\))", a=f(g1, 4), b=f(g2, 4), d1=f(den1, 4), d0=f(den0, 4)),
           T(r"\(F(z) = \dfrac{@n1@z + @n0@}{z^2 @d1@z + @d0@}\)", n1=f(n1, 4), n0=f(n0, 4), d1=f(den1, 4), d0=f(den0, 4)),
           r"\(\textbf{Confere pelo ganho DC:}\) contínuo \(F(s) = \dfrac{2}{s + 2} - \dfrac{10}{s + 5}\), \(F(0) = 1 - 2 = -1\). Discreto: \(F(1) = \dfrac{h_1}{1 - g_{11}} - \dfrac{2h_2}{1 - g_{22}} = 1 - 2 = -1\) ✓ (o ZOH preserva o ganho estático)"],
    interp="Atalho que salva tempo: com A diagonal, não precisa de transformada de Laplace inversa; cada estado é um 1ª ordem independente. Os polos discretos são e^{λT} (e^{−0,4}, e^{−1}): exatamente o mapeamento z = e^{sT}.")

# ---------------- Questão 4: motor CC, ZOH e integrador ----------------
J, R, bb, Kt, Ke = 0.1, 10, 0.1, 1, 1
A4 = -(bb * R + Kt * Ke) / (J * R); B4 = Kt / (J * R)
T4 = 0.05
G4 = math.exp(A4 * T4); H4 = (G4 - 1) / A4 * B4
sd = -4.0
zp = math.exp(sd * T4)
c1, c0 = -2 * zp, zp**2               # (z - zp)^2
HK = 1 + G4 + c1                      # coef de z: -(1 + G - HK) = c1
Kx = HK / H4
HKi = c0 - (G4 - HK)
Ki = HKi / H4
Ga = np.array([[G4 - H4 * Kx, H4 * Ki], [-1, 1]])
assert np.allclose(np.linalg.eigvals(Ga), zp, atol=1e-4)
# simulação: degrau de 1 rad/s
N = 60; x = 0; v = 0; ys = [0]; us = []
for k in range(N):
    e = 1 - x
    u = -Kx * x + Ki * v
    us.append(u)
    x = G4 * x + H4 * u
    v = v + e
    ys.append(x)
tt = np.arange(N + 1) * T4
umax = max(us)
svg4 = response([(tt, np.array(ys), ACC, "ω(k) (rad/s)"), (tt[:-1], np.array(us) / 4, BLUE, "v(k)/4 (V)")], tt[-1], ylim=(0, 1.15),
                hlines=[(1, RED, "referência 1 rad/s")], title="Malha fechada: degrau de 1 rad/s, T = 0,05 s")
fig4 = fig(svg4, f"Sem sobressinal e com erro nulo em regime (o integrador garante). A tensão começa em {f(Kx + Ki, 2)} V e assenta em 2 V, que é o necessário para 1 rad/s (ganho DC do motor = 0,5).")

add(id="Q64", topic="realim", title="Motor CC: espaço de estados, ZOH e integrador (P2, questão 4)",
    text=r"Motor CC com L = 0: \(\ddot\theta = -\dfrac{bR + K_tK_e}{JR}\dot\theta + \dfrac{K_t}{JR}v\), com J = 0,1, R = 10, b = 0,1 e \(K_t = K_e = 1\). Com \(x = \omega = \dot\theta\), entrada v e saída ω: (a) A e (b) B. Discretizando com ZOH e o período escolhido T = 0,05 s: (c) G e (d) H. Com integrador \(v_I(k+1) = v_I(k) + r(k) - y(k)\), lei \(u = -Kx + K_iv_I\) e os dois polos de malha fechada em \(z = e^{-4T}\) (duplo): (e) K e (f) \(K_i\).",
    hint=[r"\(bR + K_tK_e = 0{,}1\cdot10 + 1 = 2\); \(JR = 1\)", r"1ª ordem: \(G = e^{AT}\), \(H = \dfrac{e^{AT} - 1}{A}B\)",
          r"Aumentado (forma F do formulário): \(\begin{bmatrix}G - HK & HK_i\\-C & 1\end{bmatrix}\), \(\det = z^2 - (1 + G - HK)z + (G - HK + HK_i)\)"],
    parts=[{"lab": "(a) A", "unit": "", "v": A4}, {"lab": "(b) B", "unit": "", "v": B4}, {"lab": "(c) G", "unit": "", "v": G4}, {"lab": "(d) H", "unit": "", "v": H4},
           {"lab": "(e) K", "unit": "", "v": Kx}, {"lab": "(f) K_i", "unit": "", "v": Ki}],
    steps=[r"\(\textbf{(a) Modelo contínuo.}\) Com \(x = \omega\), \(\dot\theta = \omega\) e \(\ddot\theta = \dot\omega\): \(\dot\omega = -\dfrac{0{,}1\cdot10 + 1\cdot1}{0{,}1\cdot10}\omega + \dfrac{1}{0{,}1\cdot10}v = -2\omega + v\)",
           r"\(A = \mathbf{-2}\), \(B = \mathbf{1}\), \(C = 1\), \(D = 0\). θ não entra porque não aparece na equação (só ω e ω̇): o modelo de velocidade é de 1ª ordem. Polo em s = −2, τ = 0,5 s, ganho DC \(= -C A^{-1}B = 0{,}5\) rad/s por volt.",
           r"\(\textbf{(b) ZOH em função de T}\): \(G = e^{-2T}\), \(H = \displaystyle\int_0^T e^{-2\lambda}d\lambda\cdot1 = \dfrac{1 - e^{-2T}}{2}\), \(C = 1\), \(D = 0\)",
           r"\(\textbf{(c) Escolha de T.}\) Critério: amostrar bem mais rápido que a dinâmica. Regras usuais: \(T \le \tau/10\) ou \(\omega_s\) de 10 a 30 vezes a banda de malha fechada. Com τ = 0,5 s → T ≤ 0,05 s. Escolho \(\mathbf{T = 0{,}05\ s}\) (20 Hz): a malha fechada que vou projetar (s ≈ −4) tem \(\omega_s/\omega_b = (2\pi/0{,}05)/4 \approx 31\).",
           T(r"(c) \(G = e^{-0{,}1} = \mathbf{@g@}\); (d) \(H = \dfrac{1 - e^{-0{,}1}}{2} = \mathbf{@h@}\)", g=f(G4, 4), h=f(H4, 5)),
           r"\(\textbf{Por que o integrador?}\) Só com \(u = -Kx\) o sistema vai a zero; para seguir referência sem erro mesmo com carga (atrito, torque de perturbação) acumulo o erro: \(v_I(k+1) = v_I(k) + r(k) - y(k)\). Em regime \(v_I\) para de mudar só se \(r = y\) → erro nulo ao degrau.",
           r"Sistema aumentado \(x_a = [x;\ v_I]\): \(x_a(k+1) = \begin{bmatrix}G & 0\\-C & 1\end{bmatrix}x_a + \begin{bmatrix}H\\0\end{bmatrix}u + \begin{bmatrix}0\\1\end{bmatrix}r\) e \(u = -[K\ \ -K_i]\,x_a\) (são \(G_{aF}\), \(H_{aF}\) do formulário).",
           r"Malha fechada: \(\begin{bmatrix}G - HK & HK_i\\-1 & 1\end{bmatrix}\) → \(\det(zI - \cdot) = (z - G + HK)(z - 1) + HK_i = z^2 - (1 + G - HK)z + (G - HK + HK_i)\)",
           T(r"\(\textbf{Escolha dos polos}\): quero ser 2× mais rápido que a malha aberta (s = −2) sem sobressinal → polo duplo real em s = −4, \(t_s \approx 5{,}8/4 \approx 1{,}5\) s. No plano z: \(z = e^{-4\cdot0{,}05} = e^{-0{,}2} = @z@\). Desejado: \((z - @z@)^2 = z^2 - @c1@z + @c0@\)", z=f(zp, 4), c1=f(-c1, 4), c0=f(c0, 4)),
           T(r"Coeficiente de z: \(1 + G - HK = @c1@ \Rightarrow HK = @hk@\) → (e) \(K = @hk@/@h@ = \mathbf{@k@}\)", c1=f(-c1, 4), hk=f(HK, 4), h=f(H4, 5), k=f(Kx, 3)),
           T(r"Termo independente: \(G - HK + HK_i = @c0@ \Rightarrow HK_i = @hki@\) → (f) \(K_i = \mathbf{@ki@}\)", c0=f(c0, 4), hki=f(HKi, 5), ki=f(Ki, 3)),
           T(r"Esforço de controle: no 1º instante \(v = K_i\cdot1 = @u0@\) V... e o pico é \(@um@\) V, assentando em 2 V. Valores modestos: polos mais perto de 0 dariam resposta mais rápida mas com tensão maior (e mais sensível a ruído).", u0=f(Ki, 2), um=f(umax, 2)),
           r"\(\textit{Se usar a forma B do formulário}\) (\(v_B(k) = v_B(k-1) + e(k)\)): \(G_{aB} = \begin{bmatrix}G & 0\\-CG & 1\end{bmatrix}\), \(H_{aB} = \begin{bmatrix}H\\-CH\end{bmatrix}\) e o ganho aumentado sai por Ackermann \(K_a = [0\ \ 1]\,U_a^{-1}\varphi(G_a)\). Os números mudam um pouco, o procedimento é o mesmo."],
    fig=fig4,
    interp="Na prova a questão aceita só o procedimento. Roteiro: (1) modelo contínuo, (2) G e H em função de T, (3) T pela regra τ/10 ou 10–30× a banda, (4) polos desejados em s e z = e^{sT}, justificando (sem sobressinal, 2× mais rápido), (5) sistema aumentado e igualar coeficientes ou Ackermann, (6) comentar o esforço de controle.")
# corrige a 1ª tensão: em k=0 o erro ainda não foi integrado, então u(0) = 0
Q[-1]['steps'][-2] = T(r"Esforço de controle: como \(v_I(0) = 0\), a tensão começa em 0 e sobe; o pico é \(@um@\) V e assenta em 2 V (o necessário para 1 rad/s com ganho DC 0,5). Polos mais perto de 0 dariam resposta mais rápida, mas com tensão maior e mais sensível a ruído.", um=f(umax, 2))
Q[-1]['fig']['cap'] = "Sem sobressinal e com erro nulo em regime (o integrador garante). A tensão sobe aos poucos e assenta em 2 V, o necessário para 1 rad/s (ganho DC do motor = 0,5)."

pth = os.path.join(here, 'p2.json')
cur = [q for q in json.load(open(pth)) if not q['id'].startswith('Q6')]
json.dump(cur + Q, open(pth, 'w'), ensure_ascii=False)
sp = os.path.join(here, 'src.json'); src = json.load(open(sp))
for i in range(1, 5):
    src[f'Q6{i}'] = {"k": "L", "t": f"Prova antiga P2 (enviada em foto), questão {i}"}
src['Q64'] = {"k": "A", "t": "Prova antiga P2 (enviada em foto), questão 4 (T e polos escolhidos aqui)"}
for k in ['EE1', 'EE2', 'RE1', 'RE2', 'OB1', 'IN1']:
    while 'igual à Prova antiga P2 (2024/2), ' in src[k]['t']:
        src[k]['t'] = src[k]['t'].replace('igual à Prova antiga P2 (2024/2), ', '')
json.dump(src, open(sp, 'w'), ensure_ascii=False, indent=0)
for q in Q: print(q['id'], [(x['lab'], round(float(x['v']), 4) if not x.get('mc') else x['v']) for x in q['parts']])
print('Kp', Kp, 'umax', umax, 'zd', zd)
