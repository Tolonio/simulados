# Simulados UFOP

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
| CAT183 Teoria de Controle II (controle digital) | `teoria-de-controle-2/` | P1, P2 | 15 |

## Como funciona

- `gen_*.py` calcula todas as respostas em Python e grava `p1.json`, `p2.json`...
- `theory_*.py` / `why_*.py` geram a teoria (`th_*.json`) e o "por trás" (`why_*.json`).
- `meta.json` tem título, cores, nomes dos assuntos e o índice do material.
- `shared/template.html` é a página única usada por todos; `shared/build.py <pasta>` gera o `index.html`.

```bash
cd resistencia-dos-materiais && python3 gen_p12.py && python3 theory_p3.py && python3 theory_p12.py && python3 why_res.py && cd ..
cd acionamentos-eletricos && python3 gen_acion.py && python3 theory_acion.py && python3 why_acion.py && cd ..
cd teoria-de-controle-1 && python3 gen_tc1.py && python3 theory_tc1.py && cd ..
cd teoria-de-controle-2 && python3 gen_tc2.py && python3 theory_tc2.py && cd ..
for d in resistencia-dos-materiais acionamentos-eletricos teoria-de-controle-1 teoria-de-controle-2; do python3 shared/build.py $d; done
```

## Executável para Windows

`launcher/` gera o `Simulados UFOP.exe` com os quatro simulados, um menu e os PDFs embutidos.
Ao abrir, ele copia tudo para `%LOCALAPPDATA%\SimuladosUFOP` e abre o menu no navegador.
Os PDFs (material das disciplinas) ficam em `launcher/pdf/` e não vão para o repositório.

```bash
cd launcher && rm -rf web && mkdir web
cp ../resistencia-dos-materiais/index.html web/resistencia.html
cp ../acionamentos-eletricos/index.html web/acionamentos.html
cp ../teoria-de-controle-1/index.html web/teoria-1.html
cp ../teoria-de-controle-2/index.html web/teoria-2.html
cp menu.html web/index.html && cp -r pdf web/pdf
GOOS=windows GOARCH=amd64 go build -trimpath -ldflags "-H windowsgui -s -w" -o "Simulados UFOP.exe" .
```
