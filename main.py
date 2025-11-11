import os
import shutil

pasta_origem = r"C:\Users\Felipe Brito\Downloads"

categorias = {
    'Imagens': ['.png', '.jpg', '.gif', '.jpeg'],
    'Documentos': ['.pdf', '.xml', '.html', '.xlsx', '.txt'],
    'Instaladores': ['.exe', '.msi', 'rar'],
}

for categoria in categorias:
    caminho_destino = os.path.join(pasta_origem, categoria)
    os.makedirs(caminho_destino, exist_ok=True)

for arquivo in os.listdir(pasta_origem):
    caminho_arquivo = os.path.join(pasta_origem, arquivo)

    if os.path.isdir(caminho_arquivo):
        continue

    _, extensao = os.path.splitext(arquivo)

    for categoria, extensoes in categorias.items():
        if extensao.lower() in extensoes:
            destino = os.path.join(pasta_origem, categoria, arquivo)
            shutil.move(caminho_arquivo, destino)
            print(f"Movido: {arquivo} -> {categoria}")
            break