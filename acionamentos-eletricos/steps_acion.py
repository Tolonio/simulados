"""Resolução passo a passo detalhada (fórmula → números → resultado) para Acionamentos. Roda depois do gen_acion.py."""
import json, math, cmath, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'shared'))
from qhelp import f, T
pi, r2, r3 = math.pi, math.sqrt(2), math.sqrt(3)
S, CHK = {}, {}

# ---------- RT1 ----------
Vm = r2*127; Vcc = Vm/pi; Vr = Vm/2; P = Vr**2/10
S['RT1'] = [
 T(r"Tensão de pico: \(V_m = \sqrt2\,V_s = 1{,}4142\cdot127 = @a@\) V", a=f(Vm, 2)),
 T(r"(a) \(V_{cc} = \dfrac{V_m}{\pi} = \dfrac{@a@}{3{,}1416} = \mathbf{@b@\ V}\)", a=f(Vm, 2), b=f(Vcc, 2)),
 T(r"(b) Meia onda: \(V_{rms} = \dfrac{V_m}{2} = \dfrac{@a@}{2} = \mathbf{@c@\ V}\)", a=f(Vm, 2), c=f(Vr, 2)),
 T(r"(c) \(P = \dfrac{V_{rms}^2}{R} = \dfrac{@c@^2}{10} = \dfrac{@d@}{10} = \mathbf{@p@\ W}\)", c=f(Vr, 2), d=f(Vr**2, 1), p=f(P, 1)),
 T(r"(d) No semiciclo negativo o diodo bloqueia a tensão inteira: \(PIV = V_m = \mathbf{@a@\ V}\)", a=f(Vm, 2))]
CHK['RT1'] = [Vcc, Vr, P, Vm]

# ---------- RT2 ----------
Vm = r2*220; Vcc = 2*Vm/pi; I = Vcc/50
S['RT2'] = [
 T(r"\(V_m = \sqrt2\cdot220 = @a@\) V", a=f(Vm, 2)),
 T(r"(a) Onda completa: \(V_{cc} = \dfrac{2V_m}{\pi} = \dfrac{2\cdot@a@}{3{,}1416} = \dfrac{@b@}{3{,}1416} = \mathbf{@c@\ V}\)", a=f(Vm, 2), b=f(2*Vm, 2), c=f(Vcc, 2)),
 T(r"(b) \(I_{cc} = \dfrac{V_{cc}}{R} = \dfrac{@c@}{50} = \mathbf{@i@\ A}\)", c=f(Vcc, 2), i=f(I, 3)),
 T(r"(c) Cada par de diodos conduz meio ciclo: \(I_D = \dfrac{I_{cc}}{2} = \dfrac{@i@}{2} = \mathbf{@d@\ A}\)", i=f(I, 3), d=f(I/2, 3)),
 T(r"(d) Na ponte, cada diodo bloqueado fica com a tensão de pico: \(PIV = V_m = \mathbf{@a@\ V}\)", a=f(Vm, 2))]
CHK['RT2'] = [Vcc, I, I/2, Vm]

# ---------- RT3 ----------
Vm = r2*110; Vcc = 2*Vm/pi; Icc = Vcc/25; V2 = 4*Vm/(3*pi); XL = 2*2*pi*60*0.05; Z2 = math.hypot(25, XL); I2 = V2/(r2*Z2); Ir = math.hypot(Icc, I2); P = Ir**2*25
S['RT3'] = [
 T(r"Secundário: 110 V → \(V_m = \sqrt2\cdot110 = @a@\) V; \(V_{cc} = \dfrac{2V_m}{\pi} = \dfrac{2\cdot@a@}{\pi} = @b@\) V", a=f(Vm, 2), b=f(Vcc, 2)),
 T(r"(a) O indutor não altera a média: \(I_{cc} = \dfrac{V_{cc}}{R} = \dfrac{@b@}{25} = \mathbf{@c@\ A}\)", b=f(Vcc, 2), c=f(Icc, 3)),
 T(r"Amplitude da 2ª harmônica da saída: \(V_2 = \dfrac{4V_m}{3\pi} = \dfrac{4\cdot@a@}{3\cdot3{,}1416} = @v@\) V", a=f(Vm, 2), v=f(V2, 2)),
 T(r"Reatância na frequência da harmônica (2·60 = 120 Hz): \(X = 2\omega L = 2\cdot377\cdot0{,}05 = @x@\ \Omega\)", x=f(XL, 2)),
 T(r"\(Z_2 = \sqrt{R^2 + X^2} = \sqrt{25^2 + @x@^2} = \sqrt{625 + @x2@} = @z@\ \Omega\)", x=f(XL, 2), x2=f(XL**2, 1), z=f(Z2, 2)),
 T(r"(b) \(I_2 = \dfrac{V_2}{\sqrt2\,Z_2} = \dfrac{@v@}{1{,}4142\cdot@z@} = \mathbf{@i@\ A}\) (eficaz)", v=f(V2, 2), z=f(Z2, 2), i=f(I2, 3)),
 T(r"(c) \(I_{rms} = \sqrt{I_{cc}^2 + I_2^2} = \sqrt{@c@^2 + @i@^2} = \sqrt{@s@} = \mathbf{@r@\ A}\)", c=f(Icc, 3), i=f(I2, 3), s=f(Icc**2 + I2**2, 3), r=f(Ir, 3)),
 T(r"(d) \(P = I_{rms}^2R = @r@^2\cdot25 = \mathbf{@p@\ W}\)", r=f(Ir, 3), p=f(P, 1))]
CHK['RT3'] = [Icc, I2, Ir, P]

# ---------- RT4 ----------
Vm = r2*220; Vcc = Vm/(2*pi)*(1 + math.cos(math.radians(60))); I = Vcc/20
S['RT4'] = [
 T(r"\(V_m = \sqrt2\cdot220 = @a@\) V; \(\cos60° = 0{,}5\)", a=f(Vm, 2)),
 T(r"(a) Meia onda controlada: \(V_{cc} = \dfrac{V_m}{2\pi}(1 + \cos\alpha) = \dfrac{@a@}{6{,}2832}\cdot(1 + 0{,}5) = @q@\cdot1{,}5 = \mathbf{@b@\ V}\)", a=f(Vm, 2), q=f(Vm/(2*pi), 2), b=f(Vcc, 2)),
 T(r"(b) \(I_{cc} = \dfrac{V_{cc}}{R} = \dfrac{@b@}{20} = \mathbf{@i@\ A}\)", b=f(Vcc, 2), i=f(I, 3)),
 T(r"Confere: com α = 0 daria \(V_m/\pi = @z@\) V (meia onda a diodo); o disparo atrasado reduz a média", z=f(Vm/pi, 2))]
