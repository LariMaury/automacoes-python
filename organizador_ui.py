import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime

def selecionar_origem():
    pasta = filedialog.askdirectory()
    entrada_origem.delete(0, tk.END)
    entrada_origem.insert(0, pasta)

def selecionar_destino():
    pasta = filedialog.askdirectory()
    entrada_destino.delete(0, tk.END)
    entrada_destino.insert(0, pasta)

def organizar():
    origem = entrada_origem.get()
    destino = entrada_destino.get()
    
    if not origem or not destino:
        messagebox.showerror("Erro", "Selecione as pastas primeiro!")
        return

    # Cria subpasta com Ano/Mês
    ano_mes = datetime.now().strftime("%Y/%m")
    caminho_final = os.path.join(destino, ano_mes)
    
    if not os.path.exists(caminho_final):
        os.makedirs(caminho_final)
        
    contagem = 0
    for nome in os.listdir(origem):
        if nome.endswith(".pdf"):
            shutil.move(os.path.join(origem, nome), os.path.join(caminho_final, nome))
            contagem += 1
    
    messagebox.showinfo("Sucesso", f"Pronto! {contagem} PDFs organizados em {ano_mes}.")

# Configuração da Janela
root = tk.Tk()
root.title("Organizador de PDFs - Maurylia")
root.geometry("400x250")

# Elementos da interface
tk.Label(root, text="Pasta de Origem:").pack(pady=5)
entrada_origem = tk.Entry(root, width=50)
entrada_origem.pack()
tk.Button(root, text="Selecionar", command=selecionar_origem).pack()

tk.Label(root, text="Pasta de Destino:").pack(pady=5)
entrada_destino = tk.Entry(root, width=50)
entrada_destino.pack()
tk.Button(root, text="Selecionar", command=selecionar_destino).pack()

tk.Button(root, text="ORGANIZAR AGORA", command=organizar, bg="green", fg="white").pack(pady=20)

root.mainloop()