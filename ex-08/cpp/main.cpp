#include <stdio.h>
#include <string>
#include <iostream>
using namespace std;

class Criptografia{
private:
    string mensagem;
    int k;

    int paraNumero(char c){
        if(c == ' ') return 0;
        return c - 'a' + 1;
    }

    char paraLetra(int n){
        if(n == 0) return ' ';
        return 'a' + n - 1;
    }

public:
    Criptografia(string mensagem, int k){
        this->mensagem = "";
        this->k = k;
        for(int i = 0; i < mensagem.length(); i++){
            char c = tolower(mensagem[i]);
            if((c >= 'a' && c <= 'z') || c == ' ')
                this->mensagem += c;
        }
    }

    string criptografar(){
        string resultado = "";
        for(int i = 0; i < mensagem.length(); i++){
            int n = (paraNumero(mensagem[i]) + k) % 27;
            if(n < 0) n += 27;
            resultado += paraLetra(n);
        }
        return resultado;
    }
};

int main(){
    string mensagem;
    int k;
    cout << "Digite a mensagem: ";
    getline(cin, mensagem);
    cout << "Digite a chave: ";
    cin >> k;
    Criptografia cripto(mensagem, k);
    cout << cripto.criptografar() << endl;
    return 0;
}
