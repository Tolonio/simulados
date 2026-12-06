import json
P1 = [
 {"topic": "chaves", "title": "Chaves estáticas (semicondutores de potência)",
  "intro": "Os conversores funcionam ligando e desligando chaves semicondutoras. Cada dispositivo tem um modo de comando, uma faixa de frequência e de potência.",
  "f": [
   [r"\text{Diodo: não controlado}", "Conduz quando o anodo está mais positivo que o catodo. Bloqueia tensão reversa até a PIV."],
   [r"\text{SCR: liga pelo gatilho, desliga com } i < I_H", "Tiristor: um pulso no gatilho dispara; só desliga quando a corrente cai abaixo da de manutenção (comutação natural, fim do semiciclo). GTO pode ser desligado pelo gatilho."],
   [r"\text{TBJ, MOSFET, IGBT: totalmente controlados}", "TBJ: comando por corrente de base. MOSFET: comando por tensão, o mais rápido. IGBT: comando por tensão + baixa queda em condução, padrão em inversores."],
   [r"P_{perdas} = P_{cond} + P_{sw},\quad P_{sw} \propto f_s", "Perdas de condução (estado ligado) + perdas de chaveamento, que crescem com a frequência."]],
  "interp": ["Rede elétrica (50/60 Hz, alta potência): diodos e tiristores. CC-CC de baixa tensão: MOSFET. Acionamentos de motores: IGBT.", "Esforços nas chaves (PIV, corrente de pico) definem a especificação do componente."],
  "traps": ["Achar que o SCR desliga ao tirar o pulso do gatilho.", "Confundir tensão de bloqueio da ponte (V_m) com a do center-tap (2V_m)."]},
 {"topic": "retificadores", "title": "Retificadores (CA → CC)",
  "intro": "Convertem tensão alternada em contínua. Com diodos a tensão média é fixa; com tiristores, ajustável pelo ângulo de disparo α.",
  "f": [
   [r"V_m = \sqrt2\,V_{rms}", "Sempre comece pelo valor de pico."],
   [r"\text{Meia onda: } V_{cc} = \dfrac{V_m}{\pi},\ V_{rms} = \dfrac{V_m}{2}", "Carga resistiva."],
   [r"\text{Onda completa: } V_{cc} = \dfrac{2V_m}{\pi},\ V_{rms} = \dfrac{V_m}{\sqrt2}", "Ponte ou center-tap."],
   [r"\text{Controlado meia onda (R): } V_{cc} = \dfrac{V_m}{2\pi}(1+\cos\alpha)", r"Semiconversor monofásico: \(V_{cc} = \dfrac{V_m}{\pi}(1+\cos\alpha)\). Completo monofásico (carga indutiva): \(\dfrac{2V_m}{\pi}\cos\alpha\)."],
   [r"\text{Ponte trifásica: } V_{cc} = \dfrac{3\sqrt3\,V_m}{\pi}\cos\alpha = 1{,}35\,V_L\cos\alpha", r"V_m = pico de fase, V_L = eficaz de linha. Semiconversor trifásico: \(\dfrac{3\sqrt3 V_m}{2\pi}(1+\cos\alpha)\)."],
   [r"v_o = \dfrac{2V_m}{\pi} - \dfrac{4V_m}{3\pi}\cos2\omega t - \dfrac{4V_m}{15\pi}\cos4\omega t \dots", r"Fourier da onda completa. Para carga RL, cada harmônica n vê \(Z_n = \sqrt{R^2 + (n\omega L)^2}\)."],
   [r"I_{rms} = \sqrt{I_{cc}^2 + \textstyle\sum I_n^2}", r"Corrente eficaz total; potência no resistor \(P = I_{rms}^2R\)."]],
  "interp": ["α > 90° no conversor completo: V_cc negativa, energia volta para a rede (inversor não autônomo, regeneração).", "Mais pulsos por ciclo (trifásico) = menos ondulação e filtros menores."],
  "traps": ["Usar a tensão de linha onde a fórmula pede o pico de fase (ou o contrário).", "Calcular potência com V_cc em vez do valor eficaz."]},
 {"topic": "cccc", "title": "Conversores CC-CC (choppers)",
  "intro": "Mudam o nível de uma tensão contínua chaveando rapidamente e filtrando com L e C. O ciclo de trabalho k = t_on/T controla o ganho.",
  "f": [
   [r"\text{Buck: } V_a = kV_s,\quad \Delta I = \dfrac{V_a(V_s - V_a)}{fLV_s},\quad \Delta V_c = \dfrac{\Delta I}{8fC}", "Abaixador. Lc = (1−k)R/(2f), Cc = (1−k)/(16Lf²)."],
   [r"\text{Boost: } V_a = \dfrac{V_s}{1-k},\quad \Delta I = \dfrac{V_sk}{fL},\quad \Delta V_c = \dfrac{I_ak}{fC}", "Elevador."],
   [r"\text{Buck-boost: } V_a = -\dfrac{V_sk}{1-k},\quad \Delta I = \dfrac{V_sk}{fL},\quad \Delta V_c = \dfrac{I_ak}{fC}", "Inverte a polaridade; k < 0,5 abaixa, k > 0,5 eleva."],
   [r"I_L = \dfrac{I_a}{1-k},\quad I_p = I_L + \dfrac{\Delta I}{2}", "Corrente média no indutor e de pico no transistor (boost e buck-boost)."],
   [r"L_c = \dfrac{(1-k)^2R}{2f},\quad C_c = \dfrac{k}{2fR}", "Valores críticos do buck-boost (fronteira da condução contínua)."],
   [r"G = V_a/V_s", "Ganho estático."]],
  "interp": ["Escolha da topologia: saída menor e mesma polaridade → buck; maior → boost; polaridade invertida ou faixa larga → buck-boost.", "Balanço de potência ideal: V_s·I_s = V_a·I_a."],
  "traps": ["Esquecer o sinal negativo do buck-boost.", "Usar μ e m errado nas unidades de L e C (μH = 10⁻⁶ H)."]}]

