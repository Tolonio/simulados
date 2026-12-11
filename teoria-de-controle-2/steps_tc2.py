"""Resolução detalhada (o que fazer, por quê e as contas) para Teoria de Controle II. Roda depois dos geradores."""
import json, math, os, sys
import numpy as np, scipy.linalg as la
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'shared'))
from qhelp import f, T
e = math.exp
S, CHK, I = {}, {}, {}
P = lambda s: r"\(\textit{Por quê?}\) " + s   # marca de explicação

# ---------------- TZ1 ----------------
S['TZ1'] = [
 r"\(\textbf{Ideia:}\) a tabela da transformada z tem pares do tipo \(\dfrac{z}{z - a} \leftrightarrow a^k\). Então o objetivo é escrever X(z) como soma de termos \(\dfrac{c\,z}{z - a}\).",
 P(r"divide-se X(z) por z antes das frações parciais: assim cada fração vira \(\dfrac{c}{z - a}\) e, ao multiplicar de volta por z, aparece o \(\dfrac{cz}{z - a}\) da tabela."),
 r"\(\dfrac{X(z)}{z} = \dfrac{4}{(z - 1)(z - 0{,}6)} = \dfrac{c_1}{z - 1} + \dfrac{c_2}{z - 0{,}6}\)",
 r"Resíduos (tampe o fator e substitua o polo): \(c_1 = \left.\dfrac{4}{z - 0{,}6}\right|_{z=1} = \dfrac{4}{0{,}4} = 10\); \(c_2 = \left.\dfrac{4}{z - 1}\right|_{z=0{,}6} = \dfrac{4}{-0{,}4} = -10\)",
 r"\(X(z) = \dfrac{10z}{z - 1} - \dfrac{10z}{z - 0{,}6}\) → pela tabela: \(x(k) = 10\cdot1^k - 10\cdot0{,}6^k = 10\,(1 - 0{,}6^k)\)",
 r"(a) \(x(1) = 10(1 - 0{,}6) = \mathbf{4}\); (b) \(x(2) = 10(1 - 0{,}36) = \mathbf{6{,}4}\); (c) \(x(3) = 10(1 - 0{,}216) = \mathbf{7{,}84}\)",
 r"(d) Teorema do valor final: \(x(\infty) = \lim_{z\to1}(z - 1)X(z) = \left.\dfrac{4z}{z - 0{,}6}\right|_{z=1} = \dfrac{4}{0{,}4} = \mathbf{10}\) (confere com \(10(1 - 0{,}6^\infty) = 10\))",
 P(r"o valor final só pode ser usado porque o outro polo (0,6) está dentro do círculo unitário; se houvesse polo fora, x(k) divergiria.")]
I['TZ1'] = "Polo em z = 1 vira um degrau (a parte que fica) e polo em 0,6 vira 0,6ᵏ, uma exponencial que morre. Confira sempre x(0): aqui 10(1 − 1) = 0, igual ao lim X(z) com z → ∞ (teorema do valor inicial)."
CHK['TZ1'] = [4, 6.4, 7.84, 10]

# ---------------- TZ2 ----------------
S['TZ2'] = [
 r"Amostrar = olhar o sinal só em t = kT: \(x(k) = e^{-2kT} = \left(e^{-2T}\right)^k\)",
 P(r"isso é uma sequência geométrica \(a^k\), cuja transformada é \(\dfrac{z}{z - a}\). Então o polo é a própria base a."),
 T(r"(a) \(a = e^{-2\cdot0{,}1} = e^{-0{,}2} = \mathbf{@a@}\) → \(X(z) = \dfrac{z}{z - @a@}\)", a=f(e(-0.2), 4)),
 T(r"(b) \(x(3) = a^3 = e^{-0{,}6} = \mathbf{@b@}\) (o mesmo que \(x(t)\) em t = 0,3 s)", b=f(e(-0.6), 4)),
 r"Regra geral: um polo contínuo em \(s = p\) vira polo discreto em \(z = e^{pT}\)"]
I['TZ2'] = r"É a relação fundamental \(z = e^{sT}\): o polo contínuo em −2 vira \(e^{-2T}\). Quanto menor T, mais perto de 1 ficam os polos (amostras muito próximas mudam pouco de uma para a outra)."
CHK['TZ2'] = [e(-0.2), e(-0.6)]

