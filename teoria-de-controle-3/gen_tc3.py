"""CAT166 Teoria de Controle III (resposta em frequência e controle moderno). Respostas calculadas aqui."""
import json, math, sys, os
import numpy as np, scipy.linalg as la
from scipy.optimize import brentq
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))
from qhelp import f, T, mk
pi = math.pi; deg = math.degrees
db = lambda x: 20*math.log10(x)

def G_eval(num, den, w):
    s = 1j*w
    return np.polyval(num, s)/np.polyval(den, s)

def margins(num, den):
    mag = lambda w: abs(G_eval(num, den, w))
    ph = lambda w: np.unwrap([np.angle(G_eval(num, den, x)) for x in np.logspace(-3, math.log10(w), 400)])[-1]
    wc = brentq(lambda w: mag(w) - 1, 1e-3, 1e3)
    pm = 180 + deg(ph(wc))
    return wc, pm

# ============================== P1: resposta em frequência ==============================
P1, add = mk()

add(id="BD1", topic="bode", title="Forma de Bode e assíntotas",
    text=r"Para \(G(s) = \dfrac{100(s+2)}{s(s+10)(s+20)}\), escreva G na forma de Bode e determine (a) o ganho de Bode K, (b) as frequências de canto em ordem crescente (a primeira), (c) o valor assintótico do módulo em ω = 1 rad/s (dB) e (d) a inclinação final do módulo (dB/década).",
    hint=[r"Forma de Bode: cada fator vira \((1 + s/\omega_c)\); o que sobra na frente é K", r"Baixas frequências: \(K/(j\omega)\) → \(20\log K - 20\log\omega\)", r"Cada zero soma +20 dB/déc e cada polo −20 dB/déc depois do canto"],
    parts=[{"lab": "(a) K", "unit": "", "v": 1.0}, {"lab": "(b) 1º canto", "unit": "rad/s", "v": 2}, {"lab": "(c) |G| em ω=1", "unit": "dB", "v": 0.0, "tol": 0}, {"lab": "(d) inclinação final", "unit": "dB/déc", "v": -40}],
    steps=[r"\(G = \dfrac{100\cdot2\,(1 + s/2)}{10\cdot20\,s(1 + s/10)(1 + s/20)} = \dfrac{1\cdot(1 + s/2)}{s(1 + s/10)(1 + s/20)}\) → (a) \(K = \mathbf{1}\)",
           r"(b) Cantos: 2 (zero), 10 e 20 (polos) → primeiro em \(\mathbf{2\ rad/s}\)",
           r"(c) Antes de 2 rad/s só valem K e o integrador: \(20\log1 - 20\log1 = \mathbf{0\ dB}\)",
           r"(d) Inclinações: −20 até 2; 0 entre 2 e 10; −20 entre 10 e 20; \(\mathbf{-40\ dB/déc}\) depois"],
    interp="O diagrama assintótico é só somar retas: cada fator contribui com uma reta que 'dobra' na sua frequência de canto. A inclinação final é −20·(n − m) dB/déc.")

w = 100; tau = 0.1
add(id="BD2", topic="bode", title="Fator de 1ª ordem: canto, erro e fase",
    text=r"Para \(G(s) = \dfrac{1}{0{,}1s + 1}\), determine (a) a frequência de canto, (b) o módulo exato no canto (dB), (c) a fase no canto e, em ω = 100 rad/s, (d) o módulo exato (dB) e (e) a fase.",
    hint=[r"Canto: \(\omega_c = 1/\tau\)", r"\(|G| = \dfrac{1}{\sqrt{1 + (\omega\tau)^2}}\), \(\angle G = -\arctan(\omega\tau)\)", r"No canto o erro da assíntota é −3 dB"],
    parts=[{"lab": "(a) ω_c", "unit": "rad/s", "v": 10}, {"lab": "(b) |G| canto", "unit": "dB", "v": db(1/math.sqrt(2))}, {"lab": "(c) fase canto", "unit": "°", "v": -45},
           {"lab": "(d) |G| ω=100", "unit": "dB", "v": db(1/math.sqrt(1+(w*tau)**2))}, {"lab": "(e) fase ω=100", "unit": "°", "v": -deg(math.atan(w*tau))}],
    steps=[r"(a) \(\omega_c = 1/0{,}1 = \mathbf{10\ rad/s}\)", T(r"(b) \(20\log(1/\sqrt2) = \mathbf{@a@\ dB}\); (c) \(-\arctan1 = \mathbf{-45°}\)", a=f(db(1/math.sqrt(2)), 2)),
           T(r"(d) \(20\log(1/\sqrt{101}) = \mathbf{@b@\ dB}\) (assíntota: −20 dB); (e) \(-\arctan10 = \mathbf{@c@°}\)", b=f(db(1/math.sqrt(101)), 2), c=f(-deg(math.atan(10)), 2))],
    interp="Uma década acima do canto a assíntota já é quase exata (erro de 0,04 dB). A fase vai de 0° a −90° ao longo de duas décadas centradas no canto.")

