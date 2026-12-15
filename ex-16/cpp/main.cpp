#include <stdio.h>
#include <string>
#include <iostream>
using namespace std;

class Conversor{
public:
    long binarioParaDecimal(string binario){
        long decimal = 0;
        for(int i = 0; i < binario.length(); i++)
            decimal = decimal * 2 + (binario[i] - '0');
        return decimal;
    }

    string decimalParaBinario(long decimal){
        if(decimal == 0) return "0";
        string binario = "";
        while(decimal > 0){
            binario = (char)('0' + decimal % 2) + binario;
            decimal /= 2;
        }
        return binario;
    }
};

int main(){
    Conversor conversor;
    int opcao = -1;
    while(opcao != 0){
        cout << "1 - Binario para decimal" << endl;
        cout << "2 - Decimal para binario" << endl;
        cout << "0 - Sair" << endl;
        cin >> opcao;
        if(opcao == 1){
            string binario;
            cout << "Binario: ";
            cin >> binario;
            cout << "Decimal: " << conversor.binarioParaDecimal(binario) << endl;
        }
        else if(opcao == 2){
            long decimal;
            cout << "Decimal: ";
            cin >> decimal;
            cout << "Binario: " << conversor.decimalParaBinario(decimal) << endl;
        }
    }
    return 0;
}
