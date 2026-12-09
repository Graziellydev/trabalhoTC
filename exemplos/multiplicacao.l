# Multiplica X1 * X2 em Y e preserva as duas entradas.
# Z1 e contador temporario da multiplicacao; Z2 e a condicao sempre verdadeira.
# Z3 guarda uma copia de X1 para contar as repeticoes; Z4 ajuda a restaurar X1.
Z2 <- Z2 + 1

# Copia X1 para Z3 e Z4, sem perder o valor original de X1.
[L5] IF X1 != 0 GOTO L6
IF Z2 != 0 GOTO L7

[L6] X1 <- X1 - 1
Z3 <- Z3 + 1
Z4 <- Z4 + 1
IF X1 != 0 GOTO L6

# Restaura X1 usando Z4.
[L7] IF Z4 != 0 GOTO L8
IF Z2 != 0 GOTO L1

[L8] Z4 <- Z4 - 1
X1 <- X1 + 1
IF Z4 != 0 GOTO L8

# Para cada unidade de Z3, soma X2 em Y.
[L1] IF Z3 != 0 GOTO L2
IF Z2 != 0 GOTO L4

[L2] IF X2 != 0 GOTO L3
IF Z2 != 0 GOTO L4

[L3] X2 <- X2 - 1
Y <- Y + 1
Z1 <- Z1 + 1
IF X2 != 0 GOTO L3

# Restaura X2 a partir de Z1.
[L9] Z1 <- Z1 - 1
X2 <- X2 + 1
IF Z1 != 0 GOTO L9

Z3 <- Z3 - 1
IF Z3 != 0 GOTO L1

[L4] Z2 <- Z2 + 1
