#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#include <vector>
#include <iostream>
using namespace std;

class JogoMemoria{
private:
    vector<int> sequencia;

    void mostrarBotoes(){
        cout << "[1] [2] [3] [4] [5]" << endl;
    }

    void mostrarSequencia(){
        for(int i = 0; i < sequencia.size(); i++){
            cout << "Botao: " << sequencia[i] << flush;
            sleep(1);
            cout << "\r           \r" << flush;
        }
    }

public:
    JogoMemoria(){
        srand(time(NULL));
    }

    void jogar(){
        bool errou = false;
        while(!errou){
            sequencia.push_back(rand() % 5 + 1);
            cout << "Rodada " << sequencia.size() << endl;
            mostrarSequencia();
            mostrarBotoes();
            cout << "Repita a sequencia: ";
            for(int i = 0; i < sequencia.size(); i++){
                int botao;
                cin >> botao;
                if(botao != sequencia[i]){
                    errou = true;
                    break;
                }
            }
        }
        cout << "Fim de jogo! Voce acertou " << sequencia.size() - 1 << " rodadas." << endl;
    }
};

int main(){
    JogoMemoria jogo;
    jogo.jogar();
    return 0;
}
