import json
P1 = [
 {"topic": "estatica", "title": "Estática: equilíbrio e reações de apoio",
  "intro": "Uma estrutura parada está em equilíbrio: a soma das forças e dos momentos é zero. As reações de apoio são as forças que os vínculos fazem para garantir isso.",
  "f": [
   [r"\sum F_x = 0,\quad \sum F_y = 0,\quad \sum M = 0", "Três equações no plano → no máximo 3 reações desconhecidas numa estrutura isostática."],
   [r"\text{Móvel: } 1\ \text{reação}\quad \text{Fixo: } 2\quad \text{Engaste: } 3", "Apoio móvel (rolete) dá força perpendicular ao apoio; fixo (pino) dá Rx e Ry; engaste dá Rx, Ry e momento."],
   [r"M = F\cdot d", "Momento = força × braço (distância perpendicular). Escolha um sentido positivo (ex.: anti-horário) e mantenha."],
   [r"R = w\,L\ \text{(uniforme)},\quad R = \dfrac{w L}{2}\ \text{(triangular)}", "Resultante da carga distribuída = área do diagrama de carga, aplicada no centroide (L/2 ou 2L/3 do vértice zero)."],
   [r"F_x = F\cos\theta,\ F_y = F\sin\theta", "Decomponha forças inclinadas antes de montar as equações (θ medido da horizontal)."]],
  "interp": ["Tire momento em relação ao ponto com mais incógnitas: elas somem da equação.",
             "Reação negativa = o sentido real é o contrário do arbitrado. Não refaça, só interprete.",
             "Binários entram só na equação de momento e valem o mesmo em relação a qualquer ponto."],
  "traps": ["Esquecer a componente horizontal de uma força inclinada (gera A_x).",
            "Colocar a resultante triangular no meio em vez de 2L/3.",
            "Errar o sentido do momento de forças à esquerda do ponto de referência."]},
 {"topic": "vigas", "title": "Esforços internos em vigas (V e M)",
  "intro": "Cortando a viga numa seção, o equilíbrio de cada lado exige esforços internos: força cortante V e momento fletor M (e normal N, se houver força axial). Os diagramas mostram como eles variam ao longo do vão.",
  "f": [
   [r"\dfrac{dV}{dx} = -w(x),\quad \dfrac{dM}{dx} = V(x)", "A inclinação do diagrama de V é a carga; a de M é a cortante. Logo M é máximo onde V = 0."],
   [r"M_2 - M_1 = \int_{x_1}^{x_2} V\,dx", "A variação de M entre dois pontos é a área do diagrama de V entre eles."],
   [r"M_{máx} = \dfrac{wL^2}{8}\ \ \text{e}\ \ \dfrac{P a b}{L}", "Biapoiada com carga uniforme (no meio) e com carga concentrada (sob a carga)."],
   [r"\Delta V = -P,\quad \Delta M = +M_0\ (\text{horário})", "Carga concentrada → salto em V; binário → salto em M."]],
  "interp": ["Convenção usual: V positivo quando gira o trecho no sentido horário; M positivo quando comprime em cima (viga 'sorri').",
             "Sem carga: V constante, M linear. Carga uniforme: V linear, M parabólico. Carga triangular: V parabólico, M cúbico.",
             "Em balanço, M é negativo (traciona em cima) e máximo no engaste."],
  "traps": ["Esquecer de incluir as reações de apoio ao cortar a viga.",
            "Não procurar o M máximo no ponto onde V cruza zero (ele pode não estar no meio).",
            "Sinal trocado ao olhar o lado direito do corte."]},
 {"topic": "trelicas", "title": "Treliças: nós e seções",
  "intro": "Treliças são barras ligadas por pinos e carregadas só nos nós. Cada barra trabalha apenas à tração ou à compressão.",
  "f": [
   [r"\text{Nós: } \sum F_x = 0,\ \sum F_y = 0", "Em cada nó, 2 equações → resolva nós com no máximo 2 forças desconhecidas."],
   [r"\text{Seções: } \sum F_x = 0,\ \sum F_y = 0,\ \sum M = 0", "Corte até 3 barras e use o equilíbrio de um lado inteiro. Tire momento no ponto onde duas das barras cortadas se cruzam."],
   [r"m + r = 2n", "Treliça isostática: barras + reações = 2 × nós."],
   [r"\text{3-4-5: } \sin = \tfrac{3}{5},\ \cos = \tfrac{4}{5}", "Use as proporções do triângulo da geometria em vez de ângulos."]],
  "interp": ["Arbitre todas as barras tracionadas (saindo do nó). Resultado positivo = tração (T), negativo = compressão (C).",
             "Barras de força zero: nó com duas barras não colineares sem carga → ambas zero; nó com duas colineares e uma terceira sem carga → a terceira é zero.",
             "Em treliça tipo viga, banzo superior comprime e inferior traciona."],
  "traps": ["Não calcular as reações antes de começar pelos nós dos apoios.",
            "Usar o comprimento da barra no lugar da projeção no cálculo de momentos.",
            "Cortar mais de 3 barras desconhecidas na seção."]}]

