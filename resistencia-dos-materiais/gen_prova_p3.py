"""Questões da P3 CIV107 2026/1 (prova aplicada). Acrescenta/atualiza ids PV* em p3.json e src.json."""
import json, math, sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'shared'))
from qhelp import f, T, mk
pi = math.pi
Q, add = mk()

# 1) verificação de perfil
M, sad, I, h = 80e6, 140, 120e6, 300
s = M*(h/2)/I; Mad = sad*I/(h/2)
add(id="PV1", topic="flexao", title="Verificar se o perfil atende (σ admissível)",
    text=r"Uma viga de aço estrutural (\(E = 200\) GPa) deve resistir a um momento fletor puro de \(M = 80\) kN·m. A tensão admissível é \(\sigma_{adm} = 140\) MPa. Um perfil comercial com \(I_x = 120\times10^6\) mm⁴ e altura total \(h = 300\) mm atende ao projeto? Determine (a) a tensão máxima de flexão, (b) se atende e (c) o maior momento que esse perfil suportaria.",
    fig=None,
    hint=[r"\(\sigma_{máx} = \dfrac{M\,c}{I}\), com \(c = h/2\) (perfil simétrico)", r"Atende se \(\sigma_{máx} \le \sigma_{adm}\)", r"Cuidado com unidades: use N·mm e mm⁴ → resultado em MPa. E não entra na conta"],
    parts=[{"lab": "(a) σ máx", "unit": "MPa", "v": s}, {"lab": "(b) atende?", "mc": ["Sim, σ máx ≤ σ adm", "Não, σ máx > σ adm"], "v": 0}, {"lab": "(c) M adm", "unit": "kN·m", "v": Mad/1e6}],
    steps=[r"\(c = 300/2 = 150\) mm; \(M = 80\times10^6\) N·mm",
           T(r"(a) \(\sigma_{máx} = \dfrac{80\times10^6\cdot150}{120\times10^6} = \mathbf{@s@\ MPa}\)", s=f(s, 1)),
           r"(b) \(100 \le 140\) MPa → \(\mathbf{atende}\) (sobra de 40%)",
           T(r"(c) \(M_{adm} = \dfrac{\sigma_{adm}\,I}{c} = \dfrac{140\cdot120\times10^6}{150} = \mathbf{@m@\ kN·m}\)", m=f(Mad/1e6, 0))],
    interp="Questão de verificação: compare a tensão atuante com a admissível. O erro comum é isolar y ou 'b' com a fórmula de I do retângulo: o I do perfil já é dado, só falta c = h/2. E (módulo de elasticidade) não entra em tensão de flexão.")

# 2) seção T
bf, tf, tw, hw = 100, 20, 20, 120
A1, y1 = bf*tf, hw + tf/2; A2, y2 = tw*hw, hw/2
yb = (A1*y1 + A2*y2)/(A1 + A2)
Ix = bf*tf**3/12 + A1*(y1-yb)**2 + tw*hw**3/12 + A2*(y2-yb)**2
add(id="PV2", topic="flexao", title="Seção T: centroide e inércia (Steiner)",
    text=r"Uma viga tem seção em T: mesa superior com largura de 100 mm e espessura de 20 mm, e alma vertical com altura de 120 mm e espessura de 20 mm (altura total 140 mm). Determine (a) a posição do centroide \(\bar y\) em relação à base e (b) o momento de inércia \(I_x\) em relação ao eixo horizontal que passa pelo centroide, usando o teorema dos eixos paralelos.",
    fig={"t": "T", "bf": bf, "tf": tf, "tw": tw, "hw": hw},
    hint=[r"Divida em mesa (100×20, centro a 130 mm da base) e alma (20×120, centro a 60 mm)", r"\(\bar y = \dfrac{\sum A_i y_i}{\sum A_i}\)", r"\(I_x = \sum\left(\dfrac{b_i h_i^3}{12} + A_i d_i^2\right)\), \(d_i = y_i - \bar y\). A mesa é 'deitada': \(h_i = 20\) mm"],
    parts=[{"lab": "(a) ȳ", "unit": "mm", "v": yb}, {"lab": "(b) I_x", "unit": "×10⁶ mm⁴", "v": Ix/1e6}],
    steps=[r"Mesa: \(A_1 = 2000\) mm², \(y_1 = 120 + 10 = 130\) mm. Alma: \(A_2 = 2400\) mm², \(y_2 = 60\) mm",
           T(r"(a) \(\bar y = \dfrac{2000\cdot130 + 2400\cdot60}{4400} = \mathbf{@y@\ mm}\)", y=f(yb, 2)),
           T(r"Mesa: \(\dfrac{100\cdot20^3}{12} + 2000\,(130 - @y@)^2 = @a@\times10^6\) mm⁴", y=f(yb, 2), a=f((bf*tf**3/12 + A1*(y1-yb)**2)/1e6, 3)),
           T(r"Alma: \(\dfrac{20\cdot120^3}{12} + 2400\,(60 - @y@)^2 = @b@\times10^6\) mm⁴", y=f(yb, 2), b=f((tw*hw**3/12 + A2*(y2-yb)**2)/1e6, 3)),
           T(r"(b) \(I_x = \mathbf{@i@\times10^6\ mm^4}\)", i=f(Ix/1e6, 3))],
    interp="Erros típicos nessa questão: trocar as posições dos centros (a mesa fica em cima, a 130 mm da base) e usar b·h³/12 com b e h trocados na mesa. O centroide fica mais perto da mesa porque ela concentra área no alto.")