# ---------------- ZH1 ----------------
a = e(-0.5); b = 1 - a
S['ZH1'] = [
 r"\(\textbf{Fórmula do ZOH:}\) \(G(z) = (1 - z^{-1})\,\mathcal Z\left\{\dfrac{G_p(s)}{s}\right\}\)",
 P(r"o segurador mantém u constante durante T. Um degrau que liga e um que desliga T depois: o \(1/s\) é o degrau, e o \((1 - z^{-1})\) é 'liga agora, desliga uma amostra depois'."),
 r"Frações parciais: \(\dfrac{G_p}{s} = \dfrac{1}{s(s + 1)} = \dfrac1s - \dfrac{1}{s + 1}\)",
 r"Tabela: \(\mathcal Z\left\{\dfrac1s\right\} = \dfrac{z}{z - 1}\), \(\mathcal Z\left\{\dfrac{1}{s + 1}\right\} = \dfrac{z}{z - e^{-T}}\)",
 T(r"\(G(z) = \dfrac{z - 1}{z}\left[\dfrac{z}{z - 1} - \dfrac{z}{z - e^{-T}}\right] = 1 - \dfrac{z - 1}{z - e^{-T}} = \dfrac{1 - e^{-T}}{z - e^{-T}}\); com T = 0,5: \(e^{-0{,}5} = @a@\)", a=f(a, 4)),
 T(r"(a) polo \(= \mathbf{@a@}\); (b) numerador \(= 1 - @a@ = \mathbf{@b@}\) → \(G(z) = \dfrac{@b@}{z - @a@}\)", a=f(a, 4), b=f(b, 4)),
 T(r"Malha fechada com \(K_p\): \(\dfrac{K_pG}{1 + K_pG} = \dfrac{@b@K_p}{z - @a@ + @b@K_p}\) → polo em \(z = @a@ - @b@K_p\)", a=f(a, 4), b=f(b, 4)),
 P(r"estável no discreto = polo dentro do círculo unitário, \(-1 < z < 1\). Aumentando \(K_p\) o polo anda para a esquerda e sai em z = −1."),
 T(r"(c) \(@a@ - @b@K_p > -1\) → \(K_p < \dfrac{1 + @a@}{@b@} = \dfrac{@s@}{@b@} = \mathbf{@k@}\)", a=f(a, 4), b=f(b, 4), s=f(1+a, 4), k=f((1+a)/b, 3)),
 r"(d) Constante de posição: \(K_{pos} = \lim_{z\to1}K_pG(z) = 2\cdot\dfrac{b}{1 - a} = 2\cdot1 = 2\) → \(e(\infty) = \dfrac{1}{1 + K_{pos}} = \dfrac13 = \mathbf{0{,}333}\)",
 P(r"G(1) = 1 porque o ganho DC do ZOH é o mesmo da planta contínua (\(G_p(0) = 1\)). O controle P sozinho sempre deixa erro ao degrau nessa planta (não há integrador).")]
I['ZH1'] = "No contínuo, um controlador P numa planta de 1ª ordem nunca instabiliza. No digital, o segurador age como um atraso de meio período, e isso cria um ganho máximo: o polo de malha fechada sai pelo lado negativo do círculo (oscila trocando de sinal a cada amostra)."
CHK['ZH1'] = [a, b, (1+a)/b, 1/3]

# ---------------- ZH2 ----------------
b1, b0 = e(-1), 1 - 2*e(-1); K = (1 - e(-1))/b0
S['ZH2'] = [
 r"Mesmo roteiro do ZOH: \(G(z) = (1 - z^{-1})\mathcal Z\left\{\dfrac{1}{s^2(s + 1)}\right\}\), com \(\dfrac{1}{s^2(s + 1)} = \dfrac{1}{s^2} - \dfrac1s + \dfrac{1}{s + 1}\)",
 r"Tabela (T = 1): \(\dfrac{z}{(z - 1)^2} - \dfrac{z}{z - 1} + \dfrac{z}{z - e^{-1}}\). Multiplicando por \(\dfrac{z - 1}{z}\) e juntando sobre \((z - 1)(z - e^{-1})\):",
 T(r"(a) \(b_1 = e^{-1} = \mathbf{@a@}\); (b) \(b_0 = 1 - 2e^{-1} = 1 - 0{,}7358 = \mathbf{@b@}\)", a=f(b1, 4), b=f(b0, 4)),
 T(r"Equação característica \(1 + KG = 0\): \((z - 1)(z - 0{,}3679) + K(@a@z + @b@) = 0\) → \(z^2 + (@a@K - 1{,}3679)z + (0{,}3679 + @b@K) = 0\)", a=f(b1, 4), b=f(b0, 4)),
 r"\(\textbf{Jury para 2ª ordem}\) (\(z^2 + a_1z + a_0\)): estável ⟺ \(P(1) > 0\), \(P(-1) > 0\) e \(|a_0| < 1\)",
 P(r"são as três condições que garantem as duas raízes dentro do círculo. \(a_0\) é o produto das raízes: se for maior que 1, pelo menos uma tem módulo maior que 1."),
 T(r"\(P(1) = 1 + @a@K - 1{,}3679 + 0{,}3679 + @b@K = 0{,}632K > 0\) ✓ para K > 0", a=f(b1, 4), b=f(b0, 4)),
 T(r"(c) \(|a_0| < 1\): \(0{,}3679 + @b@K < 1\) → \(K < \dfrac{0{,}6321}{@b@} = \mathbf{@k@}\)", b=f(b0, 4), k=f(K, 3)),
 r"\(P(-1) = 1 - (0{,}3679K - 1{,}3679) + 0{,}3679 + 0{,}2642K > 0\) só falha com K ≈ 26,4: a condição que manda é \(|a_0| < 1\)"]
