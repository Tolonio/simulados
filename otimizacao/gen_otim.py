"""BCC342 Introdução à Otimização (Prof. Gladston Moreira). Respostas calculadas aqui."""
import json, math, sys, os, itertools
import numpy as np
from scipy.optimize import linprog
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'shared'))
from qhelp import f, T, mk

def lp_max(c, A, b):
    r = linprog(-np.array(c, float), A_ub=A, b_ub=b, bounds=[(0, None)]*len(c), method='highs')
    return r.x, -r.fun
def ip_max(c, A, b, lim=30):
    best = (None, -1e18)
    for x in itertools.product(range(lim+1), repeat=len(c)):
        if all(sum(a*xi for a, xi in zip(row, x)) <= bi + 1e-9 for row, bi in zip(A, b)):
            v = sum(ci*xi for ci, xi in zip(c, x))
            if v > best[1]: best = (x, v)
    return best

# ===================== P1: não linear, KKT, heurísticas, metaheurísticas =====================
P1, add = mk()

x0 = np.array([2., 1.]); g = np.array([4*x0[0]*(x0[0]**2-1), 50*x0[1]]); a = 0.02; x1 = x0 - a*g
fx = lambda x: (x[0]**2-1)**2 + 25*x[1]**2
add(id="GR1", topic="nl", title="Uma iteração do método do gradiente",
    text=r"Seja \(f(x) = (x_1^2 - 1)^2 + 25x_2^2\) e \(x_0 = (2,\ 1)\). (a) Calcule o gradiente em \(x_0\). (b) Aplique uma iteração do método do gradiente com passo \(\alpha = 0{,}02\): \(x_1 = x_0 - \alpha\nabla f(x_0)\). (c) Para qual dos dois mínimos, (1, 0) ou (−1, 0), o algoritmo está indo?",
    hint=[r"\(\dfrac{\partial f}{\partial x_1} = 2(x_1^2 - 1)\cdot2x_1 = 4x_1(x_1^2 - 1)\)", r"\(\dfrac{\partial f}{\partial x_2} = 50x_2\)", r"\(x_1 = x_0 - \alpha\nabla f(x_0)\), componente por componente"],
    parts=[{"lab": "(a) ∂f/∂x₁", "unit": "", "v": g[0]}, {"lab": "(a) ∂f/∂x₂", "unit": "", "v": g[1]}, {"lab": "(b) x₁ (1ª comp.)", "unit": "", "v": x1[0]}, {"lab": "(b) x₁ (2ª comp.)", "unit": "", "v": x1[1], "tol": 0},
           {"lab": "(c) mínimo", "mc": ["(1, 0)", "(−1, 0)", "Nenhum (diverge)"], "v": 0}],
    steps=[r"(a) \(\nabla f(2, 1) = \big(4\cdot2\cdot(4 - 1),\ 50\cdot1\big) = \mathbf{(24,\ 50)}\)",
           T(r"(b) \(x_1 = (2, 1) - 0{,}02\,(24, 50) = (2 - 0{,}48,\ 1 - 1) = \mathbf{(@a@,\ 0)}\)", a=f(x1[0], 2)),
           T(r"\(f(x_0) = 9 + 25 = 34\) → \(f(x_1) = @b@\): desceu bastante", b=f(fx(x1), 4)),
           r"(c) \(x_1\) tem \(x_2 = 0\) e \(x_1 > 0\), perto de 1: vai para \(\mathbf{(1, 0)}\)"],
    interp="O gradiente aponta para onde f mais cresce; andar no sentido contrário desce. O termo 25x₂² tem curvatura muito maior, por isso a componente x₂ foi zerada num passo só. Com α maior o método poderia oscilar em x₂.")

gp = np.array([400*1*(1+1) - 2*(1-1), 200*(1+1)])
add(id="GR2", topic="nl", title="Condições de 1ª e 2ª ordem em (1, 1)",
    text=r"Seja \(f(x) = 100(x_2 + x_1^2)^2 + (1 - x_1)^2\) (como está na lista). Verifique se as condições necessárias de primeira ordem para mínimo local valem em (1, 1): calcule (a) \(\partial f/\partial x_1\) e (b) \(\partial f/\partial x_2\) nesse ponto e (c) conclua.",
    hint=[r"1ª ordem: \(\nabla f(x^*) = 0\); 2ª ordem: Hessiana \(\nabla^2 f(x^*)\) semidefinida positiva", r"\(\dfrac{\partial f}{\partial x_1} = 400x_1(x_2 + x_1^2) - 2(1 - x_1)\)", r"\(\dfrac{\partial f}{\partial x_2} = 200(x_2 + x_1^2)\)"],
    parts=[{"lab": "(a) ∂f/∂x₁", "unit": "", "v": gp[0]}, {"lab": "(b) ∂f/∂x₂", "unit": "", "v": gp[1]},
           {"lab": "(c) conclusão", "mc": ["Gradiente não nulo: (1, 1) não é mínimo local", "Gradiente nulo e Hessiana positiva: mínimo local", "Gradiente nulo, mas é ponto de sela"], "v": 0}],
    steps=[r"(a) \(400\cdot1\cdot(1 + 1) - 0 = \mathbf{800}\); (b) \(200\cdot(1 + 1) = \mathbf{400}\)",
           r"(c) \(\nabla f(1, 1) \neq 0\): a condição de 1ª ordem falha, então \(\mathbf{(1, 1)}\) não é mínimo local (nem precisa olhar a Hessiana)",
           r"Atenção: a função de Rosenbrock clássica é \(100(x_2 - x_1^2)^2 + (1 - x_1)^2\). Com o sinal −, \(\nabla f(1, 1) = 0\) e \(\nabla^2 f = \begin{bmatrix}802 & -400\\-400 & 200\end{bmatrix}\) (det = 400 > 0, traço > 0): mínimo local (e global, f = 0)."],
    interp="Na prova, confira o enunciado: se for a Rosenbrock com '−', a resposta muda para 'sim, é mínimo'. O roteiro é o mesmo: gradiente zero → Hessiana positiva definida (todos os menores principais > 0).")