wn, z = 10, 0.1
Mr = 1/(2*z*math.sqrt(1-z*z)); wr = wn*math.sqrt(1-2*z*z)
add(id="BD3", topic="bode", title="Pico de ressonância de 2ª ordem",
    text=r"Para \(G(s) = \dfrac{100}{s^2 + 2s + 100}\), determine (a) \(\zeta\), (b) a frequência de ressonância \(\omega_r\), (c) o pico de ressonância \(M_r\) (em dB) e (d) a fase em \(\omega = \omega_n\).",
    hint=[r"\(\omega_n^2 = 100\), \(2\zeta\omega_n = 2\)", r"\(\omega_r = \omega_n\sqrt{1 - 2\zeta^2}\)", r"\(M_r = \dfrac{1}{2\zeta\sqrt{1-\zeta^2}}\) (só existe para \(\zeta < 0{,}707\))", r"Em \(\omega_n\) a fase é sempre −90°"],
    parts=[{"lab": "(a) ζ", "unit": "", "v": z}, {"lab": "(b) ω_r", "unit": "rad/s", "v": wr}, {"lab": "(c) M_r", "unit": "dB", "v": db(Mr)}, {"lab": "(d) fase em ω_n", "unit": "°", "v": -90}],
    steps=[r"(a) \(\omega_n = 10\), \(\zeta = 2/20 = \mathbf{0{,}1}\)", T(r"(b) \(\omega_r = 10\sqrt{0{,}98} = \mathbf{@w@\ rad/s}\)", w=f(wr, 3)),
           T(r"(c) \(M_r = 1/(0{,}2\sqrt{0{,}99}) = @m@\) → \(\mathbf{@d@\ dB}\)", m=f(Mr, 3), d=f(db(Mr), 2)), r"(d) \(\mathbf{-90°}\)"],
    interp="ζ pequeno = pico alto no Bode = sobre-elevação grande no tempo. É a ponte entre o domínio da frequência e a resposta ao degrau.")

num, den = [10], np.polymul([1, 0], np.polymul([1, 1], [1, 5]))
w180 = math.sqrt(5); m180 = abs(G_eval(num, den, w180)); GM = db(1/m180)
wc, pm = margins(num, den)
add(id="MG1", topic="margens", title="Margem de ganho e margem de fase",
    text=r"Para \(G(s) = \dfrac{10}{s(s+1)(s+5)}\) (malha aberta, realimentação unitária), determine (a) a frequência de cruzamento de fase \(\omega_{180}\), (b) a margem de ganho em dB, (c) a frequência de cruzamento de ganho \(\omega_c\) e (d) a margem de fase.",
    hint=[r"\(\angle G(j\omega) = -90° - \arctan\omega - \arctan(\omega/5) = -180°\)", r"\(MG = -20\log|G(j\omega_{180})|\)", r"\(\omega_c\): \(|G(j\omega_c)| = 1\) (0 dB)", r"\(MF = 180° + \angle G(j\omega_c)\)"],
    parts=[{"lab": "(a) ω_180", "unit": "rad/s", "v": w180}, {"lab": "(b) MG", "unit": "dB", "v": GM}, {"lab": "(c) ω_c", "unit": "rad/s", "v": wc}, {"lab": "(d) MF", "unit": "°", "v": pm}],
    steps=[r"(a) \(\arctan\omega + \arctan(\omega/5) = 90°\) ⟺ \(\omega\cdot\omega/5 = 1\) → \(\omega_{180} = \sqrt5 = \mathbf{2{,}236}\)",
           T(r"(b) \(|G| = \dfrac{10}{\sqrt5\sqrt6\sqrt{30}} = \dfrac{10}{30}\) → \(MG = 20\log3 = \mathbf{@g@\ dB}\) (o ganho pode triplicar: K crítico = 30)", g=f(GM, 2)),
           T(r"(c) Resolvendo \(\dfrac{10}{\omega\sqrt{1+\omega^2}\sqrt{25+\omega^2}} = 1\): \(\omega_c = \mathbf{@w@\ rad/s}\)", w=f(wc, 3)),
           T(r"(d) \(MF = 180 - 90 - \arctan(@w@) - \arctan(@w@/5) = \mathbf{@p@°}\)", w=f(wc, 3), p=f(pm, 1))],
    interp="Margem de ganho = quanto o ganho pode subir até instabilizar; margem de fase = quanto atraso de fase extra cabe. Ambas positivas = estável (para sistema de fase mínima). Confere com Routh: K_crítico = 30.")