CHK['RT4'] = [Vcc, I]

# ---------- RT5 ----------
Vm = r2*400; Vcc = 3*Vm/pi
S['RT5'] = [
 T(r"Pico da tensão de linha: \(V_{m,L} = \sqrt2\cdot400 = @a@\) V", a=f(Vm, 2)),
 T(r"(a) Ponte trifásica (6 pulsos): \(V_{cc} = \dfrac{3V_{m,L}}{\pi} = \dfrac{3\cdot@a@}{3{,}1416} = \dfrac{@b@}{3{,}1416} = \mathbf{@c@\ V}\) (≈ 1,35·V_L)", a=f(Vm, 2), b=f(3*Vm, 1), c=f(Vcc, 1)),
 T(r"(b) Cada diodo bloqueia o pico da tensão de linha: \(PIV = \sqrt2\,V_L = \mathbf{@a@\ V}\)", a=f(Vm, 1))]
CHK['RT5'] = [Vcc, Vm]

# ---------- RT6 ----------
Vmf = r2*220; Vmax = 3*r3*Vmf/pi; ca = 400/Vmax; al = math.degrees(math.acos(ca))
S['RT6'] = [
 T(r"Pico da tensão de fase: \(V_m = \sqrt2\cdot220 = @a@\) V (o pico de linha é \(\sqrt3V_m = @l@\) V)", a=f(Vmf, 2), l=f(r3*Vmf, 2)),
 T(r"(a) \(V_{cc,máx} = \dfrac{3\sqrt3\,V_m}{\pi} = \dfrac{3\cdot1{,}7321\cdot@a@}{3{,}1416} = \dfrac{@n@}{3{,}1416} = \mathbf{@v@\ V}\)", a=f(Vmf, 2), n=f(3*r3*Vmf, 1), v=f(Vmax, 1)),
 T(r"(b) \(V_{cc} = V_{cc,máx}\cos\alpha\) → \(\cos\alpha = \dfrac{400}{@v@} = @c@\)", v=f(Vmax, 1), c=f(ca, 4)),
 T(r"\(\alpha = \arccos(@c@) = \mathbf{@g@°}\)", c=f(ca, 4), g=f(al, 1))]
CHK['RT6'] = [Vmax, al]

# ---------- CC1 ----------
k = 400/540; L = 400*(540 - 400)/(50e3*1*540); C = 1/(8*50e3*20)
S['CC1'] = [
 T(r"(a) Buck: \(V_a = kV_s\) → \(k = \dfrac{V_a}{V_s} = \dfrac{400}{540} = \mathbf{@k@}\)", k=f(k, 4)),
 T(r"(b) \(\Delta I = \dfrac{V_a(V_s - V_a)}{f\,L\,V_s}\) → \(L = \dfrac{V_a(V_s - V_a)}{f\,\Delta I\,V_s} = \dfrac{400\cdot(540 - 400)}{50\,000\cdot1\cdot540} = \dfrac{56\,000}{27\times10^6} = \mathbf{@l@\ mH}\)", l=f(L*1e3, 3)),
 r"(c) \(\Delta V_c = 0{,}05\cdot400 = 20\) V",
 T(r"\(\Delta V_c = \dfrac{\Delta I}{8fC}\) → \(C = \dfrac{\Delta I}{8f\,\Delta V_c} = \dfrac{1}{8\cdot50\,000\cdot20} = \dfrac{1}{8\times10^6} = \mathbf{@c@\ \mu F}\)", c=f(C*1e6, 3))]
CHK['CC1'] = [k, L*1e3, C*1e6]

# ---------- CC2 ----------
S['CC2'] = [
 r"(a) Precisa elevar 100 → 600 V sem inverter a polaridade: \(\mathbf{boost}\) (o buck só abaixa; o buck-boost inverte o sinal)",
 r"(b) Boost: \(V_a = \dfrac{V_s}{1 - k}\) → \(1 - k = \dfrac{V_s}{V_a} = \dfrac{100}{600} = 0{,}1667\) → \(k = 1 - 0{,}1667 = \mathbf{0{,}8333}\)",
 r"(c) Ganho estático: \(G = \dfrac{V_a}{V_s} = \dfrac{1}{1 - k} = \dfrac{1}{0{,}1667} = \mathbf{6}\)"]
CHK['CC2'] = [None, 5/6, 6]

# ---------- CC3 ----------
Vs, k, fs, L, C, R = 24, 0.4, 20e3, 200e-6, 100e-6, 5
Va = -Vs*k/(1 - k); Ia = -Va/R; dV = Ia*k/(fs*C); dI = Vs*k/(fs*L); IL = Ia/(1 - k); Ip = IL + dI/2; Lc = (1 - k)**2*R/(2*fs); Cc = k/(2*fs*R)
S['CC3'] = [
 T(r"(a) \(V_a = -V_s\dfrac{k}{1 - k} = -24\cdot\dfrac{0{,}4}{0{,}6} = -24\cdot0{,}6667 = \mathbf{@v@\ V}\); corrente na carga \(I_a = \dfrac{16}{5} = @i@\) A", v=f(Va, 2), i=f(Ia, 2)),
 T(r"(b) \(\Delta V_c = \dfrac{I_a\,k}{f\,C} = \dfrac{@i@\cdot0{,}4}{20\,000\cdot100\times10^{-6}} = \dfrac{1{,}28}{2} = \mathbf{@d@\ V}\)", i=f(Ia, 2), d=f(dV, 3)),
 T(r"(c) \(\Delta I = \dfrac{V_s\,k}{f\,L} = \dfrac{24\cdot0{,}4}{20\,000\cdot200\times10^{-6}} = \dfrac{9{,}6}{4} = \mathbf{@d@\ A}\)", d=f(dI, 2)),
 T(r"(d) Corrente média no indutor: \(I_L = \dfrac{I_a}{1 - k} = \dfrac{@i@}{0{,}6} = @l@\) A; \(I_p = I_L + \dfrac{\Delta I}{2} = @l@ + @h@ = \mathbf{@p@\ A}\)", i=f(Ia, 2), l=f(IL, 3), h=f(dI/2, 2), p=f(Ip, 3)),
 T(r"(e) \(L_c = \dfrac{(1 - k)^2R}{2f} = \dfrac{0{,}36\cdot5}{40\,000} = \dfrac{1{,}8}{40\,000} = \mathbf{@a@\ \mu H}\) (L = 200 μH > L_c: condução contínua ✓)", a=f(Lc*1e6, 1)),
 T(r"(f) \(C_c = \dfrac{k}{2fR} = \dfrac{0{,}4}{2\cdot20\,000\cdot5} = \dfrac{0{,}4}{200\,000} = \mathbf{@c@\ \mu F}\)", c=f(Cc*1e6, 2))]
