#include <stdio.h>
#include <string>
#include <vector>
#include <iostream>
using namespace std;

class Aluno{
private:
    string nome;
    int nota1;
    int nota2;

public:
    Aluno(string nome, int nota1, int nota2){
        this->nome = nome;
        this->nota1 = nota1;
        this->nota2 = nota2;
    }

    string getNome(){
        return nome;
    }

    float getMedia(){
        return (nota1 + nota2) / 2.0;
    }
};

class Controle{
private:
    vector<Aluno> alunos;

public:
    void lerAlunos(){
        string nome;
        int n1, n2;
        while(true){
            cout << "Nome do aluno (fim para encerrar): ";
            cin >> ws;
            getline(cin, nome);
            if(nome == "fim") break;
            cout << "Nota 1: ";
            cin >> n1;
            cout << "Nota 2: ";
            cin >> n2;
            alunos.push_back(Aluno(nome, n1, n2));
        }
    }

    void mostrarResultados(){
        if(alunos.empty()) return;
        float soma = 0;
        int aprovados = 0, final = 0, reprovados = 0;
        for(int i = 0; i < alunos.size(); i++){
            float media = alunos[i].getMedia();
            soma += media;
            if(media >= 60) aprovados++;
            else if(media >= 50) final++;
            else reprovados++;
        }
        float mediaTurma = soma / alunos.size();
        cout << "Media da turma: " << mediaTurma << endl;
        cout << "Aprovados: " << aprovados << endl;
        cout << "Final: " << final << endl;
        cout << "Reprovados: " << reprovados << endl;
        cout << "Abaixo da media da turma:" << endl;
        for(int i = 0; i < alunos.size(); i++)
            if(alunos[i].getMedia() < mediaTurma)
                cout << "  " << alunos[i].getNome() << endl;
    }
};

int main(){
    Controle controle;
    controle.lerAlunos();
    controle.mostrarResultados();
    return 0;
}
