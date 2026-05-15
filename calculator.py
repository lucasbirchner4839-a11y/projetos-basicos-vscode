import tkinter as tk

# janela principal
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("400x430")

# onde os números aparecem
entrada = tk.Entry(
    janela,
    font=("Arial", 20),
    justify="right"
)

entrada.pack(fill="both", padx=10, pady=10)

# função quando clicar nos botões
def clicar(valor):
    entrada.insert(tk.END, valor)

# função para calcular
def calcular():
    conta = entrada.get()
    resultado = eval(conta)
    
    entrada.delete(0, tk.END)
    entrada.insert(0, resultado)

# função limpar
def limpar():
    entrada.delete(0, tk.END)

# frame dos botões
frame = tk.Frame(janela)
frame.pack()

# botões
botoes = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "+", "="
]

linha = 0
coluna = 0

for botao in botoes:

    if botao == "=":
        comando = calcular
    else:
        comando = lambda x=botao: clicar(x)

    b = tk.Button(
        frame,
        text=botao,
        width=5,
        height=2,
        font=("Arial", 18),
        command=comando
    )

    b.grid(row=linha, column=coluna, padx=5, pady=5)

    coluna += 1

    if coluna > 3:
        coluna = 0
        linha += 1

# botão limpar
limpar_botao = tk.Button(
    janela,
    text="Limpar",
    font=("Arial", 16),
    command=limpar
)

limpar_botao.pack(pady=10)

# loop da janela
janela.mainloop()