num2, den2 = [4], [1, 2, 0]
wc2, pm2 = margins(num2, den2)
add(id="MG2", topic="margens", title="Margem de fase e amortecimento",
    text=r"Para \(G(s) = \dfrac{4}{s(s+2)}\), determine (a) a frequência de cruzamento de ganho, (b) a margem de fase e (c) o \(\zeta\) da malha fechada. (d) Confira a regra prática MF ≈ 100ζ.",
    hint=[r"\(|G(j\omega)| = \dfrac{4}{\omega\sqrt{\omega^2 + 4}} = 1\) → equação biquadrada", r"\(MF = 90° - \arctan(\omega_c/2)\)", r"Malha fechada: \(s^2 + 2s + 4\)"],
    parts=[{"lab": "(a) ω_c", "unit": "rad/s", "v": wc2}, {"lab": "(b) MF", "unit": "°", "v": pm2}, {"lab": "(c) ζ", "unit": "", "v": 0.5}],
    steps=[T(r"(a) \(\omega^4 + 4\omega^2 - 16 = 0\) → \(\omega^2 = 2{,}472\) → \(\omega_c = \mathbf{@w@}\)", w=f(wc2, 3)),
           T(r"(b) \(MF = 90° - \arctan(@w@/2) = \mathbf{@p@°}\)", w=f(wc2, 3), p=f(pm2, 1)), r"(c) \(\omega_n = 2\), \(2\zeta\omega_n = 2\) → \(\zeta = \mathbf{0{,}5}\)",
           T(r"(d) \(100\zeta = 50\) ≈ @p@° ✓ (vale para ζ até ~0,6)", p=f(pm2, 1))],
    interp="A margem de fase é o 'termômetro' do amortecimento: MF baixa = polos de malha fechada pouco amortecidos = resposta oscilatória.")

add(id="NY1", topic="nyquist", title="Critério de Nyquist com polo instável",
    text=r"Para \(G(s) = \dfrac{K}{(s-1)(s+2)}\) com realimentação unitária: (a) quantos polos de malha aberta estão no semiplano direito (P)? (b) Para estabilidade, quantas voltas o diagrama de Nyquist deve dar em torno de −1 e em que sentido? (c) Qual o menor K estável?",
    hint=[r"\(Z = N + P\) (Z: polos de malha fechada no SPD; N: voltas horárias em torno de −1)", r"Estável ⟺ Z = 0 ⟺ N = −P", r"Confira pela equação característica \(s^2 + s - 2 + K = 0\)"],
    parts=[{"lab": "(a) P", "unit": "", "v": 1, "tol": 0}, {"lab": "(b) voltas", "mc": ["Nenhuma volta", "1 volta no sentido anti-horário", "1 volta no sentido horário", "2 voltas no sentido horário"], "v": 1}, {"lab": "(c) K mín", "unit": "", "v": 2}],
    steps=[r"(a) Polo em s = +1 → \(P = \mathbf{1}\)", r"(b) Z = 0 exige N = −1: \(\mathbf{uma\ volta\ anti\text{-}horária}\) em torno de −1",
           r"(c) \(G(0) = -K/2\): o diagrama só envolve −1 quando \(K/2 > 1\). Pela equação característica, \(-2 + K > 0 \Rightarrow K > \mathbf{2}\)"],
    interp="Com polo instável em malha aberta, 'não envolver −1' NÃO basta: é preciso envolver no sentido certo para cancelar o polo instável. Esse é o caso que o Bode sozinho não resolve.")

