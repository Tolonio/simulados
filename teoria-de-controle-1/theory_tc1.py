import json
P1 = [
 {"topic": "modelagem", "title": "Modelagem e função de transferência",
  "intro": "Modelar é escrever a equação diferencial do sistema físico e passá-la para Laplace. A função de transferência (FT) é a razão saída/entrada com condições iniciais nulas.",
  "f": [[r"G(s) = \dfrac{Y(s)}{U(s)}\Big|_{CI = 0}", "Só vale para sistemas lineares e invariantes no tempo."],
        [r"m\ddot x + b\dot x + kx = f \ \Rightarrow\ \dfrac{X}{F} = \dfrac{1}{ms^2 + bs + k}", "Mecânico de translação (Ogata cap. 3)."],
        [r"\dfrac{V_C}{V_i} = \dfrac{1}{LCs^2 + RCs + 1}", "RLC série, saída no capacitor. Impedâncias: R, sL, 1/(sC)."],
        [r"\dfrac{K\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}", "Forma padrão de 2ª ordem: compare coeficientes para achar ωn e ζ."]],
  "interp": ["Polos = raízes do denominador; zeros = raízes do numerador. Os polos definem a resposta livre.", "Ganho estático = G(0): quanto a saída vale em regime para entrada unitária constante."],
  "traps": ["Esquecer de dividir pelo coeficiente de s² antes de comparar com a forma padrão.", "Usar CI não nulas na FT."]},
 {"topic": "blocos", "title": "Diagrama de blocos e realimentação",
  "intro": "Cada bloco multiplica o sinal que entra nele. A realimentação negativa compara a saída medida com a referência.",
  "f": [[r"\text{série: } G_1G_2\quad \text{paralelo: } G_1 \pm G_2", "Regras básicas de redução."],
        [r"\dfrac{Y}{R} = \dfrac{G}{1 + GH}", "Malha fechada com realimentação negativa. Positiva: 1 − GH."],
        [r"1 + G(s)H(s) = 0", "Equação característica: suas raízes são os polos de malha fechada."],
        [r"T = \dfrac{1}{\Delta}\sum P_k\Delta_k", "Regra de Mason para grafos de fluxo de sinal."]],
  "interp": ["A FTMA G·H é o ponto de partida de tudo: estabilidade, erro e LGR saem dela.", "Mover um ponto de soma ou de ramificação exige compensar com o bloco pelo qual ele passou."],
  "traps": ["Esquecer o H no denominador quando o sensor não é unitário.", "Trocar o sinal da realimentação."]},
 {"topic": "estabilidade", "title": "Estabilidade e critério de Routh-Hurwitz",
  "intro": "Um sistema LTI é estável se todos os polos de malha fechada têm parte real negativa. Routh diz quantos polos estão à direita sem calcular as raízes.",
  "f": [[r"\text{estável} \iff \mathrm{Re}(p_i) < 0\ \forall i", "Polo no eixo jω (simples): marginalmente estável (oscila sem crescer)."],
        [r"b_1 = \dfrac{a_{n-1}a_{n-2} - a_na_{n-3}}{a_{n-1}}", "Cada elemento da tabela de Routh vem do 'determinante cruzado' das duas linhas acima."],
        [r"\#\text{polos no SPD} = \#\text{trocas de sinal na 1ª coluna}", "Critério."],
        [r"s^3 + a_2s^2 + a_1s + a_0:\ \text{estável} \iff a_i > 0,\ a_2a_1 > a_0", "Atalho para 3ª ordem."]],
  "interp": ["Linha inteira de zeros: há raízes simétricas (ex.: ±jω). Use o polinômio auxiliar da linha de cima e sua derivada.", "Faixa de K: imponha 1ª coluna positiva; o K que zera a linha s¹ é o K crítico."],
  "traps": ["Achar que coeficientes positivos bastam (só para 1ª e 2ª ordem).", "Esquecer que zero na 1ª coluna se trata com ε."]},
 {"topic": "resposta", "title": "Resposta transitória: 1ª e 2ª ordem",
  "intro": "A resposta ao degrau é o 'raio-X' do sistema. Em 2ª ordem, ζ diz o formato (quanto oscila) e ωn a escala de tempo.",
  "f": [[r"\dfrac{K}{\tau s + 1}:\ y(t) = K(1 - e^{-t/\tau}),\ t_s = 4\tau", "1ª ordem: 63,2% em t = τ."],
        [r"s = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2} = -\sigma \pm j\omega_d", "Polos de 2ª ordem; ζ = cos θ (θ medido do semieixo real negativo)."],
        [r"M_p = e^{-\zeta\pi/\sqrt{1-\zeta^2}}", "Sobre-elevação (só depende de ζ)."],
        [r"t_p = \dfrac{\pi}{\omega_d},\ t_s = \dfrac{4}{\zeta\omega_n},\ t_r = \dfrac{\pi - \beta}{\omega_d}", "Tempos de pico, de acomodação (2%) e de subida; β = arccos ζ."],
        [r"\zeta = \dfrac{-\ln M_p}{\sqrt{\pi^2 + \ln^2M_p}}", "Inversa: de M_p para ζ."]],
  "interp": ["Polos dominantes: os mais próximos do eixo jω mandam no transitório.", "Zero perto dos polos dominantes aumenta a sobre-elevação; polo extra deixa mais lento."],
  "traps": ["Usar t_s = 4/σ com o critério de 5% (aí é 3/σ).", "Trocar ωn por ωd em t_p."]},
 {"topic": "erro", "title": "Erro em regime permanente",
  "intro": "Depois que o transitório passa, sobra (ou não) uma diferença entre referência e saída. Ela depende do tipo do sistema e da entrada.",
  "f": [[r"e(\infty) = \lim_{s\to0} s\,\dfrac{R(s)}{1 + G(s)}", "Teorema do valor final (só se a malha fechada for estável)."],
        [r"K_p = \lim G,\ K_v = \lim sG,\ K_a = \lim s^2G", "Constantes de erro estático."],
        [r"e_{degrau} = \dfrac{1}{1+K_p},\ e_{rampa} = \dfrac{1}{K_v},\ e_{parábola} = \dfrac{1}{K_a}", "Para entradas unitárias."],
        [r"\text{tipo} = \#\text{polos de } GH \text{ em } s = 0", "Tipo 0: erro finito ao degrau; tipo 1: zero ao degrau, finito à rampa."]],
  "interp": ["Cada integrador na malha 'lembra' o erro passado e só para quando ele zera.", "Erro e estabilidade brigam: ganho alto reduz erro mas aproxima da instabilidade."],
  "traps": ["Aplicar valor final em sistema instável.", "Calcular K_v com a FTMF em vez da FTMA."]}]

