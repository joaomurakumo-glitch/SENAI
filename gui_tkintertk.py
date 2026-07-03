import tkinter as tk
from tkinter import Tk


janela = tk.Tk()
janela.title("Financiamento de imóveis")
janela.geometry("400x200")

label = tk.Label(janela, text="olá!", font=("Arial", 20))
label.pack(pady=20, padx=20)
texto = tk.entry(janela, width=20)
label.pack(pady=30)

# loop eventos
janela.mainloop()