CHK['CC3'] = [Va, dV, dI, Ip, Lc*1e6, Cc*1e6]

# ---------- MC1 ----------
Vm = r2*220; Vf = 2*Vm/pi; If = Vf/200; Ia = 60/(1.0*If); w = 800*2*pi/60; Eg = 1.0*If*w; Va = Eg + 0.15*Ia; ca = pi*Va/Vm - 1; al = math.degrees(math.acos(ca))
S['MC1'] = [
 T(r"\(V_m = \sqrt2\cdot220 = @a@\) V. Corrente de campo máxima = semiconversor com \(\alpha_f = 0\): \(V_f = \dfrac{V_m}{\pi}(1 + \cos0) = \dfrac{2V_m}{\pi} = \dfrac{2\cdot@a@}{\pi} = @v@\) V", a=f(Vm, 2), v=f(Vf, 2)),
 T(r"(a) \(I_f = \dfrac{V_f}{R_f} = \dfrac{@v@}{200} = \mathbf{@i@\ A}\)", v=f(Vf, 2), i=f(If, 4)),
 T(r"(b) Sem perdas, o torque desenvolvido = torque da carga: \(T_d = K_vI_fI_a\) → \(I_a = \dfrac{T_d}{K_vI_f} = \dfrac{60}{1{,}0\cdot@i@} = \mathbf{@a@\ A}\)", i=f(If, 4), a=f(Ia, 2)),
 T(r"Velocidade: \(\omega = 800\cdot\dfrac{2\pi}{60} = @w@\) rad/s; fcem: \(E_g = K_vI_f\,\omega = 1{,}0\cdot@i@\cdot@w@ = @e@\) V", w=f(w, 2), i=f(If, 4), e=f(Eg, 2)),
 T(r"(c) \(V_a = E_g + R_aI_a = @e@ + 0{,}15\cdot@a@ = @e@ + @r@ = \mathbf{@v@\ V}\)", e=f(Eg, 2), a=f(Ia, 2), r=f(0.15*Ia, 2), v=f(Va, 2)),
 T(r"(d) Semiconversor: \(V_a = \dfrac{V_m}{\pi}(1 + \cos\alpha_a)\) → \(\cos\alpha_a = \dfrac{\pi V_a}{V_m} - 1 = \dfrac{3{,}1416\cdot@v@}{@m@} - 1 = @x@ - 1 = @c@\)", v=f(Va, 2), m=f(Vm, 2), x=f(pi*Va/Vm, 4), c=f(ca, 4)),
 T(r"\(\alpha_a = \arccos(@c@) = \mathbf{@g@°}\)", c=f(ca, 4), g=f(al, 1))]
CHK['MC1'] = [If, Ia, Va, al]

# ---------- MC2 ----------
Vf = 3*r2*208/pi; If = Vf/220; w = 1750*2*pi/60; Td = 15*746/w; Ia = Td/(0.9*If); Eg = 0.9*If*w; Va = Eg + 0.3*Ia; ca = Va/Vf; al = math.degrees(math.acos(ca))
Ia0 = 0.1*Ia; w0 = (Va - 0.3*Ia0)/(0.9*If); n0 = w0*60/(2*pi)
S['MC2'] = [
 T(r"Campo com α = 0 (conversor completo trifásico): \(V_f = \dfrac{3\sqrt2\,V_L}{\pi} = \dfrac{3\cdot1{,}4142\cdot208}{3{,}1416} = @v@\) V", v=f(Vf, 2)),
 T(r"(a) \(I_f = \dfrac{V_f}{R_f} = \dfrac{@v@}{220} = \mathbf{@i@\ A}\)", v=f(Vf, 2), i=f(If, 4)),
 T(r"Nominal: \(\omega = 1750\cdot\dfrac{2\pi}{60} = @w@\) rad/s; \(P = 15\cdot746 = 11\,190\) W → \(T_d = \dfrac{P}{\omega} = \dfrac{11\,190}{@w@} = @t@\) N·m", w=f(w, 2), t=f(Td, 2)),
 T(r"\(I_a = \dfrac{T_d}{K_vI_f} = \dfrac{@t@}{0{,}9\cdot@i@} = \dfrac{@t@}{@k@} = @a@\) A", t=f(Td, 2), i=f(If, 4), k=f(0.9*If, 4), a=f(Ia, 2)),
 T(r"\(E_g = K_vI_f\,\omega = @k@\cdot@w@ = @e@\) V; \(V_a = E_g + R_aI_a = @e@ + 0{,}3\cdot@a@ = @va@\) V", k=f(0.9*If, 4), w=f(w, 2), e=f(Eg, 2), a=f(Ia, 2), va=f(Va, 2)),
 T(r"(b) Armadura: \(V_a = V_f\cos\alpha_a\) (mesmo conversor e mesma rede) → \(\cos\alpha_a = \dfrac{@va@}{@v@} = @c@\) → \(\alpha_a = \mathbf{@g@°}\)", va=f(Va, 2), v=f(Vf, 2), c=f(ca, 4), g=f(al, 1)),
 T(r"(c) A vazio: \(I_{a0} = 0{,}1\cdot@a@ = @a0@\) A; mesma \(V_a\): \(\omega_0 = \dfrac{V_a - R_aI_{a0}}{K_vI_f} = \dfrac{@va@ - 0{,}3\cdot@a0@}{@k@} = @w0@\) rad/s", a=f(Ia, 2), a0=f(Ia0, 3), va=f(Va, 2), k=f(0.9*If, 4), w0=f(w0, 2)),
 T(r"\(n_0 = @w0@\cdot\dfrac{60}{2\pi} = \mathbf{@n@\ rpm}\)", w0=f(w0, 2), n=f(n0, 0))]
