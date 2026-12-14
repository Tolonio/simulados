"""Gráficos, passos com a calculadora (Pol) e as questões do Moodle (Ex. 11 e 12) para a P2.
Roda depois de gen_tc1.py: lê p2.json, acrescenta e grava de novo."""
import json, math, sys, os, cmath
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))
from plots import Plane, fig, response, step, RED, BLUE, ACC
from qhelp import f

deg = math.degrees
P2 = json.load(open("p2.json"))
Q = {q["id"]: q for q in P2}
GREEN, GRAY, ORANGE = "#1d7a4a", "#8a847b", "#d9822b"


def pol(dx, dy):
    return math.hypot(dx, dy), deg(math.atan2(dy, dx))


def polstep(nome, frm, sd):
    dx, dy = sd.real - frm.real, sd.imag - frm.imag
    r, t = pol(dx, dy)
    return (rf"Calculadora, {nome} em \({_c(frm)}\): \(\Delta x = {f(dx,3)}\), \(\Delta y = {f(dy,3)}\) → "
            rf"<b>Pol({f(dx,3)}; {f(dy,3)})</b> = \(r = {f(r,3)}\), \(\theta = {f(t,2)}°\)"), r, t


def _c(z):
    if abs(z.imag) < 1e-9:
        return f(z.real, 3)
    return f"{f(z.real,3)} {'+' if z.imag > 0 else '-'} j{f(abs(z.imag),3)}"


# ---------------- LG1 ----------------
p = Plane((-8, 2), (-5, 5), title="LGR de K/[s(s+2)(s+5)]")
p.locus([1], [1, 7, 10, 0], kmax=2000)
c = -7 / 3
for a in (60, -60):
    p.line(complex(c, 0), complex(c + 6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a))), color=GRAY, dash="5 4")
p.point(complex(c, 0), "σa = −2,33", color=GRAY, dy=18, dx=-30)
p.point(complex(-0.88, 0), "saída −0,88", color=BLUE, dy=-10, dx=-70)
for s in (1, -1):
    p.point(complex(0, s * math.sqrt(10)), "K = 70, ω = 3,16" if s > 0 else None, color=RED, dx=-8, anchor="end")
for z in (0, -2, -5):
    p.pole(complex(z, 0))
Q["LG1"]["fig"] = fig(p.svg(), "Os ramos saem de 0 e −2, se encontram em −0,88 e sobem seguindo as assíntotas de ±60° (tracejado) até cruzar o eixo jω em K = 70.")

# ---------------- LG2 ----------------
sd = complex(-2, 2 * math.tan(math.radians(60)))
p = Plane((-6, 1.5), (-4.5, 4.5), title="LGR de K/[s(s+4)] e a reta ζ = 0,5")
p.locus([1], [1, 4, 0], kmax=200)
p.line(0, complex(-2.6, 2.6 * math.tan(math.radians(60))), color=GRAY, dash="5 4")
p.text(complex(-4.6, 3.9), "reta ζ = 0,5 (θ = 60°)", color=GRAY)
p.vector(0, sd, color=BLUE, label="|s| = 4", lab_dx=4)
p.vector(complex(-4, 0), sd, color=GREEN, label="|s+4| = 4", lab_dx=-80, arc_r=16)
p.point(sd, "s_d", dx=8)
for z in (0, -4):
    p.pole(complex(z, 0))
Q["LG2"]["fig"] = fig(p.svg(), "O LGR sobe na vertical σ = −2. O ponto com ζ = 0,5 é onde essa vertical corta a reta de 60°: ωd = 2·tan 60°.")
s1, _, _ = polstep("polo", 0, sd); s2, _, _ = polstep("polo", complex(-4, 0), sd)
Q["LG2"]["steps"] += [s1, s2, r"Módulo: \(K = |s|\cdot|s+4| = 4\cdot4 = 16\) (os \(r\) do Pol são exatamente essas distâncias)"]

# ---------------- LG3 ----------------
pk = complex(-1, 2)
p = Plane((-4, 1.5), (-3, 3), title="Ângulo de partida de −1 + j2")
p.locus([1, 2], [1, 2, 5], kmax=300)
p.vector(complex(-1, -2), pk, color=BLUE, label="90°", lab_dx=0, arc_r=14)
p.vector(complex(-2, 0), pk, color=GREEN, label="63,4°", lab_dx=-48, arc_r=16)
d = math.radians(153.43)
p.line(pk, pk + 0.9 * complex(math.cos(d), math.sin(d)), color=RED, w=2.4)
p.text(pk + complex(-0.9, 0.55), "θ = 153,4°", color=RED, anchor="middle", weight=700)
p.pole(pk); p.pole(complex(-1, -2)); p.zero(complex(-2, 0))
Q["LG3"]["fig"] = fig(p.svg(), "Os vetores do outro polo (90°) e do zero (63,4°) até o polo de cima. O ramo sai do polo na direção de 153,4° (vermelho), contorna pela esquerda e chega ao zero em −2.")
s1, _, _ = polstep("o outro polo", complex(-1, -2), pk); s2, _, _ = polstep("o zero", complex(-2, 0), pk)
Q["LG3"]["steps"][1:3] = [s1, s2]

