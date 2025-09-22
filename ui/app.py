import tkinter as tk
from tkinter import messagebox
from models.categoria import Categoria
from models.desktop import Desktop
from models.notebook import Notebook

def iniciar_interface():
    def cadastrarDesktop():
        cat = Categoria(1, "Desktop")
        d = Desktop(entryModelo.get(), entryCor.get(), entryPreco.get(), cat, entryExtra.get())
        messagebox.showinfo("Sucesso", d.cadastrar() + "\n" + d.getInformacoes())

    def cadastrarNotebook():
        cat = Categoria(2, "Notebook")
        n = Notebook(entryModelo.get(), entryCor.get(), entryPreco.get(), cat, entryExtra.get())
        messagebox.showinfo("Sucesso", n.cadastrar() + "\n" + n.getInformacoes())

    root = tk.Tk()
    root.title("Cadastro de Produtos")

    tk.Label(root, text="Modelo:").grid(row=0, column=0)
    entryModelo = tk.Entry(root)
    entryModelo.grid(row=0, column=1)

    tk.Label(root, text="Cor:").grid(row=1, column=0)
    entryCor = tk.Entry(root)
    entryCor.grid(row=1, column=1)

    tk.Label(root, text="Preço:").grid(row=2, column=0)
    entryPreco = tk.Entry(root)
    entryPreco.grid(row=2, column=1)

    tk.Label(root, text="Potência Fonte / Tempo Bateria:").grid(row=3, column=0)
    entryExtra = tk.Entry(root)
    entryExtra.grid(row=3, column=1)

    btnDesktop = tk.Button(root, text="Cadastrar Desktop", command=cadastrarDesktop)
    btnDesktop.grid(row=4, column=0)

    btnNotebook = tk.Button(root, text="Cadastrar Notebook", command=cadastrarNotebook)
    btnNotebook.grid(row=4, column=1)

    root.mainloop()
