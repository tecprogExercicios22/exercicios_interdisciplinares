import tkinter as tk

class Conversor():
    """Interface gráfica para conversão entre base binária e base decimal"""
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Conversor Binário - Decimal")
        self.janela.resizable(False, False)

        self.frame = tk.Frame(self.janela, padx=15, pady=15)
        self.frame.pack()

        tk.Label(self.frame, text="Binário:", font=("Arial", 11)).grid(row=0, column=0, sticky="e", pady=5)
        self.entrada_binario = tk.Entry(self.frame, width=25, font=("Arial", 11))
        self.entrada_binario.grid(row=0, column=1, padx=8, pady=5)

        tk.Label(self.frame, text="Decimal:", font=("Arial", 11)).grid(row=1, column=0, sticky="e", pady=5)
        self.entrada_decimal = tk.Entry(self.frame, width=25, font=("Arial", 11))
        self.entrada_decimal.grid(row=1, column=1, padx=8, pady=5)

        self.botao_bin_dec = tk.Button(
            self.frame,
            text="Binário -> Decimal",
            command=self.converterBinarioParaDecimal,
            width=18
        )
        self.botao_bin_dec.grid(row=2, column=0, padx=5, pady=10)

        self.botao_dec_bin = tk.Button(
            self.frame,
            text="Decimal -> Binário",
            command=self.converterDecimalParaBinario,
            width=18
        )
        self.botao_dec_bin.grid(row=2, column=1, padx=5, pady=10)

    def binarioParaDecimal(self, valor_binario: str) -> str:
        """Converte uma string binária em string decimal (vazio equivale a 0)"""
        texto = valor_binario.strip()
        if texto == "":
            return "0"
        return str(int(texto, 2))

    def decimalParaBinario(self, valor_decimal: str) -> str:
        """Converte uma string decimal em string binária (vazio equivale a 0)"""
        texto = valor_decimal.strip()
        if texto == "":
            return "0"
        numero = int(texto)
        return format(numero, "b")

    def converterBinarioParaDecimal(self):
        """Lê a caixa binária e preenche a caixa decimal"""
        resultado = self.binarioParaDecimal(self.entrada_binario.get())
        self.entrada_decimal.delete(0, tk.END)
        self.entrada_decimal.insert(0, resultado)

    def converterDecimalParaBinario(self):
        """Lê a caixa decimal e preenche a caixa binária"""
        resultado = self.decimalParaBinario(self.entrada_decimal.get())
        self.entrada_binario.delete(0, tk.END)
        self.entrada_binario.insert(0, resultado)

    def iniciar(self):
        """Inicia o loop principal da interface gráfica"""
        self.janela.mainloop()