# ---------------- CP1 ----------------
sd = complex(-2, 4 * math.sqrt(0.75))
p = Plane((-5, 1), (-1, 4.5), title="1) Ângulos da planta em s_d")
p.line(0, complex(-2.4, 2.4 * math.sqrt(3)), color=GRAY, dash="5 4")
p.vector(0, sd, color=BLUE, label="120°", lab_dx=6, arc_r=18)
p.vector(complex(-2, 0), sd, color=GREEN, label="90°", lab_dx=-40, lab_at=0.35, arc_r=14)
p.point(sd, "s_d = −2 + j3,46", dx=8)
p.pole(0); p.pole(complex(-2, 0))
f1 = fig(p.svg(), "∠G(s_d) = −(120° + 90°) = −210°. Para s_d estar no LGR o total teria que dar −180°: faltam +30°.")
p = Plane((-5, 1), (-1, 4.5), title="2) Zero em −2 e polo em −4")
p.vector(complex(-2, 0), sd, color=GREEN, label="θz = 90°", lab_dx=6, lab_at=0.3, arc_r=14)
p.vector(complex(-4, 0), sd, color=ORANGE, label="θp = 60°", lab_dx=-66, lab_at=0.5, arc_r=16)
p.point(sd, "s_d", dx=8)
p.zero(complex(-2, 0)); p.pole(complex(-4, 0), color=ORANGE); p.pole(0)
f2 = fig(p.svg(), "O compensador dá θz − θp = 90° − 60° = +30°: exatamente o que faltava. O polo sai da tangente: p = 2 + 3,464/tan 60° = 4.")
p = Plane((-6, 1), (-5, 5), title="3) LGR antes (cinza) e depois (cor)")
p.locus([4], [1, 2, 0], kmax=200, color=GRAY)
p.locus([4], [1, 4, 0], kmax=200)
p.point(sd, "s_d", dx=8); p.point(sd.conjugate())
p.pole(0); p.pole(complex(-4, 0)); p.text(complex(-1, -4.4), "antes: σ = −1 · depois: σ = −2", color=GRAY)
f3 = fig(p.svg(), "Sem compensador o LGR sobe em σ = −1 (não passa por s_d). Com o avanço ele é empurrado para σ = −2 e passa por s_d.")
t, y1 = step([4], [1, 2, 4], 6); _, y2 = step([16], [1, 4, 16], 6)
f4 = fig(response([(t, y1, GRAY, "sem compensador"), (t, y2, RED, "com avanço")], 6, (0, 1.3), title="4) Degrau em malha fechada", hlines=[(1, GRAY, "")]),
         "Mesmo sobressinal (ζ = 0,5, cerca de 16%), mas a versão com avanço acomoda em cerca de 2 s em vez de 4 s.")
Q["CP1"]["sfig"] = [f1, f2, f3, f4]
a, _, _ = polstep("polo", 0, sd); b, _, _ = polstep("polo", complex(-2, 0), sd)
Q["CP1"]["steps"] = [a, b] + Q["CP1"]["steps"] + [r"Confira o polo com Pol: <b>Pol(2; 3,464)</b> (vetor de −4 até \(s_d\)) dá \(\theta = 60°\) ✓ e \(r = 4\) = \(|s_d + 4|\)"]

# ---------------- CP2 ----------------
p = Plane((-3, 0.5), (-2, 2), title="LGR antes (cinza) e com o atraso (cor)", grid=0.5)
p.locus([1.06], [1, 3, 2, 0], kmax=60, color=GRAY)
p.locus([1, 0.05], np.polymul([1, 0.0053], [1, 3, 2, 0]), kmax=60)
p.pole(0); p.pole(complex(-1, 0)); p.pole(complex(-2, 0))
p.point(complex(-0.3376, 0.5623), "polos dominantes", dx=8, dy=-6)
p.text(complex(-0.02, -0.35), "polo −0,0053 e zero −0,05 (quase em cima da origem)", anchor="end", color=RED, size=11)
Q["CP2"]["sfig"] = [fig(p.svg(), "As duas curvas quase coincidem: o par polo-zero do atraso está tão perto da origem que, visto dos polos dominantes, os dois vetores têm quase o mesmo ângulo e se anulam.")]
t = np.linspace(0, 25, 500)
from scipy import signal
def ramp(num, den):
    cl_den = np.polyadd(den, num)
    _, y, _ = signal.lsim((num, cl_den), t, t)
    return y
