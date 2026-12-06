"""Banco de questões CAT169 Acionamentos Elétricos (notação Rashid). Respostas calculadas aqui."""
import json, math, cmath
pi = math.pi; r2 = math.sqrt(2); r3 = math.sqrt(3)

def f(x, d=2):
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def T(_s, **kw):
    for k, v in kw.items():
        _s = _s.replace("@" + k + "@", v if isinstance(v, str) else f(v))
    return _s

def mk():
    L = []
    def add(**q):
        q.setdefault("fig", None)
        for p in q["parts"]:
            p.setdefault("tol", 0.02)
        L.append(q)
    return L, add

# ============================ P1: eletrônica de potência ============================
P1, add = mk()

Vs, R = 127, 10; Vm = r2*Vs
Vdc = Vm/pi; Vr = Vm/2
add(id="RT1", topic="retificadores", title="Retificador monofásico de meia onda (carga R)",
    text=r"Um retificador monofásico de meia onda a diodo alimenta uma carga resistiva \(R = 10\ \Omega\) a partir de uma fonte de 127 V eficazes, 60 Hz. Determine (a) a tensão média na carga, (b) a tensão eficaz na carga, (c) a potência na carga e (d) a tensão de pico reversa no diodo.",
    hint=[r"\(V_m = \sqrt2\,V_s\)", r"Meia onda: \(V_{cc} = \dfrac{V_m}{\pi} = 0{,}318V_m\)", r"\(V_{rms} = \dfrac{V_m}{2}\)", r"\(P = V_{rms}^2/R\); PIV \(= V_m\)"],
    parts=[{"lab": "(a) V_cc", "unit": "V", "v": Vdc}, {"lab": "(b) V_rms", "unit": "V", "v": Vr}, {"lab": "(c) P", "unit": "W", "v": Vr**2/R}, {"lab": "(d) PIV", "unit": "V", "v": Vm}],
    steps=[T(r"\(V_m = \sqrt2\cdot127 = @m@\) V", m=f(Vm, 1)),
           T(r"(a) \(V_{cc} = @m@/\pi = \mathbf{@v@\ V}\)", m=f(Vm, 1), v=f(Vdc, 2)),
           T(r"(b) \(V_{rms} = @m@/2 = \mathbf{@v@\ V}\)", m=f(Vm, 1), v=f(Vr, 2)),
           T(r"(c) \(P = @v@^2/10 = \mathbf{@p@\ W}\)", v=f(Vr, 2), p=f(Vr**2/R, 1)),
           T(r"(d) No semiciclo negativo o diodo bloqueia toda a tensão: PIV \(= V_m = \mathbf{@m@\ V}\)", m=f(Vm, 1))],
    interp="A potência na carga usa o valor eficaz, não o médio: V_cc²/R daria só 327 W, mas o resistor dissipa 806 W. A diferença é a parte alternada (ripple), que não é útil para cargas CC.")

Vs, R = 220, 50; Vm = r2*Vs
add(id="RT2", topic="retificadores", title="Ponte monofásica a diodos",
    text=r"Uma ponte retificadora monofásica de onda completa (4 diodos) alimenta \(R = 50\ \Omega\) com 220 V eficazes. Determine (a) a tensão média, (b) a corrente média na carga, (c) a corrente média em cada diodo e (d) a tensão de pico reversa em cada diodo.",
    hint=[r"Onda completa: \(V_{cc} = \dfrac{2V_m}{\pi} = 0{,}9\,V_s\)", r"Cada diodo conduz meio ciclo: \(I_D = I_{cc}/2\)", r"Ponte: PIV \(= V_m\) (com center-tap seria \(2V_m\))"],
    parts=[{"lab": "(a) V_cc", "unit": "V", "v": 2*Vm/pi}, {"lab": "(b) I_cc", "unit": "A", "v": 2*Vm/pi/R}, {"lab": "(c) I_D", "unit": "A", "v": Vm/pi/R}, {"lab": "(d) PIV", "unit": "V", "v": Vm}],
    steps=[T(r"(a) \(V_{cc} = 2\cdot@m@/\pi = \mathbf{@v@\ V}\)", m=f(Vm, 1), v=f(2*Vm/pi, 1)),
           T(r"(b) \(I_{cc} = @v@/50 = \mathbf{@i@\ A}\)", v=f(2*Vm/pi, 1), i=f(2*Vm/pi/R, 3)),
           T(r"(c) \(I_D = @i@/2 = \mathbf{@d@\ A}\)", i=f(2*Vm/pi/R, 3), d=f(Vm/pi/R, 3)),
           T(r"(d) PIV \(= V_m = \mathbf{@m@\ V}\)", m=f(Vm, 1))],
    interp="A ponte dobra a tensão média em relação à meia onda e cada diodo leva só metade da corrente, por isso é a topologia padrão.")

V1, V2, R, L, fr = 220, 110, 25, 0.05, 60
Vm = r2*V2; w = 2*pi*fr
Vdc = 2*Vm/pi; Idc = Vdc/R
V2h = 4*Vm/(3*pi); Z2 = math.hypot(R, 2*w*L); I2 = V2h/Z2/r2
Irms = math.sqrt(Idc**2 + I2**2); P = Irms**2*R
add(id="RT3", topic="retificadores", title="Ponte com carga RL: harmônica e corrente eficaz",
    text=r"Uma ponte monofásica a diodos é alimentada pelo secundário de um transformador 220/110 V, 60 Hz, e alimenta uma carga \(R = 25\ \Omega\) em série com \(L = 50\) mH. Considerando só a primeira harmônica da tensão de saída (n = 2), determine (a) a corrente média, (b) o valor eficaz da corrente alternada fundamental (2ª harmônica), (c) a corrente eficaz total e (d) a potência entregue a R.",
    hint=[r"Série de Fourier da onda completa: \(v_o = \dfrac{2V_m}{\pi} - \dfrac{4V_m}{3\pi}\cos2\omega t - \dfrac{4V_m}{15\pi}\cos4\omega t - \dots\)", r"Corrente média: \(I_{cc} = V_{cc}/R\) (L não age em CC)", r"2ª harmônica: \(Z_2 = \sqrt{R^2 + (2\omega L)^2}\), \(I_2 = \dfrac{4V_m/3\pi}{\sqrt2\,Z_2}\)", r"\(I_{rms} = \sqrt{I_{cc}^2 + I_2^2}\), \(P = I_{rms}^2 R\)"],
    parts=[{"lab": "(a) I_cc", "unit": "A", "v": Idc}, {"lab": "(b) I_2 (rms)", "unit": "A", "v": I2}, {"lab": "(c) I_rms", "unit": "A", "v": Irms}, {"lab": "(d) P", "unit": "W", "v": P}],
    steps=[T(r"\(V_m = \sqrt2\cdot110 = @m@\) V; \(V_{cc} = 2V_m/\pi = @v@\) V", m=f(Vm, 2), v=f(Vdc, 2)),
           T(r"(a) \(I_{cc} = @v@/25 = \mathbf{@i@\ A}\)", v=f(Vdc, 2), i=f(Idc, 3)),
           T(r"Amplitude da 2ª harmônica: \(4V_m/3\pi = @a@\) V; \(2\omega L = @x@\ \Omega\) → \(Z_2 = @z@\ \Omega\)", a=f(V2h, 2), x=f(2*w*L, 2), z=f(Z2, 2)),
           T(r"(b) \(I_2 = \dfrac{@a@}{\sqrt2\cdot @z@} = \mathbf{@i@\ A}\)", a=f(V2h, 2), z=f(Z2, 2), i=f(I2, 3)),
           T(r"(c) \(I_{rms} = \sqrt{@a@^2 + @b@^2} = \mathbf{@c@\ A}\)", a=f(Idc, 3), b=f(I2, 3), c=f(Irms, 3)),
           T(r"(d) \(P = @c@^2\cdot25 = \mathbf{@p@\ W}\)", c=f(Irms, 3), p=f(P, 1))],
    interp="O indutor quase não muda a média, mas filtra as harmônicas: quanto maior 2ωL, menor a ondulação de corrente. Por isso a corrente eficaz fica muito próxima da média.")

