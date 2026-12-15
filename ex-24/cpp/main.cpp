#include <stdio.h>
#include <string>
#include <iostream>
using namespace std;

class Departamento;

class Universidade{
private:
    string nome;
    Departamento* departamentos[50];
    int quantidade;

public:
    Universidade(string nome){
        this->nome = nome;
        quantidade = 0;
    }

    string informaNome(){
        return nome;
    }

    bool adicionarDepartamento(Departamento* departamento){
        if(quantidade >= 50) return false;
        departamentos[quantidade++] = departamento;
        return true;
    }

    void listarDepartamentos();
};

class Departamento{
private:
    string nome;
    Universidade* universidade;

public:
    Departamento(string nome, Universidade* universidade){
        this->nome = nome;
        this->universidade = universidade;
        universidade->adicionarDepartamento(this);
    }

    string informaNome(){
        return nome;
    }

    Universidade* getUniversidade(){
        return universidade;
    }
};

void Universidade::listarDepartamentos(){
    cout << "Departamentos de " << nome << ":" << endl;
    for(int i = 0; i < quantidade; i++)
        cout << "  " << departamentos[i]->informaNome() << endl;
}

class Pessoa{
private:
    string nome;
    Departamento* departamento;

public:
    Pessoa(string nome){
        this->nome = nome;
        departamento = nullptr;
    }

    void setDepartamento(Departamento* departamento){
        this->departamento = departamento;
    }

    void informaOndeTrabalha(){
        if(departamento)
            cout << nome << " trabalha no departamento de " << departamento->informaNome()
                 << " da universidade " << departamento->getUniversidade()->informaNome() << "." << endl;
        else
            cout << nome << " nao esta associado a um departamento." << endl;
    }
};

int main(){
    Universidade princeton("Princeton");
    Universidade cambridge("Cambridge");
    Departamento fisicaP("Fisica", &princeton);
    Departamento matematicaP("Matematica", &princeton);
    Departamento fisicaC("Fisica", &cambridge);
    Departamento matematicaC("Matematica", &cambridge);
    Departamento astronomiaC("Astronomia", &cambridge);

    Pessoa einstein("Albert Einstein");
    Pessoa newton("Isaac Newton");
    einstein.setDepartamento(&fisicaP);
    newton.setDepartamento(&matematicaC);

    princeton.listarDepartamentos();
    cambridge.listarDepartamentos();
    einstein.informaOndeTrabalha();
    newton.informaOndeTrabalha();
    return 0;
}