H = np.array([[2, 1], [1, 4.]]); bb = np.array([4, 6.]); xs = np.linalg.solve(H, bb)
fq = lambda x: x[0]**2 + x[0]*x[1] + 2*x[1]**2 - 4*x[0] - 6*x[1]
add(id="GR3", topic="nl", title="Ponto estacionário e Hessiana de uma quadrática",
    text=r"Para \(f(x) = x_1^2 + x_1x_2 + 2x_2^2 - 4x_1 - 6x_2\), determine (a) e (b) as coordenadas do ponto estacionário, (c) o determinante da Hessiana e (d) o tipo do ponto.",
    hint=[r"\(\nabla f = (2x_1 + x_2 - 4,\ x_1 + 4x_2 - 6) = 0\)", r"\(\nabla^2 f = \begin{bmatrix}2 & 1\\1 & 4\end{bmatrix}\) (constante)", r"Critério de Sylvester: \(h_{11} > 0\) e \(\det H > 0\) → positiva definida → mínimo"],
    parts=[{"lab": "(a) x₁*", "unit": "", "v": xs[0]}, {"lab": "(b) x₂*", "unit": "", "v": xs[1]}, {"lab": "(c) det H", "unit": "", "v": 7},
           {"lab": "(d) tipo", "mc": ["Mínimo global", "Máximo", "Ponto de sela"], "v": 0}],
    steps=[r"\(2x_1 + x_2 = 4\) e \(x_1 + 4x_2 = 6\)", T(r"(a) \(x_1 = \dfrac{16 - 6}{7} = \mathbf{@a@}\); (b) \(x_2 = \dfrac{12 - 4}{7} = \mathbf{@b@}\)", a=f(xs[0], 4), b=f(xs[1], 4)),
           r"(c) \(\det = 2\cdot4 - 1 = \mathbf{7} > 0\) com \(h_{11} = 2 > 0\)", T(r"(d) H positiva definida em todo lugar → f convexa → \(\mathbf{mínimo\ global}\), \(f^* = @v@\)", v=f(fq(xs), 4))],
    interp="Em quadrática, a Hessiana é constante: se ela é positiva definida, a função é convexa e o único ponto estacionário é o mínimo global. É por isso que o método de Newton resolve quadráticas em um passo.")

xn0 = 2.; d1 = 4*xn0**3 - 6*xn0; d2 = 12*xn0**2 - 6; xn1 = xn0 - d1/d2
add(id="NW1", topic="nl", title="Uma iteração do método de Newton (1D)",
    text=r"Aplique uma iteração do método de Newton para minimizar \(f(x) = x^4 - 3x^2 + 2\) a partir de \(x_0 = 2\). Determine (a) \(f'(x_0)\), (b) \(f''(x_0)\) e (c) \(x_1\). (d) Qual é o mínimo local para onde o método converge?",
    hint=[r"Newton para minimização: \(x_{k+1} = x_k - \dfrac{f'(x_k)}{f''(x_k)}\) (em n dimensões: \(x - [\nabla^2 f]^{-1}\nabla f\))", r"\(f' = 4x^3 - 6x\), \(f'' = 12x^2 - 6\)"],
    parts=[{"lab": "(a) f′(x₀)", "unit": "", "v": d1}, {"lab": "(b) f″(x₀)", "unit": "", "v": d2}, {"lab": "(c) x₁", "unit": "", "v": xn1}, {"lab": "(d) x*", "unit": "", "v": math.sqrt(1.5)}],
    steps=[r"(a) \(32 - 12 = \mathbf{20}\); (b) \(48 - 6 = \mathbf{42}\)", T(r"(c) \(x_1 = 2 - 20/42 = \mathbf{@x@}\)", x=f(xn1, 4)),
           T(r"(d) \(f' = 0\): \(x^2 = 3/2\) → \(x^* = \sqrt{1{,}5} = \mathbf{@s@}\) (\(f'' = 12 > 0\): mínimo)", s=f(math.sqrt(1.5), 4))],
    interp="Newton usa a curvatura (f″) para escolher o passo: converge muito rápido perto do mínimo, mas se f″ < 0 ele anda para um máximo. Por isso se combina com busca unidirecional ou se troca a Hessiana por uma aproximação (quasi-Newton).")

