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
    Pessoa(string nome, int dia, int mes, int ano){
        this->nome = nome;
        diaNasc = dia;
        mesNasc = mes;
        anoNasc = ano;
        idade = 0;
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
    Pessoa einstein("Albert Einstein", 14, 3, 1879);
    Pessoa newton("Isaac Newton", 4, 1, 1643);
    einstein.calculaIdade(15, 12, 2026);
    newton.calculaIdade(15, 12, 2026);
    cout << einstein.informaNome() << " teria " << einstein.informaIdade() << " anos." << endl;
    cout << newton.informaNome() << " teria " << newton.informaIdade() << " anos." << endl;
    return 0;
}