# 3) coluna curta excêntrica
P, e, b1, b2 = 180e3, 50, 150, 250
A = b1*b2; I3 = b1*b2**3/12; Mm = P*e; c = b2/2
s0 = -P/A; sf = Mm*c/I3
add(id="PV3", topic="flexao", title="Coluna curta com carga excêntrica",
    text=r"Uma coluna curta de madeira tem seção retangular de 150 mm × 250 mm e recebe uma força de compressão \(P = 180\) kN aplicada com excentricidade \(e = 50\) mm ao longo do eixo de simetria que divide o lado de 250 mm. Determine (a) a tensão normal máxima e (b) a mínima na seção, dizendo se são de tração ou compressão.",
    fig={"t": "ecc", "bx": b2, "by": b1, "e": e},
    hint=[r"Superposição: \(\sigma = -\dfrac{P}{A} \pm \dfrac{M\,c}{I}\), com \(M = P\,e\)", r"A carga anda 50 mm na direção dos 250 mm, então a flexão é nessa direção: \(I = \dfrac{150\cdot250^3}{12}\), \(c = 125\) mm", r"Sinal: + tração, − compressão"],
    parts=[{"lab": "(a) σ máx", "unit": "MPa", "v": s0 + sf}, {"lab": "(b) σ mín", "unit": "MPa", "v": s0 - sf}],
    steps=[T(r"\(A = 37\,500\) mm²; \(\sigma_N = -180\,000/37\,500 = @a@\) MPa", a=f(s0, 2)),
           T(r"\(M = 180\cdot0{,}05 = 9\) kN·m; \(I = 150\cdot250^3/12 = @i@\times10^6\) mm⁴; \(c = 125\) mm", i=f(I3/1e6, 2)),
           T(r"\(\sigma_M = \dfrac{9\times10^6\cdot125}{@i@\times10^6} = @m@\) MPa", i=f(I3/1e6, 2), m=f(sf, 2)),
           T(r"(a) \(\sigma_{máx} = @a@ + @m@ = \mathbf{@x@\ MPa}\) (tração, na face oposta à carga)", a=f(s0, 2), m=f(sf, 2), x=f(s0+sf, 2)),
           T(r"(b) \(\sigma_{mín} = @a@ - @m@ = \mathbf{@n@\ MPa}\) (compressão, na face do lado da carga)", a=f(s0, 2), m=f(sf, 2), n=f(s0-sf, 2))],
    interp="O ponto-chave é escolher I na direção em que a carga está deslocada. Usar 150 mm como altura (I = 250·150³/12) dá −14,4 e +4,8 MPa, que é a resposta errada. Como e = 50 mm é maior que 250/6 ≈ 41,7 mm (fora do núcleo central), aparece tração numa face.")

