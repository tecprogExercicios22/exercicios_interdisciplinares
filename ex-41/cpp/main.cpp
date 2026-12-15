#include <stdio.h>
#include <math.h>
#include <iostream>
using namespace std;

class Movimento{
private:
    double v0;
    double tTotal;

public:
    Movimento(double v0, double tTotal){
        this->v0 = v0;
        this->tTotal = tTotal;
    }

    double deslocamentoAnalitico(){
        return v0 * (pow(2, tTotal) - 1) / log(2);
    }

    double simular(double dt){
        double deslocamento = 0, v = v0;
        int passos = round(tTotal / dt);
        for(int i = 0; i < passos; i++){
            deslocamento += v * dt;
            v *= pow(2, dt);
        }
        return deslocamento;
    }

    double getTempo(){
        return tTotal;
    }
};

int main(){
    Movimento movimento(2, 10);
    double analitico = movimento.deslocamentoAnalitico();
    cout << "Analitico: deslocamento = " << analitico << " m, velocidade media = " << analitico / movimento.getTempo() << " m/s" << endl;
    double dts[] = {1, 0.5, 0.25, 0.1};
    for(int i = 0; i < 4; i++){
        double d = movimento.simular(dts[i]);
        cout << "dt = " << dts[i] << ": deslocamento = " << d << " m, velocidade media = " << d / movimento.getTempo()
             << " m/s, erro = " << fabs(d - analitico) / analitico * 100 << "%" << endl;
    }
    return 0;
}