num_lag = [1.06, 1.06 * 0.05]; den_lag = list(np.polymul([1, 0.0053], [1, 3, 2, 0]))
t = np.linspace(0, 60, 900)
e1 = t - ramp([1.06], [1, 3, 2, 0]); e2 = t - ramp(num_lag, den_lag)
Q["CP2"]["sfig"].append(fig(response([(t, e1, GRAY, "erro sem atraso → 1/0,53 = 1,89"), (t, e2, RED, "com atraso → cai para ≈ 0,2")], 60, (0, 2.4), title="Erro à rampa ao longo do tempo"),
                            "O atraso multiplica K_v por β ≈ 9,4: o erro final cai de 1,89 para cerca de 0,2. Ele demora a cair (a 'cauda lenta' do polo perto da origem)."))
Q["CP2"]["steps"].append(r"Por que quase não muda o LGR: de \(s_d = -0{,}34 + j0{,}56\), <b>Pol(0,05 − 0,34; 0,56)</b> e <b>Pol(0,0053 − 0,34; 0,56)</b> dão ângulos de 117,4° e 121,2°: a diferença (≈ −3,8°) é o que o atraso tira, quase nada")

# ---------------- CP3 ----------------
sd = complex(-4, 4)
p = Plane((-10, 1), (-1, 5.5), title="PD: o zero dá os 45° que faltam")
p.vector(0, sd, color=BLUE, label="135°", lab_dx=8, arc_r=16)
p.vector(complex(-4, 0), sd, color=GREEN, label="90°", lab_dx=-38, lab_at=0.3, arc_r=14)
p.vector(complex(-8, 0), sd, color=ORANGE, label="θz = 45°", lab_dx=-70, arc_r=18)
p.point(sd, "s_d = −4 + j4", dx=8); p.pole(0); p.pole(complex(-4, 0)); p.zero(complex(-8, 0), color=ORANGE)
f1 = fig(p.svg(), "Planta: −(135° + 90°) = −225°. Falta +45°, e o PD só tem um zero: ele tem que ver s_d a 45°, então fica 4 unidades à esquerda de −4: em −8.")
p = Plane((-14, 1), (-7, 7), title="LGR de K(s+8)/[s(s+4)]", grid=2)
p.locus([1, 8], [1, 4, 0], kmax=500)
p.point(sd, "s_d", dx=8); p.point(sd.conjugate()); p.pole(0); p.pole(complex(-4, 0)); p.zero(complex(-8, 0))
f2 = fig(p.svg(), "Com o zero em −8 o LGR vira um círculo em volta do zero e passa por s_d.")
Q["CP3"]["sfig"] = [f1, f2]
a, _, _ = polstep("polo", 0, sd); b, _, _ = polstep("polo", complex(-4, 0), sd)
Q["CP3"]["steps"] = [a, b] + Q["CP3"]["steps"]

# ---------------- ZN1 ----------------
p = Plane((-7, 2), (-4, 4), title="LGR de K/[s(s+1)(s+5)]: cruza jω em K = 30")
p.locus([1], [1, 6, 5, 0], kmax=400)
p.point(complex(0, math.sqrt(5)), "K_cr = 30, ω = √5", dx=-8, anchor="end"); p.point(complex(0, -math.sqrt(5)))
for z in (0, -1, -5): p.pole(complex(z, 0))
Kp, Ti, Td = 18, 0.5 * 2 * math.pi / math.sqrt(5), 0.125 * 2 * math.pi / math.sqrt(5)
num = np.polymul([Kp * Td, Kp, Kp / Ti], [1]); den = np.polyadd(np.polymul([1, 0], [1, 6, 5, 0]), [0, 0] + list(num))
t, y = step(num, den, 12)
Q["ZN1"]["sfig"] = [fig(p.svg(), "O ganho crítico é onde o LGR do controle P cruza o eixo jω. Ali a malha oscila sem parar, com período 2π/√5 = 2,81 s."),
                    fig(response([(t, y, RED, "PID de Z-N")], 12, (0, 1.8), title="Degrau com o PID de Ziegler-Nichols", hlines=[(1, GRAY, "")]), "Sobressinal alto, típico de Z-N: é o ponto de partida, depois você ajusta.")]

# ---------------- ZN2 ----------------
t, y = step([1], np.polymul([4, 1], np.polymul([0.3, 1], [0.3, 1])), 20)
dy = np.gradient(y, t); i = int(np.argmax(dy)); m = dy[i]
L = t[i] - y[i] / m; Tt = 1 / m
def marks(X, Y):
    return [f'<line x1="{X(L):.1f}" y1="{Y(0):.1f}" x2="{X(L + Tt):.1f}" y2="{Y(1):.1f}" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="5 4"/>',
            f'<text x="{X(L / 2):.1f}" y="{Y(0) - 6:.1f}" font-size="12" font-weight="700" fill="{ORANGE}" text-anchor="middle">L</text>',
            f'<line x1="{X(L):.1f}" y1="{Y(1.08):.1f}" x2="{X(L + Tt):.1f}" y2="{Y(1.08):.1f}" stroke="{ORANGE}" stroke-width="1.6"/>',
            f'<text x="{X(L + Tt / 2):.1f}" y="{Y(1.08) - 6:.1f}" font-size="12" font-weight="700" fill="{ORANGE}" text-anchor="middle">T</text>']