# 4) linha elástica balanço
add(id="PV4", topic="deflexao", title="Linha elástica do balanço com carga distribuída",
    text=r"Uma viga engastada em \(x = L\) e livre em \(x = 0\) tem comprimento L e rigidez EI constantes, com carga uniforme q em todo o comprimento. Determine a equação da linha elástica e (a) a deflexão máxima (na extremidade livre) e (b) a inclinação na extremidade livre, em módulo.",
    fig={"t": "beam", "kind": "cant-w"},
    hint=[r"Com x a partir da ponta livre: \(M(x) = -\dfrac{q x^2}{2}\)", r"Integre duas vezes \(EI\,y'' = M(x)\)", r"Condições no engaste (x = L): \(y'(L) = 0\) e \(y(L) = 0\)"],
    parts=[{"lab": "(a) |y máx|", "mc": [r"qL⁴/(8EI)", r"qL⁴/(24EI)", r"5qL⁴/(384EI)", r"qL³/(6EI)"], "v": 0},
           {"lab": "(b) |θ ponta|", "mc": [r"qL³/(6EI)", r"qL²/(2EI)", r"qL³/(24EI)", r"qL⁴/(8EI)"], "v": 0}],
    steps=[r"\(EI\,y'' = -\dfrac{q x^2}{2}\) → \(EI\,y' = -\dfrac{q x^3}{6} + C_1\) → \(EI\,y = -\dfrac{q x^4}{24} + C_1 x + C_2\)",
           r"\(y'(L) = 0\): \(C_1 = \dfrac{qL^3}{6}\). \(y(L) = 0\): \(C_2 = \dfrac{qL^4}{24} - \dfrac{qL^4}{6} = -\dfrac{qL^4}{8}\)",
           r"Linha elástica: \(y(x) = \dfrac{q}{24EI}\left(-x^4 + 4L^3x - 3L^4\right)\)",
           r"(a) \(y(0) = -\dfrac{qL^4}{8EI}\) → \(\mathbf{qL^4/(8EI)}\) para baixo; (b) \(y'(0) = \dfrac{qL^3}{6EI}\) → \(\mathbf{qL^3/(6EI)}\)"],
    interp="Com a origem na ponta livre, as constantes saem das condições do engaste (x = L), e não de x = 0. Confira sempre com a tabela: balanço com q uniforme → qL⁴/8EI e qL³/6EI.")

# 5) flambagem barra alumínio
d, L, E = 40, 2500, 70e3
Iz = pi*d**4/64
Pa = pi**2*E*Iz/(2*L)**2; Pb = pi**2*E*Iz/(0.5*L)**2
add(id="PV5", topic="flambagem", title="Mesma barra, dois tipos de apoio",
    text=r"Uma barra cilíndrica de alumínio (\(E = 70\) GPa) com diâmetro de 40 mm e comprimento real de 2,5 m é usada como coluna. Calcule a carga crítica de flambagem \(P_{cr}\) quando (a) a coluna é engastada na base e livre no topo e (b) engastada nas duas extremidades.",
    fig={"t": "col", "k": "fixed-free"},
    hint=[r"\(P_{cr} = \dfrac{\pi^2 E I}{L_e^2}\), \(I = \dfrac{\pi d^4}{64}\)", r"Engastada-livre: \(L_e = 2L\); biengastada: \(L_e = 0{,}5L\)", r"Use N e mm: E = 70 000 MPa"],
    parts=[{"lab": "(a) P_cr", "unit": "kN", "v": Pa/1e3}, {"lab": "(b) P_cr", "unit": "kN", "v": Pb/1e3}],
    steps=[T(r"\(I = \pi\cdot40^4/64 = @i@\) mm⁴", i=f(Iz, 0)),
           T(r"(a) \(L_e = 2\cdot2500 = 5000\) mm → \(P_{cr} = \dfrac{\pi^2\cdot70\,000\cdot@i@}{5000^2} = \mathbf{@a@\ kN}\)", i=f(Iz, 0), a=f(Pa/1e3, 2)),
           T(r"(b) \(L_e = 0{,}5\cdot2500 = 1250\) mm → \(P_{cr} = \mathbf{@b@\ kN}\)", b=f(Pb/1e3, 2)),
           r"Razão: \((2/0{,}5)^2 = 16\) vezes mais carga só mudando os apoios"],
    interp="O comprimento efetivo é o que manda: engastar as duas pontas multiplica a carga crítica por 16 em relação ao engastado-livre. Erro comum: esquecer o fator de L_e e usar L = 2,5 m direto.")

