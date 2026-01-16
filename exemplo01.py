import numpy as np
import pandas as pd 
import os

os.system('cls')
df_planilha_custos = pd.read_csv('./Aula03/planilha_de_custos.csv')
# print(df_planilha_custos)
# print(df_planilha_custos.head(10))

df_planilha_custos['Custo Total (R$)'] = (
    df_planilha_custos['Preco de Compra (R$)'] +
    (df_planilha_custos['Preco de Compra (R$)'] * df_planilha_custos['Imposto (%)']) / 100 +
    df_planilha_custos['Frete (R$)'] +
    df_planilha_custos['Taxa Operacional (R$)']
).round(2)

# print(df_planilha_custos[['Produto','Custo Total (R$)']].head())


# total_custos = df_planilha_custos['Custo Total (R$)'].sum()
# media_custos = df_planilha_custos['Custo Total (R$)'].mean()
# maior_custo = df_planilha_custos['Custo Total (R$)'].min()
# menor_custo = df_planilha_custos['Custo Total (R$)'].max()

# print(50*"=")
# print('\nResumo: (R$)')
# print(f'Total:{total_custos}')
# print(f'Média Custo:{media_custos}')
# print(f'Menor Custo:{maior_custo}')
# print(f'Maior Custo:{menor_custo}')

#-------------------- Medidas Estatísticas - Biblioteca Numpy ------------ #

array_custo_total = np.array(df_planilha_custos['Custo Total (R$)'])
# print(array_custo_total)

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

#Calculando os Quartis
q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print('\nMedidas Estatísticas')
print(50*"=")
print(f'Media:{media:.2f}')
print(f'Mediana:{mediana:.2f}')
print(f'Q1:{q1:.2f}')
print(f'Q2:{q2:.2f}')
print(f'Q3:{q3:.2f}')
print(50*"=")