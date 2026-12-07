import json
P1 = {
 "chaves": ["Em eletrônica de potência o semicondutor trabalha como chave (totalmente ligado ou totalmente desligado), porque nesses dois estados ele dissipa pouco: ligado tem tensão quase zero, desligado tem corrente quase zero. A perda acontece principalmente na transição, por isso cresce com a frequência.",
            "O SCR tem uma realimentação interna (dois transistores acoplados) que, uma vez disparada, se sustenta sozinha. Por isso o gatilho só liga; para desligar é preciso que a corrente caia abaixo da de manutenção.",
            "MOSFET conduz por portadores majoritários (sem cargas armazenadas para remover), por isso é muito rápido; o IGBT junta a entrada de MOSFET com a condução bipolar, que tem menos queda de tensão em alta corrente."],
 "retificadores": ["A tensão média é a área sob a forma de onda dividida pelo período. Para meia onda, integrar Vm sen ωt de 0 a π e dividir por 2π dá Vm/π; a onda completa tem o dobro.",
                   "Com tiristor, a condução só começa em α: a integral passa a ser de α a π, o que gera o fator (1 + cos α). Num conversor completo com carga indutiva, a corrente continua depois do zero da tensão e a média vira cos α, podendo até ficar negativa.",
                   "Carga RL: a tensão de saída é CC mais harmônicas. O indutor tem impedância nωL, que cresce com a ordem da harmônica, por isso filtra a ondulação e a corrente fica quase plana."],
 "cccc": ["No regime permanente, a tensão média no indutor é zero (senão a corrente cresceria sem parar). Escrevendo a tensão no indutor com a chave ligada e desligada e igualando as áreas, saem os ganhos: buck k, boost 1/(1−k), buck-boost −k/(1−k).",
          "A ondulação de corrente sai de v = L di/dt aplicado durante t_on: ΔI = V·k·T/L. A ondulação de tensão vem da carga que entra e sai do capacitor: ΔV = ΔQ/C.",
          "Os valores críticos L_c e C_c marcam o limite em que a corrente no indutor (ou a tensão no capacitor) chegaria a zero em parte do ciclo, mudando o modo de operação."]}
P2 = {
 "maqcc": ["O motor CC tem duas relações físicas: o condutor girando no campo gera tensão (E_g = K_vI_fω, lei de Faraday) e a corrente no campo gera força (T_d = K_vI_fI_a, força de Lorentz). A mesma constante aparece nas duas porque é o mesmo acoplamento eletromecânico.",
           "Em regime, V_a = E_g + R_aI_a. Como R_aI_a costuma ser pequeno, V_a ≈ E_g ∝ ω: controlar a tensão é controlar a velocidade. Por isso os conversores (retificador controlado ou chopper) servem de 'acelerador'.",
           "A força contraeletromotriz é uma realimentação natural: se o motor acelera, E_g cresce, a corrente cai e o torque diminui. Em malha fechada, o sensor de velocidade reforça isso e a queda de velocidade com carga é dividida pelo ganho de malha."]}
P3 = {
 "inversores": ["O inversor faz o inverso do retificador: liga o barramento CC alternadamente em polaridades opostas na carga. Com onda quadrada, a série de Fourier tem só harmônicas ímpares, com amplitude 4V/(nπ).",
                "A fundamental de uma onda quadrada de amplitude V tem pico 4V/π, ou seja, eficaz 4V/(√2π) = 0,9V. Na meia ponte a onda vai só até V_s/2, daí o 0,45V_s.",
                "A DHT de 48% é sempre a mesma para onda quadrada porque depende só da forma. PWM muda a forma (pulsos de largura variável) e empurra as harmônicas para frequências altas, onde são fáceis de filtrar."],
 "mit": ["As três bobinas do estator, defasadas 120° no espaço e alimentadas com correntes defasadas 120° no tempo, criam um campo que gira na velocidade síncrona 120f/p.",
         "O rotor só sente o campo se girar mais devagar que ele: a diferença (escorregamento s) é o que induz corrente no rotor. A frequência dessa corrente é s·f e a resistência equivalente vista do estator é R_r/s.",
         "Toda a potência que atravessa o entreferro, P_g, se divide em s·P_g (perdas no cobre do rotor) e (1 − s)·P_g (potência mecânica). Por isso operar com escorregamento grande é ineficiente, e T_d = P_g/ω_s.",
         "Controle V/f: o fluxo é proporcional a V/f. Mantendo essa razão, o fluxo e o torque máximo ficam constantes enquanto a velocidade varia com a frequência."]}
for k, v in (("p1", P1), ("p2", P2), ("p3", P3)):
    with open(f"why_{k}.json", "w") as fh: json.dump(v, fh, ensure_ascii=False)
print("ok")