P2 = [
 {"topic": "maqcc", "title": "Acionamento de motores CC",
  "intro": "A velocidade de um motor CC é controlada pela tensão de armadura (abaixo da nominal) e pela corrente de campo (acima da nominal). Retificadores controlados e choppers fornecem essas tensões.",
  "f": [
   [r"E_g = K_v I_f\,\omega,\quad T_d = K_v I_f\,I_a", r"K_v: constante de tensão (V/(A·rad/s)). Com campo constante, \(K_b = K_vI_f\)."],
   [r"V_a = E_g + R_aI_a", "Malha da armadura em regime (sem ondulação)."],
   [r"\omega = \dfrac{V_a - R_aI_a}{K_vI_f}", "Velocidade em função da tensão: proporcional a V_a, cai com a carga."],
   [r"T_d = T_L + B\omega,\quad P = T_d\,\omega = E_gI_a", "Equilíbrio mecânico e potência desenvolvida."],
   [r"\text{Série: } T_d = K_vI_a^2,\ \omega = \dfrac{V_a - R_mI_a}{K_vI_a}", "Campo em série: I_f = I_a."],
   [r"\text{Chopper: } V_a = kV_s,\ I_s = kI_a,\ R_{eq} = \dfrac{V_s}{kI_a}", "Acionamento por conversor CC-CC."],
   [r"\omega = \dfrac{K_2K_bV_r - R_mT_L}{R_mB + K_b^2 + K_1K_2K_b}", "Malha fechada em regime: K_1 sensor de velocidade, K_2 ganho do conversor."]],
  "interp": ["Roteiro típico: campo (I_f) → corrente de armadura pelo torque → E_g pela velocidade → V_a → ângulo de disparo pela fórmula do conversor.", "Regulação de velocidade = (ω_vazio − ω_plena)/ω_plena. A malha fechada a reduz muito."],
  "traps": ["rpm × 2π/60 para rad/s antes de usar K_v.", "Usar a fórmula do conversor errado (semi × completo, mono × trifásico).", "Campo 'ajustado ao máximo' = ângulo de disparo zero no conversor de campo."]}]