CHK['MC2'] = [If, al, n0]

# ---------- MC3 ----------
Va = 0.55*500; Pi = Va*200; Is = 0.55*200; Req = 500/Is; Eg = Va - 0.06*200; w = Eg/(1.4*2.2); n = w*60/(2*pi); Td = 1.4*2.2*200
S['MC3'] = [
 r"Tensão média na armadura: \(V_a = kV_s = 0{,}55\cdot500 = 275\) V",
 T(r"(a) \(P_i = V_aI_a = 275\cdot200 = 55\,000\) W \(= \mathbf{@p@\ kW}\) (igual à potência que sai da fonte: \(V_sI_s\))", p=f(Pi/1e3, 1)),
 T(r"(b) Corrente média da fonte: \(I_s = kI_a = 0{,}55\cdot200 = 110\) A → \(R_{eq} = \dfrac{V_s}{I_s} = \dfrac{500}{110} = \mathbf{@r@\ \Omega}\)", r=f(Req, 3)),
 T(r"(c) \(E_g = V_a - R_aI_a = 275 - 0{,}06\cdot200 = 275 - 12 = 263\) V; \(\omega = \dfrac{E_g}{K_vI_f} = \dfrac{263}{1{,}4\cdot2{,}2} = \dfrac{263}{3{,}08} = @w@\) rad/s", w=f(w, 2)),
 T(r"\(n = @w@\cdot\dfrac{60}{2\pi} = \mathbf{@n@\ rpm}\)", w=f(w, 2), n=f(n, 1)),
 r"(d) \(T_d = K_vI_fI_a = 1{,}4\cdot2{,}2\cdot200 = 3{,}08\cdot200 = \mathbf{616\ N·m}\)"]
CHK['MC3'] = [Pi/1e3, Req, n, Td]

# ---------- MC4 ----------
Kv = 20/25**2; Ia = math.sqrt(30/Kv); w = (220 - 0.4*Ia)/(Kv*Ia); n = w*60/(2*pi)
S['MC4'] = [
 r"Motor série: \(I_f = I_a\), então \(T_d = K_vI_a^2\) e \(E_g = K_vI_a\,\omega\)",
 r"(a) \(K_v = \dfrac{T_d}{I_a^2} = \dfrac{20}{25^2} = \dfrac{20}{625} = \mathbf{0{,}032}\)",
 T(r"(b) \(I_a = \sqrt{\dfrac{T_d}{K_v}} = \sqrt{\dfrac{30}{0{,}032}} = \sqrt{937{,}5} = \mathbf{@i@\ A}\)", i=f(Ia, 2)),
 T(r"(c) \(\omega = \dfrac{V - R_mI_a}{K_vI_a} = \dfrac{220 - 0{,}4\cdot@i@}{0{,}032\cdot@i@} = \dfrac{@n1@}{@d1@} = @w@\) rad/s", i=f(Ia, 2), n1=f(220 - 0.4*Ia, 2), d1=f(Kv*Ia, 4), w=f(w, 2)),
 T(r"\(n = @w@\cdot\dfrac{60}{2\pi} = \mathbf{@n@\ rpm}\)", w=f(w, 2), n=f(n, 0))]
CHK['MC4'] = [Kv, Ia, n]

# ---------- MC5 ----------
w = 1750*2*pi/60; TL = 30e3/w; Kb = 0.95*1.2; Rm, B, K1, K2 = 0.08, 0.25, 0.1, 120
den = Rm*B + Kb**2 + K1*K2*Kb; Vr = w*den/(K2*Kb); wc = (K2*Kb*Vr - Rm*TL)/den; wd = (K2*Kb*Vr - Rm*1.1*TL)/den
S['MC5'] = [
 T(r"(a) \(\omega = 1750\cdot\dfrac{2\pi}{60} = @w@\) rad/s → \(T_L = \dfrac{P}{\omega} = \dfrac{30\,000}{@w@} = \mathbf{@t@\ N·m}\)", w=f(w, 2), t=f(TL, 2)),
 T(r"\(K_b = K_vI_f = 0{,}95\cdot1{,}2 = @k@\) V·s/rad", k=f(Kb, 2)),
 r"Malha fechada em regime: \(\omega = \dfrac{K_2K_bV_r - R_mT_L}{R_mB + K_b^2 + K_1K_2K_b}\)",
 T(r"Denominador: \(0{,}08\cdot0{,}25 + 1{,}14^2 + 0{,}1\cdot120\cdot1{,}14 = 0{,}02 + 1{,}2996 + 13{,}68 = @d@\)", d=f(den, 4)),
 T(r"(b) A vazio (\(T_L = 0\)): \(V_r = \dfrac{\omega\cdot den}{K_2K_b} = \dfrac{@w@\cdot@d@}{120\cdot1{,}14} = \dfrac{@n@}{136{,}8} = \mathbf{@v@\ V}\)", w=f(w, 2), d=f(den, 4), n=f(w*den, 2), v=f(Vr, 3)),
 T(r"(c) \(\omega = \dfrac{136{,}8\cdot@v@ - 0{,}08\cdot@t@}{@d@} = \dfrac{@a@ - @b@}{@d@} = @wc@\) rad/s = \(\mathbf{@nc@\ rpm}\)", v=f(Vr, 3), t=f(TL, 2), d=f(den, 4), a=f(K2*Kb*Vr, 2), b=f(Rm*TL, 2), wc=f(wc, 2), nc=f(wc*60/(2*pi), 1)),
 T(r"(d) \(T = 1{,}1\cdot@t@ = @t2@\) N·m → \(\omega = \dfrac{@a@ - 0{,}08\cdot@t2@}{@d@} = @wd@\) rad/s = \(\mathbf{@nd@\ rpm}\)", t=f(TL, 2), t2=f(1.1*TL, 2), a=f(K2*Kb*Vr, 2), d=f(den, 4), wd=f(wd, 2), nd=f(wd*60/(2*pi), 1)),
 r"A velocidade quase não cai com a carga: essa é a vantagem da malha fechada."]
