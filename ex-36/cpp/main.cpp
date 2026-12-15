#include <stdio.h>
#include <math.h>
#include <string>
#include <sstream>
#include <fstream>
#include <iostream>
using namespace std;

class SistemaLinear{
private:
    double m[10][11];
    int n;

public:
    SistemaLinear(){
        n = 0;
    }

    bool ler(string arquivo){
        ifstream entrada(arquivo);
        if(!entrada) return false;
        string linha;
        while(getline(entrada, linha) && n < 10){
            stringstream ss(linha);
            double valor;
            int j = 0;
            while(ss >> valor && j < 11)
                m[n][j++] = valor;
            if(j) n++;
        }
        return n > 0;
    }

    bool resolver(double* x){
        for(int i = 0; i < n; i++){
            int pivo = i;
            for(int k = i + 1; k < n; k++)
                if(fabs(m[k][i]) > fabs(m[pivo][i])) pivo = k;
            if(fabs(m[pivo][i]) < 1e-12) return false;
            for(int j = 0; j <= n; j++){
                double aux = m[i][j];
                m[i][j] = m[pivo][j];
                m[pivo][j] = aux;
            }
            for(int k = i + 1; k < n; k++){
                double fator = m[k][i] / m[i][i];
                for(int j = i; j <= n; j++)
                    m[k][j] -= fator * m[i][j];
            }
        }
        for(int i = n - 1; i >= 0; i--){
            x[i] = m[i][n];
            for(int j = i + 1; j < n; j++)
                x[i] -= m[i][j] * x[j];
            x[i] /= m[i][i];
        }
        return true;
    }

    int getN(){
        return n;
    }
};

int main(){
    SistemaLinear sistema;
    double x[10];
    if(!sistema.ler("sistema.txt")){
        cout << "Erro ao ler o arquivo." << endl;
        return 0;
    }
    if(!sistema.resolver(x)){
        cout << "Sistema sem solucao unica." << endl;
        return 0;
    }
    for(int i = 0; i < sistema.getN(); i++)
        cout << "x" << i + 1 << " = " << x[i] << endl;
    return 0;
}
