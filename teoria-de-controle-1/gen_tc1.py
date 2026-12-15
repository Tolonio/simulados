"""CAT141 Teoria de Controle I (Ogata). Respostas calculadas aqui."""
import json, math, sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))
from qhelp import f, T, mk
pi = math.pi
deg = math.degrees

def mp(z): return 100*math.exp(-z*pi/math.sqrt(1-z*z))

# ============================== P1 ==============================
P1, add = mk()

m, b, k = 2, 8, 50
wn = math.sqrt(k/m); z = b/(2*math.sqrt(k*m))
add(id="MO1", topic="modelagem", title="Sistema massa-mola-amortecedor",
    text=r"Uma massa \(m = 2\) kg presa a uma mola \(k = 50\) N/m e a um amortecedor \(b = 8\) N·s/m recebe uma força f(t). Obtenha a função de transferência \(X(s)/F(s)\) e determine (a) a frequência natural \(\omega_n\), (b) o coeficiente de amortecimento \(\zeta\) e (c) o ganho estático (deslocamento final por newton aplicado).",
    hint=[r"2ª lei de Newton: \(m\ddot x + b\dot x + kx = f\)", r"Laplace com CI nulas: \(\dfrac{X}{F} = \dfrac{1}{ms^2 + bs + k}\)", r"Compare com \(\dfrac{K\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}\): \(\omega_n = \sqrt{k/m}\), \(\zeta = \dfrac{b}{2\sqrt{km}}\)", r"Ganho estático: s = 0 → \(1/k\)"],
    parts=[{"lab": "(a) ω_n", "unit": "rad/s", "v": wn}, {"lab": "(b) ζ", "unit": "", "v": z}, {"lab": "(c) ganho", "unit": "m/N", "v": 1/k}],
    steps=[r"\(\dfrac{X(s)}{F(s)} = \dfrac{1}{2s^2 + 8s + 50} = \dfrac{0{,}5}{s^2 + 4s + 25}\)",
           r"(a) \(\omega_n^2 = 25 \Rightarrow \omega_n = \mathbf{5\ rad/s}\)", r"(b) \(2\zeta\omega_n = 4 \Rightarrow \zeta = \mathbf{0{,}4}\)", r"(c) \(G(0) = 1/50 = \mathbf{0{,}02\ m/N}\)"],
    interp="ζ = 0,4 é subamortecido: a massa passa do ponto final e oscila antes de parar. Aumentar b aumenta ζ; aumentar k deixa mais rápido (ωn maior) e menos amortecido.")

R, L, C = 10, 0.1, 1e-3
wn = 1/math.sqrt(L*C); z = R/2*math.sqrt(C/L)
add(id="MO2", topic="modelagem", title="Circuito RLC série (saída no capacitor)",
    text=r"Num circuito RLC série com \(R = 10\ \Omega\), \(L = 0{,}1\) H e \(C = 1\) mF, a saída é a tensão no capacitor e a entrada é a tensão da fonte. Determine (a) \(\omega_n\), (b) \(\zeta\) e (c) o ganho estático.",
    hint=[r"Divisor de impedâncias: \(\dfrac{V_C}{V_i} = \dfrac{1/sC}{R + sL + 1/sC} = \dfrac{1}{LCs^2 + RCs + 1}\)", r"\(\omega_n = 1/\sqrt{LC}\), \(\zeta = \dfrac{R}{2}\sqrt{C/L}\)"],
    parts=[{"lab": "(a) ω_n", "unit": "rad/s", "v": wn}, {"lab": "(b) ζ", "unit": "", "v": z}, {"lab": "(c) ganho", "unit": "", "v": 1.0}],
    steps=[r"\(LC = 10^{-4}\), \(RC = 10^{-2}\) → \(\dfrac{V_C}{V_i} = \dfrac{1}{10^{-4}s^2 + 10^{-2}s + 1} = \dfrac{10^4}{s^2 + 100s + 10^4}\)",
           r"(a) \(\omega_n = \sqrt{10^4} = \mathbf{100\ rad/s}\)", r"(b) \(2\zeta\cdot100 = 100 \Rightarrow \zeta = \mathbf{0{,}5}\)", r"(c) Em CC o capacitor fica em aberto e recebe toda a tensão: ganho \(\mathbf{1}\)"],
    interp="Analogia: L ↔ massa, R ↔ amortecedor, 1/C ↔ mola. A mesma forma de EDO de 2ª ordem descreve os dois sistemas.")

