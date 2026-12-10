# Predição de Óbitos | Protótipo Analítico

> **Status:** versão beta demonstrativa  
> **Escopo:** estudo independente com dados sintéticos. Nenhum dado empresarial, institucional ou pessoal é utilizado.

Protótipo de um pipeline analítico para organizar uma série histórica mensal, observar tendências e produzir uma projeção exploratória de curto prazo. O projeto foi estruturado para demonstrar o raciocínio de um fluxo que pode ser reproduzido em ferramentas de preparação de dados, como o Alteryx, e validado com um script simples em Python.

## Objetivo

Demonstrar como uma sequência básica de preparação, agregação, análise de tendência e visualização pode apoiar discussões de planejamento. O exemplo usa apenas uma série fictícia de contagens mensais.

## O que esta versão entrega

- Base mensal sintética incluída no repositório.
- Leitura e validação básica dos dados.
- Separação de um pequeno período para avaliação exploratória.
- Ajuste de uma tendência linear simples.
- Projeção demonstrativa dos três meses seguintes.
- Exportação de CSV e gráfico para a pasta `outputs/`.
- Documentação de como as etapas podem ser organizadas em um fluxo Alteryx.

## Tecnologias

- Python
- Pandas
- NumPy
- Matplotlib
- Alteryx: fluxo documentado como referência conceitual, não como workflow executável anexado.

## Estrutura

```text
predicao-obitos/
├── data/
│   ├── dados_sinteticos.csv
│   └── README.md
├── docs/
│   └── fluxo-alteryx.md
├── outputs/
│   └── .gitkeep
├── src/
│   └── main.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Como executar

Requer Python 3.10 ou superior.

```bash
python -m venv .venv
```

Ative o ambiente virtual e instale as dependências:

```bash
pip install -r requirements.txt
python src/main.py
```

O script cria `outputs/previsao_obitos.csv` e `outputs/tendencia_obitos.png`.

## Como interpretar

A projeção é uma referência didática baseada em tendência linear. Ela não incorpora sazonalidade, mudanças de definição, sub-registro, variáveis demográficas ou fatores epidemiológicos externos. O erro calculado no período separado serve apenas como exercício de validação, não como garantia de desempenho futuro.

## Privacidade e anonimização

Todos os registros da pasta `data/` foram gerados artificialmente para este protótipo. Não há nomes de organizações, unidades, localidades, pessoas, fontes internas ou qualquer dado operacional real.

## Próximos passos

1. Comparar a tendência linear com uma média móvel.
2. Incluir validação temporal em mais de uma janela.
3. Documentar variáveis externas que poderiam ser avaliadas em uma versão futura.
4. Converter o fluxo conceitual em um workflow Alteryx, quando houver ambiente apropriado.

## Aviso

Projeto educacional e demonstrativo. Não é ferramenta de vigilância epidemiológica, não produz estimativas oficiais e não deve ser usado isoladamente para decisões de saúde.
