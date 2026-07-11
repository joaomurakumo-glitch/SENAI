import tkinter as tk
from tkinter import ttk, messagebox
from fpdf import FPDF


def gerar_pdf():
    # busca dados de formulário
    cliente = entrada_cliente.get()
    servico = combo_servico.get()
    valor = entrada_valor.get()

    # validação de campos
    if not cliente or not servico or not valor:
        messagebox.showerror("Erro", "Informe os campos")
        return


try:
    pdf = FPDF()
    pdf.add_page()  # adicionar pagina
    pdf.set_font('arial', size=15)
    pdf.cel(200, 10, txt="ORDEM DE SERVIÇO")
    pdf.set_font('arial', size=15)

    pdf.ln(10)
    pdf.cell(200, 10, txt=f"clinte: {cliente}", ln=1)
    pdf.cell(200, 10, txt=f"servico: {servico}", ln=1)
    pdf.cell(200, 10, txt=f"valor: {valor}", ln=1)

    pdf.output("ordem_de_servico.pdf ")
    messagebox.showinfo("Sucesso", "PDF gerado com sucesso!")

except Exception as e:
    messagebox.showerror("Erro", f"erro ao gerar_pdf: {e}")

# Criação da interface grafica (tkinter)
janela = tk.Tk()
janela.title("gerador de ordem de serviço")
janela.geometry("350x220")

tk.Label(janela, text="cliente").grid(
    row=0,
    column=0,
    padx=10,
    sticky="w",
    pady=5,
)
entrada_valor = tk.Entry(janela, width=28)
entrada_valor.grid(row=2, column=1, padx=10, pady=5)

#combobox servicos usando listas no python
sevicos =[
    "formacao de computador"
    "instalacao de windows",
    "manutencao de rede",
    "Criação de sitio",
    "suporte tecnico"
]
tk.Label(janela, text="Servico").grid(
    row=1,
    column=0,
    padx=10,
    sticky="w",
    pady=5,
)

botao_pdf = tk.Button(janela, text=" gerar PDF", command=gerar_pdf, bg='green', fg='white')
botao_pdf.grid(row=3, column=1, columnspan=2, pady=10)
janela.mainloop()