I['ZH2'] = "Em 2ª ordem discreta, |a₀| < 1 quer dizer 'produto dos polos menor que 1': os polos complexos saem pelo círculo unitário. É o equivalente do K crítico de Routh no contínuo."
CHK['ZH2'] = [b1, b0, K]

# ---------------- MZ1 ----------------
S['MZ1'] = [
 r"\(\textbf{Mapeamento:}\) \(z = e^{sT}\). Com \(s = \sigma + j\omega\): \(z = e^{\sigma T}\cdot e^{j\omega T}\)",
 P(r"a parte real de s vira o módulo de z (\(|z| = e^{\sigma T}\)) e a parte imaginária vira o ângulo (\(\angle z = \omega T\) em radianos)."),
 T(r"(a) \(|z| = e^{-1\cdot1} = \mathbf{@a@}\)", a=f(e(-1), 4)),
 T(r"(b) \(\angle z = 0{,}5\cdot1 = 0{,}5\) rad \(= 0{,}5\cdot\dfrac{180}{\pi} = \mathbf{@b@°}\)", b=f(math.degrees(0.5), 2)),
 r"(c) Na reta \(\sigma = -1\), todos os pontos têm \(|z| = e^{-1}\) e só o ângulo muda → \(\mathbf{círculo\ de\ raio\ 0{,}368}\) centrado na origem"]
I['MZ1'] = "Semiplano esquerdo → interior do círculo unitário; eixo jω → o próprio círculo. σ fixo (mesmo tempo de acomodação) → círculo; ω fixo → raio; ζ fixo → espiral logarítmica."
CHK['MZ1'] = [e(-1), math.degrees(0.5)]

# ---------------- MZ2 ----------------
wd = 2*math.sqrt(1 - 0.25); mod = e(-1*0.2); ang = wd*0.2
S['MZ2'] = [
 T(r"Polos contínuos desejados: \(s = -\zeta\omega_n \pm j\omega_n\sqrt{1 - \zeta^2} = -0{,}5\cdot2 \pm j2\sqrt{0{,}75} = -1 \pm j@w@\)", w=f(wd, 3)),
 r"Leva para o plano z com \(z = e^{sT}\): módulo \(e^{\sigma T}\), ângulo \(\omega_dT\)",
 T(r"(a) \(|z| = e^{-1\cdot0{,}2} = \mathbf{@m@}\); ângulo \(= @w@\cdot0{,}2 = @g@\) rad", m=f(mod, 4), w=f(wd, 3), g=f(ang, 4)),
 T(r"(b) \(\mathrm{Re} = |z|\cos\theta = @m@\cdot\cos(@g@) = @m@\cdot@c@ = \mathbf{@r@}\)", m=f(mod, 4), g=f(ang, 4), c=f(math.cos(ang), 4), r=f(mod*math.cos(ang), 4)),
 T(r"(c) \(\mathrm{Im} = |z|\sin\theta = @m@\cdot@s@ = \mathbf{@i@}\)", m=f(mod, 4), s=f(math.sin(ang), 4), i=f(mod*math.sin(ang), 4)),
 P(r"o projeto digital é igual ao contínuo, só que o 'alvo' (polo desejado) é transportado para o plano z antes de comparar com a equação característica.")]
I['MZ2'] = "Os polos desejados em z = 0,770 ± j0,278 viram o polinômio (z − z₁)(z − z₂) = z² − 1,540z + 0,670, que é o que se iguala à equação característica no LGR ou na alocação de polos."
CHK['MZ2'] = [mod, mod*math.cos(ang), mod*math.sin(ang)]

# ---------------- PD1 ----------------
S['PD1'] = [
 r"Euler para trás: troca-se \(s\) por \(\dfrac{1 - z^{-1}}{T}\) (derivada ≈ diferença entre a amostra atual e a anterior, dividida por T)",
 r"\(C(z) = K_p\left[1 + \dfrac{1}{T_i\,\frac{1 - z^{-1}}{T}}\right] = K_p\left[1 + \dfrac{T}{T_i(1 - z^{-1})}\right]\)",
 r"Multiplica tudo por \((1 - z^{-1})\): \((1 - z^{-1})U = K_p\left[(1 - z^{-1}) + \dfrac{T}{T_i}\right]E = K_p\left[\left(1 + \dfrac{T}{T_i}\right) - z^{-1}\right]E\)",
 P(r"\(z^{-1}\) significa 'uma amostra atrás'. Então \((1 - z^{-1})U\) vira \(u(k) - u(k-1)\) e \(z^{-1}E\) vira \(e(k-1)\)."),
 r"\(u(k) = u(k-1) + K_p\left(1 + \dfrac{T}{T_i}\right)e(k) - K_p\,e(k-1)\)",
 r"(a) \(q_0 = 2\left(1 + \dfrac{0{,}1}{0{,}5}\right) = 2\cdot1{,}2 = \mathbf{2{,}4}\); (b) \(q_1 = -K_p = \mathbf{-2}\)",
 r"No código: u = u_ant + 2,4·e − 2·e_ant; depois u_ant = u e e_ant = e"]
