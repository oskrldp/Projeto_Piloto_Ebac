from pathlib import Path # Manipulação de caminhos de arquivos e diretórios
import requests # Requisições HTTP para acessar a API
import pandas as pd # Manipulação e análise de dados em formato tabular

URL = ("https://api.bcb.gov.br/dados/serie/bcdata.sgs.22050/dados?formato=json")  # URL da API do Banco Central para transações Pix por município

response = requests.get(URL, timeout=30)
response.raise_for_status()  # Levanta um erro se a resposta não for bem-sucedida

#Dirertório do projeto
OUTDIR = Path(r"D:\Project\VS Code\Projeto\data\raw")
OUTFILE = OUTDIR / "bcb_tabela.csv"  # Caminho completo do arquivo de saída
OUTDIR.mkdir(parents=True, exist_ok=True)  # Cria a pasta de destino se não existir

dados = response.json() # Converte a resposta JSON em um dicionário Python

df = pd.DataFrame(dados)  # Cria um DataFrame a partir dos dados

df.to_csv(OUTFILE, index=False, encoding='utf-8-sig') # Salva o DataFrame em um arquivo CSV sem o índice

print(f"DataFrame salvo em: {OUTFILE}")  