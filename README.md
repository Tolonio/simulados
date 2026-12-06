# Simulados UFOP

Apps de questões para estudar as matérias do curso de Engenharia de Controle e Automação (UFOP).
Cada app é uma página HTML única: abra o `index.html` no navegador.

Em cada questão você tenta o resultado, pode abrir a **dica de fórmulas** e, ao conferir,
vê a resposta, a resolução passo a passo e como interpretar o resultado. Há também uma aba
de **teoria e formulário** por assunto.

| Matéria | Pasta | Conteúdo |
|---|---|---|
| CIV107 Resistência dos Materiais | `resistencia-dos-materiais/` | P1, P2, P3 e modo Geral (58 questões) |
| CAT169 Acionamentos Elétricos | `acionamentos-eletricos/` | P1 (eletrônica de potência), P2 (motores CC), P3 (inversores e MIT) e Geral (23 questões) |

## Como as questões são geradas

As respostas são calculadas em Python (`gen_*.py`), que salva os bancos em JSON.
`theory_*.py` gera a teoria. `build.py` junta tudo no `template.html` e escreve o `index.html`.

```bash
# Acionamentos
cd acionamentos-eletricos && python3 gen_acion.py && python3 theory_acion.py && python3 build.py && cd ..

# Resistência
cd resistencia-dos-materiais
python3 gen_p12.py   # também gera p3.json
python3 theory_p3.py && python3 theory_p12.py
python3 build.py
```

## Executável para Windows

`launcher/` gera o `Simulados UFOP.exe`, que embute os dois simulados e um menu inicial.
Ao abrir, ele copia as páginas para `%LOCALAPPDATA%\SimuladosUFOP` e abre o menu no navegador padrão.

```bash
cd launcher
mkdir -p web && cp ../resistencia-dos-materiais/index.html web/resistencia.html \
  && cp ../acionamentos-eletricos/index.html web/acionamentos.html && cp menu.html web/index.html
GOOS=windows GOARCH=amd64 go build -trimpath -ldflags "-H windowsgui -s -w" -o "Simulados UFOP.exe" .
```