add(id="KT1", topic="kkt", title="KKT gráfico: maximizar a distância à origem",
    text=r"Resolva \(\min f(x) = -x_1^2 - x_2^2\) sujeito a \(x_1 + x_2 \le 3\), \(x_1 \le 2\), \(x_1 \ge 0\), \(x_2 \ge 0\). Determine (a) \(x_1^*\), (b) \(x_2^*\), (c) \(f^*\) e os multiplicadores KKT das restrições ativas: (d) \(\mu\) de \(x_1 + x_2 \le 3\) e (e) \(\mu\) de \(x_1 \ge 0\) (escrita como \(-x_1 \le 0\)).",
    hint=[r"Minimizar \(-(x_1^2 + x_2^2)\) = achar o ponto viável mais longe da origem: teste os vértices (0, 0), (2, 0), (2, 1), (0, 3)", r"KKT: \(\nabla f + \sum\mu_i\nabla g_i = 0\), \(\mu_i \ge 0\), \(\mu_i g_i = 0\)", r"\(\nabla f = (-2x_1, -2x_2)\)"],
    parts=[{"lab": "(a) x₁*", "unit": "", "v": 0, "tol": 0}, {"lab": "(b) x₂*", "unit": "", "v": 3}, {"lab": "(c) f*", "unit": "", "v": -9}, {"lab": "(d) μ₁", "unit": "", "v": 6}, {"lab": "(e) μ₃", "unit": "", "v": 6}],
    steps=[r"Distâncias² dos vértices: 0, 4, 5, 9 → (a), (b) \(x^* = \mathbf{(0,\ 3)}\), (c) \(f^* = \mathbf{-9}\)",
           r"Ativas em (0, 3): \(g_1 = x_1 + x_2 - 3\) (\(\nabla g_1 = (1, 1)\)) e \(g_3 = -x_1\) (\(\nabla g_3 = (-1, 0)\)); \(\nabla f = (0, -6)\)",
           r"Componente 2: \(-6 + \mu_1 = 0\) → (d) \(\mu_1 = \mathbf{6}\); componente 1: \(0 + \mu_1 - \mu_3 = 0\) → (e) \(\mu_3 = \mathbf{6}\)",
           r"Os dois são ≥ 0 → KKT satisfeitas. Graficamente: \(-\nabla f\) está no cone dos gradientes das restrições ativas."],
    interp="f é côncava, então o mínimo está num vértice (como em PL). Cuidado: KKT é só necessária. Em (2, 1) ela também vale (μ = 2 e 2, ambos ≥ 0) e o ponto é mínimo local, mas não global (f = −5 > −9). Sem convexidade, compare os candidatos.")

add(id="KT2", topic="kkt", title="Mínimo com restrição circular (lista, questão 8)",
    text=r"Considere \(\min f(x) = 5x_1^2\) sujeito a \(x_1 + x_2 \le 0\) e \(x_1^2 + x_2^2 - 4 \le 0\). Determine (a) o valor ótimo \(f^*\) e (b) o conjunto de soluções ótimas.",
    hint=[r"f só depende de \(x_1\) e é ≥ 0: tente \(x_1 = 0\)", r"Com \(x_1 = 0\): \(x_2 \le 0\) e \(x_2^2 \le 4\)", r"KKT com \(\nabla f = (10x_1, 0) = 0\): basta \(\mu = 0\)"],
    parts=[{"lab": "(a) f*", "unit": "", "v": 0, "tol": 0}, {"lab": "(b) soluções", "mc": ["Todos os pontos (0, x₂) com −2 ≤ x₂ ≤ 0", "Só o ponto (0, 0)", "Só o ponto (0, −2)", "(−√2, √2)"], "v": 0}],
    steps=[r"\(f \ge 0\) e \(f = 0 \iff x_1 = 0\) → (a) \(f^* = \mathbf{0}\)", r"Viabilidade com \(x_1 = 0\): \(x_2 \le 0\) e \(-2 \le x_2 \le 2\) → (b) \(\mathbf{\{(0, x_2):\ -2 \le x_2 \le 0\}}\)",
           r"KKT em qualquer desses pontos: \(\nabla f = 0\), então \(\mu_1 = \mu_2 = 0\) satisfaz estacionariedade e complementaridade"],
    interp="Solução ótima não precisa ser única: f é convexa mas não estritamente (não depende de x₂), então há um segmento inteiro de ótimos. Esboçar a região (semiplano ∩ disco) deixa isso óbvio.")

us = [10, 100]
add(id="PN1", topic="kkt", title="Penalidade exterior",
    text=r"Para \(\min x^2\) sujeito a \(x \ge 1\), usa-se a penalidade exterior \(F(x) = x^2 + u\,[\max(0,\ 1 - x)]^2\). Determine o minimizador de F para (a) \(u = 10\) e (b) \(u = 100\). (c) Para onde vai quando \(u \to \infty\)?",
    hint=[r"Para \(x < 1\): \(F = x^2 + u(1 - x)^2\); \(F' = 2x - 2u(1 - x) = 0\)", r"\(x(u) = \dfrac{u}{1 + u}\)"],
    parts=[{"lab": "(a) x(10)", "unit": "", "v": 10/11}, {"lab": "(b) x(100)", "unit": "", "v": 100/101}, {"lab": "(c) limite", "unit": "", "v": 1}],
    steps=[r"\(F'(x) = 2x - 2u(1 - x) = 0 \Rightarrow x = \dfrac{u}{1 + u}\)", T(r"(a) \(\mathbf{@a@}\); (b) \(\mathbf{@b@}\)", a=f(10/11, 4), b=f(100/101, 4)), r"(c) \(x \to \mathbf{1}\) (a solução do problema restrito)"],
    interp="Penalidade exterior chega pelo lado inviável: x(u) < 1 sempre, e só vira viável no limite. Por isso u deve crescer aos poucos (u muito grande de cara deixa a Hessiana mal condicionada, como nos slides). A barreira (interior) faz o contrário: anda sempre por dentro.")

v = [3, 3, 2, 4, 2, 3, 5, 2]; w = [5, 4, 7, 8, 4, 4, 6, 8]; C = 25
order = sorted(range(8), key=lambda i: -v[i]/w[i]); sel, cap = [], 0
for i in order:
    if cap + w[i] <= C: sel.append(i); cap += w[i]
