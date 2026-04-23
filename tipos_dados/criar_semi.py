#dados semi estruturados 
# json
import pandas as pd

dados_json = {
    "Nome":  ["Arthur", "Gustavo Giglio" , "Thyérrisson" , "Matheus" , "Gustavo Rodrigues" , "Gustavo Zacharin", "Thomas"],
    "Idade":  [18, 19 , 19 , 18 , 18 , 18, 18],
    "Cidade": ["São Bernardo do Campo", "São Caetano do sul", "São Paulo", "Diadema", "Manaus", "São João do Oriente", "Belo Horizonte"]
}

df_json = pd.DataFrame(dados_json)

df_json.to_json("dadosSemi.json", orient="records", lines=False)