KS = {"topic": "ks", "title": "Resumão: todos os K (o que é cada um)",
  "intro": "Na P2 aparecem vários K com nomes parecidos. Antes de calcular, pergunte: este K é <b>ganho de alguém</b> (planta, compensador, PID) ou é uma <b>constante de erro</b> (K_p, K_v, K_a, que se calcula com s → 0)? Quando aparece um produto como K·z ou K·K_c, é porque dois ganhos se multiplicaram na mesma malha.",
  "f": [[r"G(s) = K\,\dfrac{N(s)}{D(s)}", "<b>K (da planta ou do LGR)</b>: o ganho que varia de 0 a ∞ quando você desenha o LGR. Sai da condição de módulo: K = Π dist. aos polos / Π dist. aos zeros."],
        [r"G_c(s) = K_c\,\dfrac{s+z}{s+p}", "<b>K_c</b>: ganho do compensador (avanço ou atraso). z e p são as posições do zero e do polo (ficam em −z e −p)."],
        [r"|K_c\,G_c'(s_d)\,G(s_d)| = 1", "Ganho da malha = produto de todos os ganhos em série. Se a planta já tem número (ex.: G = 4/[s(s+2)]), o módulo dá o produto 4K_c, e você divide: no CP1, 4K_c = 16 ⇒ K_c = 4."],
        [r"\begin{gathered}K_p = \lim_{s\to0}G_cG\\ K_v = \lim_{s\to0}s\,G_cG\\ K_a = \lim_{s\to0}s^2G_cG\end{gathered}", "<b>Constantes de erro</b> (não são ganhos de controlador!): erro ao degrau 1/(1+K_p), à rampa 1/K_v, à parábola 1/K_a. Use a FTMA inteira, com o compensador."],
        [r"K_p^{novo} = K\cdot\dfrac{z}{p}\cdot K_p^{planta}", "Por isso aparece K·z: no Ex. 12, G_cG = K(s+z)/[(s+p)(s+2)(s+3)] ⇒ K_p = Kz/(6p) = 9 ⇒ <b>Kz = 54p</b>. O atraso multiplica a constante de erro por z/p = β."],
        [r"G_c = K_p + \dfrac{K_i}{s} + K_d\,s", "<b>PID paralelo</b>: K_p ganho proporcional, K_i ganho integral, K_d ganho derivativo. Atenção: este K_p é outro K_p (mesmo símbolo da constante de erro)."],
        [r"\begin{gathered}G_c = K_p\left(1 + \dfrac{1}{T_is} + T_ds\right)\\ K_i = \dfrac{K_p}{T_i},\quad K_d = K_pT_d\end{gathered}", "<b>PID padrão (Ogata, Ziegler-Nichols)</b>: T_i tempo integral, T_d tempo derivativo. Para passar para a forma paralela, multiplique por K_p."],
        [r"\begin{gathered}G_c = \dfrac{K(s+z_1)(s+z_2)}{s}\\ K_d = K,\ K_p = K(z_1+z_2),\ K_i = K\,z_1z_2\end{gathered}", "<b>PID na forma de polos e zeros</b> (a do LGR). Daí saem os produtos K·z: expanda o numerador e compare: K s² + K(z₁+z₂)s + Kz₁z₂, dividido por s."],
        [r"\begin{gathered}\text{PI: } \dfrac{K(s+z)}{s} \Rightarrow K_p = K,\ K_i = Kz\\ \text{PD: } K(s+z) \Rightarrow K_d = K,\ K_p = Kz\end{gathered}", "Mesma ideia para PI e PD: o zero fica em −K_i/K_p (PI) ou em −K_p/K_d (PD)."],
        [r"s(s^2+5s+6) + K_ds^2 + K_ps + K_i = 0", "Na equação característica cada K vira coeficiente de uma potência de s: K_d soma no s², K_p no s¹, K_i é o termo independente. É assim que você comparou coeficientes no Ex. 12."],
        [r"\begin{gathered}K_p = 0{,}6K_{cr}\\ T_i = 0{,}5P_{cr},\ T_d = 0{,}125P_{cr}\end{gathered}", "<b>K_cr</b>: ganho P que deixa a malha no limite (oscilação sustentada), sai do Routh. Z-N usa K_cr e P_cr para dar K_p, T_i, T_d."],
        [r"\begin{gathered}G_c = K_c\,\alpha\dfrac{Ts+1}{\alpha Ts+1}\\ = K_c\dfrac{s+1/T}{s+1/(\alpha T)}\end{gathered}", "Avanço na forma do Ogata: α < 1 (atraso: β > 1). As duas formas são a mesma coisa; muda só onde o ganho fica escrito."]],
  "interp": ["Como identificar: se a conta tem s → 0, é constante de erro (K_p, K_v, K_a). Se o K multiplica a função do controlador, é ganho (K, K_c, K_p/K_i/K_d do PID).",
             "Produto K·z, K·K_c, K·z₁z₂: é ganho vezes posição de zero (ou ganho vezes ganho). Não separe: muitas vezes a equação só determina o produto, e o outro valor sai de outra equação.",
             "Quantas incógnitas × quantas equações: no PID por comparação de coeficientes são 4 incógnitas (K_p, K_i, K_d e o 3º polo a) para 3 equações. Você escolhe uma livremente."],
  "traps": ["Usar o K_p do PID na fórmula do erro 1/(1+K_p): são coisas diferentes.",
            "Esquecer o ganho que já vem na planta (o 4 de 4/[s(s+2)], o 1,06 do CP2) ao aplicar a condição de módulo ou ao calcular K_v.",
            "Na forma padrão do PID, K_i = K_p/T_i (dividir), não K_p·T_i.",
            "Calcular K_p ou K_v só com G, sem o compensador."]}