gv = sum(v[i] for i in sel)
opt = max((sum(v[i] for i in S), S) for r in range(9) for S in itertools.combinations(range(8), r) if sum(w[i] for i in S) <= C)
add(id="HE1", topic="heur", title="Mochila: heurística gulosa por razão valor/peso",
    text=r"Mochila (dos slides) com capacidade 25: valores \(v = (3, 3, 2, 4, 2, 3, 5, 2)\) e pesos \(w = (5, 4, 7, 8, 4, 4, 6, 8)\). Aplique a heurística gulosa: ordene por \(v_j/w_j\) decrescente e coloque cada item se couber. Determine (a) o valor obtido, (b) o peso usado e (c) o valor ótimo (por enumeração).",
    hint=[r"Razões \(v_j/w_j\): 0,6; 0,75; 0,29; 0,5; 0,5; 0,75; 0,83; 0,25", r"Ordem: item 7, 2, 6, 1, 4, 5, 3, 8 (empates na ordem do índice)", r"Pule o item que não cabe e continue tentando os próximos"],
    parts=[{"lab": "(a) valor guloso", "unit": "", "v": gv}, {"lab": "(b) peso", "unit": "", "v": cap}, {"lab": "(c) ótimo", "unit": "", "v": opt[0]}],
    steps=[r"Item 7 (6) → 6; item 2 (4) → 10; item 6 (4) → 14; item 1 (5) → 19; item 4 (8) → 27 > 25 ✗; item 5 (4) → 23; item 3 (7) ✗; item 8 (8) ✗",
           T(r"(a) valor \(= 5 + 3 + 3 + 3 + 2 = \mathbf{@g@}\); (b) peso \(= \mathbf{@c@}\)", g=gv, c=cap),
           T(r"(c) Enumerando as \(2^8\) combinações: ótimo \(= \mathbf{@o@}\) (itens @s@)", o=opt[0], s=', '.join(str(i+1) for i in opt[1]))],
    interp="Aqui o guloso acertou o ótimo (16), mas isso não é garantido: com outros pesos ele pode parar longe, e sobraram 2 de capacidade sem uso. Por isso se aplica refinamento (busca local) ou metaheurísticas em cima da solução construída.")

D = np.array([[0, 2, 9, 10, 7], [2, 0, 6, 4, 3], [9, 6, 0, 8, 5], [10, 4, 8, 0, 6], [7, 3, 5, 6, 0]])
tour = [0]; left = set(range(1, 5))
while left:
    j = min(left, key=lambda k: D[tour[-1], k]); tour.append(j); left.remove(j)
cost = sum(D[tour[i], tour[(i+1) % 5]] for i in range(5))
best = min(sum(D[p[i], p[(i+1) % 5]] for i in range(5)) for p in ([0]+list(q) for q in itertools.permutations(range(1, 5))))
add(id="HE2", topic="heur", title="PCV: vizinho mais próximo",
    text=r"Caixeiro viajante com 5 cidades (A a E) e distâncias simétricas: AB = 2, AC = 9, AD = 10, AE = 7, BC = 6, BD = 4, BE = 3, CD = 8, CE = 5, DE = 6. Começando em A, aplique a heurística do vizinho mais próximo. Determine (a) o custo da rota e (b) o custo ótimo (enumerando as rotas).",
    hint=[r"A cada passo vá para a cidade não visitada mais próxima; no fim volte para A", r"Ótimo: são 4!/2 = 12 rotas diferentes"],
    parts=[{"lab": "(a) custo guloso", "unit": "", "v": cost}, {"lab": "(b) custo ótimo", "unit": "", "v": best}],
    steps=[T(r"Rota: @r@ → A", r=' → '.join('ABCDE'[i] for i in tour)),
           T(r"(a) custo \(= \mathbf{@c@}\)", c=cost), T(r"(b) ótimo \(= \mathbf{@b@}\)", b=best)],
    interp="O vizinho mais próximo costuma deixar a última aresta (a volta) cara, porque a cidade que sobra pode estar longe. Uma busca local 2-opt (trocar duas arestas) corrige boa parte disso.")

d, Ts = 5, [10, 2]
add(id="ME1", topic="meta", title="Simulated Annealing: probabilidade de aceitar piora",
    text=r"No Simulated Annealing (minimização), um vizinho piora a solução em \(\Delta = 5\). Qual a probabilidade de aceitá-lo com temperatura (a) T = 10 e (b) T = 2?",
    hint=[r"Critério de Metropolis: \(P = e^{-\Delta/T}\) se \(\Delta > 0\); melhora (\(\Delta \le 0\)) é sempre aceita"],
    parts=[{"lab": "(a) P (T=10)", "unit": "", "v": math.exp(-d/Ts[0])}, {"lab": "(b) P (T=2)", "unit": "", "v": math.exp(-d/Ts[1])}],
    steps=[T(r"(a) \(e^{-5/10} = \mathbf{@a@}\)", a=f(math.exp(-0.5), 4)), T(r"(b) \(e^{-5/2} = \mathbf{@b@}\)", b=f(math.exp(-2.5), 4))],
    interp="Temperatura alta = aceita muita piora (diversifica, escapa de ótimos locais); ao resfriar, vira quase uma busca local (intensifica).")