Vs, al = 220, 60; Vm = r2*Vs
Vdc = Vm/(2*pi)*(1+math.cos(math.radians(al)))
add(id="RT4", topic="retificadores", title="Retificador controlado de meia onda (tiristor)",
    text=r"Um retificador monofásico de meia onda com tiristor alimenta uma carga resistiva \(R = 20\ \Omega\) a partir de 220 V eficazes, com ângulo de disparo \(\alpha = 60°\). Determine (a) a tensão média na carga e (b) a corrente média.",
    hint=[r"\(V_{cc} = \dfrac{V_m}{2\pi}(1 + \cos\alpha)\)", r"Com α = 0 vira o retificador a diodo: \(V_m/\pi\)"],
    parts=[{"lab": "(a) V_cc", "unit": "V", "v": Vdc}, {"lab": "(b) I_cc", "unit": "A", "v": Vdc/20}],
    steps=[T(r"\(V_m = @m@\) V", m=f(Vm, 1)), T(r"(a) \(V_{cc} = \dfrac{@m@}{2\pi}(1 + 0{,}5) = \mathbf{@v@\ V}\)", m=f(Vm, 1), v=f(Vdc, 2)), T(r"(b) \(I_{cc} = @v@/20 = \mathbf{@i@\ A}\)", v=f(Vdc, 2), i=f(Vdc/20, 3))],
    interp="O ângulo de disparo atrasa o início da condução e reduz a área da tensão na carga. É assim que se controla a tensão média sem perdas em resistores.")

VL = 400; Vdc3 = 3*r2*VL/pi
add(id="RT5", topic="retificadores", title="Ponte trifásica a diodos (estação de recarga)",
    text=r"Numa estação de recarga de veículos elétricos, a tensão de linha na entrada de um retificador trifásico em ponte a diodos (ponte de Graetz) é 400 V eficazes. Determine (a) a tensão CC no barramento e (b) a tensão de bloqueio (pico reverso) dos diodos.",
    hint=[r"\(V_{cc} = \dfrac{3\sqrt2\,V_L}{\pi} = 1{,}35\,V_L = \dfrac{3\sqrt3\,V_m}{\pi}\) (V_m = pico de fase)", r"Cada diodo bloqueia o pico da tensão de linha: \(\sqrt2\,V_L\)"],
    parts=[{"lab": "(a) V_cc", "unit": "V", "v": Vdc3}, {"lab": "(b) PIV", "unit": "V", "v": r2*VL}],
    steps=[T(r"(a) \(V_{cc} = 3\sqrt2\cdot400/\pi = \mathbf{@v@\ V}\)", v=f(Vdc3, 1)), T(r"(b) PIV \(= \sqrt2\cdot400 = \mathbf{@p@\ V}\)", p=f(r2*VL, 1))],
    interp="A saída trifásica tem 6 pulsos por ciclo, então a ondulação é pequena (a tensão fica entre 0,866 e 1 vez o pico de linha).")

Vf, Vd = 220, 400; Vm = r2*Vf; Vmax = 3*r3*Vm/pi
al = math.degrees(math.acos(Vd/Vmax))
add(id="RT6", topic="retificadores", title="Ângulo de disparo do retificador trifásico controlado",
    text=r"Um retificador trifásico controlado em ponte (6 tiristores) é alimentado por uma rede com 220 V eficazes de fase. O barramento CC deve ficar em 400 V. Determine (a) a máxima tensão média possível (α = 0) e (b) o ângulo de disparo necessário.",
    hint=[r"\(V_{cc} = \dfrac{3\sqrt3\,V_m}{\pi}\cos\alpha\), com \(V_m = \sqrt2\,V_{fase}\)", r"\(\alpha = \arccos\left(\dfrac{V_{cc}}{V_{cc,máx}}\right)\)"],
    parts=[{"lab": "(a) V_cc máx", "unit": "V", "v": Vmax}, {"lab": "(b) α", "unit": "°", "v": al, "tol": 0.02}],
    steps=[T(r"\(V_m = \sqrt2\cdot220 = @m@\) V", m=f(Vm, 1)), T(r"(a) \(V_{cc,máx} = 3\sqrt3\cdot @m@/\pi = \mathbf{@v@\ V}\)", m=f(Vm, 1), v=f(Vmax, 1)),
           T(r"(b) \(\cos\alpha = 400/@v@ = @c@\) → \(\alpha = \mathbf{@a@°}\)", v=f(Vmax, 1), c=f(Vd/Vmax, 4), a=f(al, 1))],
    interp="Com tiristores a tensão média vai de +V_máx (α = 0) até −V_máx (α = 180°). Para α > 90° o conversor inverte, devolvendo energia à rede (modo regenerativo).")

Vs, Va, fs, dI = 540, 400, 50e3, 1.0
k = Va/Vs; Lb = Va*(Vs-Va)/(fs*dI*Vs); dV = 0.05*Va; Cb = dI/(8*fs*dV)
add(id="CC1", topic="cccc", title="Conversor buck: ciclo de trabalho, L e C",
    text=r"Um conversor buck abaixa o barramento de 540 V para 400 V, que carrega uma bateria. A frequência de chaveamento é 50 kHz, a ondulação de corrente no indutor deve ser 1 A e a ondulação da tensão de saída 5%. Determine (a) o ciclo de trabalho k, (b) a indutância L e (c) a capacitância C.",
    hint=[r"Buck: \(V_a = k\,V_s\)", r"\(\Delta I = \dfrac{V_a(V_s - V_a)}{f\,L\,V_s}\)", r"\(\Delta V_c = \dfrac{\Delta I}{8 f C}\)"],
    parts=[{"lab": "(a) k", "unit": "", "v": k}, {"lab": "(b) L", "unit": "mH", "v": Lb*1e3}, {"lab": "(c) C", "unit": "μF", "v": Cb*1e6}],
    steps=[T(r"(a) \(k = 400/540 = \mathbf{@k@}\)", k=f(k, 4)),
           T(r"(b) \(L = \dfrac{400\cdot140}{50\,000\cdot1\cdot540} = \mathbf{@l@\ mH}\)", l=f(Lb*1e3, 3)),
           T(r"(c) \(\Delta V_c = 0{,}05\cdot400 = 20\) V → \(C = \dfrac{1}{8\cdot50\,000\cdot20} = \mathbf{@c@\ \mu F}\)", c=f(Cb*1e6, 3))],
    interp="Frequência de chaveamento alta reduz L e C (componentes menores e mais baratos), à custa de mais perdas de comutação nas chaves.")

