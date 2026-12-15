#include <stdio.h>
#include <iostream>
using namespace std;

class Calculadora{
public:
    void desenhar(){
        cout << "+-------------------+" << endl;
        cout << "|                 0 |" << endl;
        cout << "+-------------------+" << endl;
        cout << "| [7] [8] [9] | [+] |" << endl;
        cout << "| [4] [5] [6] |     |" << endl;
        cout << "| [1] [2] [3] | [-] |" << endl;
        cout << "| [0] [.] [=] |     |" << endl;
        cout << "+-------------------+" << endl;
        cout << "|   [*]     [/]     |" << endl;
        cout << "+-------------------+" << endl;
    }
};

int main(){
    Calculadora calculadora;
    calculadora.desenhar();
    return 0;
}
