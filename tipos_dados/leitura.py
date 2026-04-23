import pandas as pd

df_excel = pd.read_excel("tipos_dados/dadosEstruturados.xlsx", sheet_name="Planilha Estruturada")

print(df_excel)