Vs, Va = 100, 600; kb = 1 - Vs/Va
add(id="CC2", topic="cccc", title="Escolha e cálculo do conversor (bateria → barramento)",
    text=r"Um banco de baterias de 100 V deve alimentar um barramento CC de 600 V. (a) Qual conversor usar? (b) Qual o ciclo de trabalho? (c) Qual o ganho estático?",
    hint=[r"Saída maior que a entrada, mesma polaridade → elevador (boost)", r"Boost: \(V_a = \dfrac{V_s}{1-k}\)", r"Ganho estático \(G = V_a/V_s\)"],
    parts=[{"lab": "(a) Conversor", "mc": ["Buck", "Boost", "Buck-boost", "Retificador"], "v": 1}, {"lab": "(b) k", "unit": "", "v": kb}, {"lab": "(c) G", "unit": "", "v": Va/Vs}],
    steps=[r"(a) Precisa elevar 100 → 600 V sem inverter polaridade: \(\mathbf{boost}\)",
           T(r"(b) \(600 = 100/(1-k)\) → \(k = 1 - 1/6 = \mathbf{@k@}\)", k=f(kb, 4)),
           r"(c) \(G = 600/100 = \mathbf{6}\)"],
    interp="Ganhos muito altos exigem k perto de 1, onde perdas e esforços nas chaves crescem muito. Na prática, ganhos acima de ~5 costumam usar topologias com transformador.")

Vs, k, fs, L, C, R = 24, 0.4, 20e3, 200e-6, 100e-6, 5
Va = -Vs*k/(1-k); Ia = abs(Va)/R; dVc = Ia*k/(fs*C); dI = Vs*k/(fs*L)
IL = Ia/(1-k); Ip = IL + dI/2; Lc = (1-k)**2*R/(2*fs); Cc = k/(2*fs*R)
add(id="CC3", topic="cccc", title="Conversor buck-boost completo",
    text=r"Um conversor buck-boost tem \(V_s = 24\) V, k = 0,4, f = 20 kHz, L = 200 μH, C = 100 μF e carga R = 5 Ω. Determine (a) a tensão média de saída \(V_a\), (b) a ondulação da tensão \(\Delta V_c\), (c) a ondulação da corrente no indutor \(\Delta I\), (d) a corrente de pico no transistor \(I_p\), (e) a indutância crítica \(L_c\) e (f) a capacitância crítica \(C_c\).",
    hint=[r"\(V_a = -\dfrac{V_s\,k}{1-k}\) (polaridade invertida)", r"\(\Delta V_c = \dfrac{I_a\,k}{f C}\), \(\Delta I = \dfrac{V_s\,k}{f L}\)", r"\(I_L = \dfrac{I_a}{1-k}\), \(I_p = I_L + \dfrac{\Delta I}{2}\)", r"\(L_c = \dfrac{(1-k)^2 R}{2f}\), \(C_c = \dfrac{k}{2fR}\)"],
    parts=[{"lab": "(a) V_a", "unit": "V", "v": Va}, {"lab": "(b) ΔV_c", "unit": "V", "v": dVc}, {"lab": "(c) ΔI", "unit": "A", "v": dI}, {"lab": "(d) I_p", "unit": "A", "v": Ip}, {"lab": "(e) L_c", "unit": "μH", "v": Lc*1e6}, {"lab": "(f) C_c", "unit": "μF", "v": Cc*1e6}],
    steps=[T(r"(a) \(V_a = -24\cdot0{,}4/0{,}6 = \mathbf{@v@\ V}\); \(I_a = 16/5 = @i@\) A", v=f(Va, 2), i=f(Ia, 2)),
           T(r"(b) \(\Delta V_c = \dfrac{@i@\cdot0{,}4}{20\,000\cdot100\times10^{-6}} = \mathbf{@d@\ V}\)", i=f(Ia, 2), d=f(dVc, 3)),
           T(r"(c) \(\Delta I = \dfrac{24\cdot0{,}4}{20\,000\cdot200\times10^{-6}} = \mathbf{@d@\ A}\)", d=f(dI, 2)),
           T(r"(d) \(I_L = @i@/0{,}6 = @l@\) A → \(I_p = @l@ + @h@ = \mathbf{@p@\ A}\)", i=f(Ia, 2), l=f(IL, 3), h=f(dI/2, 2), p=f(Ip, 3)),
           T(r"(e) \(L_c = \dfrac{0{,}6^2\cdot5}{2\cdot20\,000} = \mathbf{@l@\ \mu H}\); (f) \(C_c = \dfrac{0{,}4}{2\cdot20\,000\cdot5} = \mathbf{@c@\ \mu F}\)", l=f(Lc*1e6, 1), c=f(Cc*1e6, 2))],
    interp="L > L_c garante condução contínua no indutor; C > C_c garante tensão contínua no capacitor. Com k < 0,5 o buck-boost abaixa a tensão; com k > 0,5, eleva.")

add(id="CH1", topic="chaves", title="Chaves estáticas: características",
    text=r"Responda sobre os dispositivos semicondutores de potência: (a) qual dispositivo, depois de disparado pelo gatilho, só desliga quando a corrente cai abaixo da corrente de manutenção? (b) Qual tem a maior frequência de chaveamento, típica de fontes chaveadas de baixa tensão? (c) Qual combina controle por tensão no gatilho com baixa queda em condução, sendo o padrão em inversores de média potência?",
    hint=[r"SCR: liga pelo gatilho, desliga por comutação natural/forçada", r"MOSFET: portadores majoritários, comutação muito rápida", r"IGBT: entrada tipo MOSFET + condução tipo TBJ"],
    parts=[{"lab": "(a)", "mc": ["MOSFET", "SCR (tiristor)", "IGBT", "Diodo"], "v": 1}, {"lab": "(b)", "mc": ["SCR", "GTO", "MOSFET", "TBJ"], "v": 2}, {"lab": "(c)", "mc": ["IGBT", "Diodo", "SCR", "UJT"], "v": 0}],
    steps=[r"(a) \(\mathbf{SCR}\): o gatilho só liga; para desligar, a corrente de anodo precisa cair abaixo de \(I_H\) (fim do semiciclo, comutação natural).",
           r"(b) \(\mathbf{MOSFET}\): sem armazenamento de cargas minoritárias, chaveia de dezenas de kHz a MHz.",
           r"(c) \(\mathbf{IGBT}\): gatilho isolado (comando por tensão, como o MOSFET) e baixa queda em condução (como o TBJ)."],
    interp="Regra prática: rede (60 Hz, alta potência) → diodos e SCRs; conversores CC-CC de baixa tensão → MOSFET; inversores e acionamentos de motores → IGBT.")

json.dump(P1, open("p1.json", "w"), ensure_ascii=False)

# ============================ P2: acionamento de máquinas CC ============================
P2, add = mk()

