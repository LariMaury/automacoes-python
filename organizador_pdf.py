import os
import shutil

# 1. Defina os caminhos
origem = "C:/Users/maury/Downloads"
destino = "C:/Users/maury/Documents/PDFs_Organizados"

# 2. Cria a pasta de destino caso ela não exista
if not os.path.exists(destino):
    os.makedirs(destino)
    print(f"Pasta criada em: {destino}")

# 3. Lista e move os arquivos
arquivos = os.listdir(origem)

for nome in arquivos:
    if nome.endswith(".pdf"):
        # Define o caminho completo do arquivo para mover
        caminho_origem = os.path.join(origem, nome)
        caminho_destino = os.path.join(destino, nome)
        
        # O comando que realmente move o arquivo
        shutil.move(caminho_origem, caminho_destino)
        print(f"PDF movido: {nome}")
    else:
        # Apenas para sabermos o que ele ignorou
        print(f"Ignorado (não é PDF): {nome}")

print("Tarefa concluída com sucesso!")