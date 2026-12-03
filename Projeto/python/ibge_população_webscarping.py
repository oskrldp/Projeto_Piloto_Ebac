from pathlib import Path # Manipulação de caminhos de arquivos e diretórios
import requests # Requisições HTTP para acessar a API

XLSX_URL = ("https://ftp.ibge.gov.br/Projecao_da_Populacao/Projecao_da_Populacao_2024/projecoes_2024_tab1_idade_simples.xlsx")  # URL do arquivo XLSX do IBGE com estimativas de população para 2025

resp = requests.get(XLSX_URL, stream=True, timeout=30) # Envia a solicitação para baixar o arquivo XLSX
resp.raise_for_status()  # Levanta um erro se a resposta não for bem-sucedida

OUTDIR = Path(r"D:\Project\VS Code\Projeto\data\raw")  # Diretório de saída para salvar o arquivo XLSX
XLSX_LOCAL = OUTDIR / "ibge_tabela.xlsx"  # Caminho completo do arquivo de saída
OUTDIR.mkdir(parents=True, exist_ok=True)  # Cria a pasta de destino se não existir

with open(XLSX_LOCAL, 'wb') as f:  # Abre o arquivo em modo de escrita binária
    for chunk in resp.iter_content(chunk_size=8192):  # Itera sobre os chunks do conteúdo, (significado de chunk: um pedaço do arquivo que está sendo baixado, para não sobrecarregar a memória)
        if chunk:  # Se o chunk não estiver vazio
            f.write(chunk)  # Escreve o chunk no arquivo
print(f"Arquivo XLSX salvo em: {XLSX_LOCAL}")  # Exibe no terminal o caminho do arquivo salvo