I['PD1'] = "É exatamente a lei que roda dentro de um microcontrolador: uma equação de diferenças com memória do valor anterior. T pequeno em relação à dinâmica (aqui T/Tᵢ = 0,2) mantém o comportamento parecido com o PI contínuo."
CHK['PD1'] = [2.4, -2]

# ---------------- PD2 ----------------
S['PD2'] = [
 r"Malha fechada desejada \(T(z) = \dfrac{DG}{1 + DG} = z^{-1}\). Isolando D: \(DG(1 - T) = T\) → \(D = \dfrac{1}{G}\cdot\dfrac{T}{1 - T}\)",
 r"\(\dfrac{T}{1 - T} = \dfrac{z^{-1}}{1 - z^{-1}} = \dfrac{1}{z - 1}\) (multiplique em cima e embaixo por z)",
 r"\(\dfrac1G = \dfrac{z - 0{,}5}{0{,}5} = 2(z - 0{,}5)\) → \(D(z) = 2\,\dfrac{z - 0{,}5}{z - 1}\)",
 r"(a) \(K = \mathbf{2}\); (b) \(a = \mathbf{0{,}5}\)",
 P(r"o zero em 0,5 cancela o polo da planta, e o polo em z = 1 é um integrador (erro nulo ao degrau). Só dá para cancelar porque o polo da planta está dentro do círculo.")]
I['PD2'] = "Dead-beat zera o erro em um número finito de amostras: algo impossível no contínuo. O preço é sinal de controle grande e sensibilidade a erro de modelo (o cancelamento só é perfeito se o polo for exatamente 0,5)."
CHK['PD2'] = [2, 0.5]

# ---------------- EE1 ----------------
S['EE1'] = [
 r"Isole a derivada: \(\dfrac{dh}{dt} = -\dfrac{1}{RC}h + \dfrac1Cq_i\) → é \(\dot x = Ax + Bu\) com x = h e u = q_i",
 r"(a) \(A = -\dfrac{1}{RC} = -\dfrac{1}{2\cdot0{,}5} = \mathbf{-1}\); (b) \(B = \dfrac1C = \dfrac{1}{0{,}5} = \mathbf{2}\); saída y = h → C = 1, D = 0",
 r"\(\textbf{Discretização ZOH:}\) \(G = e^{AT}\), \(H = \left(\displaystyle\int_0^T e^{A\lambda}d\lambda\right)B\)",
 P(r"com u constante durante T, a solução exata de \(\dot x = Ax + Bu\) de kT até (k+1)T é \(x(k+1) = e^{AT}x(k) + \int_0^Te^{A\lambda}d\lambda\,Bu(k)\)."),
 T(r"(c) \(G = e^{-1\cdot1} = \mathbf{@g@}\)", g=f(e(-1), 4)),
 T(r"(d) \(\displaystyle\int_0^1 e^{-\lambda}d\lambda = \left[-e^{-\lambda}\right]_0^1 = 1 - e^{-1} = 0{,}6321\) → \(H = 0{,}6321\cdot2 = \mathbf{@h@}\)", h=f(2*(1 - e(-1)), 4)),
 r"Cuidado com o sinal: com A = −1 fica \(e^{-T} = 0{,}3679\), não \(e^{+1} = 2{,}7183\). G > 1 seria um tanque instável, o que não faz sentido físico.",
 T(r"Conferência: em regime \(h = Gh + Hq\) → \(\dfrac{h}{q} = \dfrac{H}{1 - G} = \dfrac{@h@}{@d@} = 2 = R\) ✓ (mesmo ganho do modelo contínuo)", h=f(2*(1 - e(-1)), 4), d=f(1 - e(-1), 4))]
I['EE1'] = "G é quanto do nível 'sobra' de uma amostra para a outra sem entrada (0,37: o tanque esvazia); H é quanto nível a vazão constante durante um período acrescenta."
CHK['EE1'] = [-1, 2, e(-1), 2*(1 - e(-1))]

