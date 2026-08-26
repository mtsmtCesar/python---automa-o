import os           #para ler pastas
import shutil       #para mover arquivos

# 1. Definir a pasta que quer limpar e para onde os arquivos vão:
PASTA_DOWNLOADS = os.path.expanduser("~/Downloads")
PASTA_IMAGEM = os.path.expanduser("~/Pictures")
PASTA_DOCUMENTOS = os.path.expanduser("~/Documents")

# 2. Liste todos os arquivos que estão na pasta de Downloads agora:
for arquivo in os.listdir(PASTA_DOWNLOADS):
    caminho_antigo = os.path.join(PASTA_DOWNLOADS, arquivo)

    # Ignora pastas, foca apenas em arquivos:
    if os.path.isfile(caminho_antigo):
        nome_minusculo = arquivo.lower()

        # 3. Identifica a extensão e move para o lugar certo
        if nome_minusculo.endswith(('.png','.jpg','.jpeg', '.txt')):
            shutil.move(caminho_antigo, os.path.join(PASTA_IMAGEM, arquivo))
            print(f"Imagem movida: {arquivo}")

        elif nome_minusculo.endswith(('.pdf', '.docx', '.xlsx', '.txt')):
            shutil.move(caminho_antigo, os.path.join(PASTA_DOCUMENTOS, arquivo))
            print(f"Documento movido: {arquivo}")