Vs, Ra, Rf, Kv, TL, n = 220, 0.15, 200, 1.0, 60, 800
Vm = r2*Vs; Vf = 2*Vm/pi; If = Vf/Rf; w = n*2*pi/60
Ia = TL/(Kv*If); Eg = Kv*If*w; Va = Eg + Ra*Ia
ca = Va*pi/Vm - 1; aa = math.degrees(math.acos(ca))
add(id="MC1", topic="maqcc", title="Motor CC com semiconversores monofásicos",
    text=r"Um motor CC de excitação independente tem armadura e campo alimentados por semiconversores monofásicos a partir de 220 V, 60 Hz. A corrente de campo é ajustada ao máximo possível. \(R_a = 0{,}15\ \Omega\), \(R_f = 200\ \Omega\), \(K_v = 1{,}0\) V/(A·rad/s). A carga exige 60 N·m a 800 rpm; atrito e perdas a vazio desprezíveis, correntes contínuas. Determine (a) a corrente de campo, (b) a corrente de armadura, (c) a tensão de armadura e (d) o ângulo de disparo \(\alpha_a\).",
    hint=[r"Semiconversor: \(V = \dfrac{V_m}{\pi}(1 + \cos\alpha)\); máximo com α = 0: \(2V_m/\pi\)", r"\(I_f = V_f/R_f\)", r"\(T_d = K_v I_f I_a\), \(E_g = K_v I_f\,\omega\)", r"\(V_a = E_g + R_a I_a\)"],
    parts=[{"lab": "(a) I_f", "unit": "A", "v": If}, {"lab": "(b) I_a", "unit": "A", "v": Ia}, {"lab": "(c) V_a", "unit": "V", "v": Va}, {"lab": "(d) α_a", "unit": "°", "v": aa}],
    steps=[T(r"\(V_m = @m@\) V; campo com α = 0: \(V_f = 2V_m/\pi = @f@\) V", m=f(Vm, 2), f=f(Vf, 2)),
           T(r"(a) \(I_f = @f@/200 = \mathbf{@i@\ A}\)", f=f(Vf, 2), i=f(If, 4)),
           T(r"(b) \(I_a = \dfrac{60}{1{,}0\cdot @i@} = \mathbf{@a@\ A}\)", i=f(If, 4), a=f(Ia, 2)),
           T(r"\(\omega = 800\cdot2\pi/60 = @w@\) rad/s; \(E_g = 1{,}0\cdot @i@\cdot @w@ = @e@\) V", w=f(w, 2), i=f(If, 4), e=f(Eg, 2)),
           T(r"(c) \(V_a = @e@ + 0{,}15\cdot @a@ = \mathbf{@v@\ V}\)", e=f(Eg, 2), a=f(Ia, 2), v=f(Va, 2)),
           T(r"(d) \(\cos\alpha_a = \dfrac{\pi V_a}{V_m} - 1 = @c@\) → \(\alpha_a = \mathbf{@g@°}\)", c=f(ca, 4), g=f(aa, 1))],
    interp="Para baixa velocidade a força contraeletromotriz E_g é pequena, então o conversor precisa de tensão baixa (α grande). Velocidade ≈ proporcional à tensão de armadura.")

hp, Vr_, n, VLs, Ra, Rf, Kv = 15, 240, 1750, 208, 0.3, 220, 0.9
Vf = 3*r2*VLs/pi; If = Vf/Rf; w = n*2*pi/60; Pn = hp*746
Td = Pn/w; Ia = Td/(Kv*If); Eg = Kv*If*w; Va = Eg + Ra*Ia; ca = Va/Vf; aa = math.degrees(math.acos(ca))
Ia0 = 0.1*Ia; w0 = (Va - Ra*Ia0)/(Kv*If); n0 = w0*60/(2*pi)
add(id="MC2", topic="maqcc", title="Conversor completo trifásico: disparo e velocidade a vazio",
    text=r"Um motor CC de excitação independente de 15 hp, 240 V, 1750 rpm é acionado por um conversor completo trifásico; o campo também é alimentado por um conversor completo trifásico, ajustado ao máximo. A entrada é trifásica, 208 V de linha, 60 Hz. \(R_a = 0{,}3\ \Omega\), \(R_f = 220\ \Omega\), \(K_v = 0{,}9\) V/(A·rad/s). Determine (a) a corrente de campo, (b) o ângulo de disparo da armadura para potência nominal na velocidade nominal e (c) a velocidade a vazio (mesmo α, corrente de armadura a vazio = 10% da nominal), em rpm.",
    hint=[r"Completo trifásico: \(V = \dfrac{3\sqrt2\,V_L}{\pi}\cos\alpha\)", r"\(T_d = P/\omega\), \(I_a = T_d/(K_vI_f)\)", r"A vazio: \(\omega_0 = \dfrac{V_a - R_a I_{a0}}{K_v I_f}\)"],
    parts=[{"lab": "(a) I_f", "unit": "A", "v": If}, {"lab": "(b) α_a", "unit": "°", "v": aa}, {"lab": "(c) n_0", "unit": "rpm", "v": n0}],
    steps=[T(r"Campo (α = 0): \(V_f = 3\sqrt2\cdot208/\pi = @f@\) V → (a) \(I_f = \mathbf{@i@\ A}\)", f=f(Vf, 2), i=f(If, 4)),
           T(r"\(\omega = @w@\) rad/s; \(T_d = 15\cdot746/@w@ = @t@\) N·m; \(I_a = @t@/(0{,}9\cdot @i@) = @a@\) A", w=f(w, 2), t=f(Td, 2), i=f(If, 4), a=f(Ia, 2)),
           T(r"\(E_g = 0{,}9\cdot @i@\cdot @w@ = @e@\) V; \(V_a = @e@ + 0{,}3\cdot @a@ = @v@\) V", i=f(If, 4), w=f(w, 2), e=f(Eg, 2), a=f(Ia, 2), v=f(Va, 2)),
           T(r"(b) \(\cos\alpha_a = @v@/@f@ = @c@\) → \(\alpha_a = \mathbf{@g@°}\)", v=f(Va, 2), f=f(Vf, 2), c=f(ca, 4), g=f(aa, 1)),
           T(r"(c) \(\omega_0 = \dfrac{@v@ - 0{,}3\cdot @a0@}{0{,}9\cdot @i@} = @w0@\) rad/s = \(\mathbf{@n@\ rpm}\)", v=f(Va, 2), a0=f(Ia0, 3), i=f(If, 4), w0=f(w0, 2), n=f(n0, 0))],
    interp="Ao tirar a carga, a corrente cai e a queda R_a·I_a diminui: a velocidade sobe um pouco. A diferença percentual é a regulação de velocidade em malha aberta.")

