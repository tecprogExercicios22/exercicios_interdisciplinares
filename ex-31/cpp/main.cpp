#include <stdio.h>
#include <string>
#include <iostream>
using namespace std;

class Empregado{
private:
    string nome;
    string cpf;
    float salario;

public:
    Empregado(string nome, string cpf, float salario){
        this->nome = nome;
        this->cpf = cpf;
        this->salario = salario;
    }

    string getNome(){
        return nome;
    }

    string getCpf(){
        return cpf;
    }

    float getSalario(){
        return salario;
    }
};

class Principal{
private:
    Empregado* empregados[5];
    int quantidade;

public:
    Principal(){
        quantidade = 0;
    }

    ~Principal(){
        for(int i = 0; i < quantidade; i++)
            delete empregados[i];
    }

    void lerEmpregados(){
        string nome, cpf;
        float salario;
        for(int i = 0; i < 5; i++){
            cout << "Nome: ";
            cin >> ws;
            getline(cin, nome);
            cout << "CPF: ";
            cin >> cpf;
            cout << "Salario: ";
            cin >> salario;
            empregados[quantidade++] = new Empregado(nome, cpf, salario);
        }
    }

    void ordenar(){
        for(int i = 0; i < quantidade - 1; i++){
            for(int j = 0; j < quantidade - 1 - i; j++){
                if(empregados[j]->getSalario() > empregados[j + 1]->getSalario()){
                    Empregado* aux = empregados[j];
                    empregados[j] = empregados[j + 1];
                    empregados[j + 1] = aux;
                }
            }
        }
    }

    void remover(string cpf){
        for(int i = 0; i < quantidade; i++){
            if(empregados[i]->getCpf() == cpf){
                delete empregados[i];
                for(int j = i; j < quantidade - 1; j++)
                    empregados[j] = empregados[j + 1];
                quantidade--;
                return;
            }
        }
        cout << "CPF nao encontrado." << endl;
    }

    void mostrar(){
        for(int i = 0; i < quantidade; i++)
            cout << empregados[i]->getNome() << " - " << empregados[i]->getCpf() << " - " << empregados[i]->getSalario() << endl;
    }

    void executar(){
        string cpf;
        lerEmpregados();
        ordenar();
        mostrar();
        cout << "CPF a remover: ";
        cin >> cpf;
        remover(cpf);
        mostrar();
    }
};

int main(){
    Principal principal;
    principal.executar();
    return 0;
}