CHK['MC5'] = [TL, Vr, wc*60/(2*pi), wd*60/(2*pi)]

# ---------- MC6 ----------
Eg = 220 - 0.5*20; w = Eg/1.1; n = w*60/(2*pi)
S['MC6'] = [
 r"(a) \(E_g = V_a - R_aI_a = 220 - 0{,}5\cdot20 = 220 - 10 = \mathbf{210\ V}\)",
 T(r"(b) \(E_g = K_vI_f\,\omega\) → \(\omega = \dfrac{210}{1{,}1} = @w@\) rad/s → \(n = @w@\cdot\dfrac{60}{2\pi} = \mathbf{@n@\ rpm}\)", w=f(w, 2), n=f(n, 0)),
 r"(c) \(T_d = K_vI_f\,I_a = 1{,}1\cdot20 = \mathbf{22\ N·m}\)",
 T(r"(d) \(P_d = E_gI_a = 210\cdot20 = 4200\) W \(= \mathbf{4{,}2\ kW}\); confere: \(T_d\,\omega = 22\cdot@w@ = 4200\) W", w=f(w, 2))]
CHK['MC6'] = [Eg, n, 22, 4.2]

# ---------- IN1 ----------
Vs, R = 240, 8; V1 = 4*(Vs/2)/(r2*pi); P1 = V1**2/R; Ip = Vs/(2*R); Vo = Vs/2; THD = math.sqrt(Vo**2 - V1**2)/V1
S['IN1'] = [
 r"Meia ponte: a carga vê uma onda quadrada de \(\pm V_s/2 = \pm120\) V",
 T(r"(a) Fundamental de onda quadrada de amplitude \(V_s/2\): \(V_1 = \dfrac{4\,(V_s/2)}{\sqrt2\,\pi} = \dfrac{2V_s}{\sqrt2\pi} = 0{,}45\,V_s = 0{,}45\cdot240 = \mathbf{@v@\ V}\)", v=f(V1, 2)),
 T(r"(b) \(P_1 = \dfrac{V_1^2}{R} = \dfrac{@v@^2}{8} = \dfrac{@q@}{8} = \mathbf{@p@\ W}\)", v=f(V1, 2), q=f(V1**2, 1), p=f(P1, 1)),
 T(r"Corrente de pico na carga: \(I_p = \dfrac{V_s/2}{R} = \dfrac{120}{8} = 15\) A; cada transistor conduz meio período"),
 r"(c) \(I_{méd} = \dfrac{I_p}{2} = \dfrac{15}{2} = \mathbf{7{,}5\ A}\); (d) \(I_{rms} = \dfrac{I_p}{\sqrt2} = \dfrac{15}{1{,}4142} = \mathbf{10{,}61\ A}\)",
 r"(e) Quando um transistor conduz, o outro fica com toda a tensão do barramento: \(V_{BR} = V_s = \mathbf{240\ V}\)",
 T(r"(f) Eficaz total \(V_o = V_s/2 = 120\) V → \(DHT = \dfrac{\sqrt{V_o^2 - V_1^2}}{V_1} = \dfrac{\sqrt{14\,400 - @q@}}{@v@} = \dfrac{@h@}{@v@} = \mathbf{@t@\%}\)", q=f(V1**2, 1), v=f(V1, 2), h=f(math.sqrt(Vo**2 - V1**2), 2), t=f(THD*100, 2))]
CHK['IN1'] = [V1, P1, 7.5, Ip/r2, 240, THD*100]

# ---------- IN2 ----------
V1 = 4*200/(r2*pi); THD = math.sqrt(200**2 - V1**2)/V1
S['IN2'] = [
 r"Ponte completa: a carga vê onda quadrada de \(\pm V_s = \pm200\) V",
 r"(a) O valor eficaz de uma onda quadrada é a própria amplitude: \(V_o = V_s = \mathbf{200\ V}\)",
 T(r"(b) \(V_1 = \dfrac{4V_s}{\sqrt2\,\pi} = 0{,}9003\,V_s = 0{,}9003\cdot200 = \mathbf{@v@\ V}\)", v=f(V1, 2)),
 r"(c) Potência total (fundamental + harmônicas): \(P = \dfrac{V_o^2}{R} = \dfrac{200^2}{10} = \dfrac{40\,000}{10} = \mathbf{4000\ W}\)",
 T(r"(d) \(DHT = \dfrac{\sqrt{200^2 - @v@^2}}{@v@} = \dfrac{\sqrt{40\,000 - @q@}}{@v@} = \dfrac{@h@}{@v@} = \mathbf{@t@\%}\) (igual à meia ponte: a forma de onda é a mesma)", v=f(V1, 2), q=f(V1**2, 1), h=f(math.sqrt(200**2 - V1**2), 2), t=f(THD*100, 2))]
CHK['IN2'] = [200, V1, 4000, THD*100]

# ---------- IN3 ----------
VL = math.sqrt(2/3)*600; VL1 = 4/(r2*pi)*math.cos(pi/6)*600; Vp = VL/r3
S['IN3'] = [
 T(r"(a) Condução de 180°: \(V_L = \sqrt{\tfrac23}\,V_s = 0{,}8165\cdot600 = \mathbf{@a@\ V}\)", a=f(VL, 1)),
 T(r"(b) Fundamental de linha: \(V_{L1} = \dfrac{4V_s}{\sqrt2\,\pi}\cos30° = 0{,}9003\cdot0{,}8660\cdot600 = 0{,}7797\cdot600 = \mathbf{@b@\ V}\)", b=f(VL1, 1)),
 T(r"(c) Carga em Y equilibrada: \(V_p = \dfrac{V_L}{\sqrt3} = \dfrac{@a@}{1{,}7321} = \mathbf{@c@\ V}\)", a=f(VL, 1), c=f(Vp, 1))]
CHK['IN3'] = [VL, VL1, Vp]