add(id="BL1", topic="blocos", title="Redução de diagrama de blocos",
    text=r"Um sistema tem \(G_1(s) = \dfrac{10}{s+1}\) em série com \(G_2(s) = \dfrac{1}{s}\), com realimentação negativa por um sensor \(H = 2\). Determine para a malha fechada \(Y/R\): (a) o ganho estático, (b) \(\omega_n\) e (c) \(\zeta\).",
    hint=[r"Série: \(G = G_1G_2\)", r"Malha fechada: \(\dfrac{Y}{R} = \dfrac{G}{1 + GH}\)", r"Multiplique numerador e denominador por \(s(s+1)\)"],
    parts=[{"lab": "(a) ganho", "unit": "", "v": 0.5}, {"lab": "(b) ω_n", "unit": "rad/s", "v": math.sqrt(20)}, {"lab": "(c) ζ", "unit": "", "v": 1/(2*math.sqrt(20))}],
    steps=[r"\(G = \dfrac{10}{s(s+1)}\) → \(\dfrac{Y}{R} = \dfrac{10}{s(s+1) + 20} = \dfrac{10}{s^2 + s + 20}\)",
           r"(a) \(s = 0\): \(10/20 = \mathbf{0{,}5}\) (= 1/H, como esperado com integrador na malha)",
           T(r"(b) \(\omega_n = \sqrt{20} = \mathbf{@w@\ rad/s}\); (c) \(2\zeta\omega_n = 1 \Rightarrow \zeta = \mathbf{@z@}\)", w=f(math.sqrt(20), 3), z=f(1/(2*math.sqrt(20)), 4))],
    interp="Com um integrador na malha direta, a saída se ajusta até o sensor ler exatamente r: y(∞) = r/H. O ζ muito baixo indica resposta bem oscilatória.")

Kc = 48; wc = math.sqrt(8)
add(id="RH1", topic="estabilidade", title="Faixa de ganho pelo critério de Routh",
    text=r"Para \(G(s) = \dfrac{K}{s(s+2)(s+4)}\) com realimentação unitária, determine (a) o maior K que mantém a malha fechada estável e (b) a frequência de oscilação nesse limite.",
    hint=[r"Equação característica: \(1 + G = 0 \Rightarrow s^3 + 6s^2 + 8s + K = 0\)", r"Routh de 3ª ordem \(s^3 + a_2s^2 + a_1s + a_0\): estável se \(a_2a_1 > a_0\)", r"No limite, a linha \(s^2\) dá o polinômio auxiliar \(a_2s^2 + a_0 = 0\)"],
    parts=[{"lab": "(a) K crít.", "unit": "", "v": Kc}, {"lab": "(b) ω", "unit": "rad/s", "v": wc}],
    steps=[r"Tabela: \(s^3: 1,\ 8\); \(s^2: 6,\ K\); \(s^1: (48 - K)/6\); \(s^0: K\)",
           r"(a) Primeira coluna positiva: \(0 < K < \mathbf{48}\)",
           T(r"(b) Em K = 48: \(6s^2 + 48 = 0 \Rightarrow s = \pm j\sqrt8\) → \(\omega = \mathbf{@w@\ rad/s}\)", w=f(wc, 3))],
    interp="Acima de K = 48 dois polos cruzam para o semiplano direito: é o ponto em que o LGR atravessa o eixo jω. Routh dá a fronteira sem precisar achar as raízes.")

coef = [1, 2, 3, 4, 5]
add(id="RH2", topic="estabilidade", title="Quantos polos no semiplano direito?",
    text=r"A equação característica de um sistema é \(s^4 + 2s^3 + 3s^2 + 4s + 5 = 0\). Monte a tabela de Routh e determine (a) o primeiro elemento da linha \(s^1\) e (b) quantos polos estão no semiplano direito.",
    hint=[r"Linha \(s^2\): \(b_1 = \dfrac{a_3a_2 - a_4a_1}{a_3}\)", r"Número de polos instáveis = número de trocas de sinal na 1ª coluna"],
    parts=[{"lab": "(a) c₁ (s¹)", "unit": "", "v": -6.0}, {"lab": "(b) nº polos SPD", "unit": "", "v": 2, "tol": 0}],
    steps=[r"\(s^4: 1,\ 3,\ 5\); \(s^3: 2,\ 4\)", r"\(s^2: (2\cdot3 - 1\cdot4)/2 = 1\), \((2\cdot5)/2 = 5\)", r"(a) \(s^1: (1\cdot4 - 2\cdot5)/1 = \mathbf{-6}\); \(s^0: 5\)",
           r"(b) 1ª coluna: +1, +2, +1, −6, +5 → duas trocas → \(\mathbf{2}\) polos no semiplano direito"],
    interp="Todos os coeficientes positivos NÃO garantem estabilidade a partir da 3ª ordem; é condição necessária, não suficiente.")