# ---------------- EE2 ----------------
A = np.array([[0, 1], [-3, -4.]]); G = la.expm(A); x0 = np.array([1, 1.]); x1 = G @ x0; x2 = G @ x1; x3 = G @ x2
e1, e3 = e(-1), e(-3)
S['EE2'] = [
 r"\(\textbf{Objetivo:}\) achar \(G = e^{AT}\) e depois iterar \(x(k+1) = Gx(k)\) (não há entrada), com \(y = x_1\).",
 r"\(\textbf{Passo 1}\) — \(e^{At} = \mathcal L^{-1}\{(sI - A)^{-1}\}\). Monte \(sI - A = \begin{bmatrix}s & -1\\3 & s + 4\end{bmatrix}\)",
 r"Inversa 2×2: troca a diagonal, muda o sinal da outra e divide pelo determinante. \(\det = s(s + 4) + 3 = s^2 + 4s + 3 = (s + 1)(s + 3)\)",
 r"\((sI - A)^{-1} = \dfrac{1}{(s + 1)(s + 3)}\begin{bmatrix}s + 4 & 1\\-3 & s\end{bmatrix}\)",
 r"\(\textbf{Passo 2}\) — frações parciais em cada elemento (polos −1 e −3):",
 r"\(\dfrac{s + 4}{(s+1)(s+3)} = \dfrac{3/2}{s + 1} - \dfrac{1/2}{s + 3}\) → \(\dfrac{3e^{-t} - e^{-3t}}{2}\);  \(\dfrac{1}{(s+1)(s+3)} = \dfrac{1/2}{s + 1} - \dfrac{1/2}{s + 3}\) → \(\dfrac{e^{-t} - e^{-3t}}{2}\)",
 r"\(\dfrac{-3}{(s+1)(s+3)}\) → \(\dfrac{-3e^{-t} + 3e^{-3t}}{2}\);  \(\dfrac{s}{(s+1)(s+3)} = \dfrac{-1/2}{s + 1} + \dfrac{3/2}{s + 3}\) → \(\dfrac{-e^{-t} + 3e^{-3t}}{2}\)",
 P(r"cada resíduo sai tampando o fator: por exemplo, para \(\frac{s + 4}{(s+1)(s+3)}\) em s = −1: \(\frac{-1 + 4}{-1 + 3} = \frac32\)."),
 T(r"\(\textbf{Passo 3}\) — substitua T = 1: \(e^{-1} = @a@\), \(e^{-3} = @b@\)", a=f(e1, 4), b=f(e3, 4)),
 T(r"(a) \(g_{11} = \dfrac{3\cdot@a@ - @b@}{2} = \dfrac{@n@}{2} = \mathbf{@g@}\)", a=f(e1, 4), b=f(e3, 4), n=f(3*e1 - e3, 4), g=f(G[0, 0], 4)),
 T(r"(b) \(g_{12} = \dfrac{@a@ - @b@}{2} = \mathbf{@g@}\); \(g_{21} = \dfrac{-3\cdot@a@ + 3\cdot@b@}{2} = @c@\); \(g_{22} = \dfrac{-@a@ + 3\cdot@b@}{2} = @d@\)", a=f(e1, 4), b=f(e3, 4), g=f(G[0, 1], 4), c=f(G[1, 0], 4), d=f(G[1, 1], 4)),
 T(r"\(\textbf{Passo 4}\) — iterar. \(x(1) = Gx(0) = \begin{bmatrix}@a@ + @b@\\@c@ + (@d@)\end{bmatrix} = \begin{bmatrix}@x1@\\@x2@\end{bmatrix}\)", a=f(G[0, 0], 4), b=f(G[0, 1], 4), c=f(G[1, 0], 4), d=f(G[1, 1], 4), x1=f(x1[0], 4), x2=f(x1[1], 4)),
 T(r"(c) \(y(1) = x_1(1) = \mathbf{@y@}\)", y=f(x1[0], 4)),
 T(r"\(x(2) = Gx(1)\): \(x_1(2) = @a@\cdot@p@ + @b@\cdot(@q@) = \mathbf{@y@}\) → (d) \(y(2) = \mathbf{@y@}\); \(x_2(2) = @z@\)", a=f(G[0, 0], 4), b=f(G[0, 1], 4), p=f(x1[0], 4), q=f(x1[1], 4), y=f(x2[0], 4), z=f(x2[1], 4)),
 T(r"(e) \(y(3) = @a@\cdot@p@ + @b@\cdot(@q@) = \mathbf{@y@}\)", a=f(G[0, 0], 4), b=f(G[0, 1], 4), p=f(x2[0], 4), q=f(x2[1], 4), y=f(x3[0], 4)),
 T(r"Atalho para conferir: a solução contínua é \(y(t) = 2e^{-t} - e^{-3t}\) (para x(0) = (1, 1)), e \(y(1) = 2\cdot@a@ - @b@ = @y@\) ✓", a=f(e1, 4), b=f(e3, 4), y=f(2*e1 - e3, 4))]
I['EE2'] = r"O sistema é homogêneo (sem entrada): a saída só decai a partir da condição inicial. Os autovalores de G são \(e^{-1}\) e \(e^{-3}\) (os polos −1 e −3 levados por \(z = e^{sT}\)), ambos dentro do círculo unitário."
CHK['EE2'] = [G[0, 0], G[0, 1], x1[0], x2[0], x3[0]]