P3 = [
 {"topic": "inversores", "title": "Inversores (CC → CA)",
  "intro": "Geram tensão alternada a partir de um barramento CC, ligando as chaves em sequência. A forma de onda mais simples é a quadrada; PWM melhora o conteúdo harmônico.",
  "f": [
   [r"\text{Meia ponte: } v_o = \pm\dfrac{V_s}{2},\ V_o = \dfrac{V_s}{2},\ V_1 = \dfrac{2V_s}{\sqrt2\,\pi} = 0{,}45V_s", "Dois capacitores dividem o barramento."],
   [r"\text{Ponte completa: } V_o = V_s,\ V_1 = \dfrac{4V_s}{\sqrt2\,\pi} = 0{,}9V_s", "Quatro chaves; dobro da amplitude."],
   [r"V_n = \dfrac{V_1}{n}\ (n \text{ ímpar})", "Onda quadrada: só harmônicas ímpares, decaindo com 1/n."],
   [r"DHT = \dfrac{\sqrt{V_o^2 - V_1^2}}{V_1} = 48{,}3\%", "Distorção harmônica total da onda quadrada. FD ≈ 3,8% (harmônicas atenuadas por n²)."],
   [r"\text{Trifásico 180°: } V_L = 0{,}8165V_s,\ V_{L1} = 0{,}7797V_s,\ V_p = 0{,}4714V_s", "Condução de 180°, carga em Y."]],
  "interp": ["Corrente nos transistores (carga R, meia ponte): cada um conduz metade do período → I_méd = I_p/2, I_rms = I_p/√2.", "Tensão de bloqueio de cada chave = tensão total do barramento."],
  "traps": ["Confundir V_s/2 (meia ponte) com V_s (ponte).", "Usar valor de pico da fundamental no lugar do eficaz."]},
 {"topic": "mit", "title": "Motor de indução trifásico (MIT)",
  "intro": "O estator cria um campo girante na velocidade síncrona; o rotor gira um pouco mais devagar (escorregamento) e o campo induz correntes nele, produzindo torque.",
  "f": [
   [r"n_s = \dfrac{120f}{p},\quad \omega_s = \dfrac{4\pi f}{p},\quad s = \dfrac{n_s - n}{n_s}", "p = número de polos. Frequência no rotor: f_r = s·f."],
   [r"\bar I_r = \dfrac{V_s}{(R_s + R_r'/s) + j(X_s + X_r')},\quad \bar I_m = \dfrac{V_s}{jX_m}", "Circuito equivalente aproximado (ramo magnetizante nos terminais). V_s = tensão de FASE."],
   [r"P_g = 3I_r^2\dfrac{R_r'}{s},\ P_{ru} = sP_g,\ P_d = (1-s)P_g", "Potência no entreferro, perdas no cobre do rotor e potência desenvolvida."],
   [r"T_d = \dfrac{P_g}{\omega_s},\quad P_o = P_d - P_{vazio},\quad \eta = \dfrac{P_o}{P_i}", "Torque e eficiência. P_su = 3I_r²R_s (perdas no cobre do estator)."],
   [r"s_m = \dfrac{R_r'}{\sqrt{R_s^2 + (X_s + X_r')^2}}", "Escorregamento de torque máximo."],
   [r"T_{mm} = \dfrac{3V_s^2}{2\omega_s\left[R_s + \sqrt{R_s^2 + (X_s+X_r')^2}\right]}", r"Torque máximo motor. Partida (s = 1): \(T_s = 3I_{rs}^2R_r'/\omega_s\)."],
   [r"\dfrac{V}{f} = \text{constante}", "Controle escalar: fluxo e torque máximo constantes abaixo da frequência nominal."]],
  "interp": ["Fluxo de potência: P_i → (perdas estator) → P_g → (s·P_g perdas rotor) → P_d → (atrito/ventilação) → P_o.", "Abaixo de s_m o motor opera estável; acima (perto da partida) a corrente é alta e o torque cai."],
  "traps": ["Usar tensão de linha no circuito por fase em ligação Y.", "Calcular torque com ω do rotor em vez de ω_s (T_d = P_g/ω_s = P_d/ω_m)."]}]
for k, v in (("p1", P1), ("p2", P2), ("p3", P3)):
    with open(f"th_{k}.json", "w") as fh:
        json.dump(v, fh, ensure_ascii=False)
print("ok")
