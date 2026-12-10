# Fluxo conceitual no Alteryx

Este documento descreve como o protótipo poderia ser reproduzido em um workflow Alteryx. Nenhum arquivo `.yxmd` acompanha esta versão beta.

1. **Input Data:** carregar `data/dados_sinteticos.csv`.
2. **Select:** definir `mes` como Date e `obitos` como inteiro.
3. **Data Cleansing:** remover linhas sem data ou contagem e validar valores não negativos.
4. **Formula:** criar índice temporal sequencial.
5. **Sample:** separar os seis meses finais para validação temporal.
6. **Linear Regression:** ajustar uma tendência simples no período de treino.
7. **Generate Rows:** gerar os três meses futuros.
8. **Browse / Output Data:** inspecionar e exportar projeções e métricas.

A implementação Python deste repositório é a referência executável. A descrição acima é um roteiro conceitual, não uma alegação de que o workflow Alteryx foi construído ou validado.