# 📊 Desafio de Análise de Dados — Estágio Data Analyst

Este projeto foi desenvolvido como parte de um **desafio prático para entrevista de estágio em Data Analyst**, com foco em **Python, Pandas e Matplotlib**.  
O objetivo é demonstrar habilidades de **limpeza, análise, agrupamento e visualização de dados**.

---

## 🧠 Descrição do Desafio

A empresa fictícia forneceu dois arquivos CSV:

- **`sales.csv`** — contém as vendas realizadas (data, produto, cliente, quantidade e preço)
- **`products.csv`** — contém as informações dos produtos e suas categorias

O objetivo foi responder a perguntas de negócio utilizando **análise exploratória de dados (EDA)**.

---

## 🧩 Etapas do Projeto

### 1. Preparação e Limpeza

- Importação das bibliotecas `pandas` e `matplotlib`
- Leitura dos arquivos CSV
- Tratamento de valores ausentes
- Conversão da coluna `date` para o tipo `datetime`
- Criação da coluna `total = quantity * price`

### 2. Análises Realizadas

- **Faturamento total** do período
- **Categorias mais rentáveis**
- **Dia de maior venda**
- **Número de clientes únicos**
- **Ticket médio por cliente**

### 3. Visualizações

Foram criados gráficos para melhor interpretação dos resultados:

- 📊 **Barras** — Faturamento por categoria
- 📈 **Linha** — Evolução diária do faturamento
- 🥧 **Pizza** — Percentual de vendas por categoria

### 4. Função extra

Implementação da função:

```python
def top_products(sales, products, n=5):
    """
    Retorna os n produtos mais vendidos (em receita),
    juntando os dados de vendas e produtos.
    """

Tecnologias Utilizadas:
Python 3.10+
Pandas
Matplotlib
VS Code
```