KS_WHY = ["Todo ganho em série se multiplica: se o compensador tem K_c e a planta tem K, a malha enxerga só o produto K_cK. É por isso que a condição de módulo devolve um produto e você precisa dividir pelo ganho que já estava na planta.",
          "Os K do PID são só os coeficientes do numerador do controlador. Escrevendo \\(G_c = (K_ds^2 + K_ps + K_i)/s\\), as raízes do numerador são os zeros do PID. Se você escreve o mesmo numerador fatorado, \\(K(s+z_1)(s+z_2)\\), e expande, os coeficientes ficam K, K(z₁+z₂) e Kz₁z₂. Daí vêm os produtos K·z e K·z₁z₂ que aparecem nas contas.",
          "Já K_p, K_v e K_a (constantes de erro) olham só para s → 0, ou seja, para o ganho em baixa frequência da malha inteira. Elas dizem quanto erro sobra em regime, não descrevem o controlador. O nome K_p repetido é coincidência histórica: 'p' de posição (erro) e 'p' de proporcional (PID)."]

P2 = [KS,
 {"topic": "lgr", "title": "Lugar geométrico das raízes (LGR)",
  "intro": "O LGR mostra por onde andam os polos de malha fechada quando o ganho K vai de 0 a ∞. Começa nos polos de malha aberta e termina nos zeros (ou no infinito).",
  "f": [[r"\angle G(s)H(s) = \pm180°(2k+1)", "Condição de ângulo: define a curva."],
        [r"K = \dfrac{\prod|s - p_i|}{\prod|s - z_j|}", "Condição de módulo: define o K em cada ponto."],
        [r"\sigma_a = \dfrac{\sum p - \sum z}{n - m},\ \theta_a = \dfrac{\pm180°(2k+1)}{n-m}", "Assíntotas (n − m ramos vão ao infinito)."],
        [r"\dfrac{dK}{ds} = 0", "Pontos de saída/chegada no eixo real."],
        [r"\theta_{part} = 180° - \sum\angle_{polos} + \sum\angle_{zeros}", "Ângulo de partida de um polo complexo."]],
  "interp": ["Eixo real: pertence ao LGR à esquerda de um número ímpar de polos+zeros reais.", "Cruzamento com jω: Routh (K crítico e ω)."],
  "traps": ["Esquecer que o LGR é simétrico em relação ao eixo real.", "Medir ângulos no sentido errado (sempre a partir do eixo real positivo, anti-horário)."]},
 {"topic": "compensadores", "title": "Compensadores de avanço e atraso",
  "intro": "Quando só o ganho não resolve, muda-se a geometria do LGR com um par polo-zero. Avanço cuida do transitório; atraso cuida do erro.",
  "f": [[r"G_c = K_c\dfrac{s+z}{s+p},\ z < p", "Avanço: o zero vem antes (mais perto da origem) e dá ângulo positivo."],
        [r"\phi = -180° - \angle G(s_d)", "Deficiência angular que o avanço precisa fornecer em s_d."],
        [r"\phi = \theta_z - \theta_p", "Ângulo líquido do compensador no ponto desejado."],
        [r"G_c = \dfrac{s + z_c}{s + p_c},\ z_c/p_c = \beta > 1", "Atraso perto da origem: multiplica K_v (ou K_p) por ≈ β."],
        [r"|G_c(s_d)G(s_d)| = 1", "Condição de módulo para achar K_c."]],
  "interp": ["Roteiro do avanço: especificação → s_d → deficiência → escolhe zero → calcula polo → módulo → confere.", "Atraso: escolha z_c bem pequeno (≈ 1/10 da parte real dominante) para não mexer no LGR."],
  "traps": ["Avanço não melhora erro (pode até piorar por reduzir o ganho estático).", "Cancelar polo instável com zero."]},
 {"topic": "pid", "title": "Controladores PID e Ziegler-Nichols",
  "intro": "O PID combina três reações ao erro: proporcional (presente), integral (passado) e derivativa (tendência).",
  "f": [[r"G_c = K_p\left(1 + \dfrac{1}{T_is} + T_ds\right) = K_p + \dfrac{K_i}{s} + K_ds", "Formas padrão e paralela."],
        [r"\text{PD: } K(s+z)\quad \text{PI: } K\dfrac{s+z}{s}", "PD = zero (≈ avanço); PI = polo na origem + zero (≈ atraso)."],
        [r"K_p = 1{,}2\dfrac{T}{L},\ T_i = 2L,\ T_d = 0{,}5L", "Z-N 1º método (curva de reação em S)."],
        [r"K_p = 0{,}6K_{cr},\ T_i = 0{,}5P_{cr},\ T_d = 0{,}125P_{cr}", "Z-N 2º método (ganho crítico)."]],
  "interp": ["I sobe o tipo (erro zero ao degrau), D amortece, P anda sobre o LGR.", "Z-N é ponto de partida: costuma dar ~25% de sobre-elevação."],
  "traps": ["Derivativo puro amplifica ruído; na prática filtra-se com um polo.", "Integrador acumula durante saturação (wind-up)."]}]