# ---------- MI1 ----------
S['MI1'] = [
 r"(a) \(n_s = \dfrac{120f}{p} = \dfrac{120\cdot60}{4} = \dfrac{7200}{4} = \mathbf{1800\ rpm}\)",
 T(r"(b) \(\omega_s = n_s\cdot\dfrac{2\pi}{60} = 1800\cdot0{,}10472 = \mathbf{@w@\ rad/s}\)", w=f(1800*2*pi/60, 2)),
 r"(c) \(s = \dfrac{n_s - n}{n_s} = \dfrac{1800 - 1740}{1800} = \dfrac{60}{1800} = \mathbf{0{,}0333}\) (3,33%)",
 r"(d) \(f_r = s\,f = 0{,}0333\cdot60 = \mathbf{2\ Hz}\)"]
CHK['MI1'] = [1800, 1800*2*pi/60, 1/30, 2]

# ---------- MI2 / MI3 ----------
V = 460/r3; ns = 1200; ws = ns*2*pi/60; s = 30/1200; Rs, Rr, Xs, Xr, Xm = 0.1, 0.12, 0.5, 0.6, 12
Zr = complex(Rs + Rr/s, Xs + Xr); Ir = V/Zr; Im = V/complex(0, Xm); Ii = Ir + Im; FP = math.cos(-cmath.phase(Ii)); Pi = 3*V*abs(Ii)*FP; Pg = 3*abs(Ir)**2*Rr/s; Td = Pg/ws
S['MI2'] = [
 T(r"Tensão de fase (Y): \(V_s = \dfrac{460}{\sqrt3} = @v@\) V; \(n_s = \dfrac{120\cdot60}{6} = 1200\) rpm → \(\omega_s = 1200\cdot\dfrac{2\pi}{60} = @w@\) rad/s", v=f(V, 2), w=f(ws, 2)),
 r"(a) \(s = \dfrac{1200 - 1170}{1200} = \dfrac{30}{1200} = \mathbf{0{,}025}\)",
 r"Ramo do rotor: \(\dfrac{R_r'}{s} = \dfrac{0{,}12}{0{,}025} = 4{,}8\ \Omega\) → \(Z = (R_s + R_r'/s) + j(X_s + X_r') = 4{,}9 + j1{,}1\ \Omega\)",
 T(r"\(|Z| = \sqrt{4{,}9^2 + 1{,}1^2} = \sqrt{25{,}22} = @z@\ \Omega\), ângulo \(= \arctan(1{,}1/4{,}9) = @a@°\)", z=f(abs(Zr), 3), a=f(math.degrees(cmath.phase(Zr)), 2)),
 T(r"\(\bar I_r = \dfrac{@v@}{@z@\angle @a@°} = @i@\angle -@a@°\) A", v=f(V, 2), z=f(abs(Zr), 3), a=f(math.degrees(cmath.phase(Zr)), 2), i=f(abs(Ir), 2)),
 T(r"Magnetizante: \(\bar I_m = \dfrac{@v@}{j12} = @m@\angle -90°\) A", v=f(V, 2), m=f(abs(Im), 2)),
 T(r"Somando em retangular: \(\bar I_r = @rr@ - j@ri@\); \(\bar I_m = -j@m@\) → \(\bar I_i = @rr@ - j@ti@\) A", rr=f(Ir.real, 2), ri=f(-Ir.imag, 2), m=f(abs(Im), 2), ti=f(-Ii.imag, 2)),
 T(r"(b) \(I_i = \sqrt{@rr@^2 + @ti@^2} = \mathbf{@i@\ A}\); ângulo \(= -\arctan\dfrac{@ti@}{@rr@} = -@g@°\)", rr=f(Ii.real, 2), ti=f(-Ii.imag, 2), i=f(abs(Ii), 2), g=f(-math.degrees(cmath.phase(Ii)), 2)),
 T(r"(c) \(FP = \cos(@g@°) = \mathbf{@p@}\) (indutivo)", g=f(-math.degrees(cmath.phase(Ii)), 2), p=f(FP, 4)),
 T(r"(d) \(P_i = 3V_sI_i\,FP = 3\cdot@v@\cdot@i@\cdot@p@ = @x@\) W \(= \mathbf{@k@\ kW}\)", v=f(V, 2), i=f(abs(Ii), 2), p=f(FP, 4), x=f(Pi, 0), k=f(Pi/1e3, 2)),
 T(r"(e) \(P_g = 3I_r^2\dfrac{R_r'}{s} = 3\cdot@i@^2\cdot4{,}8 = 3\cdot@q@\cdot4{,}8 = @x@\) W \(= \mathbf{@k@\ kW}\)", i=f(abs(Ir), 2), q=f(abs(Ir)**2, 1), x=f(Pg, 0), k=f(Pg/1e3, 2)),
 T(r"(f) \(T_d = \dfrac{P_g}{\omega_s} = \dfrac{@x@}{@w@} = \mathbf{@t@\ N·m}\)", x=f(Pg, 0), w=f(ws, 2), t=f(Td, 1))]
