from pathlib import Path
import pandas as pd

arquivo_bcb = Path(r"D:\Project\VS Code\Projeto\data\raw\bcb_tabela.csv") # Pasta do arquivo que quero pegar
arquivo_ibge = Path(r"D:\Project\VS Code\Projeto\data\raw\ibge_tabela.xlsx") # Pasta do arquivo que quero pegar

df_bcb = pd.read_csv(arquivo_bcb, encoding="cp1252") # Lê o arquivo CSV usando a codificação UTF-8 com BOM
df_ibge = pd.read_excel(arquivo_ibge, engine='openpyxl')  # Lê o arquivo XLSX usando o engine 'openpyxl', em outras palavras é a representação do arquivo XLSX em um DataFrame do pandas
df_ibge = df_ibge.astype("string")# Converter todas as colunas para string, desta forma poderei converter pro parquet

print("\nInformações do Banco Central:")
print(df_bcb.info())

print("\nValores nulos:")
print(df_bcb.isnull().sum())

print("\nDuplicidades:")
print(df_bcb.duplicated().sum())

print("\nInformações do IBGE:")
print(df_ibge.info())

print("\nValores nulos:")
print(df_ibge.isnull().sum())

print("\nDuplicidades:")
print(df_ibge.duplicated().sum())

pasta_processed = Path(r"D:\Project\VS Code\Projeto\data\processed") # Define a pasta onde os arquivos convertidos serão salvos
pasta_processed.mkdir(parents=True, exist_ok=True) # Cria a pasta caso ela ainda não exista (Codigo obrigatorio junto com o de cima, caso contrario o codigo abaixo nao vai funcionar)

df_ibge.to_csv(pasta_processed / "ibge_processado.csv", index=False, encoding="utf-8-sig") # Converte os dados do IBGE para CSV
df_ibge.to_parquet(pasta_processed / "ibge_processado.parquet", index=False) # Converte os dados do IBGE para Parquet
df_bcb.to_parquet(pasta_processed / "bcb_processado.parquet", index=False) # Converte os dados do BCB para Parquet
df_bcb.to_csv(pasta_processed / "bcb_processado.csv", index=False, encoding="utf-8-sig") # Converte os dados do BCB para CSV (copia e cola)

print("Conversão dos arquivos concluída!") #Confirmação de que a conversão foi concluída com sucesso