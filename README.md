# Simulados UFOP

**Site:** https://tolonio.github.io/simulados/

Apps de questões para estudar as matérias de Engenharia de Controle e Automação (UFOP).
Em cada questão você tenta o resultado, pode abrir a **dica de fórmulas** e, ao conferir,
vê a resposta, a resolução passo a passo e como interpretar o resultado.

Cada app tem quatro abas: **Praticar**, **Teoria e formulário**, **Por trás** (de onde vêm as fórmulas)
e **Material** (índice dos PDFs da disciplina; no executável os PDFs abrem com um clique).

| Matéria | Pasta | Provas | Questões |
|---|---|---|---|
| CIV107 Resistência dos Materiais | `resistencia-dos-materiais/` | P1, P2, P3 | 58 |
| CAT169 Acionamentos Elétricos | `acionamentos-eletricos/` | P1, P2, P3 | 23 |
| CAT141 Teoria de Controle I (Ogata) | `teoria-de-controle-1/` | P1, P2 | 20 |
| CAT183 Teoria de Controle II (controle digital) | `teoria-de-controle-2/` | P1, P2 | 24 |
| CAT166 Teoria de Controle III (resposta em frequência e controle moderno) | `teoria-de-controle-3/` | P1, P2 | 16 |
| BCC342 Introdução à Otimização | `otimizacao/` | P1, P2 | 23 |

## Site

A pasta `docs/` é o site publicado no GitHub Pages (menu + uma página por matéria). Para atualizar, gere os `index.html` e copie para `docs/` com os nomes `resistencia.html`, `acionamentos.html`, `teoria-1.html`, `teoria-2.html` e `teoria-3.html`.

## Como funciona

- `gen_*.py` calcula todas as respostas em Python e grava `p1.json`, `p2.json`...
- `theory_*.py` / `why_*.py` geram a teoria (`th_*.json`) e o "por trás" (`why_*.json`).
- `meta.json` tem título, cores, nomes dos assuntos e o índice do material.
- `shared/template.html` é a página única usada por todos; `shared/build.py <pasta>` gera o `index.html`.

```bash
cd resistencia-dos-materiais && python3 gen_p12.py && python3 theory_p3.py && python3 theory_p12.py && python3 why_res.py && cd ..
cd acionamentos-eletricos && python3 gen_acion.py && python3 theory_acion.py && python3 why_acion.py && cd ..
cd teoria-de-controle-1 && python3 gen_tc1.py && python3 extra_tc1.py && python3 theory_tc1.py && cd ..
cd teoria-de-controle-2 && python3 gen_tc2.py && python3 gen_p2_251.py && python3 steps_tc2.py && python3 gen_p2_foto.py && python3 theory_tc2.py && cd ..
for d in resistencia-dos-materiais acionamentos-eletricos teoria-de-controle-1 teoria-de-controle-2; do python3 shared/build.py $d; done
```

## Executável para Windows

Arquitetura leve (funciona com dois cliques):

- `launcher/lancador/` gera o **Simulados UFOP.exe** (~1,6 MB, não embute nada). Ele procura a pasta
  `Simulados UFOP` ao lado dele e abre o `index.html` direto no Chrome (ou Edge/Firefox/Opera).
- A pasta `Simulados UFOP` tem a tela inicial leve (`index.html`), uma página por matéria
  (carregada só quando você clica) e `pdf/<matéria>/` com o material.

```bash
cd launcher/lancador && GOOS=windows GOARCH=amd64 go build -trimpath -ldflags "-H windowsgui -s -w" -o "Simulados UFOP.exe" .
# Pasta: Simulados UFOP/{index.html (menu.html), resistencia.html, acionamentos.html, teoria-1.html, teoria-2.html, teoria-3.html, pdf/}
```

`launcher/main.go` é a versão antiga (tudo embutido num exe de 100 MB), mantida só como referência.