# avanço por frequência (estilo Ogata 7-26)
K = 10; numu, denu = [4*K], [1, 2, 0]
_, pmu = margins(numu, denu)
phim = 50 - pmu + 5
alpha = (1 - math.sin(math.radians(phim)))/(1 + math.sin(math.radians(phim)))
target = -20*math.log10(1/math.sqrt(alpha))
wm = brentq(lambda w: db(abs(G_eval(numu, denu, w))) - target, 0.1, 100)
Tl = 1/(math.sqrt(alpha)*wm); zc, pc = 1/Tl, 1/(alpha*Tl); Kc = K/alpha
numc = np.polymul([Kc*4], [1, zc]); denc = np.polymul([1, 2, 0], [1, pc])
_, pmc = margins(numc, denc)
add(id="CF1", topic="compfreq", title="Compensador de avanço pela resposta em frequência",
    text=r"Para \(G(s) = \dfrac{4}{s(s+2)}\), projete um avanço \(G_c = K_c\dfrac{s + 1/T}{s + 1/(\alpha T)}\) para \(K_v = 20\) e MF ≥ 50° (use 5° de folga). Determine (a) o ganho K que dá \(K_v = 20\), (b) a MF sem compensação (com esse ganho), (c) α, (d) a nova frequência de cruzamento \(\omega_m\) e (e) a MF final.",
    hint=[r"\(K_v = \lim sKG = 2K\)", r"\(\phi_m = MF_{desejada} - MF_{atual} + \text{folga}\); \(\sin\phi_m = \dfrac{1-\alpha}{1+\alpha}\)", r"\(\omega_m\): onde \(|KG| = -20\log(1/\sqrt\alpha)\) dB", r"\(1/T = \sqrt\alpha\,\omega_m\), \(K_c = K/\alpha\)"],
    parts=[{"lab": "(a) K", "unit": "", "v": K}, {"lab": "(b) MF atual", "unit": "°", "v": pmu, "tol": 0.04}, {"lab": "(c) α", "unit": "", "v": alpha, "tol": 0.04}, {"lab": "(d) ω_m", "unit": "rad/s", "v": wm, "tol": 0.04}, {"lab": "(e) MF final", "unit": "°", "v": pmc, "tol": 0.04}],
    steps=[r"(a) \(2K = 20 \Rightarrow K = \mathbf{10}\): \(KG = \dfrac{40}{s(s+2)}\)",
           T(r"(b) Cruzamento de ganho de 40/(s(s+2)) e \(MF = \mathbf{@p@°}\)", p=f(pmu, 1)),
           T(r"(c) \(\phi_m = 50 - @p@ + 5 = @f@°\) → \(\alpha = \dfrac{1 - \sin\phi_m}{1 + \sin\phi_m} = \mathbf{@a@}\)", p=f(pmu, 1), f=f(phim, 1), a=f(alpha, 3)),
           T(r"(d) \(-20\log(1/\sqrt\alpha) = @t@\) dB; \(|KG(j\omega)| = @t@\) dB em \(\omega_m = \mathbf{@w@\ rad/s}\)", t=f(target, 2), w=f(wm, 2)),
           T(r"\(1/T = @z@\), \(1/(\alpha T) = @pc@\), \(K_c = 10/\alpha = @k@\) → \(G_c = @k@\dfrac{s + @z@}{s + @pc@}\)", z=f(zc, 2), pc=f(pc, 2), k=f(Kc, 1)),
           T(r"(e) Conferindo numericamente: \(MF = \mathbf{@m@°}\). Ficou ~0,2° abaixo de 50°: a folga de 5° foi consumida pela subida de ω_c. Na prova, refaça com 6° a 7° de folga se precisar garantir o mínimo.", m=f(pmc, 1))],
    interp="O avanço coloca o máximo de fase φm exatamente na nova frequência de cruzamento, que sobe porque o compensador também dá ganho 1/√α ali. A folga de 5° compensa essa mudança de ω_c.")

