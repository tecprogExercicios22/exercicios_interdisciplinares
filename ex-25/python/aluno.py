class Aluno():
    """Representa um aluno com código, nome e duas notas parciais (0 a 100)"""
    def __init__(self, codigo: int, nome: str = "", nota1: int = 0, nota2: int = 0):
        self.codigo = codigo
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2

    def setNome(self, nome: str):
        self.nome = nome

    def getNome(self) -> str:
        return self.nome

    def getCodigo(self) -> int:
        return self.codigo

    def setNota1(self, nota: int):
        self.nota1 = nota

    def getNota1(self) -> int:
        return self.nota1

    def setNota2(self, nota: int):
        self.nota2 = nota

    def getNota2(self) -> int:
        return self.nota2

    def calculaMedia(self) -> float:
        return (self.nota1 + self.nota2) / 2


class Controle():
    """Controla a leitura dos alunos e o cálculo das estatísticas da turma"""
    def __init__(self):
        self.alunos = []

    def lerNota(self, mensagem: str) -> int:
        """Lê uma nota inteira válida no intervalo de 0 a 100"""
        while True:
            try:
                nota = int(input(mensagem))
                if 0 <= nota <= 100:
                    return nota
                print("A nota deve estar entre 0 e 100.")
            except ValueError:
                print("Valor inválido inserido.")

    def cadastrarAlunos(self):
        """Solicita dados dos alunos até que o nome informado seja 'fim'"""
        codigo = 1
        while True:
            nome = input("Digite o nome do aluno (ou 'fim' para encerrar): ").strip()
            if nome.lower() == "fim":
                break
            if nome == "":
                print("Nome inválido.")
                continue

            nota1 = self.lerNota("Digite a primeira nota parcial (0 a 100): ")
            nota2 = self.lerNota("Digite a segunda nota parcial (0 a 100): ")
            self.alunos.append(Aluno(codigo, nome, nota1, nota2))
            codigo += 1

    def exibirRelatorio(self):
        """Calcula e exibe a média da turma, situações e alunos abaixo da média"""
        if not self.alunos:
            print("Nenhum aluno cadastrado.")
            return

        media_turma = sum(a.calculaMedia() for a in self.alunos) / len(self.alunos)
        aprovados = 0
        final = 0
        reprovados = 0

        for aluno in self.alunos:
            media = aluno.calculaMedia()
            if media < 50:
                reprovados += 1
            elif media < 60:
                final += 1
            else:
                aprovados += 1

        print(f"\nMédia da turma: {media_turma:.2f}")
        print(f"Aprovados: {aprovados}")
        print(f"Final: {final}")
        print(f"Reprovados: {reprovados}")

        abaixo = [a for a in self.alunos if a.calculaMedia() < media_turma]
        print("Códigos dos alunos abaixo da média da turma:")
        if not abaixo:
            print("\tNenhum aluno ficou abaixo da média da turma.")
        else:
            for aluno in abaixo:
                print(f"\tCódigo {aluno.getCodigo()} - {aluno.getNome()} (Média: {aluno.calculaMedia():.2f})")
