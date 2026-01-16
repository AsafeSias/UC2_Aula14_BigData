import numpy as np
import pandas as pd 
import os

def formatar_real(valor):
    return f'R$ {valor:,.2f}'.replace(".","X").replace(",",".").replace("X",",")

    

os.system('cls')
df_planilha_produtos = pd.read_csv('./Aula03/planilha_moveis.csv')
print(df_planilha_produtos)

df_planilha_produtos['Total de vendas'] = (
    df_planilha_produtos['Vendidos'] * df_planilha_produtos['Preco']
)

total_vendas = df_planilha_produtos['Total de vendas'].sum()
maior_venda = df_planilha_produtos['Total de vendas'].max()
menor_venda = df_planilha_produtos['Total de vendas'].min()
media_vendas = df_planilha_produtos['Total de vendas'].mean()
mediana_vendas = df_planilha_produtos['Total de vendas'].median()


print(59*"=")
print('\nResumo: (R$)')
print(f'Total das vendas:   {formatar_real(total_vendas)}')
print(f'Maior venda:        {formatar_real(maior_venda)}')
print(f'Menor venda:        {formatar_real(menor_venda)}')
print(f'Media das vendas:   {formatar_real(media_vendas)}')
print(f'Mediana das vendas: {formatar_real(mediana_vendas)}')