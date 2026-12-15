#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#include <iostream>
using namespace std;

class Reflexos{
private:
    int largura;
    int altura;
    int alvoX;
    int alvoY;

    void desenhar(){
        cout << "  ";
        for(int x = 0; x < largura; x++) cout << x;
        cout << endl;
        for(int y = 0; y < altura; y++){
            cout << y << " ";
            for(int x = 0; x < largura; x++){
                if(x == alvoX && y == alvoY) cout << "O";
                else cout << ".";
            }
            cout << endl;
        }
    }

public:
    Reflexos(){
        srand(time(NULL));
        largura = 10;
        altura = 10;
    }

    void executar(){
        struct timespec inicio, fim;
        int x, y;
        cout << "Se prepare..." << endl;
        usleep((rand() % 5000) * 1000);
        alvoX = rand() % largura;
        alvoY = rand() % altura;
        desenhar();
        cout << "Digite a coluna e a linha do alvo: ";
        clock_gettime(CLOCK_MONOTONIC, &inicio);
        cin >> x >> y;
        clock_gettime(CLOCK_MONOTONIC, &fim);
        double tempo = (fim.tv_sec - inicio.tv_sec) + (fim.tv_nsec - inicio.tv_nsec) / 1000000000.0;
        if(x == alvoX && y == alvoY)
            cout << "Acertou! Tempo: " << tempo << " segundos." << endl;
        else
            cout << "Errou o alvo!" << endl;
    }
};

int main(){
    Reflexos reflexos;
    reflexos.executar();
    return 0;
}