P2 = [
 {"topic": "axial", "title": "Tensão normal e coeficiente de segurança",
  "intro": "Uma força axial N distribuída sobre a seção transversal gera tensão normal média. É a base de todo o dimensionamento.",
  "f": [
   [r"\sigma = \dfrac{N}{A}", "N: esforço normal interno do trecho (N), A: área da seção (mm²). Tração +, compressão −. N/mm² = MPa."],
   [r"FS = \dfrac{\sigma_u}{\sigma_{adm}} = \dfrac{P_u}{P_{adm}}", "Coeficiente de segurança: quanto a carga de ruptura excede a de serviço."],
   [r"A_{mín} = \dfrac{|N|}{\sigma_{adm}},\quad d = \sqrt{\dfrac{4A}{\pi}}", "Dimensionamento direto da seção."],
   [r"\sigma_\theta = \dfrac{P}{A_0}\cos^2\theta,\ \tau_\theta = \dfrac{P}{A_0}\sin\theta\cos\theta", "Tensões num plano inclinado θ; τ máx = P/(2A₀) a 45°."]],
  "interp": ["Faça o diagrama de esforço normal ao longo da barra antes de calcular tensões.", "Cada trecho tem seu próprio N e sua própria A."],
  "traps": ["Usar a força aplicada em vez do esforço interno do trecho.", "Diâmetro no lugar do raio em A = πr²."]},
 {"topic": "cisal", "title": "Cisalhamento médio, esmagamento e ligações",
  "intro": "Pinos, parafusos, colas e chapas puncionadas são solicitados por forças paralelas à área resistente: cisalhamento.",
  "f": [
   [r"\tau_{méd} = \dfrac{V}{A}", "A é a área que desliza (paralela à força)."],
   [r"\tau_{simples} = \dfrac{P}{A},\quad \tau_{duplo} = \dfrac{P}{2A}", "Cisalhamento duplo: o pino é cortado em dois planos."],
   [r"\sigma_b = \dfrac{P}{t\,d}", "Esmagamento (contato pino–chapa): área projetada espessura × diâmetro."],
   [r"A_{punção} = \pi\,d\,t,\quad A_{cola} = b\,L", "Punção: lateral do cilindro. Junta colada: área sobreposta."]],
  "interp": ["Pergunte sempre: qual superfície vai escorregar? Essa é a área do cisalhamento.", "Ligação: verifique pino (τ), chapa (σ_b e tração na seção com furo) e fique com a menor carga."],
  "traps": ["Usar πd²/4 na punção (o certo é πdt).", "Esquecer o fator 2 do cisalhamento duplo."]},
 {"topic": "deform", "title": "Deformação axial, Hooke e Poisson",
  "intro": "No regime elástico a tensão é proporcional à deformação (Lei de Hooke). Isso permite calcular quanto uma barra estica ou encurta.",
  "f": [
   [r"\varepsilon = \dfrac{\delta}{L_0},\quad \sigma = E\,\varepsilon", "ε: deformação específica (adimensional). E: módulo de elasticidade (aço 200 GPa, alumínio 70 GPa)."],
   [r"\delta = \dfrac{N L}{E A}", "Alongamento de um trecho com N, E, A constantes."],
   [r"\delta_{total} = \sum \dfrac{N_i L_i}{E_i A_i}", "Barra com vários trechos: some trecho a trecho com sinal."],
   [r"\nu = -\dfrac{\varepsilon_{lat}}{\varepsilon_{long}}", "Poisson: ao alongar, a peça contrai lateralmente (aço ≈ 0,3)."]],
  "interp": ["Deslocamento de um ponto = soma das deformações entre o apoio fixo e o ponto.", "Diagrama tensão-deformação: trecho reto (Hooke) até o limite de proporcionalidade; depois escoamento."],
  "traps": ["E em GPa: multiplique por 1000 para MPa (N/mm²).", "Variação lateral é muito pequena: confira a ordem de grandeza (μm)."]},
 {"topic": "termica", "title": "Temperatura e problemas hiperestáticos",
  "intro": "Quando as reações não saem só da estática, falta uma equação: ela vem da compatibilidade de deslocamentos (a geometria que os apoios impõem).",
  "f": [
   [r"\delta_T = \alpha\,\Delta T\,L", "Dilatação térmica livre. α: coeficiente de dilatação (aço 11,7 × 10⁻⁶ /°C)."],
   [r"\delta_T + \delta_P = 0", "Barra presa entre apoios rígidos: a dilatação é anulada pela força dos apoios."],
   [r"\sigma = -E\,\alpha\,\Delta T", "Tensão térmica numa barra uniforme totalmente impedida."],
   [r"R_A = \dfrac{P\,b}{L},\ R_B = \dfrac{P\,a}{L}", "Barra biengastada com força P no ponto C (a de A, b de B)."]],
  "interp": ["Roteiro: (1) equilíbrio, (2) compatibilidade, (3) Hooke para ligar forças e deslocamentos.", "O trecho mais rígido (curto ou de maior EA) absorve mais carga."],
  "traps": ["Esquecer que em barra composta a força é a mesma nos dois trechos, mas as tensões não.", "Sinal da força térmica: aquecimento com apoio fixo = compressão."]}]
json.dump(P1, open("/home/claude/quiz/th_p1.json", "w"), ensure_ascii=False)
json.dump(P2, open("/home/claude/quiz/th_p2.json", "w"), ensure_ascii=False)
print("ok")
