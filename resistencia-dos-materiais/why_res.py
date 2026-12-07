import json
P1 = {
 "estatica": ["Uma estrutura parada não acelera nem gira, então pela 2ª lei de Newton a soma das forças é zero, e pela versão rotacional a soma dos momentos também. No plano isso dá três equações independentes, por isso uma estrutura isostática tem exatamente três reações desconhecidas.",
              "Cada tipo de apoio impede certos movimentos e, para impedir, aplica uma força naquela direção: o rolete impede só a descida (1 reação), o pino impede deslizar em x e em y (2), o engaste impede também girar (3, incluindo um momento).",
              "A carga distribuída vira uma força resultante igual à área do diagrama de carga, aplicada no centroide dessa área. É por isso que a triangular fica a 2/3 do vértice zero: o centroide de um triângulo fica a 1/3 da base."],
 "vigas": ["Ao cortar a viga, o pedaço da esquerda precisa continuar em equilíbrio. A cortante V e o momento M são exatamente as forças que o outro pedaço fazia sobre ele através do corte.",
           "Equilibrando um pedacinho dx com carga w, saem \\(dV/dx = -w\\) e \\(dM/dx = V\\). É daí que vêm as regras de desenho: carga uniforme deixa V reto inclinado e M em parábola; onde V cruza zero, M tem máximo.",
           "Carga concentrada é uma 'carga distribuída infinitamente estreita': integrar dá um salto em V. Um binário aplicado não tem força resultante, então não mexe em V, mas faz M saltar."],
 "trelicas": ["Uma barra ligada por pinos nas duas pontas e sem carga no meio só pode transmitir força na direção do próprio eixo: se houvesse componente perpendicular, ela giraria. Por isso cada barra é só tracionada ou comprimida.",
              "Método dos nós: cada pino é um ponto material, então só valem ΣFx = 0 e ΣFy = 0, ou seja, no máximo duas incógnitas por nó.",
              "Método das seções: cortando a treliça inteira, cada metade é um corpo rígido com três equações. Tirar momento no ponto onde duas barras cortadas se cruzam elimina as duas e isola a terceira."]}
P2 = {
 "axial": ["σ = N/A é a definição de tensão média: força distribuída por unidade de área. Ela supõe que a força se espalha igualmente pela seção, o que vale longe de furos e pontos de aplicação (princípio de Saint-Venant).",
           "O coeficiente de segurança existe porque nem a carga nem a resistência do material são conhecidas com exatidão. Dividir a resistência por FS cria uma folga para essas incertezas.",
           "Num plano inclinado θ, a mesma força se divide entre uma componente normal e uma tangencial, e a área do corte aumenta (A₀/cos θ). Daí saem σ = (P/A₀)cos²θ e τ = (P/A₀)sen θ cos θ, com τ máximo a 45°."],
 "cisal": ["Na tensão de cisalhamento, a força é paralela à área. A pergunta-chave é: qual superfície vai escorregar se a peça romper? Essa é a área a usar.",
           "No pino em cisalhamento duplo, a carga é transmitida por duas seções transversais do pino ao mesmo tempo, então cada uma leva metade.",
           "Esmagamento é a pressão de contato entre o pino e a parede do furo. Como a distribuição real é complicada, usa-se a área projetada t·d como aproximação."],
 "deform": ["A lei de Hooke σ = Eε vem da observação experimental do trecho reto do diagrama tensão-deformação. Combinando σ = N/A e ε = δ/L chega-se a δ = NL/(EA).",
            "EA/L funciona como a 'constante de mola' da barra: quanto maior E (material), A (seção) e menor L, mais rígida.",
            "Poisson: ao esticar uma barra, os átomos se afastam na direção da carga e se aproximam nas outras, e o volume quase se conserva. ν mede essa contração lateral (≈ 0,3 no aço)."],
 "termica": ["Aquecendo, o material dilata δ = αΔTL. Se os apoios impedem, eles empurram a barra de volta exatamente esse tanto, gerando uma força de compressão.",
             "Nos hiperestáticos a estática não basta: há mais incógnitas do que equações. A equação que falta vem da geometria (compatibilidade): o comprimento total não pode mudar, ou um ponto não pode se mover.",
             "Na tensão térmica de uma barra uniforme, L e A se cancelam: σ = −EαΔT. Só importam o material e a variação de temperatura."]}