add(id="TR1", topic="resposta", title="Sistema de 1ª ordem",
    text=r"Para \(G(s) = \dfrac{5}{2s + 1}\) com entrada degrau unitário, determine (a) a constante de tempo, (b) o tempo de acomodação (2%) e (c) o valor final da saída.",
    hint=[r"Forma padrão: \(\dfrac{K}{\tau s + 1}\)", r"\(t_s(2\%) = 4\tau\); em \(t = \tau\) a saída atinge 63,2% do final", r"Valor final: \(K\) (teorema do valor final)"],
    parts=[{"lab": "(a) τ", "unit": "s", "v": 2}, {"lab": "(b) t_s", "unit": "s", "v": 8}, {"lab": "(c) y(∞)", "unit": "", "v": 5}],
    steps=[r"Já está na forma \(K/(\tau s + 1)\): \(K = 5\), \(\tau = \mathbf{2\ s}\)", r"(b) \(t_s = 4\cdot2 = \mathbf{8\ s}\)", r"(c) \(y(\infty) = \lim_{s\to0} s\cdot G(s)\cdot\tfrac1s = \mathbf{5}\)"],
    interp="O polo está em s = −1/τ = −0,5. Quanto mais à esquerda o polo, mais rápido o sistema.")

wn, z = 5, 0.4
wd = wn*math.sqrt(1-z*z); beta = math.acos(z)
add(id="TR2", topic="resposta", title="Especificações de 2ª ordem",
    text=r"Para \(G(s) = \dfrac{25}{s^2 + 4s + 25}\) com degrau unitário, determine (a) \(\zeta\), (b) a máxima sobre-elevação \(M_p\), (c) o tempo de pico, (d) o tempo de acomodação (2%) e (e) o tempo de subida (0 a 100%).",
    hint=[r"\(\omega_n^2 = 25\), \(2\zeta\omega_n = 4\)", r"\(M_p = e^{-\zeta\pi/\sqrt{1-\zeta^2}}\)", r"\(t_p = \pi/\omega_d\), \(\omega_d = \omega_n\sqrt{1-\zeta^2}\)", r"\(t_s = 4/(\zeta\omega_n)\); \(t_r = \dfrac{\pi - \beta}{\omega_d}\), \(\beta = \arccos\zeta\)"],
    parts=[{"lab": "(a) ζ", "unit": "", "v": z}, {"lab": "(b) M_p", "unit": "%", "v": mp(z)}, {"lab": "(c) t_p", "unit": "s", "v": pi/wd}, {"lab": "(d) t_s", "unit": "s", "v": 4/(z*wn)}, {"lab": "(e) t_r", "unit": "s", "v": (pi-beta)/wd}],
    steps=[r"(a) \(\omega_n = 5\), \(\zeta = 4/10 = \mathbf{0{,}4}\)",
           T(r"(b) \(M_p = e^{-0{,}4\pi/\sqrt{0{,}84}} = \mathbf{@m@\%}\)", m=f(mp(z), 1)),
           T(r"(c) \(\omega_d = 5\sqrt{0{,}84} = @wd@\) → \(t_p = \pi/@wd@ = \mathbf{@tp@\ s}\)", wd=f(wd, 3), tp=f(pi/wd, 3)),
           r"(d) \(t_s = 4/(0{,}4\cdot5) = \mathbf{2\ s}\)",
           T(r"(e) \(\beta = \arccos0{,}4 = @b@\) rad → \(t_r = (\pi - @b@)/@wd@ = \mathbf{@tr@\ s}\)", b=f(beta, 4), wd=f(wd, 3), tr=f((pi-beta)/wd, 3))],
    interp="ζ define o formato (quanto oscila); ωn define a escala de tempo. Os polos ficam em −2 ± j4,58: a parte real dá o t_s, a imaginária dá o t_p.")

Mp, ts = 10, 2
zz = -math.log(Mp/100)/math.sqrt(pi**2 + math.log(Mp/100)**2); wnn = 4/(zz*ts)
add(id="TR3", topic="resposta", title="Das especificações para os polos",
    text=r"Deseja-se uma resposta ao degrau com sobre-elevação de 10% e tempo de acomodação (2%) de 2 s. Determine (a) \(\zeta\), (b) \(\omega_n\) e (c) a parte imaginária \(\omega_d\) dos polos desejados.",
    hint=[r"\(\zeta = \dfrac{-\ln(M_p)}{\sqrt{\pi^2 + \ln^2(M_p)}}\) (M_p em decimal)", r"\(\sigma = \zeta\omega_n = 4/t_s\)", r"\(s = -\sigma \pm j\omega_d\)"],
    parts=[{"lab": "(a) ζ", "unit": "", "v": zz}, {"lab": "(b) ω_n", "unit": "rad/s", "v": wnn}, {"lab": "(c) ω_d", "unit": "rad/s", "v": wnn*math.sqrt(1-zz*zz)}],
    steps=[T(r"(a) \(\ln0{,}1 = -2{,}303\) → \(\zeta = 2{,}303/\sqrt{\pi^2 + 2{,}303^2} = \mathbf{@z@}\)", z=f(zz, 4)),
           T(r"(b) \(\sigma = 4/2 = 2\) → \(\omega_n = 2/@z@ = \mathbf{@w@\ rad/s}\)", z=f(zz, 4), w=f(wnn, 3)),
           T(r"(c) \(\omega_d = @w@\sqrt{1 - @z@^2} = \mathbf{@d@\ rad/s}\) → polos em \(-2 \pm j@d@\)", w=f(wnn, 3), z=f(zz, 4), d=f(wnn*math.sqrt(1-zz*zz), 3))],
    interp="Este é o primeiro passo de todo projeto pelo LGR: transformar especificações em um ponto desejado do plano s.")

