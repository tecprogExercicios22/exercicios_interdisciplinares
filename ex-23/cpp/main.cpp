#include <stdio.h>
#include <string>
#include <iostream>
using namespace std;

class Universidade{
private:
    string nome;

public:
    Universidade(string nome){
        this->nome = nome;
    }

    string informaNome(){
        return nome;
    }
};

class Pessoa{
private:
    int idade;
    int diaNasc;
    int mesNasc;
    int anoNasc;
    string nome;
    Universidade* universidade;

public:
    Pessoa(string nome, int dia, int mes, int ano){
        this->nome = nome;
        diaNasc = dia;
        mesNasc = mes;
        anoNasc = ano;
        idade = 0;
        universidade = nullptr;
    }

    void calculaIdade(int dia, int mes, int ano){
        idade = ano - anoNasc;
        if(mes < mesNasc || (mes == mesNasc && dia < diaNasc))
            idade--;
    }

    int informaIdade(){
        return idade;
    }

    string informaNome(){
        return nome;
    }

    void setUniversidade(Universidade* universidade){
        this->universidade = universidade;
    }

    void informaOndeTrabalha(){
        if(universidade)
            cout << nome << " trabalha em " << universidade->informaNome() << "." << endl;
        else
            cout << nome << " nao esta associado a uma universidade." << endl;
    }
};

int main(){
    Pessoa einstein("Albert Einstein", 14, 3, 1879);
    Pessoa newton("Isaac Newton", 4, 1, 1643);
    Universidade princeton("Princeton - Nova Jersey, Estados Unidos da America");
    Universidade cambridge("Cambridge - Inglaterra");
    einstein.setUniversidade(&princeton);
    newton.setUniversidade(&cambridge);
    einstein.informaOndeTrabalha();
    newton.informaOndeTrabalha();
    return 0;
}