num3, den3 = [5], np.polymul([1, 0], np.polymul([1, 1], [0.5, 1]))
ph_target = -180 + 40 + 12
wnew = brentq(lambda w: deg(-pi/2 - math.atan(w) - math.atan(0.5*w)) - ph_target, 0.05, 1.5)
mag_new = db(abs(G_eval(num3, den3, wnew))); beta = 10**(mag_new/20)
add(id="CF2", topic="compfreq", title="Compensador de atraso pela resposta em frequência",
    text=r"Para \(G(s) = \dfrac{1}{s(s+1)(0{,}5s+1)}\), quer-se \(K_v = 5\) e MF ≥ 40°. O método do atraso escolhe a nova frequência de cruzamento onde a fase de KG vale −180° + 40° + 12° (folga). Determine (a) K, (b) a nova \(\omega_c\), (c) o módulo de KG nessa frequência (dB) e (d) β.",
    hint=[r"\(K_v = \lim sKG = K\)", r"\(\angle G = -90° - \arctan\omega - \arctan(0{,}5\omega) = -128°\)", r"O atraso precisa reduzir o módulo nessa frequência a 0 dB: \(20\log\beta = |KG(j\omega_c)|_{dB}\)", r"Zero do atraso ≈ \(\omega_c/10\), polo = zero/β"],
    parts=[{"lab": "(a) K", "unit": "", "v": 5}, {"lab": "(b) ω_c", "unit": "rad/s", "v": wnew}, {"lab": "(c) |KG|", "unit": "dB", "v": mag_new}, {"lab": "(d) β", "unit": "", "v": beta, "tol": 0.03}],
    steps=[r"(a) \(K_v = K = \mathbf{5}\)", T(r"(b) Resolvendo \(\arctan\omega + \arctan(0{,}5\omega) = 38°\): \(\omega_c = \mathbf{@w@\ rad/s}\)", w=f(wnew, 3)),
           T(r"(c) \(|KG(j@w@)| = \mathbf{@m@\ dB}\)", w=f(wnew, 3), m=f(mag_new, 2)), T(r"(d) \(\beta = 10^{@m@/20} = \mathbf{@b@}\); zero em ≈ @z@, polo em ≈ @p@", m=f(mag_new, 2), b=f(beta, 2), z=f(wnew/10, 3), p=f(wnew/10/beta, 4))],
    interp="O atraso não 'dá' fase: ele abaixa o módulo nas frequências médias para que o cruzamento aconteça mais cedo, onde a fase da planta ainda é boa. Os 12° de folga cobrem o pouco de fase negativa que o próprio atraso adiciona.")

# ============================== P2: espaço de estados ==============================
P2, add = mk()

G0 = np.array([[2, 1.5], [1, 2.]]); L = G0*np.linalg.inv(G0).T
add(id="RG1", topic="mimo", title="Matriz RGA e emparelhamento",
    text=r"Um processo 2×2 tem ganhos estáticos \(G(0) = \begin{bmatrix}2 & 1{,}5\\1 & 2\end{bmatrix}\). Determine (a) \(\lambda_{11}\), (b) \(\lambda_{12}\) da matriz RGA e (c) o melhor emparelhamento entradas-saídas.",
    hint=[r"\(\Lambda = G(0) \otimes (G(0)^{-1})^T\) (produto elemento a elemento)", r"2×2: \(\lambda_{11} = \dfrac{1}{1 - \dfrac{g_{12}g_{21}}{g_{11}g_{22}}}\), linhas e colunas somam 1", r"Emparelhe onde λ for positivo e mais perto de 1"],
    parts=[{"lab": "(a) λ₁₁", "unit": "", "v": L[0, 0]}, {"lab": "(b) λ₁₂", "unit": "", "v": L[0, 1]}, {"lab": "(c) pares", "mc": ["u₁→y₁ e u₂→y₂ (diagonal)", "u₁→y₂ e u₂→y₁ (cruzado)", "Tanto faz", "Nenhum (sistema não controlável)"], "v": 0}],
    steps=[r"\(\dfrac{g_{12}g_{21}}{g_{11}g_{22}} = \dfrac{1{,}5\cdot1}{2\cdot2} = 0{,}375\)", T(r"(a) \(\lambda_{11} = 1/(1 - 0{,}375) = \mathbf{@a@}\)", a=f(L[0, 0], 3)),
           T(r"(b) \(\lambda_{12} = 1 - \lambda_{11} = \mathbf{@b@}\)", b=f(L[0, 1], 3)), r"(c) λ₁₁ = λ₂₂ = 1,6 > 0, λ₁₂ < 0 → \(\mathbf{emparelhamento\ diagonal}\)"],
    interp="λᵢⱼ compara o ganho de uᵢ→yⱼ com as outras malhas abertas e fechadas. λ ≈ 1: pouca interação; λ < 0: aquele par inverte o sinal quando as outras malhas fecham (perigoso). λ > 1 indica interação: as malhas vão 'brigar' um pouco.")