WHY1 = {
 "modelagem": ["A ideia central é que a transformada de Laplace troca derivada por multiplicação: \\(\\mathcal L\\{\\dot x\\} = sX(s)\\) com condição inicial nula. Assim uma EDO vira uma equação algébrica e a razão saída/entrada fica um polinômio sobre outro polinômio.",
               "Por que ωn e ζ? Ao dividir \\(ms^2 + bs + k\\) por m, aparecem k/m (o quadrado da frequência em que o sistema oscilaria sem amortecimento) e b/m (a taxa com que a energia é dissipada). ζ é a razão entre o amortecimento existente e o necessário para não oscilar: \\(b_{crítico} = 2\\sqrt{km}\\).",
               "A analogia elétrica-mecânica (L ↔ m, R ↔ b, 1/C ↔ k) vem do fato de que as duas EDOs têm a mesma forma: energia cinética (massa/indutor), potencial (mola/capacitor) e dissipada (amortecedor/resistor)."],
 "blocos": ["A fórmula G/(1+GH) sai de duas equações: Y = G·E e E = R − H·Y. Substituindo E, fica Y = GR − GHY, logo Y(1 + GH) = GR.",
            "O termo GH no denominador é o 'ganho de ida e volta': quando ele é grande, Y/R ≈ 1/H, ou seja, a saída passa a depender quase só do sensor e não da planta. É por isso que a realimentação torna o sistema insensível a variações da planta.",
            "Os polos de malha fechada são as raízes de 1 + GH = 0, não os polos de G. A realimentação move os polos, e é isso que permite estabilizar ou acelerar um sistema."],
 "estabilidade": ["A resposta natural de um sistema é uma soma de termos \\(e^{p_it}\\). Se algum polo tem parte real positiva, aquele termo cresce sem limite, não importa o tamanho do coeficiente. Por isso estabilidade é uma questão só dos polos.",
                  "Routh funciona porque ele reconstrói, sem resolver, quantas raízes estão de cada lado do eixo imaginário. Cada troca de sinal na primeira coluna corresponde a uma raiz que 'passou' para a direita.",
                  "No K crítico, uma linha inteira zera: é o momento exato em que um par de polos está sobre o eixo jω. O polinômio auxiliar dá a frequência dessa oscilação sustentada, que é a mesma usada no 2º método de Ziegler-Nichols."],
 "resposta": ["Os polos \\(-\\sigma \\pm j\\omega_d\\) geram \\(e^{-\\sigma t}\\sin(\\omega_dt)\\): σ controla o quão rápido a oscilação morre (por isso \\(t_s = 4/\\sigma\\), pois \\(e^{-4} \\approx 2\\%\\)) e \\(\\omega_d\\) controla quantas vezes ela oscila (por isso \\(t_p = \\pi/\\omega_d\\), meio período).",
               "A sobre-elevação depende só da razão σ/ωd, ou seja, do ângulo dos polos. Por isso no plano s as linhas de ζ constante são retas saindo da origem: qualquer ponto nessa reta tem o mesmo M_p.",
               "Polos dominantes: um polo muito à esquerda gera um termo que some quase instantaneamente, então quem ainda está 'vivo' depois são os polos lentos, perto do eixo jω."],
 "erro": ["O teorema do valor final \\(\\lim_{t\\to\\infty}e(t) = \\lim_{s\\to0}sE(s)\\) transforma uma pergunta sobre o futuro distante em uma conta em s = 0, ou seja, só importa o comportamento de baixa frequência da FTMA.",
          "Por que o integrador zera o erro? Se sobrasse erro constante, a saída do integrador cresceria para sempre e o sistema não estaria em regime. A única forma de chegar ao repouso é com erro zero. Cada integrador extra repete o argumento para uma entrada de grau maior (rampa, parábola).",
          "\\(K_p, K_v, K_a\\) medem o 'ganho de baixa frequência' que a malha tem contra cada tipo de entrada: quanto maior, menor o erro."]}
WHY2 = {
 "ks": KS_WHY,
 "lgr": ["Todo ponto s que seja polo de malha fechada satisfaz \\(KG(s)H(s) = -1\\). Um número complexo igual a −1 tem módulo 1 e ângulo 180°. Como K é real e positivo, só o ângulo restringe onde s pode estar (a curva), e o módulo diz qual K leva até lá.",
         "O ângulo de G(s) num ponto é a soma dos ângulos dos vetores que vão dos zeros até s menos a soma dos que vão dos polos até s. Por isso o LGR é um problema de geometria: régua e transferidor bastam.",
         "Quando K → ∞, para KG = −1 é preciso G → 0, o que acontece nos zeros ou no infinito. Os ramos que vão ao infinito seguem as assíntotas, que de longe enxergam todos os polos e zeros 'concentrados' no centroide σa."],
 "compensadores": ["Se o ponto desejado s_d não está no LGR, a soma de ângulos ali não dá 180°. A diferença é a deficiência angular. Um zero contribui com ângulo positivo e um polo com negativo; no avanço o zero fica mais perto de s_d e 'ganha' a disputa, somando o ângulo que falta.",
                   "O atraso funciona pelo efeito oposto: polo e zero tão próximos entre si (e da origem) que, vistos de s_d, contribuem quase o mesmo ângulo e se anulam. O LGR quase não muda. Mas em s = 0 a razão z/p = β multiplica o ganho estático, e o erro em regime cai β vezes.",
                   "Fisicamente, avanço de fase vem de redes com capacitor em paralelo com o resistor de entrada: o capacitor deixa passar mais as altas frequências e adianta a fase, como a parte D do PID."],
 "pid": ["A parte integral é um polo na origem (tipo +1); a derivativa é um zero (ângulo positivo). Um PID é, no LGR, um polo em 0 mais dois zeros que você posiciona: os zeros moldam o transitório e o polo zera o erro.",
         "Ziegler-Nichols foi obtido empiricamente: eles mediram muitos processos industriais e acharam regras que davam uma razão de decaimento de 1/4 entre picos sucessivos. Por isso a resposta típica tem ~25% de sobre-elevação.",
         "No método do ganho crítico, \\(K_{cr}\\) e \\(P_{cr}\\) dizem 'quanto ganho cabe' e 'qual a escala de tempo' do processo; as regras só distribuem esse ganho entre P, I e D com margem de segurança."]}

# ---------- acréscimos da P2: calculadora, roteiro com gráficos, K aprofundados ----------
import sys as _sys, os as _os, math as _m
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'shared'))
from plots import Plane as _Plane, fig as _fig, RED as _RED, BLUE as _BLUE