CHK['MI2'] = [s, abs(Ii), FP, Pi/1e3, Pg/1e3, Td]
Pru = s*Pg; Psu = 3*abs(Ir)**2*Rs; Po = Pg - Pru - 400; eta = Po/Pi; Zs = complex(Rs + Rr, Xs + Xr); Irs = V/abs(Zs); Ts = 3*Irs**2*Rr/ws
sm = Rr/math.sqrt(Rs**2 + (Xs + Xr)**2); Tmm = 3*V**2/(2*ws*(Rs + math.sqrt(Rs**2 + (Xs + Xr)**2)))
S['MI3'] = [
 T(r"Da questão anterior: \(I_r = @i@\) A, \(P_g = @g@\) W, \(P_i = @p@\) W", i=f(abs(Ir), 2), g=f(Pg, 0), p=f(Pi, 0)),
 T(r"(a) \(P_{ru} = s\,P_g = 0{,}025\cdot@g@ = \mathbf{@a@\ W}\)", g=f(Pg, 0), a=f(Pru, 0)),
 T(r"(b) \(P_{su} = 3I_r^2R_s = 3\cdot@i@^2\cdot0{,}1 = \mathbf{@b@\ W}\) (no circuito aproximado, a corrente do estator que gera perda é a do ramo do rotor)", i=f(abs(Ir), 2), b=f(Psu, 0)),
 T(r"(c) \(P_o = P_g - P_{ru} - P_{vazio} = @g@ - @a@ - 400 = @o@\) W → \(\eta = \dfrac{P_o}{P_i} = \dfrac{@o@}{@p@} = \mathbf{@e@\%}\)", g=f(Pg, 0), a=f(Pru, 0), o=f(Po, 0), p=f(Pi, 0), e=f(eta*100, 2)),
 T(r"(d) Partida (s = 1): \(Z = (0{,}1 + 0{,}12) + j(0{,}5 + 0{,}6) = 0{,}22 + j1{,}1\), \(|Z| = @z@\ \Omega\) → \(I_{rs} = \dfrac{@v@}{@z@} = @r@\) A", z=f(abs(Zs), 4), v=f(V, 2), r=f(Irs, 1)),
 T(r"\(T_s = \dfrac{3I_{rs}^2R_r'}{\omega_s} = \dfrac{3\cdot@r@^2\cdot0{,}12}{@w@} = \mathbf{@t@\ N·m}\)", r=f(Irs, 1), w=f(ws, 2), t=f(Ts, 1)),
 r"(e) \(s_m = \dfrac{R_r'}{\sqrt{R_s^2 + (X_s + X_r')^2}} = \dfrac{0{,}12}{\sqrt{0{,}01 + 1{,}21}} = \dfrac{0{,}12}{1{,}1045} = \mathbf{0{,}1086}\)",
 T(r"(f) \(T_{mm} = \dfrac{3V_s^2}{2\omega_s\left[R_s + \sqrt{R_s^2 + (X_s + X_r')^2}\right]} = \dfrac{3\cdot@v@^2}{2\cdot@w@\cdot(0{,}1 + 1{,}1045)} = \dfrac{@n@}{@d@} = \mathbf{@t@\ N·m}\)", v=f(V, 2), w=f(ws, 2), n=f(3*V**2, 0), d=f(2*ws*(Rs + math.sqrt(Rs**2 + 1.21)), 2), t=f(Tmm, 1))]
CHK['MI3'] = [Pru, Psu, eta*100, Ts, sm, Tmm]

S['MI4'] = [
 r"(a) V/f constante: \(\dfrac{V}{f} = \dfrac{460}{60} = 7{,}667\) V/Hz → \(V = 7{,}667\cdot35 = \mathbf{268{,}3\ V}\)",
 r"(b) \(n_s = \dfrac{120f}{p} = \dfrac{120\cdot35}{4} = \dfrac{4200}{4} = \mathbf{1050\ rpm}\)",
 r"(c) Sem \(R_s\): \(T_m = \dfrac{3V^2}{2\omega_s(X_s + X_r')}\). Com f reduzida pelo fator \(b = 35/60\): \(V \to bV\), \(\omega_s \to b\,\omega_s\), \(X \to bX\)",
 r"\(T_m' = \dfrac{3(bV)^2}{2(b\omega_s)(bX)} = \dfrac{b^2}{b^2}T_m\) → razão \(= \mathbf{1}\): o torque máximo se mantém (só cai em frequência muito baixa, quando \(R_s\) pesa)"]
CHK['MI4'] = [460*35/60, 1050, 1]

# ---------- aplica ----------
for k in ['p1', 'p2', 'p3']:
    p = os.path.join(here, k + '.json'); Q = json.load(open(p))
    for q in Q:
        if q['id'] in S:
            ch = CHK.get(q['id'])
            if ch:
                for part, v in zip(q['parts'], ch):
                    if v is None or 'mc' in part: continue
                    assert abs(part['v'] - v) <= 1e-6*max(1, abs(v)), (q['id'], part['lab'], part['v'], v)
            q['steps'] = S[q['id']]
    json.dump(Q, open(p, 'w'), ensure_ascii=False)
print('passos atualizados:', len(S))