P3 = {
 "flexao": ["Hipótese de Navier: seções planas continuam planas ao flexionar. Então a deformação varia linearmente com a distância à linha neutra, e pela lei de Hooke a tensão também: σ = −My/I.",
            "A linha neutra passa pelo centroide porque, em flexão pura, a força axial total é zero: ∫σdA = 0 obriga ∫y dA = 0, que é a definição de centroide.",
            "I = ∫y²dA aparece porque cada fibra contribui para o momento com força (∝ y) vezes braço (y). Por isso o material longe da LN vale muito mais, e perfis I são eficientes."],
 "cisalhamento": ["Numa viga com cortante, o momento varia de uma seção para a outra, então as forças de flexão nas duas faces de um pedaço não se equilibram. A diferença precisa ser segurada por cisalhamento horizontal, e é daí que sai τ = VQ/(It).",
                  "Q é o momento estático da parte acima do ponto: mede quanto dessa parte 'puxa' com a flexão. Na borda não há nada acima (Q = 0, τ = 0); na LN, Q é máximo.",
                  "Pregos e parafusos fazem o papel desse cisalhamento horizontal na ligação entre peças: o fluxo q = VQ/I é a força por comprimento que eles precisam transmitir."],
 "deflexao": ["Da flexão vem a curvatura 1/ρ = M/(EI). Para deflexões pequenas, a curvatura é aproximadamente a segunda derivada y''. Por isso EIy'' = M(x): integra-se uma vez para a inclinação e outra para a deflexão.",
              "As constantes de integração representam o que os apoios impõem: um apoio fixa y = 0; um engaste fixa y = 0 e θ = 0.",
              "Em vigas hiperestáticas, a reação extra entra como incógnita em M(x), e a condição de contorno que sobra fornece a equação que a estática não dá."],
 "torcao": ["Num eixo circular cada seção gira como um disco rígido. A distorção γ cresce linearmente com o raio (γ = ρφ/L), e pela lei de Hooke no cisalhamento a tensão também: τ = Tρ/J.",
            "J = ∫ρ²dA aparece pelo mesmo motivo que I na flexão: cada elemento contribui com força (∝ ρ) vezes braço (ρ).",
            "Potência é torque vezes velocidade angular (P = Tω). Para a mesma potência, girar mais rápido exige menos torque, e o eixo pode ser mais fino."],
 "flambagem": ["Uma coluna levemente curvada recebe um momento P·y da própria carga. A EDO EIy'' + Py = 0 só tem solução não trivial (y ≠ 0) para valores especiais de P: o menor é a carga crítica de Euler.",
               "Não é falha do material, é perda de equilíbrio: abaixo de P_cr, uma perturbação some; acima, ela cresce. Por isso P_cr depende só de E, I e comprimento, e não da resistência.",
               "As condições de apoio mudam o 'comprimento de meia onda' da forma flambada; o comprimento efetivo Le é a distância entre pontos de momento nulo."],
 "tensoes": ["O estado de tensão num ponto é o mesmo; o que muda ao girar o elemento são as componentes que você enxerga nas faces. Equilibrando um elemento cortado em ângulo saem as equações de transformação.",
             "Essas equações são as equações paramétricas de um círculo (o círculo de Mohr) com centro σ_méd e raio R. Os extremos de σ (principais) ficam nos pontos do círculo sobre o eixo horizontal, onde τ = 0.",
             "Girar θ no elemento é girar 2θ no círculo, por isso os planos de τ máximo estão a 45° dos principais (90° no círculo)."]}
for k, v in (("p1", P1), ("p2", P2), ("p3", P3)):
    with open(f"why_{k}.json", "w") as fh: json.dump(v, fh, ensure_ascii=False)
print("ok")