_p = _Plane((-3, 1), (-0.6, 4), title="Pol(Δx; Δy) = (r; θ)")
_sd = complex(-2, 2 * _m.sqrt(3))
_p.line(0, complex(-2, 0), color="#d9822b", w=2.4); _p.line(complex(-2, 0), _sd, color="#1d7a4a", w=2.4)
_p.vector(0, _sd, color=_BLUE, label="r = 4", lab_dx=6, arc_r=22)
_p.text(complex(-1, -0.35), "Δx = −2", color="#d9822b", weight=700); _p.text(complex(-2.5, 1.7), "Δy = 3,46", color="#1d7a4a", weight=700)
_p.text(complex(0.45, 0.5), "θ = 120°", color=_BLUE, weight=700)
_p.point(_sd, "s_d", dx=8); _p.pole(0)
POLFIG = _fig(_p.svg(), "Do polo em 0 até s_d = −2 + j3,46: Δx = −2, Δy = 3,46. Pol(−2; 3,46) devolve r = 4 (a distância, para a condição de módulo) e θ = 120° (o ângulo, para a condição de ângulo), já no quadrante certo.")

_q = _Plane((-3, 0.8), (-0.6, 4), title="O triângulo do polo desejado")
_q.line(0, complex(-2, 0), color="#d9822b", w=2.6); _q.line(complex(-2, 0), _sd, color="#1d7a4a", w=2.6); _q.line(0, _sd, color=_BLUE, w=2.6)
_q.text(complex(-1, -0.35), "σ = ζωn", color="#d9822b", weight=700); _q.text(complex(-2.55, 1.7), "ωd", color="#1d7a4a", weight=700)
_q.text(complex(-0.65, 2.2), "ωn", color=_BLUE, weight=700); _q.text(complex(-0.55, 0.35), "θ", color=_BLUE, weight=700)
_q.point(_sd, "s_d = −σ + jωd", dx=8)
TRIFIG = _fig(_q.svg(), "cos θ = σ/ωn = ζ; sen θ = ωd/ωn = √(1−ζ²); tan θ = ωd/σ. θ é medido a partir do semieixo real negativo.")


_r = _Plane((-3.2, 3.2), (-0.8, 3.8), title="Mesma razão y/x, setas diferentes")
_r.vector(0, complex(2, 3), color="#1d7a4a", label="(2; 3)", lab_dx=4, lab_at=1.0, arc_r=18)
_r.vector(0, complex(-2, 3), color=_RED, label="(−2; 3)", lab_dx=-70, lab_at=1.0, arc_r=30)
_r.text(complex(1.6, 0.6), "Pol: 56,3°", color="#1d7a4a", weight=700)
_r.text(complex(-1.7, 0.55), "Pol: 123,7°", color=_RED, weight=700)
_r.text(complex(0, -0.55), "arctan(3/2) = 56,3° · arctan(3/−2) = −56,3° ✗", size=11)
QUADFIG = _fig(_r.svg(), "As duas setas têm |y/x| = 1,5. O arctan só vê a razão e dá −56,3° para a seta vermelha, que na verdade aponta para cima e para a esquerda (123,7°). O Pol olha o sinal de x e de y separados e acerta.")

_g = _Plane((-3.4, 3.4), (-3.2, 3.2), title="Os 4 quadrantes: onde a seta aponta → faixa do θ")
for _x, _y, _c, _lab in ((1.8, 1.9, "#1d7a4a", "1º: 0° a 90°"), (-1.8, 1.9, _RED, "2º: 90° a 180°"), (-1.8, -1.9, "#8a5cc2", "3º: −90° a −180°"), (1.8, -1.9, "#d9822b", "4º: 0° a −90°")):
    _g.vector(0, complex(_x, _y), color=_c, arc=False)
    _g.text(complex(_x, _y + (0.45 if _y > 0 else -0.6)), _lab, color=_c, weight=700, size=12)
_g.text(complex(1.6, 0.35), "Δx > 0, Δy > 0", color="#1d7a4a", size=11); _g.text(complex(-1.6, 0.35), "Δx < 0, Δy > 0", color=_RED, size=11)
_g.text(complex(-1.6, -0.55), "Δx < 0, Δy < 0", color="#8a5cc2", size=11); _g.text(complex(1.6, -0.55), "Δx > 0, Δy < 0", color="#d9822b", size=11)
QUADS = _fig(_g.svg(), "O θ do Pol é medido a partir do semieixo real positivo (direita), girando no sentido anti-horário. Seta para cima e para a direita: 1º quadrante. Para cima e para a esquerda: 2º. Para baixo dá ângulo negativo (3º e 4º).")

_h = _Plane((-4.5, 1.2), (-0.8, 4), title="No LGR: polo à esquerda (1º) × à direita (2º) de s_d")
_sdq = complex(-2, 2 * _m.sqrt(3))
_h.vector(complex(-4, 0), _sdq, color="#1d7a4a", arc_r=20)
_h.text(complex(-4.3, 2.3), "1º quadrante: 60°", color="#1d7a4a", anchor="start", weight=700)
_h.vector(0, _sdq, color=_RED, label="2º quadrante: 120°", lab_dx=8, lab_at=0.45, arc_r=20)
_h.vector(complex(-2, 0), _sdq, color=_BLUE, label="90°", lab_dx=-2, lab_at=0.3, arc_r=14)
_h.point(_sdq, "s_d", dx=8); _h.pole(complex(-4, 0)); _h.pole(0); _h.pole(complex(-2, 0))
QLGR = _fig(_h.svg(), "Polo em −4 (à esquerda de s_d): a seta vai para a direita e para cima, 1º quadrante, 60°. Polo em 0 (à direita): a seta vai para a esquerda, 2º quadrante, 120°. Polo bem embaixo (−2): 90° exatos.")