Q["ZN2"]["fig"] = fig(response([(t, y, RED, None)], 20, (0, 1.25), title="Curva de reação (forma em S)", hlines=[(1, GRAY, "valor final")], vlines=[(L, ORANGE, ""), (L + Tt, ORANGE, "")], labels=marks),
                      "Trace a tangente no ponto de inflexão (tracejado azul). Onde ela corta o 0 dá o atraso L; onde chega ao valor final, L + T. Curva só ilustrativa.")

# ---------------- Moodle Ex. 12 ----------------
z = -math.log(0.1) / math.sqrt(math.pi ** 2 + math.log(0.1) ** 2); wn = 1 / z; wd = wn * math.sqrt(1 - z * z)
sd = complex(-1, wd)
a1 = deg(math.atan2(wd, 1)); a2 = deg(math.atan2(wd, 2)); phi = -180 + a1 + a2
wnP = 2.5 / z; KP = wnP ** 2 - 6; eP = 1 / (1 + KP / 6)
c2 = wn ** 2
pp = 3 * c2 / (60 - c2)
Kc = c2 - 3 * pp; zc = 54 * pp / Kc
Ki = 3 * c2; KpPI = c2
P2.append(dict(id="MD12", topic="compensadores", title="Moodle Ex. 12: P, atraso e PID para 1/(s²+5s+6)", fig=None,
    text=r"Para \(G_p(s) = \dfrac{1}{s^2 + 5s + 6}\) com H = 1, quer-se sobressinal de 10% e \(t_s = 4\) s. Determine (a) \(\zeta\), (b) \(\omega_d\) do polo desejado, (c) a deficiência angular \(\phi\) em \(s_d\), (d) o K de um controlador P que dá \(\zeta\) certo (sem acertar o \(t_s\)), (e) o erro ao degrau com esse P, (f) o polo p de \(G_c = K\dfrac{s+z}{s+p}\) que dá \(s_d\) e \(e(\infty) = 0{,}1\), (g) o K e (h) o z desse compensador, e (i) o \(K_i\) de um PI (\(K_d = 0\)) que dá \(s_d\) com erro zero.",
    hint=[r"\(\zeta = \dfrac{-\ln M_p}{\sqrt{\pi^2 + \ln^2M_p}}\), \(t_s = \dfrac{4}{\zeta\omega_n}\)",
          r"Ângulos: Pol(Δx; Δy) de cada polo até \(s_d\); \(\phi = -180° - \angle G(s_d)\)",
          r"Só P: o LGR é a vertical σ = −2,5; \(K = \omega_n^2 - 6\) com \(\omega_n = 2{,}5/\zeta\)",
          r"Compensador: \(K_p = \dfrac{Kz}{6p} = 9\); iguale \((s+2)(s+3)(s+p) + K(s+z)\) a \((s^2 + 2s + 2{,}862)(s + a)\)",
          r"PI: \(s^3 + 5s^2 + (6+K_p)s + K_i = (s^2 + 2s + 2{,}862)(s + 3)\)"],
    parts=[{"lab": "(a) ζ", "unit": "", "v": z, "tol": 0.02}, {"lab": "(b) ω_d", "unit": "rad/s", "v": wd, "tol": 0.02}, {"lab": "(c) φ", "unit": "°", "v": phi, "tol": 0.02},
           {"lab": "(d) K (só P)", "unit": "", "v": KP, "tol": 0.02}, {"lab": "(e) e(∞) com P", "unit": "", "v": eP, "tol": 0.02}, {"lab": "(f) p", "unit": "", "v": pp, "tol": 0.03},
           {"lab": "(g) K", "unit": "", "v": Kc, "tol": 0.02}, {"lab": "(h) z", "unit": "", "v": zc, "tol": 0.02}, {"lab": "(i) K_i", "unit": "", "v": Ki, "tol": 0.02}],
    steps=[rf"(a) \(\zeta = 2{{,}}303/3{{,}}895 = \mathbf{{{f(z,3)}}}\)",
           rf"(b) \(\sigma = \zeta\omega_n = 4/t_s = 1\) ⇒ \(\omega_n = 1/{f(z,3)} = {f(wn,3)}\); \(\omega_d = \omega_n\sqrt{{1-\zeta^2}} = \mathbf{{{f(wd,3)}}}\) ⇒ \(s_d = -1 \pm j{f(wd,3)}\)",
           rf"Calculadora: <b>Pol(Δx; Δy)</b> de cada polo até \(s_d\). Polo −2: Pol(1; {f(wd,3)}) ⇒ \(\theta = {f(a1,1)}°\). Polo −3: Pol(2; {f(wd,3)}) ⇒ \(\theta = {f(a2,1)}°\)",
           rf"(c) \(\angle G = -({f(a1,1)}° + {f(a2,1)}°) = {f(-a1-a2,1)}°\) ⇒ \(\phi = -180° + {f(a1+a2,1)}° = \mathbf{{{f(phi,1)}°}}\). Negativo: \(s_d\) está à direita do LGR, o compensador vai ser de <b>atraso</b>",
           rf"(d) Só com P o LGR é a vertical σ = −2,5. Na reta de ζ: \(\omega_n = 2{{,}}5/{f(z,3)} = {f(wnP,3)}\) e \(\omega_n^2 = 6 + K\) ⇒ \(K = \mathbf{{{f(KP,2)}}}\)",
           rf"(e) \(K_p = K/6 = {f(KP/6,3)}\) ⇒ \(e(\infty) = 1/(1 + K_p) = \mathbf{{{f(eP,3)}}}\). O P acerta o sobressinal, mas não o erro (e deixa \(t_s = 4/2{{,}}5 = 1{{,}}6\) s)",
           r"Compensador: \(e(\infty) = 0{,}1 \Rightarrow K_p = 9\). Com \(G_cG = \dfrac{K(s+z)}{(s+p)(s+2)(s+3)}\), em s = 0: \(K_p = \dfrac{Kz}{6p} = 9 \Rightarrow Kz = 54p\)",
           r"Caracteristica: \(s^3 + (5+p)s^2 + (6+5p+K)s + (6p+Kz) = (s^2 + 2s + 2{,}862)(s+a)\)",
           rf"s²: \(a = 3 + p\); s¹: \(K = 2{{,}}862 - 3p\); s⁰: \(60p = 2{{,}}862(3+p)\) ⇒ (f) \(p = \mathbf{{{f(pp,4)}}}\)",
           rf"(g) \(K = 2{{,}}862 - 3\cdot{f(pp,4)} = \mathbf{{{f(Kc,3)}}}\); (h) \(z = 54p/K = \mathbf{{{f(zc,3)}}}\). Como z > p, é atraso ✓",
           rf"(i) PI: s²: \(5 = 2 + a \Rightarrow a = 3\); s¹: \(6 + K_p = 2{{,}}862 + 6 \Rightarrow K_p = {f(KpPI,3)}\); s⁰: \(K_i = 3\cdot2{{,}}862 = \mathbf{{{f(Ki,3)}}}\)"],
    interp="O φ negativo avisa antes de qualquer conta que o pedido é mais lento do que a planta faz sozinha: por isso o compensador sai de atraso (polo mais perto da origem que o zero). No PI, o polo na origem zera o erro ao degrau e o zero posiciona os polos."))