fit = [10, 20, 30, 40]
add(id="ME2", topic="meta", title="Algoritmo genético: roleta e cruzamento de 1 ponto",
    text=r"Numa população de 4 indivíduos com aptidões 10, 20, 30 e 40 (maximização), (a) qual a probabilidade do 4º ser escolhido na roleta? (b) No cruzamento de um ponto entre 10110|010 e 01001|101 (corte após o 5º bit), qual é o primeiro filho?",
    hint=[r"Roleta: \(p_i = \dfrac{f_i}{\sum_j f_j}\)", r"1 ponto: filho 1 = começo do pai 1 + fim do pai 2"],
    parts=[{"lab": "(a) p₄", "unit": "", "v": 0.4}, {"lab": "(b) filho 1", "mc": ["10110101", "01001010", "10110010", "11111111"], "v": 0}],
    steps=[r"(a) \(40/(10 + 20 + 30 + 40) = \mathbf{0{,}4}\)", r"(b) 10110 + 101 = \(\mathbf{10110101}\); filho 2 = 01001 + 010 = 01001010"],
    interp="Seleção favorece os melhores (intensifica); cruzamento combina partes de soluções boas; mutação (inverter bits aleatórios) mantém diversidade. Na mochila, filhos que estouram a capacidade precisam de penalidade ou reparo.")

c = [4, 7, 9, 12, 15]; al = 0.3; lim = min(c) + al*(max(c) - min(c))
add(id="ME3", topic="meta", title="GRASP: lista restrita de candidatos",
    text=r"Na construção do GRASP (minimização), os candidatos têm custos incrementais 4, 7, 9, 12 e 15. Com \(\alpha = 0{,}3\), determine (a) o limite da LRC e (b) quantos candidatos entram nela. (c) Que valor de α torna o GRASP puramente guloso?",
    hint=[r"\(LRC = \{c:\ c \le c_{mín} + \alpha\,(c_{máx} - c_{mín})\}\)", r"α = 0: só o melhor; α = 1: todos (aleatório puro)"],
    parts=[{"lab": "(a) limite", "unit": "", "v": lim}, {"lab": "(b) tamanho", "unit": "", "v": sum(x <= lim for x in c)}, {"lab": "(c) α guloso", "unit": "", "v": 0, "tol": 0}],
    steps=[T(r"(a) \(4 + 0{,}3\,(15 - 4) = \mathbf{@l@}\)", l=f(lim, 1)), r"(b) 4 e 7 ≤ 7,3 → \(\mathbf{2}\) candidatos; sorteia-se um deles", r"(c) \(\alpha = \mathbf{0}\)"],
    interp="O GRASP repete: construção gulosa-aleatória + busca local, e guarda a melhor. α controla o equilíbrio entre qualidade (guloso) e diversidade (aleatório).")

# ===================== P2: PL, Simplex e PLI =====================
P2, add = mk()

add(id="MD1", topic="modelo", title="Problema da dieta: modelagem e solução gráfica",
    text=r"Precisa-se de no mínimo 32 unidades de vitamina e 36 de proteína por dia. A carne tem 8 de vitamina e 6 de proteína e custa 3; o ovo tem 4 de vitamina e 6 de proteína e custa 2,5. Com \(x_1\) = carne e \(x_2\) = ovos, monte o modelo de custo mínimo e determine (a) \(x_1^*\), (b) \(x_2^*\) e (c) o custo mínimo.",
    hint=[r"\(\min 3x_1 + 2{,}5x_2\) s.a. \(8x_1 + 4x_2 \ge 32\), \(6x_1 + 6x_2 \ge 36\), \(x \ge 0\)", r"Vértices da região (ilimitada para cima): (0, 8), interseção das duas retas, (6, 0)", r"Interseção: \(2x_1 + x_2 = 8\) e \(x_1 + x_2 = 6\)"],
    parts=[{"lab": "(a) x₁*", "unit": "", "v": 2}, {"lab": "(b) x₂*", "unit": "", "v": 4}, {"lab": "(c) custo", "unit": "", "v": 16}],
    steps=[r"Interseção: \(x_1 = 2\), \(x_2 = 4\)", r"Custos: (0, 8) → 20; (2, 4) → 6 + 10 = 16; (6, 0) → 18", r"Ótimo: (a) \(\mathbf{2}\), (b) \(\mathbf{4}\), (c) \(\mathbf{16}\)"],
    interp="Em PL o ótimo (se existir) está num vértice: basta avaliar a função nos vértices. A região é ilimitada, mas como é minimização com custos positivos, existe ótimo.")

add(id="FP1", topic="modelo", title="Forma padrão de um PL",
    text=r"Coloque na forma padrão: \(\min x_1 - 2x_2 - 3x_3\) s.a. \(x_1 + x_2 + x_3 \le 6\), \(x_1 + 2x_2 + 4x_3 \ge 12\), \(x_1 - x_2 + x_3 \ge 2\), \(x \ge 0\). Determine (a) quantas variáveis de folga (somadas), (b) quantas de excesso (subtraídas) e (c) quantas variáveis ao todo. (d) Por que o Simplex não pode começar direto da base de folgas?",
    hint=[r"Forma padrão: \(Ax = b\), \(x \ge 0\)", r"\(\le\): \(+s\) (folga); \(\ge\): \(-e\) (excesso)"],
    parts=[{"lab": "(a) folgas", "unit": "", "v": 1, "tol": 0}, {"lab": "(b) excessos", "unit": "", "v": 2, "tol": 0}, {"lab": "(c) total", "unit": "", "v": 6, "tol": 0},
           {"lab": "(d) motivo", "mc": ["As variáveis de excesso entram com −1: a base de folgas daria valores negativos (inviável), então precisa de artificiais (duas fases)", "Porque o problema é de minimização", "Porque há mais variáveis que restrições"], "v": 0}],
    steps=[r"\(x_1 + x_2 + x_3 + s_1 = 6\); \(x_1 + 2x_2 + 4x_3 - e_2 = 12\); \(x_1 - x_2 + x_3 - e_3 = 2\)", r"(a) \(\mathbf{1}\) folga, (b) \(\mathbf{2}\) excessos, (c) \(3 + 3 = \mathbf{6}\) variáveis",
           r"(d) Com \(x = 0\): \(e_2 = -12\), \(e_3 = -2\) < 0. Soma-se artificiais \(a_2, a_3\) e a fase 1 minimiza \(a_2 + a_3\) para achar uma base viável."],
    interp="Max vira min trocando o sinal de f; variável livre vira x⁺ − x⁻. Igualdade e ≥ pedem variável artificial: é aí que entram o método das duas fases (ou o big-M).")

