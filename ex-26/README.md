### Exercicio 26

__Fazer um sistema de calculadora simples, composto das seguintes classes:__
* __`CalcControle`: controle da calculadora ("processador"), com os métodos `executar()` e `_opera(opn1, opn2, op)`.__
* __`CalcDados`: armazena os dois operandos (float) e a operação atual (char), com `setOperando(i, valor)`, `getOperando(i)`, `setOperacao(op)` e `getOperacao()`.__
* __`CalcInterface`: coleta e exibe informações ao usuário, com `recebeOperando(i)`, `recebeOperacao()` e `mostraResultado(res)`.__
* __`Principal`: instancia os objetos de controle, dados e interface e cria as associações entre eles.__
