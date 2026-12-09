from empregado import Empregado

class Principal():
    """Classe principal para cadastrar, ordenar por bubble-sort e remover empregado por CPF"""
    def __init__(self, quantidade=5):
        self.quantidade = quantidade
        self.empregados = []

    def cadastrarEmpregados(self):
        for i in range(self.quantidade):
            print(f"\n--- Empregado {i + 1} ---")
            nome = input("Digite o nome: ").strip()
            cpf = input("Digite o CPF: ").strip()
            while True:
                try:
                    salario = float(input("Digite o salário: "))
                    break
                except ValueError:
                    print("Salário inválido. Tente novamente.")
            self.empregados.append(Empregado(nome, cpf, salario))

    def bubbleSortSalario(self):
        """Ordena a lista de empregados em ordem crescente de salário usando bubble-sort"""
        n = len(self.empregados)
        for i in range(n - 1):
            trocou = False
            for j in range(n - 1 - i):
                if self.empregados[j].getSalario() > self.empregados[j + 1].getSalario():
                    self.empregados[j], self.empregados[j + 1] = self.empregados[j + 1], self.empregados[j]
                    trocou = True
            if not trocou:
                break

    def removerPorCpf(self, cpf: str) -> bool:
        """Remove o primeiro empregado cujo CPF corresponde ao informado"""
        for i, emp in enumerate(self.empregados):
            if emp.getCpf() == cpf:
                self.empregados.pop(i)
                return True
        return False

    def exibirEmpregados(self):
        if not self.empregados:
            print("(Nenhum empregado na lista)")
            return
        for emp in self.empregados:
            print(f"\t{emp}")

    def executar(self):
        self.cadastrarEmpregados()
        self.bubbleSortSalario()

        print("\nEmpregados ordenados por salário (bubble-sort):")
        self.exibirEmpregados()

        cpf_remover = input("\nDigite o CPF do empregado a ser removido: ").strip()
        if self.removerPorCpf(cpf_remover):
            print(f"Empregado com CPF {cpf_remover} removido com sucesso.")
        else:
            print(f"CPF {cpf_remover} não encontrado.")

        print("\nLista resultante de empregados:")
        self.exibirEmpregados()