CALC = {"topic": "calc", "title": "Calculadora: Pol e Rec (o atalho para ângulos e distâncias)",
  "intro": "Pense em cada polo e zero ligado ao ponto s_d por uma <b>seta</b>. Para saber se s_d está no LGR e qual K leva até lá, você precisa de duas coisas de cada seta: o <b>tamanho</b> dela (r) e a <b>direção</b> para onde ela aponta (θ, medido a partir do eixo real positivo, no sentido anti-horário). Pol(Δx; Δy) faz exatamente isso: você diz quanto a seta anda na horizontal (Δx) e na vertical (Δy), e ele devolve tamanho e direção. É como trocar 'ande 2 casas para a esquerda e 3 para cima' por 'ande 3,6 casas na direção de 123,7°'. Rec faz o caminho contrário.",
  "f": [[r"\begin{gathered}\text{Pol}(x;\,y) \Rightarrow r = \sqrt{x^2 + y^2}\\ \theta = \operatorname{atan2}(y,\,x)\in(-180°,\,180°]\end{gathered}", "O θ do Pol considera os sinais de x e y, então cai no quadrante certo. O arctan(y/x) sozinho só devolve entre −90° e 90°."],
        [r"\text{Rec}(r;\,\theta) \Rightarrow x = r\cos\theta,\quad y = r\sin\theta", "Volta de polar para retangular."],
        [r"\begin{gathered}s_d - p = \Delta x + j\Delta y\\ \Delta x = \operatorname{Re}(s_d) - \operatorname{Re}(p)\\ \Delta y = \operatorname{Im}(s_d) - \operatorname{Im}(p)\end{gathered}", "Δ = ponto desejado MENOS polo (ou zero). O vetor sai do polo e chega em s_d."],
        [r"\angle G(s_d) = \sum \theta_{zeros} - \sum \theta_{polos}", "Some os θ que o Pol deu para os zeros e subtraia os dos polos."],
        [r"|G(s_d)| = \dfrac{\prod r_{zeros}}{\prod r_{polos}} \Rightarrow K = \dfrac{\prod r_{polos}}{\prod r_{zeros}}", "Os r do Pol são as distâncias: é a condição de módulo pronta."],
        [r"s_d = \text{Rec}(\omega_n;\ 180° - \arccos\zeta)", "Atalho: das especificações (ζ, ωn) direto para −σ + jωd."]],
  "steps": ["Coloque a calculadora em graus (Deg). Em radianos o θ sai em rad.",
            "Para cada polo e zero, calcule Δx = Re(s_d) − Re(polo) e Δy = Im(s_d) − Im(polo).",
            "Digite Pol(Δx, Δy) e =. Na maioria das Casio científicas (fx-82/fx-991) o Pol fica em SHIFT + a tecla de soma e o Rec em SHIFT + a tecla de subtração; a vírgula entre os dois números é SHIFT + ). O visor mostra r e θ.",
            "Nas Casio, r e θ também ficam guardados nas memórias X e Y (RCL X, RCL Y): dá para somar ângulos sem redigitar.",
            "Anote r e θ numa tabela (polo/zero, Δx, Δy, r, θ). Ângulo: Σθ dos zeros − Σθ dos polos. Módulo: produto dos r.",
            "Exemplo (CP1): polo 0 → Pol(−2; 3,464) = (4; 120°). Polo −2 → Pol(0; 3,464) = (3,464; 90°). ∠G = −210°.",
            "<b>Quadrantes, como ler o θ:</b> olhe só os sinais de Δx e Δy. <b>1º quadrante</b> (Δx > 0, Δy > 0): θ entre 0° e 90°. No LGR é o polo ou zero que está <b>à esquerda e abaixo</b> de s_d. Aqui o arctan(Δy/Δx) comum já dá certo.",
            "<b>2º quadrante</b> (Δx < 0, Δy > 0): θ entre 90° e 180°. É o polo ou zero que está <b>à direita</b> de s_d, como a origem. O arctan comum erra (dá negativo); o certo é θ = 180° − arctan(|Δy/Δx|), e o Pol já faz isso. Ex.: Pol(−2; 3,464) = 120° = 180° − 60°.",
            "<b>Δx = 0</b>: o polo está bem embaixo de s_d, θ = 90°. <b>Δy = 0</b> com Δx > 0: θ = 0° (um polo real à esquerda, visto de um ponto do eixo real).",
            "<b>3º e 4º quadrantes</b> (Δy < 0): a seta aponta para baixo, θ negativo (4º: 0° a −90°, seta para a direita; 3º: −90° a −180°, seta para a esquerda). Só aparecem quando o polo ou zero está <b>acima</b> de s_d, por exemplo no ângulo de partida, medindo do polo de cima até o de baixo. Somar 360° não muda nada: −90° e 270° são a mesma direção.",
            "<b>Como interpretar no LGR:</b> cada polo à direita de s_d (2º quadrante) tira MAIS de 90°; cada polo à esquerda (1º) tira MENOS de 90°. Por isso polos perto da origem 'gastam' muito ângulo, e é aí que entra o zero do avanço ou do PD: um zero à esquerda (1º quadrante) devolve ângulo positivo. Para s_d estar no LGR, a conta tem que fechar em ±180°."],
  "figs": [POLFIG, QUADS, QLGR, QUADFIG],
  "interp": ["Por que Pol é natural aqui: um número complexo s − p pode ser escrito como r·e^{jθ}. Multiplicar complexos multiplica os r e SOMA os θ; dividir divide os r e SUBTRAI os θ. Por isso o ângulo de G é soma de ângulos e o módulo é produto de distâncias.",
             "Δx negativo (polo à direita do ponto, como a origem) dá θ maior que 90°: é o caso em que o arctan da calculadora erra e o Pol acerta."],
  "traps": ["Inverter o vetor (polo − s_d em vez de s_d − polo): o ângulo sai 180° errado.", "Esquecer o modo Deg.", "Em polo complexo, o Δy é Im(s_d) − Im(polo), não só Im(s_d)."]}