z2 = 1/math.sqrt(10)
add(id="TR4", topic="resposta", title="Polos dominantes em sistema de 3ª ordem",
    text=r"Para \(G(s) = \dfrac{100}{(s+10)(s^2 + 2s + 10)}\), use a aproximação de polos dominantes e estime (a) \(\zeta\) do par dominante, (b) a sobre-elevação e (c) o tempo de acomodação (2%).",
    hint=[r"O polo em −10 é 10× mais rápido que a parte real do par (−1): pode ser desprezado", r"Mantenha o ganho estático: \(G \approx \dfrac{10}{s^2 + 2s + 10}\)", r"\(M_p\) e \(t_s = 4/\sigma\) do par dominante"],
    parts=[{"lab": "(a) ζ", "unit": "", "v": z2}, {"lab": "(b) M_p", "unit": "%", "v": mp(z2)}, {"lab": "(c) t_s", "unit": "s", "v": 4.0}],
    steps=[r"Polos: −10 e −1 ± j3. O polo real está 10× mais à esquerda → domina o par −1 ± j3.",
           T(r"(a) \(\omega_n = \sqrt{10}\), \(2\zeta\omega_n = 2 \Rightarrow \zeta = 1/\sqrt{10} = \mathbf{@z@}\)", z=f(z2, 4)),
           T(r"(b) \(M_p \approx \mathbf{@m@\%}\); (c) \(t_s = 4/1 = \mathbf{4\ s}\)", m=f(mp(z2), 1))],
    interp="Regra prática: polos mais de ~5 vezes mais à esquerda que os dominantes quase não afetam o transitório. Um zero perto dos dominantes, ao contrário, aumenta a sobre-elevação.")

add(id="ER1", topic="erro", title="Erro em regime: sistema tipo 1",
    text=r"Para \(G(s) = \dfrac{10(s+2)}{s(s+5)}\) com realimentação unitária, determine (a) o tipo do sistema, (b) \(K_v\), (c) o erro ao degrau unitário e (d) o erro à rampa unitária.",
    hint=[r"Tipo = número de polos em s = 0 na FTMA", r"\(K_p = \lim_{s\to0}G\), \(K_v = \lim_{s\to0}sG\)", r"Degrau: \(e = \dfrac{1}{1+K_p}\); rampa: \(e = \dfrac{1}{K_v}\)"],
    parts=[{"lab": "(a) tipo", "unit": "", "v": 1, "tol": 0}, {"lab": "(b) K_v", "unit": "", "v": 4}, {"lab": "(c) e_degrau", "unit": "", "v": 0, "tol": 0}, {"lab": "(d) e_rampa", "unit": "", "v": 0.25}],
    steps=[r"(a) Um polo em s = 0 → \(\mathbf{tipo\ 1}\)", r"(b) \(K_v = \lim s\cdot\dfrac{10(s+2)}{s(s+5)} = 10\cdot2/5 = \mathbf{4}\)", r"(c) \(K_p = \infty\) → \(e = \mathbf{0}\)", r"(d) \(e = 1/4 = \mathbf{0{,}25}\)"],
    interp="Cada integrador na malha elimina o erro de um tipo de entrada: tipo 1 segue degrau sem erro e rampa com erro constante. (Antes, confira se a malha fechada é estável; senão o teorema do valor final não vale.)")

add(id="ER2", topic="erro", title="Erro em regime: sistema tipo 0",
    text=r"Para \(G(s) = \dfrac{20}{(s+2)(s+5)}\) com realimentação unitária, determine (a) \(K_p\), (b) o erro ao degrau unitário e (c) o ganho que faria o erro ao degrau cair para 5%, mantendo os polos de malha aberta.",
    hint=[r"\(K_p = G(0)\)", r"\(e = 1/(1+K_p)\)", r"Para \(e = 0{,}05\): \(K_p = 19\)"],
    parts=[{"lab": "(a) K_p", "unit": "", "v": 2}, {"lab": "(b) e", "unit": "", "v": 1/3}, {"lab": "(c) ganho", "unit": "", "v": 190}],
    steps=[r"(a) \(K_p = 20/10 = \mathbf{2}\)", r"(b) \(e = 1/3 = \mathbf{0{,}333}\)", r"(c) \(K_p = 19 = K/10 \Rightarrow K = \mathbf{190}\) (no lugar de 20)"],
    interp="Aumentar o ganho reduz o erro de um sistema tipo 0, mas deixa a resposta mais oscilatória. Por isso se usa PI ou compensador de atraso: erro menor sem estragar o transitório.")