# 6) torção
T6, d6, L6, G = 1.2e6, 50, 2000, 80e3
J = pi*d6**4/32; tau = T6*(d6/2)/J; phi = T6*L6/(G*J)
add(id="PV6", topic="torcao", title="Eixo maciço engastado: τ máx e ângulo de torção",
    text=r"Um eixo maciço de aço (\(G = 80\) GPa) com comprimento de 2 m e diâmetro de 50 mm recebe um torque de 1,2 kN·m na extremidade livre; a outra extremidade é engastada. Determine (a) a tensão de cisalhamento máxima e (b) o ângulo de torção na extremidade livre.",
    fig={"t": "shaft", "solid": True},
    hint=[r"\(J = \dfrac{\pi d^4}{32}\)", r"\(\tau_{máx} = \dfrac{T\,c}{J} = \dfrac{16T}{\pi d^3}\)", r"\(\phi = \dfrac{T\,L}{G\,J}\) (em rad; ×180/π para graus)"],
    parts=[{"lab": "(a) τ máx", "unit": "MPa", "v": tau}, {"lab": "(b) φ", "unit": "°", "v": math.degrees(phi)}],
    steps=[T(r"\(J = \pi\cdot50^4/32 = @j@\) mm⁴", j=f(J, 0)),
           T(r"(a) \(\tau = \dfrac{1{,}2\times10^6\cdot25}{@j@} = \mathbf{@t@\ MPa}\)", j=f(J, 0), t=f(tau, 2)),
           T(r"(b) \(\phi = \dfrac{1{,}2\times10^6\cdot2000}{80\,000\cdot@j@} = @r@\) rad \(= \mathbf{@g@°}\)", j=f(J, 0), r=f(phi, 4), g=f(math.degrees(phi), 2))],
    interp="As duas fórmulas usam o mesmo J. O erro mais comum é misturar unidades (kN·m com mm⁴): passe tudo para N·mm, mm e MPa.")

# 7) perfil I: VQ/It
V, I7, bf7, tf7, tw7, hw7 = 8e3, 2.95e7, 150, 12, 8, 200
Qa = bf7*tf7*(hw7/2 + tf7/2); Qmax = Qa + tw7*(hw7/2)*(hw7/4)
taum = V*Qmax/(I7*tw7); qj = V*Qa/I7
add(id="PV7", topic="cisalhamento", title="Perfil I: τ máx na alma e fluxo na junta",
    text=r"Um perfil I tem abas de 150 mm × 12 mm e alma com altura líquida de 200 mm e espessura de 8 mm (altura total 224 mm). A força cortante é \(V = 8\) kN e o momento de inércia total é \(I = 2{,}95\times10^{-5}\) m⁴. Determine (a) a tensão de cisalhamento máxima na alma (na linha neutra) e (b) o fluxo de cisalhamento na junta colada entre a aba e a alma.",
    fig={"t": "I", "bf": bf7, "tf": tf7, "tw": tw7, "hw": hw7},
    hint=[r"\(\tau = \dfrac{V\,Q}{I\,t}\), \(q = \dfrac{V\,Q}{I}\)", r"Na LN: Q = aba + meia alma = \(150\cdot12\cdot106 + 8\cdot100\cdot50\)", r"Na junta: Q só da aba; \(I = 2{,}95\times10^{7}\) mm⁴"],
    parts=[{"lab": "(a) τ máx", "unit": "MPa", "v": taum}, {"lab": "(b) q junta", "unit": "N/mm", "v": qj}],
    steps=[T(r"Aba: \(Q_{aba} = 150\cdot12\cdot(100 + 6) = @a@\) mm³", a=f(Qa, 0)),
           T(r"Na LN: \(Q = @a@ + 8\cdot100\cdot50 = @q@\) mm³", a=f(Qa, 0), q=f(Qmax, 0)),
           T(r"(a) \(\tau = \dfrac{8000\cdot@q@}{2{,}95\times10^7\cdot8} = \mathbf{@t@\ MPa}\)", q=f(Qmax, 0), t=f(taum, 2)),
           T(r"(b) \(q = \dfrac{8000\cdot@a@}{2{,}95\times10^7} = \mathbf{@j@\ N/mm}\)", a=f(Qa, 0), j=f(qj, 1)),
           T(r"Comparação: a aproximação \(V/A_{alma} = 8000/1600 = 5\) MPa subestima em @p@%", p=f(100*(1 - 5/taum), 0))],
    interp="A prova pede a fórmula exata VQ/It, não a aproximação V/A_alma. O fluxo q na junta é a força por mm que a cola (ou a solda) precisa segurar.")