ROTEIRO = {"topic": "roteiro", "title": "Passo a passo: projeto pelo LGR (com os gráficos)",
  "intro": "O roteiro que serve para controlador P, PD, avanço e para conferir atraso e PID. Cada passo diz o que é cada variável e para que ela serve. Os gráficos de cada questão (aba Praticar → conferir) mostram os mesmos passos desenhados.",
  "f": [[r"s_d = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2} = -\sigma \pm j\omega_d", "Polo desejado. σ define a velocidade (t_s = 4/σ); ωd a oscilação (t_p = π/ωd)."],
        [r"\zeta = \dfrac{-\ln M_p}{\sqrt{\pi^2 + \ln^2 M_p}},\quad \sigma = \dfrac{4}{t_s}", "Das especificações para ζ e σ."],
        [r"\cos\theta = \zeta,\quad \tan\theta = \dfrac{\omega_d}{\sigma}", "O cosseno e a tangente do triângulo do polo (figura)."],
        [r"\phi = -180° - \angle G(s_d)", "Deficiência angular: o que falta para s_d estar no LGR. φ > 0: avanço/PD. φ < 0: atraso/PI."],
        [r"\theta_z - \theta_p = \phi,\qquad p = \sigma + \dfrac{\omega_d}{\tan\theta_p}", "O compensador fornece φ; a tangente dá a posição do polo (ou do zero)."],
        [r"K_c = \dfrac{\prod |s_d - p_i|}{\prod |s_d - z_j|}", "Condição de módulo com todos os polos e zeros, os do compensador incluídos (e dividido pelo ganho que já estava na planta)."]],
  "steps": ["<b>Especificações → s_d.</b> Mp dá ζ; t_s dá σ = ζωn. Então ωn = σ/ζ e ωd = ωn√(1−ζ²). Escreva também o polinômio desejado s² + 2ζωn s + ωn².",
            "<b>Desenhe</b> os polos (x) e zeros (o) da planta e marque s_d. Só olhando já dá para prever: s_d à esquerda do LGR pede avanço; à direita, atraso.",
            "<b>Ângulos da planta em s_d</b>: Pol(Δx; Δy) de cada polo e zero. ∠G(s_d) = Σθz − Σθp.",
            "<b>Deficiência</b>: φ = −180° − ∠G(s_d). Se φ ≈ 0, só ganho (controle P) resolve.",
            "<b>Posicione</b> o zero (cancelar um polo estável da planta é o mais rápido; senão, fique abaixo de s_d). Calcule θp = θz − φ e p = σ + ωd/tan θp. No PD só existe zero: θz = φ e z = σ + ωd/tan φ.",
            "<b>Ganho</b>: produto das distâncias (os r do Pol) aos polos dividido pelo das distâncias aos zeros, contando os do compensador.",
            "<b>Confira</b>: a equação característica com o K achado tem raízes em s_d? O erro (K_p, K_v) atende? Os outros polos estão bem mais à esquerda (3 a 5 vezes σ) ou quase cancelados por um zero?",
            "<b>Alternativa por coeficientes</b> (Ex. 12 do Moodle): escreva a característica com as incógnitas e iguale a (s² + 2ζωn s + ωn²)(s + a). Não usa ângulo, só álgebra."],
  "figs": [TRIFIG],
  "interp": ["Se pedirem transitório E erro, faça avanço primeiro (posiciona s_d) e depois atraso (multiplica K_p ou K_v sem mexer em s_d).", "No PID por coeficientes sobram 4 incógnitas (K_p, K_i, K_d, a) para 3 equações: você escolhe uma (por exemplo K_d = 0, que vira PI)."],
  "traps": ["Usar a tangente com o ângulo medido do lado errado: θ do triângulo é a partir do semieixo real NEGATIVO; θp e θz dos vetores, a partir do eixo real POSITIVO.", "Esquecer o ganho que já vem na planta na condição de módulo.", "Cancelar polo instável com zero."]}

KS["title"] = "Os K: o que é cada um e de onde vem"
KS["steps"] = ["<b>K da planta (ou do LGR).</b> Vem da equação característica 1 + KG(s) = 0. Ela pede KG(s) = −1, um número de módulo 1 e ângulo 180°. O ângulo decide por onde o LGR passa; o módulo diz qual K leva o polo até aquele ponto: K = 1/|G(s_d)| = (produto das distâncias aos polos)/(produto das distâncias aos zeros). Fisicamente é o ganho de um amplificador na frente da planta.",
  "<b>K_c (do compensador).</b> Ao pôr um zero e um polo você muda o ângulo E o módulo em s_d. O K_c é o que devolve |K_c·G_c'·G| = 1 depois da mudança. Se a planta já tem ganho (o 4 de 4/[s(s+2)]), o módulo dá o produto 4·K_c.",
  "<b>Constantes de erro K_p, K_v, K_a.</b> Saem do teorema do valor final no erro E(s) = R(s)/(1 + G(s)): e(∞) = lim s→0 de sE(s). Degrau (R = 1/s): e = 1/(1 + G(0)), e chama-se K_p = G(0). Rampa (R = 1/s²): e = 1/lim sG(s) = 1/K_v. Parábola: 1/K_a com K_a = lim s²G(s). Elas medem o ganho da malha em frequência zero.",
  "<b>Ganhos do PID.</b> O controlador soma três reações ao erro: u(t) = K_p·e(t) + K_i·∫e dt + K_d·de/dt. Em Laplace a integral vira 1/s e a derivada vira s: G_c(s) = K_p + K_i/s + K_d·s. K_p reage ao erro de agora, K_i ao acumulado (por isso zera o erro em regime: se sobrasse erro, a integral cresceria sem parar), K_d à tendência (amortece).",
  "<b>T_i e T_d (forma padrão).</b> G_c = K_p(1 + 1/(T_i s) + T_d s), então K_i = K_p/T_i e K_d = K_p·T_d. T_i é o tempo que a parte integral leva para igualar a proporcional com erro constante. T_d é quanto tempo à frente o derivativo 'enxerga': K_p·e(t) + K_d·de/dt ≈ K_p·e(t + T_d).",
  "<b>De onde vem o K·z.</b> Juntando o PID numa fração: G_c = (K_d s² + K_p s + K_i)/s. As raízes do numerador são os zeros do PID. Escrevendo o mesmo numerador fatorado, K(s + z₁)(s + z₂), e expandindo: K_d = K, K_p = K(z₁ + z₂), K_i = K·z₁z₂. PI: K(s + z)/s ⇒ K_p = K, K_i = K·z. PD: K(s + z) ⇒ K_d = K, K_p = K·z.",
  "<b>K·z na constante de erro.</b> Com G_c = K(s + z)/(s + p), em s = 0 o compensador vale K·z/p. Por isso K_p (erro) = (K·z/p)·G(0): no Ex. 12, Kz/(6p) = 9.",
  "<b>K_cr (Ziegler-Nichols).</b> O maior ganho P antes de instabilizar: a linha s¹ do Routh zera e a linha s² dá a frequência ω_cr. P_cr = 2π/ω_cr. As regras de Z-N só repartem esse 'ganho disponível' entre P, I e D."]