# ============================== P2 ==============================
P2, add = mk()
p = np.roots([3, 14, 10]); sb = max(p)
add(id="LG1", topic="lgr", title="Construção do LGR",
    text=r"Para \(G(s) = \dfrac{K}{s(s+2)(s+5)}\), determine (a) o centroide das assíntotas, (b) o ponto de saída do eixo real, (c) o K crítico e (d) a frequência em que o LGR cruza o eixo jω.",
    hint=[r"\(\sigma_a = \dfrac{\sum p - \sum z}{n - m}\); ângulos \(\pm60°, 180°\) (n − m = 3)", r"Saída: \(K = -s(s+2)(s+5)\), \(dK/ds = 0 \Rightarrow 3s^2 + 14s + 10 = 0\)", r"Routh em \(s^3 + 7s^2 + 10s + K\)"],
    parts=[{"lab": "(a) σ_a", "unit": "", "v": -7/3}, {"lab": "(b) s saída", "unit": "", "v": sb}, {"lab": "(c) K crít.", "unit": "", "v": 70}, {"lab": "(d) ω", "unit": "rad/s", "v": math.sqrt(10)}],
    steps=[r"(a) \(\sigma_a = (0 - 2 - 5)/3 = \mathbf{-2{,}333}\)", T(r"(b) \(3s^2 + 14s + 10 = 0 \Rightarrow s = \mathbf{@s@}\) (a outra raiz, −3,79, não está no LGR)", s=f(sb, 3)),
           r"(c) Routh: \(s^1 = (70 - K)/7\) → \(K = \mathbf{70}\)", T(r"(d) \(7s^2 + 70 = 0 \Rightarrow \omega = \sqrt{10} = \mathbf{@w@\ rad/s}\)", w=f(math.sqrt(10), 3))],
    interp="Os ramos que saem de 0 e −2 se encontram em −0,88, viram par complexo e seguem as assíntotas de ±60°, cruzando para a direita em K = 70.")

add(id="LG2", topic="lgr", title="Ganho para um ζ desejado (controlador P)",
    text=r"Para \(G(s) = \dfrac{K}{s(s+4)}\) com realimentação unitária, determine (a) a parte real dos polos complexos de malha fechada, (b) o ponto do LGR com \(\zeta = 0{,}5\) (parte imaginária) e (c) o ganho K nesse ponto.",
    hint=[r"Saída do eixo real em s = −2; o LGR sobe na vertical σ = −2", r"Reta de ζ: ângulo \(\theta = \arccos\zeta\) com o semieixo real negativo", r"Condição de módulo: \(K = |s|\cdot|s+4|\)"],
    parts=[{"lab": "(a) σ", "unit": "", "v": -2}, {"lab": "(b) ω_d", "unit": "rad/s", "v": 2*math.tan(math.radians(60))}, {"lab": "(c) K", "unit": "", "v": 16}],
    steps=[r"(a) Equação \(s^2 + 4s + K = 0\): parte real sempre \(\mathbf{-2}\) para K > 4", T(r"(b) \(\theta = 60°\) → \(\omega_d = 2\tan60° = \mathbf{@w@}\)", w=f(2*math.tan(math.radians(60)), 3)),
           r"(c) \(|s| = 4\), \(|s + 4| = 4\) → \(K = \mathbf{16}\)"],
    interp="Um controlador proporcional só escolhe o ponto SOBRE o LGR existente. Se o ponto desejado estiver fora da curva, é preciso compensador (mudar polos e zeros).")

