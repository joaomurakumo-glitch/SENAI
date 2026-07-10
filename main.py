import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
#janela princiapal 

janela  = tk.Tk()
janela.title("sistema de login")
janela.geometry("350x200")

#funçao login

def login():
    usuario = edt_login.get()
    senha = edt_senha.get()
    
    if usuario == "fudencio" and senha == "123":
        #messagebox.showinfo("Liberado Pra comer sua MAE 😈", 
        # else:
        nova_janela = tk.Toplevel()
        nova_janela.title("menu principal")
        nova_janela.geometry("350x200")

        ibl_boas_vindas = ttk.Label(
            nova_janela,
            text=f"Bem Vindo, {usuario}! Preparado Pra Comerem a Sua MAE KKKKKKKKKKK!",
            font=("Ariel", 14, "bold")
        )
        ibl_boas_vindas.pack(pady=30)
        
        
    else:                         
        messagebox.showerror("Erro","acesso negado NAO Ta Liberado Pra comer AINDA😈!")
    #login

lbl_login = tk .Label(janela, text= "login:")
lbl_login.grid( row=0, column=0, padx= 10, pady= 10)   
        #campo de entrada de texto login
edt_login = tk.Entry(janela, width= 35,)
edt_login.grid(row=0, column=1, padx= 10, pady=10)
#============================================================================================================================================
#senha

lbl_senha = tk .Label(janela, text= "senha:")
lbl_senha.grid( row=1, column=1, padx= 10, pady= 10)   
        #campo de entrada de texto senha
edt_senha = tk.Entry(janela, width= 35,show="*")
edt_senha.grid(row=1, column=1, padx= 10, pady=10, )

# Botao Login

btn_login = tk.Button(janela, text= "login", command= login)

btn_login.grid(row=2, column= 0, columnspan= 2,) #mesclar a linha 2 coluna 0 com a coluna 1

janela.mainloop()