Vs, k, Ra, Kv, Ia, If = 500, 0.55, 0.06, 1.4, 200, 2.2
Va = k*Vs; Pi = Va*Ia; Is = k*Ia; Req = Vs/Is; Eg = Va - Ra*Ia; w = Eg/(Kv*If); Td = Kv*If*Ia
add(id="MC3", topic="maqcc", title="Acionamento com conversor CC-CC (chopper)",
    text=r"Um motor CC de excitação independente é alimentado por um conversor CC-CC a partir de 500 V CC. \(R_a = 0{,}06\ \Omega\), \(K_v = 1{,}4\) V/(A·rad/s), corrente média de armadura 200 A (sem ondulação) e \(I_f = 2{,}2\) A. Com ciclo de trabalho de 55%, determine (a) a potência de entrada, (b) a resistência equivalente vista pela fonte, (c) a velocidade em rpm e (d) o torque desenvolvido.",
    hint=[r"\(V_a = k\,V_s\)", r"\(P_i = V_a I_a = V_s I_s\), com \(I_s = k I_a\)", r"\(R_{eq} = V_s/I_s\)", r"\(\omega = \dfrac{V_a - R_aI_a}{K_v I_f}\), \(T_d = K_v I_f I_a\)"],
    parts=[{"lab": "(a) P_i", "unit": "kW", "v": Pi/1000}, {"lab": "(b) R_eq", "unit": "Ω", "v": Req}, {"lab": "(c) n", "unit": "rpm", "v": w*60/(2*pi)}, {"lab": "(d) T_d", "unit": "N·m", "v": Td}],
    steps=[T(r"\(V_a = 0{,}55\cdot500 = @v@\) V → (a) \(P_i = @v@\cdot200 = \mathbf{@p@\ kW}\)", v=f(Va, 0), p=f(Pi/1000, 1)),
           T(r"(b) \(I_s = 0{,}55\cdot200 = 110\) A → \(R_{eq} = 500/110 = \mathbf{@r@\ \Omega}\)", r=f(Req, 3)),
           T(r"(c) \(E_g = 275 - 0{,}06\cdot200 = @e@\) V; \(\omega = @e@/(1{,}4\cdot2{,}2) = @w@\) rad/s = \(\mathbf{@n@\ rpm}\)", e=f(Eg, 0), w=f(w, 2), n=f(w*60/(2*pi), 1)),
           T(r"(d) \(T_d = 1{,}4\cdot2{,}2\cdot200 = \mathbf{@t@\ N·m}\)", t=f(Td, 0))],
    interp="O chopper funciona como um 'transformador CC': a fonte fornece só k·I_a de corrente média e vê uma resistência equivalente R_eq = V_s/(k·I_a). Mudando k você controla a velocidade sem perdas resistivas.")

Vt, Rm, T1, I1, T2 = 220, 0.4, 20, 25, 30
Kv = T1/I1**2; I2 = math.sqrt(T2/Kv); w2 = (Vt - Rm*I2)/(Kv*I2); n2 = w2*60/(2*pi)
add(id="MC4", topic="maqcc", title="Motor CC série: nova velocidade com mais carga",
    text=r"Um motor CC série de 220 V tem resistência total (campo + armadura) \(R_m = 0{,}4\ \Omega\). Ele desenvolve 20 N·m com corrente de 25 A. Se a carga passar a exigir 30 N·m, determine (a) a constante \(K_v\), (b) a nova corrente e (c) a nova velocidade em rpm.",
    hint=[r"Série: \(I_f = I_a\) → \(T_d = K_v I_a^2\)", r"\(E_g = K_v I_a\,\omega\)", r"\(V_a = E_g + R_m I_a\) → \(\omega = \dfrac{V_a - R_m I_a}{K_v I_a}\)"],
    parts=[{"lab": "(a) K_v", "unit": "", "v": Kv}, {"lab": "(b) I_a", "unit": "A", "v": I2}, {"lab": "(c) n", "unit": "rpm", "v": n2}],
    steps=[r"(a) \(K_v = 20/25^2 = \mathbf{0{,}032}\)",
           T(r"(b) \(I_a = \sqrt{30/0{,}032} = \mathbf{@i@\ A}\)", i=f(I2, 2)),
           T(r"(c) \(\omega = \dfrac{220 - 0{,}4\cdot @i@}{0{,}032\cdot @i@} = @w@\) rad/s = \(\mathbf{@n@\ rpm}\)", i=f(I2, 2), w=f(w2, 2), n=f(n2, 0))],
    interp="No motor série o torque cresce com o quadrado da corrente: ótimo torque de partida (tração), mas a velocidade dispara a vazio. Nunca opere um motor série sem carga.")

Pn, Vn, n, If, Kv, Rm, B, K1, K2 = 30e3, 240, 1750, 1.2, 0.95, 0.08, 0.25, 0.1, 120
w = n*2*pi/60; TL = Pn/w; Kb = Kv*If; den = Rm*B + Kb**2 + K1*K2*Kb
Vr = w*den/(K2*Kb); wc = (K2*Kb*Vr - Rm*TL)/den; wd = (K2*Kb*Vr - Rm*1.1*TL)/den
add(id="MC5", topic="maqcc", title="Controle de velocidade em malha fechada",
    text=r"Um motor CC de excitação independente de 30 kW, 240 V, 1750 rpm é controlado em malha fechada. \(I_f = 1{,}2\) A constante, \(K_v = 0{,}95\) V/(A·rad/s), \(R_m = 0{,}08\ \Omega\), \(B = 0{,}25\) N·m/(rad/s). Ganho do sensor de velocidade \(K_1 = 0{,}1\) V/(rad/s) e do conversor \(K_2 = 120\). Determine (a) o torque nominal, (b) a tensão de referência \(V_r\) para a velocidade nominal (a vazio), (c) a velocidade (rpm) quando o motor desenvolve o torque nominal com esse \(V_r\) e (d) com torque 10% acima do nominal.",
    hint=[r"\(K_b = K_v I_f\)", r"Regime permanente: \(\omega = \dfrac{K_2K_bV_r - R_m T_L}{R_mB + K_b^2 + K_1K_2K_b}\)", r"Com \(T_L = 0\): \(V_r = \dfrac{\omega\,(R_mB + K_b^2 + K_1K_2K_b)}{K_2K_b}\)"],
    parts=[{"lab": "(a) T_L", "unit": "N·m", "v": TL}, {"lab": "(b) V_r", "unit": "V", "v": Vr}, {"lab": "(c) n", "unit": "rpm", "v": wc*60/(2*pi), "tol": 0.005}, {"lab": "(d) n (+10%)", "unit": "rpm", "v": wd*60/(2*pi), "tol": 0.005}],
    steps=[T(r"\(\omega = @w@\) rad/s → (a) \(T_L = 30\,000/@w@ = \mathbf{@t@\ N·m}\)", w=f(w, 2), t=f(TL, 2)),
           T(r"\(K_b = 1{,}14\); denominador \(= 0{,}08\cdot0{,}25 + 1{,}14^2 + 0{,}1\cdot120\cdot1{,}14 = @d@\)", d=f(den, 4)),
           T(r"(b) \(V_r = \dfrac{@w@\cdot @d@}{120\cdot1{,}14} = \mathbf{@v@\ V}\)", w=f(w, 2), d=f(den, 4), v=f(Vr, 3)),
           T(r"(c) \(\omega = \dfrac{120\cdot1{,}14\cdot @v@ - 0{,}08\cdot @t@}{@d@} = @x@\) rad/s = \(\mathbf{@n@\ rpm}\)", v=f(Vr, 3), t=f(TL, 2), d=f(den, 4), x=f(wc, 2), n=f(wc*60/(2*pi), 1)),
           T(r"(d) Com \(1{,}1T_L\): \(\omega = @x@\) rad/s = \(\mathbf{@n@\ rpm}\)", x=f(wd, 2), n=f(wd*60/(2*pi), 1))],
    interp="A realimentação faz a velocidade quase não cair com a carga (só alguns rpm). Em malha aberta a queda seria R_m·T_L/K_b² ≈ 10 rad/s: o ganho K₁K₂ divide esse erro.")

