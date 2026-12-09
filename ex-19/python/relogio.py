import tkinter as tk
from datetime import datetime

class Relogio():
    """Interface gráfica de relógio exibindo data e hora atuais em grid 2x2"""
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Relógio")
        self.janela.resizable(False, False)

        self.frame = tk.Frame(self.janela, padx=20, pady=15)
        self.frame.pack()

        self.label_texto_data = tk.Label(self.frame, text="Data:", font=("Arial", 14, "bold"))
        self.label_texto_data.grid(row=0, column=0, sticky="e", padx=8, pady=6)

        self.label_data = tk.Label(self.frame, text="", font=("Arial", 14), width=12, anchor="w")
        self.label_data.grid(row=0, column=1, sticky="w", padx=8, pady=6)

        self.label_texto_hora = tk.Label(self.frame, text="Hora: ", font=("Arial", 14, "bold"))
        self.label_texto_hora.grid(row=1, column=0, sticky="e", padx=8, pady=6)

        self.label_hora = tk.Label(self.frame, text="", font=("Arial", 14), width=12, anchor="w")
        self.label_hora.grid(row=1, column=1, sticky="w", padx=8, pady=6)

        self.id_agendamento = None

    def atualizarRelogio(self):
        """Obtém data e hora atuais e atualiza os labels correspondentes"""
        agora = datetime.now()
        self.label_data.config(text=agora.strftime("%d/%m/%Y"))
        self.label_hora.config(text=agora.strftime("%H:%M:%S"))
        self.id_agendamento = self.janela.after(1000, self.atualizarRelogio)

    def iniciar(self):
        """Preenche a data e hora iniciais e inicia o loop principal da janela"""
        self.atualizarRelogio()
        self.janela.mainloop()