# ---------------- RE1 ----------------
S['RE1'] = [
 r"Com \(u = -Kx\): \(x(k+1) = (G - HK)x(k)\). Os polos de malha fechada são as raízes de \(\det(zI - G + HK) = 0\)",
 r"\(HK = \begin{bmatrix}0\\1\end{bmatrix}[k_1\ \ k_2] = \begin{bmatrix}0 & 0\\k_1 & k_2\end{bmatrix}\) → \(G - HK = \begin{bmatrix}0 & 1\\0{,}2 - k_1 & 0{,}3 - k_2\end{bmatrix}\)",
 P(r"H só tem 1 na segunda linha, então K só mexe na última linha de G. Isso acontece porque G já está na forma canônica controlável."),
 r"\(\det\begin{bmatrix}z & -1\\-(0{,}2 - k_1) & z - (0{,}3 - k_2)\end{bmatrix} = z^2 - (0{,}3 - k_2)z - (0{,}2 - k_1)\)",
 r"Desejado: polos em 0 e 0 → \((z - 0)^2 = z^2\). Comparando coeficientes: \(0{,}3 - k_2 = 0\) e \(0{,}2 - k_1 = 0\)",
 r"(a) \(k_1 = \mathbf{0{,}2}\); (b) \(k_2 = \mathbf{0{,}3}\)",
 r"Confira: \(G - HK = \begin{bmatrix}0 & 1\\0 & 0\end{bmatrix}\) e \((G - HK)^2 = 0\): qualquer estado inicial zera em 2 amostras"]
I['RE1'] = "Polos em z = 0 são o 'mais rápido possível' no discreto (\\(z = e^{sT}\\) com s → −∞). Como são reais, não há oscilação (sem sobressinal). Na forma canônica controlável, K é só a última linha de G."
CHK['RE1'] = [0.2, 0.3]

# ---------------- RE2 ----------------
S['RE2'] = [
 r"\(GH = \begin{bmatrix}0 & 1\\0{,}2 & 0{,}3\end{bmatrix}\begin{bmatrix}0\\1\end{bmatrix} = \begin{bmatrix}1\\0{,}3\end{bmatrix}\) → (a) \([H\ \ GH] = \begin{bmatrix}0 & 1\\1 & 0{,}3\end{bmatrix}\), det \(= 0\cdot0{,}3 - 1\cdot1 = \mathbf{-1}\)",
 P(r"det ≠ 0 ⟺ posto completo ⟺ controlável: a entrada consegue levar o estado a qualquer ponto em n passos (e dá para alocar os polos onde quiser)."),
 r"\(CG = [1\ \ 0]\begin{bmatrix}0 & 1\\0{,}2 & 0{,}3\end{bmatrix} = [0\ \ 1]\) → (b) \(\begin{bmatrix}C\\CG\end{bmatrix} = \begin{bmatrix}1 & 0\\0 & 1\end{bmatrix}\), det \(= \mathbf{1}\): observável",
 r"(c) A lei \(u = -k_1x_1 - k_2x_2\) precisa dos dois estados, mas \(C = [1\ \ 0]\): o sensor só mede \(x_1\)",
 r"Conclusão: \(\mathbf{não\ dá\ direto}\); é preciso estimar \(x_2\) com um observador (possível porque o sistema é observável) e usar \(u = -K\hat x\)"]
I['RE2'] = "Controlabilidade diz se dá para levar os estados aonde quiser; observabilidade diz se dá para descobrir os estados a partir da saída. A pergunta 'é possível na prática?' se responde olhando C, não as matrizes de teste."
CHK['RE2'] = [-1, 1]

# ---------------- OB1 ----------------
S['OB1'] = [
 r"Erro de estimação \(\tilde x = x - \hat x\): subtraindo as equações, \(\tilde x(k+1) = (G - K_eC)\tilde x(k)\)",
 P(r"o erro não depende de u; ele morre se os autovalores de \(G - K_eC\) estiverem dentro do círculo. Por isso se escolhem os polos do observador."),
 r"\(K_eC = \begin{bmatrix}k_{e1}\\k_{e2}\end{bmatrix}[1\ \ 0] = \begin{bmatrix}k_{e1} & 0\\k_{e2} & 0\end{bmatrix}\) → \(G - K_eC = \begin{bmatrix}-k_{e1} & 1\\0{,}2 - k_{e2} & 0{,}3\end{bmatrix}\)",
 r"\(\det(zI - G + K_eC) = (z + k_{e1})(z - 0{,}3) - (0{,}2 - k_{e2}) = z^2 + (k_{e1} - 0{,}3)z - 0{,}3k_{e1} - 0{,}2 + k_{e2}\)",
 r"Desejado \(z^2\) (dois polos em 0): coeficiente de z: \(k_{e1} - 0{,}3 = 0\) → (a) \(k_{e1} = \mathbf{0{,}3}\)",
 r"Termo independente: \(-0{,}3\cdot0{,}3 - 0{,}2 + k_{e2} = 0\) → \(-0{,}09 - 0{,}2 + k_{e2} = 0\) → (b) \(k_{e2} = \mathbf{0{,}29}\)",
 r"Por que polos em 0? O observador deve ser mais rápido que o regulador (ou pelo menos tão rápido): o erro de estimação some em 2 amostras. Na prática, polos muito rápidos amplificam o ruído do sensor."]