add(id="FC1", topic="canonicas", title="Formas canônicas controlável e observável",
    text=r"Para \(G(s) = \dfrac{s + 3}{s^2 + 3s + 2}\), na forma canônica controlável (\(\dot x = Ax + Bu\), \(B = [0\ \ 1]^T\)), determine (a) \(a_{21}\), (b) \(a_{22}\) e (c) a matriz C. Na forma canônica observável, determine (d) B.",
    hint=[r"Controlável: \(A = \begin{bmatrix}0 & 1\\-a_0 & -a_1\end{bmatrix}\), \(B = \begin{bmatrix}0\\1\end{bmatrix}\), \(C = [b_0\ \ b_1]\)", r"Observável = transposta: \(A_o = A_c^T\), \(B_o = C_c^T\), \(C_o = B_c^T\)", r"Denominador \(s^2 + a_1s + a_0\), numerador \(b_1s + b_0\)"],
    parts=[{"lab": "(a) a₂₁", "unit": "", "v": -2}, {"lab": "(b) a₂₂", "unit": "", "v": -3}, {"lab": "(c) C", "mc": ["[3  1]", "[1  3]", "[0  1]", "[2  3]"], "v": 0}, {"lab": "(d) B obs.", "mc": ["[3; 1]", "[0; 1]", "[1; 3]", "[1; 0]"], "v": 0}],
    steps=[r"\(a_1 = 3\), \(a_0 = 2\); \(b_1 = 1\), \(b_0 = 3\)", r"(a) \(a_{21} = -a_0 = \mathbf{-2}\); (b) \(a_{22} = -a_1 = \mathbf{-3}\); (c) \(C = \mathbf{[3\ \ 1]}\)",
           r"(d) Observável: \(A_o = \begin{bmatrix}0 & -2\\1 & -3\end{bmatrix}\), \(B_o = \mathbf{[3;\ 1]}\), \(C_o = [0\ \ 1]\)", r"Confira: \(C(sI - A)^{-1}B = \dfrac{s+3}{s^2+3s+2}\) nas duas ✓"],
    interp="Várias matrizes diferentes representam a mesma FT; a forma controlável deixa os coeficientes do denominador na última linha (ótimo para alocar polos), a observável na última coluna (ótimo para observadores).")

add(id="FC2", topic="canonicas", title="Forma canônica diagonal",
    text=r"Para a mesma \(G(s) = \dfrac{s + 3}{(s+1)(s+2)}\), obtenha a forma diagonal com \(A = \mathrm{diag}(-1, -2)\) e \(B = [1\ \ 1]^T\). Determine (a) \(c_1\) e (b) \(c_2\) da matriz C.",
    hint=[r"Frações parciais: \(G = \dfrac{r_1}{s+1} + \dfrac{r_2}{s+2}\)", r"Com B = [1 1]ᵀ, os resíduos vão para C: \(C = [r_1\ \ r_2]\)"],
    parts=[{"lab": "(a) c₁", "unit": "", "v": 2}, {"lab": "(b) c₂", "unit": "", "v": -1}],
    steps=[r"\(r_1 = \left.\dfrac{s+3}{s+2}\right|_{s=-1} = 2\); \(r_2 = \left.\dfrac{s+3}{s+1}\right|_{s=-2} = -1\)", r"(a) \(c_1 = \mathbf{2}\); (b) \(c_2 = \mathbf{-1}\)"],
    interp="Na forma diagonal cada estado é um 'modo' independente (e^{−t} e e^{−2t}). Com polos repetidos ela não existe e vira a forma de Jordan.")