p = Plane((-4, 0.5), (-2.5, 2.5), title="Ex. 12: s_d fica à direita do LGR do P", grid=0.5)
p.locus([1], [1, 5, 6], kmax=60, color=GRAY)
p.vector(complex(-2, 0), sd, color=BLUE, label=f"{f(a1,1)}°", lab_dx=4, arc_r=14)
p.vector(complex(-3, 0), sd, color=GREEN, label=f"{f(a2,1)}°", lab_dx=-46, lab_at=0.45, arc_r=18)
p.point(sd, "s_d = −1 + j1,36", dx=-8, dy=-10, anchor="end"); p.point(sd.conjugate())
p.pole(complex(-2, 0)); p.pole(complex(-3, 0)); p.text(complex(-2.5, -2.2), "LGR do P: vertical σ = −2,5", color=GRAY)
f1 = fig(p.svg(), "A soma dos ângulos dá só 88,1°, não 180°. O LGR do controle P (cinza) passa à esquerda de s_d: para chegar lá é preciso tirar ângulo (atraso).")
t = np.linspace(0, 8, 500)
def cl(num, den):
    _, y = signal.step((num, np.polyadd(den, num)), T=t); return y
yP = cl([KP], [1, 5, 6]); yC = cl([Kc, Kc * zc], np.polymul([1, pp], [1, 5, 6])); yI = cl([KpPI, Ki], [1, 5, 6, 0])
f2 = fig(response([(t, yP, GRAY, "só P (K = 11,9)"), (t, yC, BLUE, "atraso"), (t, yI, RED, "PI")], 8, (0, 1.2), title="Degrau: P × atraso × PI", hlines=[(1, GRAY, "")]),
         "Só P: rápido mas para em 0,66 (erro 0,34). Atraso: para em 0,9 (erro 0,1). PI: chega em 1 (erro zero). Os dois últimos acomodam em cerca de 4 s, como pedido.")
P2[-1]["sfig"] = [f1, f2]