I['OB1'] = "Princípio da separação: os polos do regulador (G − HK) e do observador (G − KₑC) podem ser escolhidos independentemente. A malha completa tem os dois conjuntos de polos."
CHK['OB1'] = [0.3, 0.29]

# ---------------- RE3 ----------------
S['RE3'] = [
 r"Mesmo polinômio da questão do dead-beat: \(z^2 - (0{,}3 - k_2)z - (0{,}2 - k_1)\)",
 r"Desejado: \((z - 0{,}5 - j0{,}5)(z - 0{,}5 + j0{,}5) = (z - 0{,}5)^2 + 0{,}5^2 = z^2 - z + 0{,}5\)",
 P(r"par conjugado \(a \pm jb\) dá sempre \(z^2 - 2az + (a^2 + b^2)\): soma das raízes no coeficiente de z (com sinal trocado) e produto no termo independente."),
 r"Coeficiente de z: \(-(0{,}3 - k_2) = -1\) → \(0{,}3 - k_2 = 1\) → (b) \(k_2 = \mathbf{-0{,}7}\)",
 r"Termo independente: \(-(0{,}2 - k_1) = 0{,}5\) → \(k_1 - 0{,}2 = 0{,}5\) → (a) \(k_1 = \mathbf{0{,}7}\)"]
I['RE3'] = "Polos complexos em z dão resposta oscilatória amortecida: |z| = 0,707 diz quanto decai por amostra e o ângulo de 45° diz a frequência (360/45 = 8 amostras por ciclo)."
CHK['RE3'] = [0.7, -0.7]

# ---------------- IN1 ----------------
Gt, Ht = e(-1), 2*(1 - e(-1)); Kx = (1 + Gt)/Ht; Ki = 1/Ht
S['IN1'] = [
 r"Estado aumentado \([x;\ v]\). Com \(u = -Kx + K_iv\): \(x(k+1) = (G - HK)x + HK_iv\) e \(v(k+1) = v - Cx + r\)",
 r"Matriz de malha fechada: \(\begin{bmatrix}G - HK & HK_i\\-C & 1\end{bmatrix}\)",
 r"\(\det\begin{bmatrix}z - G + HK & -HK_i\\C & z - 1\end{bmatrix} = (z - G + HK)(z - 1) + HK_iC\)",
 r"Expandindo (C = 1): \(z^2 + (HK - G - 1)z + (G - HK + HK_i)\)",
 r"Desejado dead-beat: \(z^2\) → os dois coeficientes têm que ser zero",
 T(r"(a) \(HK - G - 1 = 0\) → \(K = \dfrac{1 + G}{H} = \dfrac{1 + @g@}{@h@} = \mathbf{@k@}\)", g=f(Gt, 4), h=f(Ht, 4), k=f(Kx, 4)),
 T(r"(b) \(G - HK + HK_i = 0\) → \(HK_i = HK - G = 1\) → \(K_i = \dfrac{1}{@h@} = \mathbf{@i@}\)", h=f(Ht, 4), i=f(Ki, 4)),
 P(r"em regime v para de mudar, e \(v(k+1) = v(k)\) obriga \(r - y = 0\): erro nulo mesmo com perturbação constante.")]
I['IN1'] = "O integrador é o mesmo truque do PI: um estado que acumula o erro e só fica parado quando o erro é zero. Por isso a questão fala em seguir degrau 'na presença de perturbações'."
CHK['IN1'] = [Kx, Ki]

# ---------------- Q52 / Q53 / Q54 / Q55 (P2 2025/1) ----------------
S['Q52'] = [
 r"\(GH = \begin{bmatrix}0 & 1\\-0{,}5 & -1{,}2\end{bmatrix}\begin{bmatrix}0\\1\end{bmatrix} = \begin{bmatrix}1\\-1{,}2\end{bmatrix}\) → \(M_c = \begin{bmatrix}0 & 1\\1 & -1{,}2\end{bmatrix}\)",
 r"(a) \(\det M_c = 0\cdot(-1{,}2) - 1\cdot1 = \mathbf{-1} \neq 0\): controlável, dá para pôr os polos onde quiser",
 r"\(G - HK = \begin{bmatrix}0 & 1\\-0{,}5 - k_1 & -1{,}2 - k_2\end{bmatrix}\) → \(\det(zI - G + HK) = z^2 + (1{,}2 + k_2)z + (0{,}5 + k_1)\)",
 r"Desejado: \((z - 0{,}5)(z - 0{,}6) = z^2 - 1{,}1z + 0{,}3\)",
 r"(b) termo independente: \(0{,}5 + k_1 = 0{,}3\) → \(k_1 = \mathbf{-0{,}2}\); (c) coeficiente de z: \(1{,}2 + k_2 = -1{,}1\) → \(k_2 = \mathbf{-2{,}3}\)",
 r"Confira: \(G - HK = \begin{bmatrix}0 & 1\\-0{,}3 & 1{,}1\end{bmatrix}\): traço 1,1 = 0,5 + 0,6 e det 0,3 = 0,5·0,6 ✓"]