Va, Ra, Kb, Ia = 220, 0.5, 1.1, 20
w = (Va - Ra*Ia)/Kb
add(id="MC6", topic="maqcc", title="Equações básicas do motor de excitação independente",
    text=r"Um motor CC de excitação independente recebe \(V_a = 220\) V, tem \(R_a = 0{,}5\ \Omega\) e \(K_vI_f = 1{,}1\) V·s/rad. Com \(I_a = 20\) A, determine (a) a força contraeletromotriz, (b) a velocidade em rpm, (c) o torque e (d) a potência desenvolvida.",
    hint=[r"\(V_a = E_g + R_aI_a\)", r"\(E_g = K_vI_f\,\omega\), \(T_d = K_vI_f\,I_a\)", r"\(P_d = E_gI_a = T_d\,\omega\)"],
    parts=[{"lab": "(a) E_g", "unit": "V", "v": Va - Ra*Ia}, {"lab": "(b) n", "unit": "rpm", "v": w*60/(2*pi)}, {"lab": "(c) T_d", "unit": "N·m", "v": Kb*Ia}, {"lab": "(d) P_d", "unit": "kW", "v": (Va-Ra*Ia)*Ia/1000}],
    steps=[r"(a) \(E_g = 220 - 0{,}5\cdot20 = \mathbf{210\ V}\)", T(r"(b) \(\omega = 210/1{,}1 = @w@\) rad/s = \(\mathbf{@n@\ rpm}\)", w=f(w, 2), n=f(w*60/(2*pi), 0)),
           r"(c) \(T_d = 1{,}1\cdot20 = \mathbf{22\ N·m}\)", r"(d) \(P_d = 210\cdot20 = \mathbf{4{,}2\ kW}\) (confira: \(22\cdot190{,}9 \approx 4200\) W)"],
    interp="Duas 'alavancas' de controle: tensão de armadura (velocidade abaixo da nominal, torque constante) e corrente de campo (enfraquecimento de campo, acima da nominal, potência constante).")

json.dump(P2, open("p2.json", "w"), ensure_ascii=False)

# ============================ P3: inversores e MIT ============================
P3, add = mk()

Vs, R = 240, 8
V1 = 2*Vs/(r2*pi); Vo = Vs/2; Ip = Vs/(2*R); THD = math.sqrt(Vo**2 - V1**2)/V1
DF = math.sqrt(sum((1/n**3)**2 for n in range(3, 400, 2)))
add(id="IN1", topic="inversores", title="Inversor monofásico em meia ponte",
    text=r"Um inversor monofásico em meia ponte tem \(V_s = 240\) V e carga resistiva \(R = 8\ \Omega\) (onda quadrada). Determine (a) a tensão eficaz da fundamental \(V_1\), (b) a potência da fundamental, (c) a corrente média e (d) a eficaz em cada transistor, (e) a tensão de bloqueio de cada transistor e (f) a DHT.",
    hint=[r"Meia ponte: saída \(\pm V_s/2\); \(V_o = V_s/2\)", r"\(V_1 = \dfrac{2V_s}{\sqrt2\,\pi} = 0{,}45\,V_s\)", r"Transistor conduz 50%: \(I_p = \dfrac{V_s}{2R}\), \(I_{méd} = I_p/2\), \(I_{rms} = I_p/\sqrt2\)", r"\(DHT = \dfrac{\sqrt{V_o^2 - V_1^2}}{V_1}\); \(V_{BR} = V_s\)"],
    parts=[{"lab": "(a) V_1", "unit": "V", "v": V1}, {"lab": "(b) P_1", "unit": "W", "v": V1**2/R}, {"lab": "(c) I_méd", "unit": "A", "v": Ip/2}, {"lab": "(d) I_rms", "unit": "A", "v": Ip/r2}, {"lab": "(e) V_BR", "unit": "V", "v": Vs}, {"lab": "(f) DHT", "unit": "%", "v": THD*100}],
    steps=[T(r"(a) \(V_1 = 0{,}45\cdot240 = \mathbf{@v@\ V}\)", v=f(V1, 2)), T(r"(b) \(P_1 = @v@^2/8 = \mathbf{@p@\ W}\)", v=f(V1, 2), p=f(V1**2/R, 1)),
           T(r"\(I_p = 240/(2\cdot8) = 15\) A → (c) \(I_{méd} = \mathbf{7{,}5\ A}\); (d) \(I_{rms} = 15/\sqrt2 = \mathbf{@i@\ A}\)", i=f(Ip/r2, 2)),
           r"(e) Quando um transistor conduz, o outro fica com toda a tensão do barramento: \(V_{BR} = \mathbf{240\ V}\)",
           T(r"(f) \(V_o = 120\) V → \(DHT = \sqrt{120^2 - @v@^2}/@v@ = \mathbf{@t@\%}\)", v=f(V1, 2), t=f(THD*100, 2)),
           T(r"Fator de distorção (só harmônicas ímpares atenuadas por n²): \(FD \approx @d@\%\)", d=f(DF*100, 1))],
    interp="A onda quadrada tem muitas harmônicas (DHT ≈ 48%). Filtros ou modulação PWM reduzem isso. Na meia ponte a amplitude é metade da ponte completa.")

Vs, R = 200, 10
V1 = 4*Vs/(r2*pi); THD = math.sqrt(Vs**2 - V1**2)/V1
add(id="IN2", topic="inversores", title="Inversor monofásico em ponte completa",
    text=r"Um inversor monofásico em ponte completa (onda quadrada) tem \(V_s = 200\) V e carga \(R = 10\ \Omega\). Determine (a) a tensão eficaz de saída, (b) a tensão eficaz da fundamental, (c) a potência total na carga e (d) a DHT.",
    hint=[r"Ponte: saída \(\pm V_s\) → \(V_o = V_s\)", r"\(V_1 = \dfrac{4V_s}{\sqrt2\,\pi} = 0{,}9\,V_s\)", r"\(P = V_o^2/R\)"],
    parts=[{"lab": "(a) V_o", "unit": "V", "v": Vs}, {"lab": "(b) V_1", "unit": "V", "v": V1}, {"lab": "(c) P", "unit": "W", "v": Vs**2/R}, {"lab": "(d) DHT", "unit": "%", "v": THD*100}],
    steps=[r"(a) \(V_o = \mathbf{200\ V}\)", T(r"(b) \(V_1 = 0{,}9003\cdot200 = \mathbf{@v@\ V}\)", v=f(V1, 2)), r"(c) \(P = 200^2/10 = \mathbf{4000\ W}\)", T(r"(d) \(DHT = \sqrt{200^2 - @v@^2}/@v@ = \mathbf{@t@\%}\)", v=f(V1, 2), t=f(THD*100, 2))],
    interp="A DHT de uma onda quadrada é sempre 48,3%, seja meia ponte ou ponte completa: muda a amplitude, não a forma.")

