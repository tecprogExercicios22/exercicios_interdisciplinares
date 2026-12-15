#include <stdio.h>
#include <string>
#include <fstream>
#include <iostream>
using namespace std;

class EscritorNotas{
public:
    void escrever(string arquivo){
        ofstream saida(arquivo, ios::binary);
        for(int i = 0; i < 3; i++){
            string nome;
            int codigo, n1, n2;
            cout << "Nome do aluno " << i + 1 << ": ";
            cin >> ws;
            getline(cin, nome);
            cout << "Codigo: ";
            cin >> codigo;
            cout << "Nota 1: ";
            cin >> n1;
            cout << "Nota 2: ";
            cin >> n2;
            int tamanho = nome.length();
            saida.write((char*)&tamanho, sizeof(int));
            saida.write(nome.c_str(), tamanho);
            saida.write((char*)&codigo, sizeof(int));
            saida.write((char*)&n1, sizeof(int));
            saida.write((char*)&n2, sizeof(int));
        }
        saida.close();
    }
};

class LeitorNotas{
public:
    void ler(string arquivo){
        ifstream entrada(arquivo, ios::binary);
        if(!entrada){
            cout << "Arquivo nao encontrado." << endl;
            return;
        }
        int tamanho, codigo, n1, n2, quantidade = 0;
        float soma = 0;
        while(entrada.read((char*)&tamanho, sizeof(int))){
            string nome(tamanho, ' ');
            entrada.read(&nome[0], tamanho);
            entrada.read((char*)&codigo, sizeof(int));
            entrada.read((char*)&n1, sizeof(int));
            entrada.read((char*)&n2, sizeof(int));
            float media = (n1 + n2) / 2.0;
            soma += media;
            quantidade++;
            cout << nome << " (" << codigo << ") - media " << media << ": ";
            if(media >= 6) cout << "aprovado" << endl;
            else if(media >= 4) cout << "exame" << endl;
            else cout << "reprovado" << endl;
        }
        entrada.close();
        if(quantidade)
            cout << "Media da turma: " << soma / quantidade << endl;
    }
};

int main(){
    int opcao;
    cout << "1 - Escrever" << endl << "2 - Ler" << endl;
    cin >> opcao;
    if(opcao == 1){
        EscritorNotas escritor;
        escritor.escrever("notas.bin");
    }
    else if(opcao == 2){
        LeitorNotas leitor;
        leitor.ler("notas.bin");
    }
    else
        cout << "Opcao invalida." << endl;
    return 0;
}
