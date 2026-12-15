#include <stdio.h>
#include <string>
#include <iostream>
using namespace std;

class Pessoa{
private:
    int idade;
    int diaNasc;
    int mesNasc;
    int anoNasc;
    string nome;

public:
    Pessoa(string nome){
        this->nome = nome;
        idade = 0;
    }

    void ajustaDataDeNascimento(int dia, int mes, int ano){
        diaNasc = dia;
        mesNasc = mes;
        anoNasc = ano;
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
};

int main(){
    Pessoa einstein("Albert Einstein");
    Pessoa newton("Isaac Newton");
    einstein.ajustaDataDeNascimento(14, 3, 1879);
    newton.ajustaDataDeNascimento(4, 1, 1643);
    einstein.calculaIdade(15, 12, 2026);
    newton.calculaIdade(15, 12, 2026);
    cout << einstein.informaNome() << " teria " << einstein.informaIdade() << " anos." << endl;
    cout << newton.informaNome() << " teria " << newton.informaIdade() << " anos." << endl;
    return 0;
}