# ---------------- Moodle Ex. 11 ----------------
pk = complex(-1, 1)
az = deg(cmath.phase(pk - 2)); ap = deg(cmath.phase(pk - 1)); ao = 90.0
th = 180 + 2 * az - ap - ao
th = (th + 180) % 360 - 180
r = np.roots([1, -6, -4, 4]); r = sorted([x.real for x in r if abs(x.imag) < 1e-9])
Kof = lambda s: -((s - 1) * (s * s + 2 * s + 2)) / (s - 2) ** 2
P2.append(dict(id="MD11", topic="lgr", title="Moodle Ex. 11: LGR com zero duplo no semiplano direito", fig=None,
    text=r"Para \(KG(s) = \dfrac{K(s-2)^2}{(s-1)(s^2 + 2s + 2)}\), determine (a) o ângulo de partida do polo \(-1 + j\) (entre −180° e 180°), (b) o ponto de chegada/saída do eixo real mais à esquerda e (c) o K nesse ponto. (d) Existe K > 0 que deixe a malha fechada estável? (1 = sim, 0 = não)",
    hint=[r"\(\theta_{part} = 180° + \sum\theta_z - \sum\theta_p\) (outros polos), cada ângulo com Pol(Δx; Δy)",
          r"\(K = -\dfrac{(s-1)(s^2+2s+2)}{(s-2)^2}\), \(dK/ds = 0\)", r"Equação característica: \(s^3 + (1+K)s^2 - 4Ks + (4K-2) = 0\)"],
    parts=[{"lab": "(a) θ_part", "unit": "°", "v": th, "tol": 0.02}, {"lab": "(b) s", "unit": "", "v": r[0], "tol": 0.02}, {"lab": "(c) K", "unit": "", "v": Kof(r[0]), "tol": 0.03}, {"lab": "(d) estável?", "unit": "", "v": 0, "tol": 0}],
    steps=[rf"Zero duplo em 2 (conta 2 vezes): <b>Pol(−3; 1)</b> ⇒ \(r = 3{{,}}162\), \(\theta = {f(az,2)}°\)",
           rf"Polo em 1: <b>Pol(−2; 1)</b> ⇒ \(r = 2{{,}}236\), \(\theta = {f(ap,2)}°\). Polo \(-1 - j\): <b>Pol(0; 2)</b> ⇒ \(\theta = 90°\)",
           rf"(a) \(\theta_{{part}} = 180° + 2\cdot{f(az,2)}° - {f(ap,2)}° - 90° = {f(180 + 2*az - ap - 90,1)}° \equiv \mathbf{{{f(th,1)}°}}\)",
           rf"\(dK/ds = 0 \Leftrightarrow s^3 - 6s^2 - 4s + 4 = 0\): raízes {f(r[0],3)}, {f(r[1],3)} e {f(r[2],3)} (esta dá K < 0, descarta)",
           rf"(b) \(s = \mathbf{{{f(r[0],3)}}}\); (c) \(K = \mathbf{{{f(Kof(r[0]),3)}}}\). A outra, \(s = {f(r[1],3)}\), tem \(K = {f(Kof(r[1]),3)}\)",
           r"(d) O coeficiente de s é \(-4K < 0\) para todo K > 0: com um coeficiente negativo já existe raiz no semiplano direito. Resposta: \(\mathbf{0}\) (nunca estável)"],
    interp="Zeros no semiplano direito puxam os ramos para lá quando K cresce. Como o polo em +1 já começa instável, nenhum ganho resolve: este sistema precisa de um compensador que mude polos e zeros."))
p = Plane((-3, 3.5), (-3, 3), title="LGR de K(s−2)²/[(s−1)(s²+2s+2)]", grid=1)
p.locus([1, -4, 4], [1, 1, 0, -2], kmax=400)
p.vector(complex(2, 0), pk, color=GREEN, label="161,6°", lab_dx=-10, lab_dy=-8, arc_r=14)
p.vector(complex(1, 0), pk, color=BLUE, label="153,4°", lab_dx=-30, lab_dy=16, arc_r=22)
p.vector(complex(-1, -1), pk, color=ORANGE, arc=False)
p.pole(pk); p.pole(complex(-1, -1)); p.pole(complex(1, 0)); p.zero(complex(2, 0))
p.point(complex(r[0], 0), "−1,08", color=RED, dy=16, dx=-16); p.point(complex(r[1], 0), "0,57", color=RED, dy=16, dx=-10)
P2[-1]["sfig"] = [fig(p.svg(), "Vetores do zero duplo (161,6°), do polo em 1 (153,4°) e do polo conjugado (90°) até −1 + j. Os ramos saem dos polos complexos, descem ao eixo real e acabam no zero duplo em +2, no semiplano direito.")]