x, z = lp_max([1, 2], [[1, 3], [1, 1]], [8, 4])
add(id="GF1", topic="modelo", title="Solução gráfica (lista 2, item a)",
    text=r"Resolva graficamente \(\max x_1 + 2x_2\) s.a. \(x_1 + 3x_2 \le 8\), \(x_1 + x_2 \le 4\), \(x \ge 0\). Determine (a) \(x_1^*\), (b) \(x_2^*\) e (c) \(z^*\).",
    hint=[r"Vértices: (0, 0), (4, 0), (0, 8/3) e a interseção das duas retas", r"Interseção: subtraia as equações → \(2x_2 = 4\)"],
    parts=[{"lab": "(a) x₁*", "unit": "", "v": x[0]}, {"lab": "(b) x₂*", "unit": "", "v": x[1]}, {"lab": "(c) z*", "unit": "", "v": z}],
    steps=[r"Interseção: \(x_2 = 2\), \(x_1 = 2\)", r"z: (0, 0) → 0; (4, 0) → 4; (0, 2,67) → 5,33; (2, 2) → 6", r"Ótimo em (2, 2): (c) \(z^* = \mathbf{6}\)"],
    interp="Graficamente: desloque a reta x₁ + 2x₂ = z no sentido do gradiente (1, 2) até o último ponto da região. As duas restrições ficam ativas (folgas zero).")

x, z = lp_max([8, 6], [[30, 20], [5, 10]], [300, 110])
add(id="SX1", topic="simplex", title="Simplex tabular: primeira iteração e ótimo",
    text=r"\(\max 8x_1 + 6x_2\) s.a. \(30x_1 + 20x_2 \le 300\), \(5x_1 + 10x_2 \le 110\), \(x \ge 0\) (lista 2, item b). No primeiro quadro (base \(s_1, s_2\)): (a) qual variável entra, (b) qual o menor quociente do teste da razão e (c) qual variável sai? Ao final: (d) \(x_1^*\), (e) \(x_2^*\) e (f) \(z^*\).",
    hint=[r"Entra a variável com o coeficiente mais negativo na linha de z (\(z - 8x_1 - 6x_2 = 0\))", r"Teste da razão: \(\min\{b_i/a_{ij}:\ a_{ij} > 0\}\) na coluna que entra", r"Pare quando nenhum coeficiente da linha z for negativo"],
    parts=[{"lab": "(a) entra", "mc": ["x₁", "x₂", "s₁", "s₂"], "v": 0}, {"lab": "(b) razão mín.", "unit": "", "v": 10}, {"lab": "(c) sai", "mc": ["s₁", "s₂", "x₂"], "v": 0},
           {"lab": "(d) x₁*", "unit": "", "v": x[0]}, {"lab": "(e) x₂*", "unit": "", "v": x[1]}, {"lab": "(f) z*", "unit": "", "v": z}],
    steps=[r"(a) Coeficientes de z: −8 (x₁), −6 (x₂) → entra \(\mathbf{x_1}\)", r"(b) Razões: 300/30 = 10 e 110/5 = 22 → mínimo \(\mathbf{10}\); (c) sai \(\mathbf{s_1}\)",
           r"Pivô 30: \(x_1 = 10 - \tfrac23x_2 - \tfrac1{30}s_1\); linha z: \(z - \tfrac23x_2 + \tfrac4{15}s_1 = 80\) → x₂ ainda negativo, entra x₂",
           r"Razões na coluna de x₂: 10/(2/3) = 15 e 60/(20/3) = 9 → sai \(s_2\)",
           T(r"Ótimo: (d) \(x_1 = \mathbf{@a@}\), (e) \(x_2 = \mathbf{@b@}\), (f) \(z^* = \mathbf{@z@}\)", a=f(x[0], 0), b=f(x[1], 0), z=f(z, 0))],
    interp="Cada pivô anda de um vértice para um vértice vizinho melhor. O teste da razão garante que nenhuma variável básica fica negativa (não sai da região viável).")

items = {'c': ([5, 3, 4], [[2, 1, 1], [3, 1, 2]], [20, 30]), 'd': ([5, 9, 7], [[1, 3, 2], [3, 4, 2], [2, 1, 2]], [10, 12, 8]),
         'f': ([3, 5, 6], [[2, 1, 1], [1, 2, 1], [1, 1, 2], [1, 1, 1]], [4, 4, 4, 3])}