ang = 180 - 90 + deg(math.atan2(2, 1))
add(id="LG3", topic="lgr", title="Ângulo de partida de polo complexo",
    text=r"Para \(G(s) = \dfrac{K(s+2)}{s^2 + 2s + 5}\), determine (a) os polos de malha aberta (parte imaginária positiva) e (b) o ângulo de partida do LGR no polo de parte imaginária positiva.",
    hint=[r"\(\theta_{part} = 180° - \sum\angle(\text{outros polos}) + \sum\angle(\text{zeros})\), medidos até o polo", r"Polos: \(-1 \pm j2\)"],
    parts=[{"lab": "(a) Im(p)", "unit": "", "v": 2}, {"lab": "(b) θ_part", "unit": "°", "v": ang}],
    steps=[r"(a) \(s = -1 \pm j2\)", r"Ângulo do outro polo (−1 − j2) até −1 + j2: 90°", T(r"Ângulo do zero (−2) até −1 + j2: \(\arctan(2/1) = @a@°\)", a=f(deg(math.atan2(2, 1)), 2)),
           T(r"(b) \(\theta = 180° - 90° + @a@° = \mathbf{@t@°}\)", a=f(deg(math.atan2(2, 1)), 2), t=f(ang, 2))],
    interp="O zero 'atrai' o LGR: os ramos saem dos polos complexos, contornam pela esquerda e um deles chega ao zero −2 pelo eixo real.")

add(id="CP1", topic="compensadores", title="Compensador de avanço pelo LGR",
    text=r"Para \(G(s) = \dfrac{4}{s(s+2)}\), deseja-se polos dominantes com \(\zeta = 0{,}5\) e \(\omega_n = 4\) rad/s. Usando um avanço \(G_c = K_c\dfrac{s+z}{s+p}\) com o zero cancelando o polo em −2, determine (a) a deficiência angular, (b) o polo p e (c) \(K_c\).",
    hint=[r"\(s_d = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2} = -2 \pm j3{,}464\)", r"Deficiência: \(\phi = -180° - \angle G(s_d)\)", r"\(\phi = \theta_z - \theta_p\); com zero em −2: \(\theta_z = 90°\)", r"Módulo: \(|G_c(s_d)G(s_d)| = 1\)"],
    parts=[{"lab": "(a) φ", "unit": "°", "v": 30}, {"lab": "(b) p", "unit": "", "v": 4}, {"lab": "(c) K_c", "unit": "", "v": 4}],
    steps=[r"\(\angle G(s_d) = -(\angle s_d + \angle(s_d+2)) = -(120° + 90°) = -210°\)", r"(a) \(\phi = -180° + 210° = \mathbf{30°}\)",
           r"(b) \(\theta_p = 90° - 30° = 60°\): \(\tan60° = \dfrac{3{,}464}{p - 2} \Rightarrow p = \mathbf{4}\)",
           r"(c) Com o cancelamento: \(G_cG = \dfrac{4K_c}{s(s+4)}\); \(|s_d| = 4\), \(|s_d + 4| = 4\) → \(4K_c = 16 \Rightarrow K_c = \mathbf{4}\)",
           r"\(G_c = 4\dfrac{s+2}{s+4}\); confira: \(s^2 + 4s + 16 = 0\) ⇒ \(\zeta = 0{,}5,\ \omega_n = 4\) ✓"],
    interp="O avanço 'empurra' o LGR para a esquerda, deixando o sistema mais rápido com o mesmo amortecimento. Cancelar um polo só é seguro se ele for estável e conhecido.")