Vs = 600
add(id="IN3", topic="inversores", title="Inversor trifásico com condução de 180°",
    text=r"Um inversor trifásico em ponte com condução de 180° é alimentado por \(V_s = 600\) V CC e carga em Y equilibrada. Determine (a) a tensão de linha eficaz, (b) a fundamental de linha eficaz e (c) a tensão de fase eficaz.",
    hint=[r"\(V_L = \sqrt{\tfrac23}\,V_s = 0{,}8165\,V_s\)", r"\(V_{L1} = \dfrac{4V_s\cos30°}{\sqrt2\,\pi} = 0{,}7797\,V_s\)", r"\(V_p = V_L/\sqrt3 = 0{,}4714\,V_s\)"],
    parts=[{"lab": "(a) V_L", "unit": "V", "v": math.sqrt(2/3)*Vs}, {"lab": "(b) V_L1", "unit": "V", "v": 4*Vs*math.cos(math.radians(30))/(r2*pi)}, {"lab": "(c) V_p", "unit": "V", "v": math.sqrt(2/3)*Vs/r3}],
    steps=[T(r"(a) \(V_L = 0{,}8165\cdot600 = \mathbf{@a@\ V}\)", a=f(math.sqrt(2/3)*Vs, 1)), T(r"(b) \(V_{L1} = 0{,}7797\cdot600 = \mathbf{@b@\ V}\)", b=f(4*Vs*math.cos(math.radians(30))/(r2*pi), 1)), T(r"(c) \(V_p = @a@/\sqrt3 = \mathbf{@c@\ V}\)", a=f(math.sqrt(2/3)*Vs, 1), c=f(math.sqrt(2/3)*Vs/r3, 1))],
    interp="Na condução de 180° cada chave conduz meio ciclo e sempre há 3 chaves ligadas. A tensão de linha tem degraus de 120° e a de fase tem forma de 'escada' de 6 degraus.")

p, fr, n = 4, 60, 1740
ns = 120*fr/p; s = (ns - n)/ns
add(id="MI1", topic="mit", title="Velocidade síncrona e escorregamento",
    text=r"Um motor de indução trifásico de 4 polos, 60 Hz, gira a 1740 rpm. Determine (a) a velocidade síncrona em rpm, (b) em rad/s, (c) o escorregamento e (d) a frequência das correntes do rotor.",
    hint=[r"\(n_s = \dfrac{120 f}{p}\)", r"\(\omega_s = \dfrac{2\omega}{p} = \dfrac{4\pi f}{p}\)", r"\(s = \dfrac{n_s - n}{n_s}\), \(f_r = s\,f\)"],
    parts=[{"lab": "(a) n_s", "unit": "rpm", "v": ns}, {"lab": "(b) ω_s", "unit": "rad/s", "v": ns*2*pi/60}, {"lab": "(c) s", "unit": "", "v": s}, {"lab": "(d) f_r", "unit": "Hz", "v": s*fr}],
    steps=[r"(a) \(n_s = 120\cdot60/4 = \mathbf{1800\ rpm}\)", T(r"(b) \(\omega_s = 1800\cdot2\pi/60 = \mathbf{@w@\ rad/s}\)", w=f(ns*2*pi/60, 2)), T(r"(c) \(s = (1800 - 1740)/1800 = \mathbf{@s@}\)", s=f(s, 4)), r"(d) \(f_r = 0{,}0333\cdot60 = \mathbf{2\ Hz}\)"],
    interp="O rotor sempre gira um pouco abaixo do campo: é esse 'atraso' (escorregamento) que induz corrente no rotor e produz torque. Com s = 0 não haveria torque.")

V, fr, p, Rs, Rr, Xs, Xr, Xm, Pv, n = 460, 60, 6, 0.1, 0.12, 0.5, 0.6, 12, 400, 1170
Vp = V/r3; ws = 4*pi*fr/p; ns = 120*fr/p; s = (ns - n)/ns
Zr = complex(Rs + Rr/s, Xs + Xr); Ir = Vp/Zr; Im = Vp/complex(0, Xm); Ii = Ir + Im
FP = math.cos(-cmath.phase(Ii)); Pi = 3*Vp*abs(Ii)*FP
Pg = 3*abs(Ir)**2*Rr/s; Pru = s*Pg; Psu = 3*abs(Ir)**2*Rs; Pd = Pg - Pru; Td = Pg/ws; Po = Pd - Pv; eta = Po/Pi
Irs = Vp/abs(complex(Rs+Rr, Xs+Xr)); Ts = 3*Irs**2*Rr/ws
sm = Rr/math.sqrt(Rs**2 + (Xs+Xr)**2); Tmm = 3*Vp**2/(2*ws*(Rs + math.sqrt(Rs**2 + (Xs+Xr)**2)))
add(id="MI2", topic="mit", title="Circuito equivalente aproximado: correntes e potências",
    text=r"Um MIT de 460 V, 60 Hz, 6 polos, ligado em Y, tem \(R_s = 0{,}1\ \Omega\), \(R_r' = 0{,}12\ \Omega\), \(X_s = 0{,}5\ \Omega\), \(X_r' = 0{,}6\ \Omega\) e \(X_m = 12\ \Omega\) (ramo magnetizante nos terminais, circuito aproximado). A 1170 rpm, determine (a) o escorregamento, (b) a corrente de entrada, (c) o fator de potência, (d) a potência de entrada, (e) a potência no entreferro e (f) o torque desenvolvido.",
    hint=[r"Tensão de fase: \(V_s = 460/\sqrt3\)", r"\(\bar I_r = \dfrac{V_s}{(R_s + R_r'/s) + j(X_s + X_r')}\), \(\bar I_m = \dfrac{V_s}{jX_m}\), \(\bar I_i = \bar I_r + \bar I_m\)", r"\(P_i = 3V_sI_i\cos\phi\)", r"\(P_g = 3I_r^2\dfrac{R_r'}{s}\), \(T_d = \dfrac{P_g}{\omega_s}\)"],
    parts=[{"lab": "(a) s", "unit": "", "v": s}, {"lab": "(b) I_i", "unit": "A", "v": abs(Ii)}, {"lab": "(c) FP", "unit": "", "v": FP}, {"lab": "(d) P_i", "unit": "kW", "v": Pi/1000}, {"lab": "(e) P_g", "unit": "kW", "v": Pg/1000}, {"lab": "(f) T_d", "unit": "N·m", "v": Td}],
    steps=[T(r"\(V_s = @v@\) V; \(n_s = 1200\) rpm, \(\omega_s = @w@\) rad/s; (a) \(s = 30/1200 = \mathbf{0{,}025}\)", v=f(Vp, 2), w=f(ws, 2)),
           T(r"\(R_r'/s = 4{,}8\ \Omega\) → \(\bar I_r = \dfrac{@v@}{4{,}9 + j1{,}1} = @a@\angle @b@°\) A", v=f(Vp, 2), a=f(abs(Ir), 2), b=f(math.degrees(cmath.phase(Ir)), 2)),
           T(r"\(\bar I_m = @v@/j12 = @m@\angle -90°\) A", v=f(Vp, 2), m=f(abs(Im), 2)),
           T(r"(b) \(\bar I_i = @i@\angle @g@°\) → \(I_i = \mathbf{@i@\ A}\); (c) \(FP = \cos(@g2@°) = \mathbf{@fp@}\) (indutivo)", i=f(abs(Ii), 2), g=f(math.degrees(cmath.phase(Ii)), 2), g2=f(-math.degrees(cmath.phase(Ii)), 2), fp=f(FP, 4)),
           T(r"(d) \(P_i = 3\cdot @v@\cdot @i@\cdot @fp@ = \mathbf{@p@\ kW}\)", v=f(Vp, 2), i=f(abs(Ii), 2), fp=f(FP, 4), p=f(Pi/1000, 2)),
           T(r"(e) \(P_g = 3\cdot @a@^2\cdot4{,}8 = \mathbf{@g@\ kW}\)", a=f(abs(Ir), 2), g=f(Pg/1000, 2)),
           T(r"(f) \(T_d = @g@/@w@ = \mathbf{@t@\ N·m}\)", g=f(Pg, 0), w=f(ws, 2), t=f(Td, 1))],
    interp="O ramo magnetizante puxa corrente reativa e piora o fator de potência, mas não produz torque. Toda a potência que atravessa o entreferro sai do rotor como perdas (s·P_g) ou potência mecânica ((1−s)·P_g).")