for k, (cc, A, b) in items.items():
    x, z = lp_max(cc, A, b)
    obj = ' + '.join(f"{ci}x_{i+1}" for i, ci in enumerate(cc))
    cons = r',\ '.join(' + '.join(f"{(a if a != 1 else '')}x_{i+1}" for i, a in enumerate(row)) + f" \\le {bi}" for row, bi in zip(A, b))
    add(id=f"SX{ {'c': 2, 'd': 3, 'f': 4}[k]}", topic="simplex", title=f"Simplex com 3 variáveis (lista 2, item {k})",
        text=rf"Resolva pelo Simplex tabular: \(\max {obj}\) s.a. \({cons}\), \(x \ge 0\). Determine \(x_1^*\), \(x_2^*\), \(x_3^*\) e \(z^*\).",
        hint=[r"Forma padrão: uma folga por restrição; base inicial = folgas", r"Entra o mais negativo da linha z; sai pelo teste da razão", r"Confira no fim: substitua x nas restrições e veja quais ficaram ativas"],
        parts=[{"lab": "x₁*", "unit": "", "v": round(x[0], 6)}, {"lab": "x₂*", "unit": "", "v": round(x[1], 6)}, {"lab": "x₃*", "unit": "", "v": round(x[2], 6)}, {"lab": "z*", "unit": "", "v": z}],
        steps=[T(r"Ótimo: \(x^* = (@a@,\ @b@,\ @c@)\), \(z^* = \mathbf{@z@}\)", a=f(x[0], 3), b=f(x[1], 3), c=f(x[2], 3), z=f(z, 3)),
               "Restrições ativas: " + ', '.join(str(i+1) for i, (row, bi) in enumerate(zip(A, b)) if abs(sum(a*xi for a, xi in zip(row, x)) - bi) < 1e-7) + " (folga zero no quadro final)"],
        interp="Na prova, mostre cada quadro: variável que entra, teste da razão, pivô e nova linha z. O valor final confere com o Cplex (como a lista pede).")
for q in P2:
    for p in q['parts']:
        if 'unit' in p and abs(p['v']) < 1e-9: p['v'] = 0; p['tol'] = 0

add(id="SX5", topic="simplex", title="Diagnósticos no quadro do Simplex",
    text=r"No Simplex (maximização), o que significa cada situação? (a) A coluna da variável que entra não tem nenhum coeficiente positivo. (b) No quadro ótimo, uma variável não básica tem coeficiente zero na linha z. (c) A fase 1 termina com valor ótimo maior que zero.",
    hint=[r"Teste da razão sem denominador positivo = nada limita o crescimento", r"Custo reduzido zero = dá para pivotar sem mudar z"],
    parts=[{"lab": "(a)", "mc": ["Problema ilimitado", "Problema inviável", "Solução degenerada"], "v": 0}, {"lab": "(b)", "mc": ["Ótimos múltiplos", "Ilimitado", "Inviável"], "v": 0}, {"lab": "(c)", "mc": ["Problema inviável", "Problema ilimitado", "Ótimo único"], "v": 0}],
    steps=[r"(a) A variável pode crescer sem limite e z cresce junto: \(\mathbf{ilimitado}\)", r"(b) Entrar com ela muda o vértice mas não o valor: \(\mathbf{ótimos\ múltiplos}\) (uma aresta inteira ótima)", r"(c) Não dá para zerar as artificiais: não existe ponto viável → \(\mathbf{inviável}\)"],
    interp="Essas três situações caem muito em prova teórica. Degeneração (razão mínima empatada ou b = 0) é outra: pode haver pivô que não melhora z.")

c0, A0, b0 = [5, 4], [[1, 1], [10, 6]], [5, 45]
xr, zr = lp_max(c0, A0, b0); x1a, z1a = lp_max(c0, A0 + [[1, 0]], b0 + [3])
r2 = linprog([-5, -4], A_ub=A0, b_ub=b0, bounds=[(4, None), (0, None)], method='highs'); z2a = -r2.fun
xi, zi = ip_max(c0, A0, b0)
add(id="BB1", topic="pli", title="Branch-and-bound (exemplo dos slides)",
    text=r"\(\max 5x_1 + 4x_2\) s.a. \(x_1 + x_2 \le 5\), \(10x_1 + 6x_2 \le 45\), \(x_1, x_2 \in \mathbb Z_+\). Determine (a) o valor da relaxação linear e (b) \(x_1\) nela. Ramificando em \(x_1\): (c) z do subproblema \(x_1 \le 3\), (d) z do subproblema \(x_1 \ge 4\) e (e) o ótimo inteiro.",
    hint=[r"Relaxação: resolva o PL ignorando a integralidade (interseção das duas retas)", r"Ramifique na variável fracionária: \(x_1 \le \lfloor x_1 \rfloor\) e \(x_1 \ge \lceil x_1 \rceil\)", r"Poda: se o z do nó (limitante superior) ≤ melhor inteiro já achado"],
    parts=[{"lab": "(a) z relax.", "unit": "", "v": zr}, {"lab": "(b) x₁ relax.", "unit": "", "v": xr[0]}, {"lab": "(c) z (x₁≤3)", "unit": "", "v": z1a}, {"lab": "(d) z (x₁≥4)", "unit": "", "v": z2a}, {"lab": "(e) z inteiro", "unit": "", "v": zi}],
    steps=[T(r"(a), (b) Interseção: \(x = (3{,}75;\ 1{,}25)\), \(z = \mathbf{@z@}\)", z=f(zr, 2)),
           T(r"(c) \(x_1 \le 3\): \(x = (3,\ 2)\), \(z = \mathbf{@a@}\) → já é inteiro: incumbente = 23", a=f(z1a, 0)),
           T(r"(d) \(x_1 \ge 4\): \(x = (4;\ 0{,}83)\), \(z = \mathbf{@b@}\) > 23 → não poda; ramifica \(x_2 \le 0\) (z = 22,5 < 23, poda) e \(x_2 \ge 1\) (inviável)", b=f(z2a, 2)),
           T(r"(e) Ótimo inteiro: \(x = (@x1@,\ @x2@)\), \(z = \mathbf{@z@}\)", x1=xi[0], x2=xi[1], z=zi)],
    interp="A relaxação dá um limitante superior (max): o inteiro nunca passa de 23,75, então z ≤ 23 é o máximo possível com coeficientes inteiros. Arredondar a relaxação (4, 1) daria 24, que é inviável (10·4 + 6 = 46 > 45).")