wd5 = 4*math.sqrt(1-0.25)
add(id="CP5", topic="compensadores", title="Avanço pelo LGR, do jeito da folha (cálculo do ωn incluído)",
    text=r"A planta \(G(s) = \dfrac{4}{s(s+2)}\) está em realimentação unitária. Quer-se manter o amortecimento \(\zeta = 0{,}5\), mas com o <b>tempo de acomodação pela metade</b> (critério de 2%). Projete um avanço \(G_c(s) = K_c\dfrac{s+z_c}{s+p_c}\) cujo zero cancela o polo em −2. Determine (a) o \(\omega_n\) do sistema sem compensador, (b) o \(\omega_n\) desejado, (c) \(\omega_d\) dos polos desejados, (d) o ângulo \(\theta_{p_c}\) que o polo do compensador precisa dar, (e) \(|p_c|\) e (f) \(K_c\).",
    hint=[r"Sem compensador: \(\dfrac{G}{1+G} = \dfrac{4}{s^2+2s+4}\) → compare com \(s^2 + 2\zeta\omega_n s + \omega_n^2\)",
          r"\(T_s(2\%) = \dfrac{4}{\zeta\omega_n} = \dfrac{4}{\sigma}\): metade do \(T_s\) ⇒ dobro de \(\sigma = \zeta\omega_n\) ⇒ (com o mesmo ζ) dobro de \(\omega_n\)",
          r"\(\omega_d = \omega_n\sqrt{1-\zeta^2}\), \(p_d = -\sigma \pm j\omega_d\)",
          r"Condição de ângulo: \(\theta_{z_c} - \theta_{p_1} - \theta_{p_2} - \theta_{p_c} = \pm180°\)",
          r"Condição de módulo: \(K_c = \dfrac{\ell_{p_1}\,\ell_{p_2}\,\ell_{p_c}}{K\,\ell_{z_c}}\) (ℓ = distância de cada polo/zero até \(p_d\))"],
    parts=[{"lab": "(a) ω_n atual", "unit": "rad/s", "v": 2}, {"lab": "(b) ω_n desejado", "unit": "rad/s", "v": 4},
           {"lab": "(c) ω_d", "unit": "rad/s", "v": wd5}, {"lab": "(d) θ_pc", "unit": "°", "v": 60},
           {"lab": "(e) |p_c|", "unit": "", "v": 4}, {"lab": "(f) K_c", "unit": "", "v": 4}],
    steps=[r"<b>De onde vem o ωn.</b> Malha fechada sem compensador: \(\dfrac{4}{s^2+2s+4}\). Comparando com \(s^2 + 2\zeta\omega_n s + \omega_n^2\): \(\omega_n^2 = 4 \Rightarrow \omega_n = \mathbf{2\ rad/s}\) (a) e \(2\zeta\omega_n = 2 \Rightarrow \zeta = 0{,}5\)",
           r"Hoje: \(\sigma = \zeta\omega_n = 1\) e \(T_s = 4/\sigma = 4\) s. Metade disso: \(T_s = 2\) s ⇒ \(\sigma = 4/2 = 2\)",
           r"(b) Mesmo ζ: \(\omega_n = \dfrac{\sigma}{\zeta} = \dfrac{2}{0{,}5} = \mathbf{4\ rad/s}\) (é o dobro do original). Na folha: \(\omega_n\zeta = \sigma = 2\)",
           r"(c) \(\omega_d = \omega_n\sqrt{1-\zeta^2} = 4\sqrt{1-0{,}5^2} = \mathbf{3{,}46\ rad/s}\) ⇒ \(p_d = -2 \pm j3{,}46\)",
           r"Avanço: \(|z_c| < |p_c|\). Zero cancela o polo da planta: \(z_c = -2\). Ângulos até \(p_d\) (medidos a partir do eixo real positivo):",
           r"\(p_1 = 0\): \(\ell_{p_1} = 4\), \(\theta_{p_1} = 120°\) · \(p_2 = -2\): \(\ell_{p_2} = 3{,}46\), \(\theta_{p_2} = 90°\) · \(z_c = -2\): \(\ell_{z_c} = 3{,}46\), \(\theta_{z_c} = 90°\)",
           r"(d) \(\theta_{z_c} - \theta_{p_1} - \theta_{p_2} - \theta_{p_c} = -180°\): \(90° - 120° - 90° - \theta_{p_c} = -180° \Rightarrow \theta_{p_c} = \mathbf{60°}\)",
           r"(e) Triângulo do polo \(p_c\) até \(p_d\): \(\tan60° = \dfrac{3{,}46}{|p_c| - 2} = \sqrt3 \Rightarrow |p_c| - 2 = \dfrac{3{,}46}{1{,}73} = 2 \Rightarrow |p_c| = \mathbf{4}\) (polo em −4, \(\ell_{p_c} = 4\))",
           r"(f) Módulo: \(\dfrac{K_c\,K\,\ell_{z_c}}{\ell_{p_1}\ell_{p_2}\ell_{p_c}} = 1 \Rightarrow K_c = \dfrac{4\cdot3{,}46\cdot4}{4\cdot3{,}46} = \mathbf{4}\)",
           r"\(G_c(s) = 4\dfrac{s+2}{s+4}\). FTMA: \(G_cG = 4\dfrac{\cancel{(s+2)}}{s+4}\cdot\dfrac{4}{s\cancel{(s+2)}} = \dfrac{16}{s(s+4)}\) → MF \(s^2+4s+16\): \(\omega_n = 4\), \(\zeta = 0{,}5\) ✓"],
    interp="Regra prática para achar ωn: a especificação quase sempre vem como ζ (ou sobressinal) e Ts. Do Ts sai σ = ζωn (4/Ts no critério de 2%, 3/Ts no de 5%), e ωn = σ/ζ. 'Mesmo ζ e metade do Ts' é o mesmo que 'dobrar ωn'. É a mesma conta da CP1, só que pela condição de ângulo direta (como na folha) em vez da deficiência angular.")

