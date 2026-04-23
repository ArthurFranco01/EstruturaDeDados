# dados estruturados
# Criação de arquivos estruturados
#pip install pandas
#pip install openpyxl  

import pandas as pd

#estrutura de dicionário
dados_planilha = {
    "Nome":  ["Arthur", "Gustavo Giglio" , "Thyérrisson" , "Matheus" , "Gustavo Rodrigues" , "Gustavo Zacharin", "Thomas"],
    "Idade":  [18, 19 , 19 , 18 , 18 , 18, 18],
    "Cidade": ["São Bernardo do Campo", "São Caetano do sul", "São Paulo", "Diadema", "Manaus", "São João do Oriente", "Belo Horizonte"]
}

df_planilha = pd.DataFrame(dados_planilha)



with pd.ExcelWriter("dadosEstruturados.xlsx") as writer:
    df_planilha.to_excel(writer,sheet_name="Planilha Estruturada", index=0)