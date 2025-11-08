# bibliotecas
import pandas as pd
import matplotlib.pyplot as plt

#atribuir o arquivo csv
df_sales = pd.read_csv('sales.csv')
df_products = pd.read_csv('products.csv')

#tratando valores ausentes =>
df_sales.dropna(axis=0,inplace=True)
df_products.dropna(axis=0,inplace=True)

#convertendo a coluna date
df_sales['date'] = pd.to_datetime(df_sales['date'])

#nova coluna TOTAL
df_sales['total'] = df_sales['quantity'] * df_sales['price']

#faturamento total do periodo
faturamento_total = df_sales['total'].sum()

#categorias que mais venderam
merge_produtos_categorias = pd.merge(df_sales,df_products, on='product_id')
mais_vendidos_por_categoria = merge_produtos_categorias.groupby('category')['total'].sum().reset_index()

#o maior dia de vendas
merge_produtos_categorias['day'] = merge_produtos_categorias['date'].dt.day
maior_dia_de_vendas = merge_produtos_categorias.groupby('date')['total'].sum().sort_values(ascending=False)
maior_dia_de_vendas = pd.DataFrame(maior_dia_de_vendas)
maior_dia_de_vendas = maior_dia_de_vendas.sort_values(by='total', ascending=False)

#quantos clientes unicos compraram no periodo
clientes = merge_produtos_categorias['total'].sum() / merge_produtos_categorias['customer_id'].nunique()

#ticket médio por cliente
val_medio = merge_produtos_categorias.groupby('customer_id')['total'].sum().mean()

#Marplotlib =>

#mostrar faturamento por categoria (grafico de barras)
faturamento_categoria = merge_produtos_categorias.groupby('category')['total'].sum()
fig, ax = plt.subplots()
ax.bar(
    faturamento_categoria.index,
    faturamento_categoria.values,
    color='r'
    )
plt.title("faturamento por categoria")
plt.xlabel('Category')
plt.ylabel('Total')
#plt.show()

#evolução diaria do faturamento (grafico de linhas)
faturamento_diario = merge_produtos_categorias.groupby('date')['total'].sum()
fig2 = plt.figure(figsize=(10,6))
plt.plot(
    faturamento_diario.index,
        faturamento_diario.values,
        marker='o',
        linestyle='--',
        linewidth=2
        )
plt.title("Evolução diária do faturamento")
plt.xlabel("Data")
plt.ylabel("Faturamento (R$)")
#plt.show()

#porcentagem de vendas por categoria (grafico de pizza)
plt.pie(
    mais_vendidos_por_categoria['total'],
    labels = mais_vendidos_por_categoria['category'],
    colors = ['olive', 'lime', 'violet', 'royalblue', 'red'],
    startangle = 90,
    shadow = True,
    explode = [0.1] * len(mais_vendidos_por_categoria)
    )
#plt.show()

#func que retorna os n produtos mais vendidos (em receita) juntando os dados de vendas e produtos
def top_products(sales, products, n=5):
    temp_merge = pd.merge(sales,products, on='product_id',how='inner')
    mais_vendidos = temp_merge.groupby('product_name')['total'].sum().reset_index().sort_values(by='total', ascending=False)
    return mais_vendidos.head(n)
top_5_produtos = top_products(df_sales, df_products)

print(f"Faturamento total: R$ {faturamento_total:,.2f}")
print(f"Clientes únicos: {clientes}")
print(f"Ticket médio: R$ {val_medio:,.2f}")
print(f"Maior dia de vendas: {maior_dia_de_vendas.index[0].strftime('%d/%m/%Y')}")
