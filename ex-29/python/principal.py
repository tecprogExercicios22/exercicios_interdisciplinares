from pessoa import Pessoa, Aluno

class Principal():
    """Classe principal para demonstrar polimorfismo entre Pessoa e Aluno"""
    def __init__(self):
        self.referencia: Pessoa | None = None

    def executar(self):
        print("Deseja instanciar:")
        print("1 - Pessoa")
        print("2 - Aluno")

        try:
            opcao = int(input("Opção: "))
            if opcao == 1:
                nome = input("Digite o nome da pessoa: ")
                idade = int(input("Digite a idade da pessoa: "))
                self.referencia = Pessoa(nome, idade)
            elif opcao == 2:
                nome = input("Digite o nome do aluno: ")
                idade = int(input("Digite a idade do aluno: "))
                curso = input("Digite o curso do aluno: ")
                self.referencia = Aluno(nome, idade, curso)
            else:
                print("Opção inválida.")
                return
        except ValueError:
            print("Valor inválido inserido.")
            return

        print()
        self.referencia.mostraDados()