A = np.array([[0, 1], [-2, -3.]]); Bb = np.array([[1], [-1.]])
Mc = np.hstack([Bb, A @ Bb])
add(id="CO1", topic="contobs", title="Sistema não controlável",
    text=r"Para \(A = \begin{bmatrix}0 & 1\\-2 & -3\end{bmatrix}\) e \(B = \begin{bmatrix}1\\-1\end{bmatrix}\), determine (a) AB, primeira componente, (b) det da matriz de controlabilidade e (c) qual modo não pode ser controlado.",
    hint=[r"\(M_c = [B\ \ AB]\)", r"Se B for autovetor de A, AB é múltiplo de B", r"Autovalores de A: −1 e −2"],
    parts=[{"lab": "(a) (AB)₁", "unit": "", "v": float((A @ Bb)[0, 0])}, {"lab": "(b) det M_c", "unit": "", "v": float(np.linalg.det(Mc)), "tol": 0},
           {"lab": "(c) modo", "mc": ["O de s = −1", "O de s = −2", "Os dois", "Nenhum"], "v": 1}],
    steps=[r"\(AB = \begin{bmatrix}-1\\1\end{bmatrix} = -B\) → (a) \(\mathbf{-1}\)", r"(b) \(M_c = \begin{bmatrix}1 & -1\\-1 & 1\end{bmatrix}\), det \(= \mathbf{0}\): não controlável",
           r"(c) B é o autovetor de λ = −1, então u só excita esse modo; o modo de \(\mathbf{s = -2}\) fica inalcançável (mas é estável: o sistema é estabilizável)"],
    interp="Controlabilidade falha quando a entrada 'aponta' só para alguns modos. Aqui não dá para mover o polo em −2 com realimentação de estados, mas como ele já é estável o sistema continua estabilizável.")

Kp = np.array([30, 5.])
add(id="AL1", topic="alocacao", title="Alocação de polos (contínuo)",
    text=r"Para \(A = \begin{bmatrix}0 & 1\\-2 & -3\end{bmatrix}\), \(B = \begin{bmatrix}0\\1\end{bmatrix}\) e \(u = -Kx\), determine K para colocar os polos em \(-4 \pm j4\): (a) \(k_1\) e (b) \(k_2\). (c) Qual o ζ desses polos?",
    hint=[r"Desejado: \((s+4)^2 + 16 = s^2 + 8s + 32\)", r"\(\det(sI - A + BK) = s^2 + (3 + k_2)s + (2 + k_1)\)", r"Forma controlável: compare coeficientes direto"],
    parts=[{"lab": "(a) k₁", "unit": "", "v": 30}, {"lab": "(b) k₂", "unit": "", "v": 5}, {"lab": "(c) ζ", "unit": "", "v": 1/math.sqrt(2)}],
    steps=[r"(a) \(2 + k_1 = 32 \Rightarrow k_1 = \mathbf{30}\)", r"(b) \(3 + k_2 = 8 \Rightarrow k_2 = \mathbf{5}\)", r"(c) Polos a 45°: \(\zeta = \cos45° = \mathbf{0{,}707}\)"],
    interp="Em forma canônica controlável o ganho sai por inspeção. Fora dela, use Ackermann ou transforme para a canônica. Polos muito rápidos exigem ganhos (e esforço de controle) grandes.")

Lo = np.array([17, 47.])
add(id="OB1", topic="alocacao", title="Observador de estados (contínuo)",
    text=r"Para o mesmo \(A = \begin{bmatrix}0 & 1\\-2 & -3\end{bmatrix}\) com \(C = [1\ \ 0]\), projete um observador \(\dot{\hat x} = A\hat x + Bu + L(y - C\hat x)\) com os dois polos em −10. Determine (a) \(l_1\) e (b) \(l_2\).",
    hint=[r"\(\det(sI - A + LC) = (s + 10)^2 = s^2 + 20s + 100\)", r"\(A - LC = \begin{bmatrix}-l_1 & 1\\-2 - l_2 & -3\end{bmatrix}\)"],
    parts=[{"lab": "(a) l₁", "unit": "", "v": 17}, {"lab": "(b) l₂", "unit": "", "v": 47}],
    steps=[r"\(\det = (s + l_1)(s + 3) + 2 + l_2 = s^2 + (3 + l_1)s + 3l_1 + 2 + l_2\)", r"(a) \(3 + l_1 = 20 \Rightarrow l_1 = \mathbf{17}\)", r"(b) \(51 + 2 + l_2 = 100 \Rightarrow l_2 = \mathbf{47}\)"],
    interp="Polos do observador 2 a 5 vezes mais rápidos que os do regulador (−4 ± j4 → −10): o estado estimado converge antes de a malha de controle 'perceber'.")