# ---------------- Realocar polos: planta com polo duplo ----------------
sd = complex(-2, 2)
ad = deg(cmath.phase(sd + 1)); rd = abs(sd + 1)
phi = -180 + 2 * ad
zpd = 2 + 2 / math.tan(math.radians(phi)); Kpd = rd ** 2 / abs(sd + zpd)
tp = 180 - ad - 0  # ângulo que o polo do avanço precisa: -ad - tp = -180 -> tp = 180 - ad
tp = 180 - ad
plead = 2 + 2 / math.tan(math.radians(tp)); Kl = rd * abs(sd + plead)
P2.append(dict(id="RP1", topic="compensadores", title="Realocar os polos: planta com polo duplo", fig=None,
    text=r"A planta \(G(s) = \dfrac{1}{(s+1)^2}\) tem um <b>polo duplo</b> em −1. Com controle P os polos de malha fechada só andam na vertical σ = −1. Quer-se realocá-los para \(s_d = -2 \pm j2\) (\(\zeta = 0{,}707\), \(\omega_n = 2{,}83\)). Determine (a) o ângulo do vetor de UM dos polos em −1 até \(s_d\), (b) o ângulo total \(\angle G(s_d)\), (c) a deficiência angular \(\phi\), (d) o zero z de um PD \(G_c = K(s+z)\) que realoca os polos em \(s_d\), (e) o K desse PD. Outra opção: um avanço \(G_c = K_c\dfrac{s+1}{s+p}\) cujo zero cancela um dos polos em −1. Determine (f) p e (g) \(K_c\).",
    hint=[r"Polo duplo = dois polos no mesmo lugar: o vetor é o mesmo e o ângulo <b>conta duas vezes</b>",
          r"Pol(Δx; Δy) com Δx = −2 − (−1) = −1 e Δy = 2 − 0 = 2",
          r"\(\phi = -180° - \angle G(s_d)\); no PD o zero dá todo o φ: \(z = \sigma + \omega_d/\tan\phi\)",
          r"Módulo: \(K = \dfrac{|s_d+1|^2}{|s_d+z|}\)",
          r"Avanço com zero em −1: sobra 1 polo em −1; o polo novo precisa de \(\theta_p = 180° - 116{,}57°\)"],
    parts=[{"lab": "(a) θ de 1 polo", "unit": "°", "v": ad}, {"lab": "(b) ∠G(s_d)", "unit": "°", "v": -2 * ad}, {"lab": "(c) φ", "unit": "°", "v": phi},
           {"lab": "(d) z do PD", "unit": "", "v": zpd}, {"lab": "(e) K do PD", "unit": "", "v": Kpd}, {"lab": "(f) p do avanço", "unit": "", "v": plead}, {"lab": "(g) K_c", "unit": "", "v": Kl}],
    steps=[rf"Vetor de −1 até \(s_d\): \(\Delta x = -2 - (-1) = -1\), \(\Delta y = 2\). <b>Pol(−1; 2)</b> ⇒ \(r = \sqrt5 = {f(rd,3)}\), \(\theta = \mathbf{{{f(ad,2)}°}}\) (a). Δx negativo: o polo está à direita de \(s_d\), por isso o ângulo passa de 90°",
           rf"(b) O polo é duplo: são dois vetores iguais, um em cima do outro. Cada um tira \({f(ad,2)}°\): \(\angle G = -2\cdot{f(ad,2)}° = \mathbf{{{f(-2*ad,2)}°}}\)",
           rf"(c) \(\phi = -180° - ({f(-2*ad,2)}°) = \mathbf{{+{f(phi,2)}°}}\): falta ângulo positivo ⇒ zero (PD ou avanço)",
           rf"(d) PD: o zero sozinho dá os \({f(phi,2)}°\). \(\tan{f(phi,2)}° = {f(math.tan(math.radians(phi)),4)} = \dfrac{{\omega_d}}{{z - \sigma}} = \dfrac{{2}}{{z - 2}}\) ⇒ \(z = 2 + 2/{f(math.tan(math.radians(phi)),4)} = \mathbf{{{f(zpd,2)}}}\). Confira: <b>Pol(1,5; 2)</b> = \((2{{,}}5;\ {f(phi,2)}°)\) ✓",
           rf"(e) Módulo: \(K = \dfrac{{|s_d+1|\cdot|s_d+1|}}{{|s_d+{f(zpd,1)}|}} = \dfrac{{\sqrt5\cdot\sqrt5}}{{2{{,}}5}} = \mathbf{{{f(Kpd,2)}}}\). Confira: \((s+1)^2 + 2(s+3{{,}}5) = s^2 + 4s + 8\) ⇒ polos \(-2 \pm j2\) ✓",
           rf"Avanço com zero em −1: o zero cancela UM dos polos. Sobra \(\dfrac{{K_c}}{{(s+1)(s+p)}}\). O polo que sobrou dá \(-{f(ad,2)}°\); o novo polo precisa dar \(\theta_p = 180° - {f(ad,2)}° = {f(tp,2)}°\)",
           rf"(f) \(\tan{f(tp,2)}° = 2 = \dfrac{{2}}{{p - 2}}\) ⇒ \(p = \mathbf{{{f(plead,2)}}}\). Confira: <b>Pol(1; 2)</b> = \((\sqrt5;\ {f(tp,2)}°)\) ✓",
           rf"(g) \(K_c = |s_d+1|\cdot|s_d+3| = \sqrt5\cdot\sqrt5 = \mathbf{{{f(Kl,2)}}}\). Confira: \((s+1)(s+3) + 5 = s^2 + 4s + 8\) ✓"],
    interp="Realocar polos = escolher onde você quer os polos de malha fechada (s_d) e mudar a soma de ângulos até s_d entrar no LGR. Com polo duplo, o mesmo vetor aparece duas vezes: o ângulo e a distância contam em dobro. Repare que o PD e o avanço levam aos mesmos polos −2 ± j2, por caminhos diferentes."))