# ---------- fórmulas gerais completas (uma para cada item pedido) ----------
FX = {
 'RT1': [r"V_m = \sqrt2\,V_s", r"V_{cc} = \dfrac{V_m}{\pi}", r"V_{rms} = \dfrac{V_m}{2}", r"P = \dfrac{V_{rms}^2}{R}", r"PIV = V_m"],
 'RT2': [r"V_m = \sqrt2\,V_s", r"V_{cc} = \dfrac{2V_m}{\pi}", r"I_{cc} = \dfrac{V_{cc}}{R}", r"I_D = \dfrac{I_{cc}}{2}", r"PIV = V_m"],
 'RT3': [r"V_{cc} = \dfrac{2V_m}{\pi},\quad I_{cc} = \dfrac{V_{cc}}{R}", r"V_2 = \dfrac{4V_m}{3\pi}\ \ (\text{amplitude da segunda harmônica})", r"Z_2 = \sqrt{R^2 + (2\omega L)^2}", r"I_2 = \dfrac{V_2}{\sqrt2\,Z_2}", r"I_{rms} = \sqrt{I_{cc}^2 + I_2^2}", r"P = I_{rms}^2R"],
 'RT4': [r"V_{cc} = \dfrac{V_m}{2\pi}(1 + \cos\alpha)", r"I_{cc} = \dfrac{V_{cc}}{R}"],
 'RT5': [r"V_{cc} = \dfrac{3\sqrt2\,V_L}{\pi} \approx 1{,}35\,V_L", r"PIV = \sqrt2\,V_L"],
 'RT6': [r"V_{cc} = \dfrac{3\sqrt3\,V_m}{\pi}\cos\alpha\ \ (V_m:\ \text{pico de fase})", r"\alpha = \arccos\dfrac{V_{cc}}{V_{cc,máx}}"],
 'CC1': [r"V_a = k\,V_s", r"L = \dfrac{V_a(V_s - V_a)}{f\,\Delta I\,V_s}", r"C = \dfrac{\Delta I}{8f\,\Delta V_c}"],
 'CC2': [r"\text{buck: } V_a = kV_s;\ \text{boost: } V_a = \dfrac{V_s}{1 - k};\ \text{buck-boost: } V_a = -\dfrac{kV_s}{1 - k}", r"G = \dfrac{V_a}{V_s}"],
 'CC3': [r"V_a = -V_s\dfrac{k}{1 - k},\quad I_a = \dfrac{|V_a|}{R}", r"\Delta V_c = \dfrac{I_a\,k}{f\,C}", r"\Delta I = \dfrac{V_s\,k}{f\,L}", r"I_L = \dfrac{I_a}{1 - k},\quad I_p = I_L + \dfrac{\Delta I}{2}", r"L_c = \dfrac{(1 - k)^2R}{2f}", r"C_c = \dfrac{k}{2fR}"],
 'MC1': [r"V_f = \dfrac{V_m}{\pi}(1 + \cos\alpha_f),\quad I_f = \dfrac{V_f}{R_f}", r"T_d = K_vI_fI_a", r"\omega = n\dfrac{2\pi}{60},\quad E_g = K_vI_f\,\omega", r"V_a = E_g + R_aI_a", r"V_a = \dfrac{V_m}{\pi}(1 + \cos\alpha_a)"],
 'MC2': [r"V = \dfrac{3\sqrt2\,V_L}{\pi}\cos\alpha,\quad I_f = \dfrac{V_f}{R_f}", r"T_d = \dfrac{P}{\omega} = K_vI_fI_a", r"E_g = K_vI_f\,\omega,\quad V_a = E_g + R_aI_a", r"\omega_0 = \dfrac{V_a - R_aI_{a0}}{K_vI_f},\quad n = \omega\dfrac{60}{2\pi}"],
 'MC3': [r"V_a = kV_s,\quad P_i = V_aI_a", r"I_s = kI_a,\quad R_{eq} = \dfrac{V_s}{I_s}", r"E_g = V_a - R_aI_a,\quad \omega = \dfrac{E_g}{K_vI_f}", r"T_d = K_vI_fI_a"],
 'MC4': [r"T_d = K_vI_a^2\ \ (\text{série: } I_f = I_a)", r"I_a = \sqrt{T_d/K_v}", r"\omega = \dfrac{V - R_mI_a}{K_vI_a}"],
 'MC5': [r"T_L = \dfrac{P}{\omega},\quad K_b = K_vI_f", r"\omega = \dfrac{K_2K_bV_r - R_mT_L}{R_mB + K_b^2 + K_1K_2K_b}", r"V_r = \dfrac{\omega\,(R_mB + K_b^2 + K_1K_2K_b)}{K_2K_b}\ \ (T_L = 0)"],
 'MC6': [r"E_g = V_a - R_aI_a", r"\omega = \dfrac{E_g}{K_vI_f},\quad n = \omega\dfrac{60}{2\pi}", r"T_d = K_vI_fI_a", r"P_d = E_gI_a = T_d\,\omega"],
 'IN1': [r"V_1 = \dfrac{4\,(V_s/2)}{\sqrt2\,\pi} = 0{,}45\,V_s", r"P_1 = \dfrac{V_1^2}{R}", r"I_p = \dfrac{V_s}{2R},\quad I_{méd} = \dfrac{I_p}{2},\quad I_{rms} = \dfrac{I_p}{\sqrt2}", r"V_{BR} = V_s", r"DHT = \dfrac{\sqrt{V_o^2 - V_1^2}}{V_1},\quad V_o = \dfrac{V_s}{2}"],
 'IN2': [r"V_o = V_s", r"V_1 = \dfrac{4V_s}{\sqrt2\,\pi} = 0{,}9\,V_s", r"P = \dfrac{V_o^2}{R}", r"DHT = \dfrac{\sqrt{V_o^2 - V_1^2}}{V_1}"],
 'IN3': [r"V_L = \sqrt{\tfrac23}\,V_s = 0{,}8165\,V_s", r"V_{L1} = \dfrac{4V_s}{\sqrt2\,\pi}\cos30° = 0{,}7797\,V_s", r"V_p = \dfrac{V_L}{\sqrt3}"],
 'MI1': [r"n_s = \dfrac{120f}{p}", r"\omega_s = n_s\dfrac{2\pi}{60}", r"s = \dfrac{n_s - n}{n_s}", r"f_r = s\,f"],
 'MI2': [r"V_s = \dfrac{V_L}{\sqrt3}\ (\text{fase, Y}),\quad n_s = \dfrac{120f}{p},\quad \omega_s = n_s\dfrac{2\pi}{60}", r"s = \dfrac{n_s - n}{n_s}", r"\bar I_r = \dfrac{V_s}{(R_s + R_r'/s) + j(X_s + X_r')},\quad \bar I_m = \dfrac{V_s}{jX_m},\quad \bar I_i = \bar I_r + \bar I_m", r"FP = \cos\phi\ \ (\phi = \text{ângulo de } \bar I_i)", r"P_i = 3V_sI_i\cos\phi", r"P_g = 3I_r^2\dfrac{R_r'}{s}", r"T_d = \dfrac{P_g}{\omega_s}"],
 'MI3': [r"P_{ru} = s\,P_g", r"P_{su} = 3I_r^2R_s", r"P_o = P_g - P_{ru} - P_{vazio},\quad \eta = \dfrac{P_o}{P_i}", r"T_s = \dfrac{3I_{rs}^2R_r'}{\omega_s},\quad I_{rs} = \dfrac{V_s}{|(R_s + R_r') + j(X_s + X_r')|}", r"s_m = \dfrac{R_r'}{\sqrt{R_s^2 + (X_s + X_r')^2}}", r"T_{mm} = \dfrac{3V_s^2}{2\omega_s\left[R_s + \sqrt{R_s^2 + (X_s + X_r')^2}\right]}"],
 'MI4': [r"\dfrac{V}{f} = \text{constante}", r"n_s = \dfrac{120f}{p}", r"T_m \approx \dfrac{3V^2}{2\omega_s(X_s + X_r')}\ \ (R_s \approx 0)"],
}
for k in ['p1', 'p2', 'p3']:
    p = os.path.join(here, k + '.json'); Q = json.load(open(p))
    for q in Q:
        if q['id'] in FX: q['fx'] = FX[q['id']]
    json.dump(Q, open(p, 'w'), ensure_ascii=False)
print('fórmulas gerais:', len(FX))