add(id="MI3", topic="mit", title="MIT: perdas, eficiência, partida e torque máximo",
    text=r"Para o mesmo motor da questão anterior (460 V, 6 polos, \(R_s = 0{,}1\), \(R_r' = 0{,}12\), \(X_s = 0{,}5\), \(X_r' = 0{,}6\), \(X_m = 12\ \Omega\), s = 0,025) com perdas a vazio de 400 W, determine (a) as perdas no cobre do rotor, (b) as perdas no cobre do estator, (c) a eficiência, (d) o torque de partida, (e) o escorregamento de torque máximo e (f) o torque máximo.",
    hint=[r"\(P_{ru} = s\,P_g\), \(P_{su} = 3I_r^2R_s\)", r"\(P_o = P_g(1-s) - P_{vazio}\), \(\eta = P_o/P_i\)", r"Partida (s = 1): \(I_{rs} = \dfrac{V_s}{|(R_s + R_r') + j(X_s + X_r')|}\), \(T_s = \dfrac{3I_{rs}^2R_r'}{\omega_s}\)", r"\(s_m = \dfrac{R_r'}{\sqrt{R_s^2 + (X_s+X_r')^2}}\), \(T_{mm} = \dfrac{3V_s^2}{2\omega_s\left[R_s + \sqrt{R_s^2 + (X_s+X_r')^2}\right]}\)"],
    parts=[{"lab": "(a) P_ru", "unit": "W", "v": Pru}, {"lab": "(b) P_su", "unit": "W", "v": Psu}, {"lab": "(c) η", "unit": "%", "v": eta*100}, {"lab": "(d) T_s", "unit": "N·m", "v": Ts}, {"lab": "(e) s_m", "unit": "", "v": sm}, {"lab": "(f) T_mm", "unit": "N·m", "v": Tmm}],
    steps=[T(r"Da questão anterior: \(I_r = @a@\) A, \(P_g = @g@\) W, \(P_i = @p@\) W", a=f(abs(Ir), 2), g=f(Pg, 0), p=f(Pi, 0)),
           T(r"(a) \(P_{ru} = 0{,}025\cdot @g@ = \mathbf{@r@\ W}\); (b) \(P_{su} = 3\cdot @a@^2\cdot0{,}1 = \mathbf{@su@\ W}\)", g=f(Pg, 0), r=f(Pru, 0), a=f(abs(Ir), 2), su=f(Psu, 0)),
           T(r"(c) \(P_o = @g@ - @r@ - 400 = @o@\) W → \(\eta = \mathbf{@e@\%}\)", g=f(Pg, 0), r=f(Pru, 0), o=f(Po, 0), e=f(eta*100, 2)),
           T(r"(d) \(I_{rs} = @v@/|0{,}22 + j1{,}1| = @i@\) A → \(T_s = 3\cdot @i@^2\cdot0{,}12/@w@ = \mathbf{@t@\ N·m}\)", v=f(Vp, 2), i=f(Irs, 1), w=f(ws, 2), t=f(Ts, 1)),
           T(r"(e) \(s_m = 0{,}12/\sqrt{0{,}01 + 1{,}21} = \mathbf{@s@}\)", s=f(sm, 4)),
           T(r"(f) \(T_{mm} = \dfrac{3\cdot @v@^2}{2\cdot @w@\,(0{,}1 + @q@)} = \mathbf{@t@\ N·m}\)", v=f(Vp, 2), w=f(ws, 2), q=f(math.sqrt(Rs**2+(Xs+Xr)**2), 4), t=f(Tmm, 1))],
    interp="A corrente de partida é várias vezes a de operação (aqui cerca de 4,5×). Por isso partidas suaves e inversores (V/f) são usados: limitam a corrente e mantêm o torque.")

V, f1, f2 = 460, 60, 35
add(id="MI4", topic="mit", title="Controle V/f constante",
    text=r"Um MIT de 4 polos, 460 V, 60 Hz é acionado por inversor com relação V/f constante. Para operar com 35 Hz, determine (a) a tensão de linha a aplicar, (b) a nova velocidade síncrona em rpm e (c) a relação entre o torque máximo a 35 Hz e o torque máximo a 60 Hz, desprezando \(R_s\).",
    hint=[r"V/f constante → fluxo constante: \(V_2 = V_1\,f_2/f_1\)", r"\(n_s = 120f/p\)", r"Com \(R_s = 0\): \(T_m = \dfrac{3}{2\omega_s}\dfrac{V^2}{X_s + X_r'}\propto \left(\dfrac{V}{f}\right)^2\) → constante"],
    parts=[{"lab": "(a) V", "unit": "V", "v": V*f2/f1}, {"lab": "(b) n_s", "unit": "rpm", "v": 120*f2/4}, {"lab": "(c) T₃₅/T₆₀", "unit": "", "v": 1.0}],
    steps=[T(r"(a) \(V = 460\cdot35/60 = \mathbf{@v@\ V}\)", v=f(V*f2/f1, 1)), r"(b) \(n_s = 120\cdot35/4 = \mathbf{1050\ rpm}\)",
           r"(c) \(\omega_s\) e \(X\) são proporcionais a f, e \(V^2\) a \(f^2\): \(T_m \propto \dfrac{V^2}{f\cdot f}\) = constante → \(\mathbf{1}\)"],
    interp="Manter V/f constante mantém o fluxo e o torque máximo abaixo da nominal. Em frequências muito baixas, R_s deixa de ser desprezível e é preciso um 'boost' de tensão.")

json.dump(P3, open("p3.json", "w"), ensure_ascii=False)
print(len(P1), len(P2), len(P3))
for q in P1+P2+P3:
    print(q["id"], [(p["lab"], round(p["v"], 4), p.get("unit", "")) for p in q["parts"]])