p = Plane((-4.5, 0.6), (-0.6, 3), title="1) O polo duplo vê s_d a 116,6° (duas vezes)", grid=1)
p.vector(complex(-1, 0), sd, color=BLUE, label="2 × 116,6°", lab_dx=4, lab_at=0.55, arc_r=22)
p.vector(complex(-1, 0), sd, color=BLUE, arc=False)
p.line(complex(-1, 0), complex(-2, 0), color=ORANGE, w=2.4); p.line(complex(-2, 0), sd, color=GREEN, w=2.4)
p.text(complex(-1.5, -0.35), "Δx = −1", color=ORANGE, weight=700); p.text(complex(-2.45, 1), "Δy = 2", color=GREEN, weight=700, anchor="end")
p.point(sd, "s_d = −2 + j2", dx=8)
p.pole(complex(-1, 0)); p.text(complex(-1, 0.28), "×2", weight=700)
f1 = fig(p.svg(), "Pol(−1; 2) = (√5; 116,6°). O polo é duplo, então são DOIS vetores iguais sobrepostos: ∠G = −2·116,6° = −233,1°. Faltam +53,1° para chegar em −180°.")
p = Plane((-4.5, 0.6), (-0.6, 3), title="2) PD: o zero em −3,5 dá os 53,1°", grid=1)
p.vector(complex(-1, 0), sd, color=BLUE, label="2 × 116,6°", lab_dx=6, lab_at=0.6, arc_r=16)
p.vector(complex(-zpd, 0), sd, color=ORANGE, label="+53,1°", lab_dx=-62, lab_at=0.45, arc_r=18)
p.point(sd, "s_d", dx=8); p.pole(complex(-1, 0)); p.text(complex(-1, 0.28), "×2", weight=700); p.zero(complex(-zpd, 0), color=ORANGE)
f2 = fig(p.svg(), "Total: +53,1° − 2·116,6° = −180° ✓. O zero fica onde a seta dele faz 53,1° com o eixo real: z = 2 + 2/tan 53,1° = 3,5.")
p = Plane((-7, 1), (-3.5, 3.5), title="3) LGR: só P (cinza) × com PD (cor)", grid=1)
p.locus([1], [1, 2, 1], kmax=100, color=GRAY)
p.locus([1, zpd], [1, 2, 1], kmax=300)
p.point(sd, "s_d", dx=8); p.point(sd.conjugate()); p.pole(complex(-1, 0)); p.text(complex(-1, 0.35), "×2", weight=700); p.zero(complex(-zpd, 0))
f3 = fig(p.svg(), "Só com P os polos sobem na vertical σ = −1 e nunca chegam em −2 ± j2. O zero do PD entorta o LGR num círculo que passa por s_d: os polos foram realocados.")
t = np.linspace(0, 6, 400)
_, y0 = signal.step(([1], [1, 2, 2]), T=t)
_, y1 = signal.step(([Kpd, Kpd * zpd], [1, 4, 8]), T=t); _, y2 = signal.step(([Kl], [1, 4, 8]), T=t)
f4 = fig(response([(t, y1, RED, "PD"), (t, y2, BLUE, "avanço"), (t, y0, GRAY, "só P (K = 1)")], 6, (0, 1.2), title="4) Degrau em malha fechada"),
         "PD e avanço têm os mesmos polos −2 ± j2 e acomodam em cerca de 2 s, contra 4 s do P. Nenhum chega em 1: não há integrador, então sobra erro ao degrau (PD para em 0,875, avanço em 0,625, P em 0,5). Para zerar esse erro, acrescente um atraso ou um I.")
P2[-1]["sfig"] = [f1, f2, f3, f4]

import re
def _fix(t):
    return re.sub(r"\\\((.*?)\\\)", lambda m: "\\(" + re.sub(r"(\d),(\d)", r"\1{,}\2", m.group(1)) + "\\)", t)
for q in P2:
    q["steps"] = [_fix(x) for x in q["steps"]]
    q["hint"] = [_fix(x) for x in q["hint"]]
    q["text"] = _fix(q["text"])
json.dump(P2, open("p2.json", "w"), ensure_ascii=False)
print("P2:", [q["id"] for q in P2])