CHK['Q52'] = [-1, -0.2, -2.3]
S['Q53'] = [
 r"Isole a derivada: \(\dfrac{d\theta}{dt} = -\dfrac{1}{R_{th}C_{th}}\theta + \dfrac{1}{C_{th}}u\)",
 r"(a) \(A = -\dfrac{1}{0{,}5\cdot10} = \mathbf{-0{,}2}\); (b) \(B = \dfrac{1}{10} = \mathbf{0{,}1}\); C = 1, D = 0",
 T(r"(c) \(G = e^{AT} = e^{-0{,}2\cdot2} = e^{-0{,}4} = \mathbf{@g@}\)", g=f(e(-0.4), 4)),
 T(r"(d) Escalar: \(H = \displaystyle\int_0^Te^{A\lambda}d\lambda\,B = \dfrac{e^{AT} - 1}{A}B = \dfrac{@g@ - 1}{-0{,}2}\cdot0{,}1 = \dfrac{@n@}{-0{,}2}\cdot0{,}1 = \mathbf{@h@}\)", g=f(e(-0.4), 4), n=f(e(-0.4) - 1, 4), h=f(0.5*(1 - e(-0.4)), 4)),
 T(r"Conferência: \(\dfrac{H}{1 - G} = \dfrac{@h@}{@d@} = 0{,}5 = R_{th}\) ✓", h=f(0.5*(1 - e(-0.4)), 4), d=f(1 - e(-0.4), 4))]
CHK['Q53'] = [-0.2, 0.1, e(-0.4), 0.5*(1 - e(-0.4))]
Gf, Hf = e(-0.4), 0.5*(1 - e(-0.4))
S['Q54'] = [
 r"Mesmo raciocínio do tanque: polinômio de malha fechada com integrador \(z^2 + (HK - G - 1)z + (G - HK + HK_i)\)",
 r"Desejado: \((z - 0{,}5)^2 = z^2 - z + 0{,}25\)",
 T(r"Coeficiente de z: \(HK - G - 1 = -1\) → \(HK = G\) → (a) \(K = \dfrac{G}{H} = \dfrac{@g@}{@h@} = \mathbf{@k@}\)", g=f(Gf, 4), h=f(Hf, 4), k=f(Gf/Hf, 3)),
 T(r"Termo independente: \(G - HK + HK_i = 0{,}25\); como \(HK = G\): \(HK_i = 0{,}25\) → (b) \(K_i = \dfrac{0{,}25}{@h@} = \mathbf{@i@}\)", h=f(Hf, 4), i=f(0.25/Hf, 3)),
 r"A prova deixa os polos livres: justifique (ex.: 0,5 dá resposta rápida sem ganho exagerado; dead-beat em z = 0 exigiria K ≈ 10)."]
CHK['Q54'] = [Gf/Hf, 0.25/Hf]
S['Q55'] = [
 r"\(CG = [1\ \ 0]G = [0\ \ 1]\) → (a) \(O = \begin{bmatrix}1 & 0\\0 & 1\end{bmatrix}\), \(\det = \mathbf{1}\): observável",
 r"\(G - K_eC = \begin{bmatrix}-k_{e1} & 1\\-0{,}5 - k_{e2} & -1{,}2\end{bmatrix}\)",
 r"\(\det(zI - G + K_eC) = (z + k_{e1})(z + 1{,}2) + (0{,}5 + k_{e2}) = z^2 + (k_{e1} + 1{,}2)z + 1{,}2k_{e1} + 0{,}5 + k_{e2}\)",
 r"Igual a \(z^2\): (b) \(k_{e1} + 1{,}2 = 0\) → \(k_{e1} = \mathbf{-1{,}2}\)",
 r"(c) \(1{,}2\cdot(-1{,}2) + 0{,}5 + k_{e2} = 0\) → \(-1{,}44 + 0{,}5 + k_{e2} = 0\) → \(k_{e2} = \mathbf{0{,}94}\)",
 r"Confere: \(G - K_eC = \begin{bmatrix}1{,}2 & 1\\-1{,}44 & -1{,}2\end{bmatrix}\): traço 0 e determinante \(-1{,}44 + 1{,}44 = 0\) → \(z^2\) ✓"]
CHK['Q55'] = [1, -1.2, 0.94]

for k in ['p1', 'p2']:
    p = os.path.join(here, k + '.json'); Q = json.load(open(p))
    for q in Q:
        if q['id'] in S:
            for part, v in zip(q['parts'], CHK.get(q['id'], [])):
                if 'mc' in part or v is None: continue
                assert abs(part['v'] - v) <= 1e-6*max(1, abs(v)), (q['id'], part['lab'], part['v'], v)
            q['steps'] = S[q['id']]
        if q['id'] in I: q['interp'] = I[q['id']]
    json.dump(Q, open(p, 'w'), ensure_ascii=False)
print('passos reescritos:', len(S))
