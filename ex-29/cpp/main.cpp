#include <stdio.h>
#include <string>
#include <iostream>
using namespace std;

class Pessoa{
protected:
    string nome;
    int idade;

public:
    Pessoa(string nome, int idade){
        this->nome = nome;
        this->idade = idade;
    }

    virtual ~Pessoa(){}

    virtual void mostraDados(){
        cout << "Nome: " << nome << endl;
        cout << "Idade: " << idade << endl;
    }
};

class Aluno : public Pessoa{
private:
    string curso;

public:
    Aluno(string nome, int idade, string curso) : Pessoa(nome, idade){
        this->curso = curso;
    }

    void mostraDados(){
        Pessoa::mostraDados();
        cout << "Curso: " << curso << endl;
    }
};

int main(){
    Pessoa* pessoa;
    string nome, curso;
    int idade, opcao;
    cout << "1 - Pessoa" << endl << "2 - Aluno" << endl;
    cin >> opcao;
    cout << "Nome: ";
    cin >> ws;
    getline(cin, nome);
    cout << "Idade: ";
    cin >> idade;
    if(opcao == 2){
        cout << "Curso: ";
        cin >> ws;
        getline(cin, curso);
        pessoa = new Aluno(nome, idade, curso);
    }
    else
        pessoa = new Pessoa(nome, idade);
    pessoa->mostraDados();
    delete pessoa;
    return 0;
}