c1, A1, b1 = [4, 3], [[-8, -3], [-5, -6]], [-24, -30]
r = linprog(c1, A_ub=A1, b_ub=b1, bounds=[(0, None)]*2, method='highs')
best = min((4*a + 3*b, a, b) for a in range(10) for b in range(12) if 8*a + 3*b >= 24 and 5*a + 6*b >= 30)
add(id="BB2", topic="pli", title="PLI de minimização: relaxação e ótimo inteiro",
    text=r"\(\min 4x_1 + 3x_2\) s.a. \(8x_1 + 3x_2 \ge 24\), \(5x_1 + 6x_2 \ge 30\), \(x_1, x_2 \in \mathbb Z_+\) (slides). Determine (a) z da relaxação linear e (b) o ótimo inteiro.",
    hint=[r"Relaxação: interseção de \(8x_1 + 3x_2 = 24\) e \(5x_1 + 6x_2 = 30\)", r"Em minimização a relaxação é limitante inferior", r"Teste candidatos inteiros perto da interseção"],
    parts=[{"lab": "(a) z relax.", "unit": "", "v": r.fun}, {"lab": "(b) z inteiro", "unit": "", "v": best[0]}],
    steps=[T(r"(a) Interseção: \(x = (@a@;\ @b@)\), \(z = \mathbf{@z@}\)", a=f(r.x[0], 3), b=f(r.x[1], 3), z=f(r.fun, 3)),
           T(r"(b) Ótimo inteiro em \((@a@,\ @b@)\): \(z = \mathbf{@z@}\)", a=best[1], b=best[2], z=best[0])],
    interp="Em minimização, o z inteiro é sempre ≥ o da relaxação. A diferença entre os dois é o 'gap' de integralidade que o B&B (ou os cortes) precisam fechar.")

add(id="CG1", topic="pli", title="Corte de Chvátal-Gomory",
    text=r"A partir da restrição \(2x_1 + 4x_2 \le 17\), com \(x_1, x_2 \in \mathbb Z_+\), gere o corte de Chvátal-Gomory multiplicando por \(u = 1/2\). Determine (a) o coeficiente de \(x_2\) no corte e (b) o lado direito do corte. (c) A solução fracionária (0; 4,25) é cortada?",
    hint=[r"Multiplique por \(u \ge 0\): \(x_1 + 2x_2 \le 8{,}5\)", r"Como as variáveis são inteiras e ≥ 0: arredonde os coeficientes para baixo, e depois o lado direito para baixo", r"\(\sum_j\lfloor ua_j\rfloor x_j \le \lfloor ub\rfloor\)"],
    parts=[{"lab": "(a) coef. x₂", "unit": "", "v": 2, "tol": 0}, {"lab": "(b) lado direito", "unit": "", "v": 8, "tol": 0}, {"lab": "(c) cortada?", "mc": ["Sim: 0 + 2·4,25 = 8,5 > 8", "Não"], "v": 0}],
    steps=[r"\(\tfrac12(2x_1 + 4x_2) \le 8{,}5\) → \(x_1 + 2x_2 \le 8{,}5\)", r"Lado esquerdo é inteiro para x inteiro → \(x_1 + \mathbf{2}x_2 \le \mathbf{8}\)", r"(c) Em (0; 4,25): 8,5 > 8 → \(\mathbf{cortada}\), sem cortar nenhum ponto inteiro"],
    interp="Um corte válido elimina parte da região fracionária sem perder pontos inteiros. Nos slides, combinações u₁, u₂ das restrições geram os cortes até o PL dar direto a solução inteira (1, 5).")

def clean(o):
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
    if isinstance(o, list): return [clean(v) for v in o]
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, (np.floating,)): return float(o)
    return o
IMGS = {'GR1': 'gr1', 'KT1': 'kt1', 'KT2': 'kt2', 'MD1': 'md1', 'GF1': 'gf1', 'BB1': 'bb1'}
for q in P1 + P2:
    if q['id'] in IMGS: q['fig'] = {'t': 'img', 'src': 'img/otim/' + IMGS[q['id']] + '.png', 'cap': 'Esboço feito a partir do enunciado (sem a resposta)', 'alt': 'Gráfico da questão ' + q['id']}
P1, P2 = clean(P1), clean(P2)
json.dump(P1, open(os.path.join(here, 'p1.json'), 'w'), ensure_ascii=False)
json.dump(P2, open(os.path.join(here, 'p2.json'), 'w'), ensure_ascii=False)
for q in P1 + P2:
    print(q['id'], [(p['lab'], round(float(p['v']), 4) if 'unit' in p else p['v']) for p in q['parts']])