KS_WHY.extend(["Repare que todas as condições do LGR são sobre KG(s) = −1. Por isso todo ganho em série (K da planta, K_c, o K do PID fatorado) entra multiplicando: para a malha só existe o produto deles.",
  "A integral vira 1/s porque, em Laplace, \\(\\mathcal L\\{\\int_0^t e\\,d\\tau\\} = E(s)/s\\); a derivada vira s porque \\(\\mathcal L\\{\\dot e\\} = sE(s)\\) com condição inicial nula. É daí que o PID ganha um polo na origem (do I) e até dois zeros (do P e do D juntos).",
  "Unidades: se e está em rad e u em V, K_p está em V/rad, K_i em V/(rad·s) e K_d em V·s/rad. Por isso K_i = K_p/T_i e K_d = K_p·T_d batem: T_i e T_d estão em segundos."])
P2.insert(1, CALC)
P2.insert(2, ROTEIRO)
WHY2["calc"] = ["<b>A ideia em uma linha:</b> uma seta no plano pode ser descrita de dois jeitos. Pelos passos (anda Δx para o lado e Δy para cima) ou pelo tamanho e direção (anda r na direção θ). Pol troca do primeiro jeito para o segundo; Rec faz o contrário.",
  "<b>Como o Pol calcula:</b> o tamanho é a hipotenusa do triângulo formado por Δx e Δy (Pitágoras: \\(r = \\sqrt{\\Delta x^2 + \\Delta y^2}\\)). A direção é o ângulo desse triângulo, mas corrigido pelo quadrante: se a seta aponta para a esquerda (Δx < 0), o ângulo passa de 90°. Na figura abaixo, as duas setas têm a mesma razão Δy/Δx, e só o Pol percebe que uma aponta para a esquerda.",
  QUADFIG,
  "<b>Os quadrantes em uma frase:</b> o sinal de Δx diz se a seta vai para a direita (+) ou esquerda (−); o sinal de Δy, se vai para cima (+) ou para baixo (−). Direita e cima: 1º quadrante, 0° a 90°. Esquerda e cima: 2º, 90° a 180°. Esquerda e baixo: 3º, −90° a −180°. Direita e baixo: 4º, 0° a −90°.",
  QUADS,
  "<b>No LGR, quase tudo é 1º ou 2º quadrante</b>, porque s_d fica acima do eixo real e os polos e zeros da planta costumam estar no eixo real (Δy > 0). Então a pergunta é só: o polo está à esquerda ou à direita de s_d? À esquerda (Δx > 0): 1º quadrante, ângulo pequeno (abaixo de 90°), arctan direto. À direita (Δx < 0): 2º quadrante, ângulo grande (acima de 90°), 180° − arctan. Bem embaixo: 90°.",
  QLGR,
  "<b>Interpretando:</b> quanto mais à direita de s_d o polo está, mais perto de 180° fica o ângulo dele, e mais ele 'puxa' a soma para longe de −180°. É por isso que os polos na origem e perto dela atrapalham o transitório, e por isso o zero do avanço é posto à esquerda: ele contribui com ângulo positivo e equilibra a conta.",
  "<b>Por que o LGR quer tamanho e direção:</b> cada fator de G(s), como (s − p), é exatamente a seta que sai do polo p e chega em s. Quando você multiplica números complexos, os tamanhos se multiplicam e as direções se SOMAM. Quando divide, os tamanhos se dividem e as direções se SUBTRAEM. Como os zeros ficam em cima e os polos embaixo da fração: \\(\\angle G = \\sum\\theta_{zeros} - \\sum\\theta_{polos}\\) e \\(|G| = \\prod r_{zeros} / \\prod r_{polos}\\).",
  POLFIG,
  "<b>Na prática, na prova:</b> monte uma tabela com uma linha por polo/zero: Δx = Re(s_d) − Re(polo), Δy = Im(s_d) − Im(polo), Pol(Δx; Δy) → r e θ. Some os θ (zeros +, polos −) para a condição de ângulo e multiplique os r para a condição de módulo. Polo duplo? A mesma linha conta duas vezes (questão RP1)."]
WHY2["roteiro"] = ["O projeto pelo LGR é geometria pura: você escolhe onde quer o polo (s_d) e muda a soma de ângulos ali até dar −180°. Um zero soma ângulo, um polo tira. O ganho só escolhe em que ponto da curva o polo fica.",
  "Por que a tangente: o vetor do compensador até s_d forma um triângulo retângulo com cateto vertical ωd e horizontal (p − σ). Se você sabe o ângulo que ele precisa fazer, tan θp = ωd/(p − σ) e isola p.",
  "Por que o cosseno: no triângulo do polo, o cateto horizontal é σ = ζωn e a hipotenusa é ωn, então cos θ = ζ. Todo ponto da reta que sai da origem com esse ângulo tem o mesmo ζ e, portanto, o mesmo sobressinal."]

json.dump(P1, open("th_p1.json", "w"), ensure_ascii=False); json.dump(P2, open("th_p2.json", "w"), ensure_ascii=False)
json.dump(WHY1, open("why_p1.json", "w"), ensure_ascii=False); json.dump(WHY2, open("why_p2.json", "w"), ensure_ascii=False)
print("ok")