a, b, q, r = 1, 1, 3, 1
P = r*(a + math.sqrt(a*a + b*b*q/r))/b**2; Kl = b*P/r
add(id="LQ1", topic="lqr", title="LQR escalar pela equação de Riccati",
    text=r"Para \(\dot x = x + u\) (instável) e custo \(J = \int_0^\infty (3x^2 + u^2)\,dt\), determine (a) a solução P da equação de Riccati, (b) o ganho ótimo K e (c) o polo de malha fechada.",
    hint=[r"Riccati: \(A^TP + PA - PBR^{-1}B^TP + Q = 0\) → escalar: \(2aP - \dfrac{b^2P^2}{r} + q = 0\)", r"Escolha a raiz P > 0", r"\(K = R^{-1}B^TP\); polo: \(a - bK\)"],
    parts=[{"lab": "(a) P", "unit": "", "v": P}, {"lab": "(b) K", "unit": "", "v": Kl}, {"lab": "(c) polo", "unit": "", "v": a - b*Kl}],
    steps=[r"\(2P - P^2 + 3 = 0 \Rightarrow P^2 - 2P - 3 = 0 \Rightarrow P = 3\) ou \(-1\)", r"(a) \(P = \mathbf{3}\) (positiva)", r"(b) \(K = 1\cdot1\cdot3 = \mathbf{3}\)", r"(c) \(1 - 3 = \mathbf{-2}\): estável"],
    interp="Aumentar Q (peso no estado) deixa o controle mais agressivo; aumentar R (peso no esforço) deixa mais suave. O LQR sempre devolve um sistema estável se (A, B) for controlável.")

A2 = np.array([[0, 1], [0, 0.]]); B2 = np.array([[0], [1.]]); P2m = la.solve_continuous_are(A2, B2, np.eye(2), np.array([[1.]])); K2 = (B2.T @ P2m).ravel()
add(id="LQ2", topic="lqr", title="LQR do duplo integrador",
    text=r"Para o duplo integrador \(\ddot y = u\) (\(A = \begin{bmatrix}0 & 1\\0 & 0\end{bmatrix}\), \(B = [0\ \ 1]^T\)) com \(Q = I\) e \(R = 1\), determine o ganho LQR (a) \(k_1\), (b) \(k_2\) e (c) o ζ da malha fechada.",
    hint=[r"Riccati com \(P = \begin{bmatrix}p_1 & p_2\\p_2 & p_3\end{bmatrix}\): 3 equações escalares", r"\(K = B^TP = [p_2\ \ p_3]\)", r"Resultado: \(p_2 = 1\), \(p_3 = \sqrt3\)"],
    parts=[{"lab": "(a) k₁", "unit": "", "v": K2[0]}, {"lab": "(b) k₂", "unit": "", "v": K2[1]}, {"lab": "(c) ζ", "unit": "", "v": math.sqrt(3)/2}],
    steps=[r"Equações: \(1 - p_2^2 = 0\); \(p_1 - p_2p_3 = 0\); \(2p_2 + 1 - p_3^2 = 0\)", r"\(p_2 = 1\) (P > 0) → \(p_3 = \sqrt3\) → \(p_1 = \sqrt3\)",
           T(r"(a) \(k_1 = \mathbf{1}\); (b) \(k_2 = \sqrt3 = \mathbf{@k@}\)", k=f(K2[1], 3)), r"(c) \(s^2 + \sqrt3 s + 1\): \(\omega_n = 1\), \(\zeta = \sqrt3/2 = \mathbf{0{,}866}\)"],
    interp="O LQR escolhe sozinho um bom amortecimento (aqui 0,866) a partir dos pesos, sem você escolher polos. É o 'PD ótimo' para posicionar uma massa.")

json.dump(P1, open("p1.json", "w"), ensure_ascii=False); json.dump(P2, open("p2.json", "w"), ensure_ascii=False)
# conferências
print('MG1 K critico via raizes', np.roots([1, 6, 5, 30]))
print('AL1', np.linalg.eigvals(A - np.array([[0], [1.]]) @ Kp.reshape(1, 2)))
print('OB1', np.linalg.eigvals(A - Lo.reshape(2, 1) @ np.array([[1, 0.]])))
print('LQ2 eig', np.linalg.eigvals(A2 - B2 @ K2.reshape(1, 2)))
print('CF1 Gc', Kc, zc, pc)
for q in P1+P2:
    print(q["id"], [(p["lab"], round(float(p["v"]), 4) if not p.get("mc") else p["v"]) for p in q["parts"]])