# 8) estado de tensões
sx, sy, txy = 80, -40, 50
c8 = (sx+sy)/2; R = math.hypot((sx-sy)/2, txy); tp = math.degrees(0.5*math.atan2(2*txy, sx-sy))
add(id="PV8", topic="tensoes", title="Tensões principais e τ máx (Mohr)",
    text=r"Um elemento estrutural em estado plano de tensões tem \(\sigma_x = 80\) MPa, \(\sigma_y = -40\) MPa e \(\tau_{xy} = 50\) MPa. Determine (a) \(\sigma_{máx}\), (b) \(\sigma_{mín}\), (c) a orientação \(\theta_p\) dos planos principais em relação ao eixo x e (d) a tensão de cisalhamento máxima no plano.",
    fig={"t": "elem", "sx": sx, "sy": sy, "txy": txy},
    hint=[r"\(\sigma_{méd} = \dfrac{\sigma_x + \sigma_y}{2}\), \(R = \sqrt{\left(\dfrac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}\)", r"\(\sigma_{1,2} = \sigma_{méd} \pm R\); \(\tau_{máx} = R\)", r"\(\tan2\theta_p = \dfrac{2\tau_{xy}}{\sigma_x - \sigma_y}\)"],
    parts=[{"lab": "(a) σ máx", "unit": "MPa", "v": c8+R}, {"lab": "(b) σ mín", "unit": "MPa", "v": c8-R}, {"lab": "(c) θ_p", "unit": "°", "v": tp}, {"lab": "(d) τ máx", "unit": "MPa", "v": R}],
    steps=[T(r"\(\sigma_{méd} = 20\) MPa; \(R = \sqrt{60^2 + 50^2} = @r@\) MPa", r=f(R, 2)),
           T(r"(a) \(\mathbf{@a@\ MPa}\); (b) \(\mathbf{@b@\ MPa}\)", a=f(c8+R, 2), b=f(c8-R, 2)),
           T(r"(c) \(\tan2\theta_p = 100/120\) → \(\theta_p = \mathbf{@t@°}\)", t=f(tp, 2)),
           T(r"(d) \(\tau_{máx} = R = \mathbf{@r@\ MPa}\)", r=f(R, 2))],
    interp="Questão de Mohr direta: centro, raio, e o resto sai do círculo. Use 2τxy/(σx − σy), e não τxy/(σx − σy).")

IMG = ['PV1', 'PV2', 'PV3', 'PV4', 'PV6', 'PV7']
for q in Q:
    if q['id'] in IMG: q['fig'] = {'t': 'img', 'src': 'img/res/' + q['id'].lower() + '.jpg', 'cap': 'Figura da prova P3 2026/1 (foto)', 'alt': 'Figura da questão ' + q['id']}
p = os.path.join(here, 'p3.json')
cur = [q for q in json.load(open(p)) if not q['id'].startswith('PV')]
json.dump(cur + Q, open(p, 'w'), ensure_ascii=False)
sp = os.path.join(here, 'src.json'); src = json.load(open(sp))
for i in range(1, 9): src[f'PV{i}'] = {"k": "L", "t": f"P3 2026/1 (prova aplicada), questão {i}"}
json.dump(src, open(sp, 'w'), ensure_ascii=False, indent=0)
for q in Q: print(q['id'], [(x['lab'], round(x['v'], 4) if not x.get('mc') else x['v']) for x in q['parts']])