Kv0 = 1.06/2; beta = 5/Kv0
add(id="CP2", topic="compensadores", title="Compensador de atraso para reduzir o erro",
    text=r"Para \(G(s) = \dfrac{1{,}06}{s(s+1)(s+2)}\), quer-se aumentar a constante de velocidade para \(K_v \approx 5\) sem mexer muito nos polos dominantes. Determine (a) o \(K_v\) atual, (b) a razão \(\beta = z_c/p_c\) do atraso e (c) o polo \(p_c\) se o zero for colocado em −0,05.",
    hint=[r"\(K_v = \lim_{s\to0} sG(s)\)", r"Atraso \(\dfrac{s + z_c}{s + p_c}\): multiplica o ganho de baixa frequência por \(z_c/p_c = \beta\)", r"Zero e polo bem perto da origem: quase não mudam o LGR"],
    parts=[{"lab": "(a) K_v", "unit": "", "v": Kv0}, {"lab": "(b) β", "unit": "", "v": beta}, {"lab": "(c) p_c", "unit": "", "v": 0.05/beta}],
    steps=[r"(a) \(K_v = 1{,}06/2 = \mathbf{0{,}53}\)", T(r"(b) \(\beta = 5/0{,}53 = \mathbf{@b@}\)", b=f(beta, 2)), T(r"(c) \(p_c = 0{,}05/@b@ = \mathbf{@p@}\)", b=f(beta, 2), p=f(0.05/beta, 5))],
    interp="O par polo-zero quase na origem quase não contribui com ângulo no ponto dominante (o LGR quase não muda), mas multiplica o ganho em baixa frequência por β: o erro cai β vezes. Efeito colateral: uma cauda lenta perto do fim.")

add(id="CP3", topic="pid", title="Projeto de um PD pelo LGR",
    text=r"Para \(G(s) = \dfrac{1}{s(s+4)}\), deseja-se polos dominantes em \(s_d = -4 \pm j4\). Com um PD \(G_c = K(s+z)\), determine (a) o ângulo que o zero deve fornecer, (b) a posição do zero z e (c) o ganho K.",
    hint=[r"\(\angle G(s_d) = -(\angle s_d + \angle(s_d+4))\)", r"Ângulo do zero: \(\theta_z = -180° - \angle G(s_d)\)", r"\(\tan\theta_z = \dfrac{4}{z - 4}\)", r"Módulo: \(K = \dfrac{|s_d||s_d+4|}{|s_d+z|}\)"],
    parts=[{"lab": "(a) θ_z", "unit": "°", "v": 45}, {"lab": "(b) z", "unit": "", "v": 8}, {"lab": "(c) K", "unit": "", "v": 4}],
    steps=[r"\(\angle s_d = 135°\), \(\angle(s_d + 4) = 90°\) → \(\angle G = -225°\)", r"(a) \(\theta_z = -180° + 225° = \mathbf{45°}\)", r"(b) \(\tan45° = 4/(z-4) \Rightarrow z = \mathbf{8}\)",
           r"(c) \(|s_d| = 5{,}657\), \(|s_d+4| = 4\), \(|s_d+8| = 5{,}657\) → \(K = \mathbf{4}\); \(G_c = 4(s+8)\)"],
    interp="O PD é um zero: adiciona ângulo positivo e puxa o LGR para a esquerda (mais rápido e mais amortecido). Na prática se acrescenta um polo distante para limitar ruído (vira um avanço).")

add(id="CP4", topic="pid", title="Efeito de cada ação do PID",
    text=r"Escolha o efeito principal de cada ação: (a) acrescentar a ação integral a uma planta tipo 0; (b) acrescentar a ação derivativa; (c) aumentar só o ganho proporcional.",
    hint=[r"I: polo na origem → sobe o tipo", r"D: zero → ângulo positivo, antecipa a tendência do erro", r"P: anda sobre o LGR existente"],
    parts=[{"lab": "(a) I", "mc": ["Zera o erro ao degrau", "Aumenta o amortecimento", "Reduz o ruído", "Diminui o tipo"], "v": 0},
           {"lab": "(b) D", "mc": ["Elimina erro à rampa", "Aumenta o amortecimento e antecipa a resposta", "Deixa mais lento", "Torna instável sempre"], "v": 1},
           {"lab": "(c) P", "mc": ["Reduz erro mas aumenta a oscilação", "Zera o erro em qualquer caso", "Não muda os polos", "Sempre estabiliza"], "v": 0}],
    steps=[r"(a) O integrador soma um polo em s = 0: tipo 0 → tipo 1, \(\mathbf{erro\ ao\ degrau\ zero}\) (se continuar estável)",
           r"(b) O derivativo é um zero: soma ângulo, puxa o LGR para a esquerda e \(\mathbf{amortece}\); amplifica ruído",
           r"(c) Mais ganho → K_p maior, erro menor, mas os polos sobem no LGR: \(\mathbf{mais\ oscilação}\)"],
    interp="Resumo do PID: P reage ao erro atual, I à soma do passado (zera o erro), D à tendência futura (amortece).")

json.dump(P1, open("p1.json", "w"), ensure_ascii=False)
json.dump(P2, open("p2.json", "w"), ensure_ascii=False)
print(len(P1), len(P2))
for q in P1+P2:
    print(q["id"], [(p["lab"], round(p["v"], 5) if not p.get("mc") else p["v"], p.get("unit", "")) for p in q["parts"]])
