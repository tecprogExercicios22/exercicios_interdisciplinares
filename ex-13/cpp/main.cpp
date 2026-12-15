#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <iostream>
using namespace std;

class MenorQueException{};
class MaiorQueException{};

class Ex2Sorteio{
private:
    int sorteado;

    void verificar(int palpite){
        if(palpite < sorteado) throw MenorQueException();
        if(palpite > sorteado) throw MaiorQueException();
    }

public:
    Ex2Sorteio(){
        srand(time(NULL));
        sorteado = rand() % 1000;
    }

    void sorteio(){
        int palpite;
        bool achou = false;
        while(!achou){
            cout << "Digite seu palpite: ";
            cin >> palpite;
            try{
                verificar(palpite);
                achou = true;
            }
            catch(MenorQueException e){
                cout << "Quase! Um pouco mais..." << endl;
            }
            catch(MaiorQueException e){
                cout << "Quase! Um pouco menos..." << endl;
            }
        }
        cout << "Parabens! Voce acertou o numero correto: " << sorteado << endl;
    }
};

int main(){
    Ex2Sorteio ex13;
    ex13.sorteio();
    return 0;
}
