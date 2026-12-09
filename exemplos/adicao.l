# Soma X1 + X2 em Y. Ao final, X1 e X2 ficam zeradas.
# Z2 funciona como uma condicao sempre verdadeira para saltos incondicionais.
Z2 <- Z2 + 1
IF X1 != 0 GOTO L1
IF Z2 != 0 GOTO L2

[L1] X1 <- X1 - 1
Y <- Y + 1
IF X1 != 0 GOTO L1
IF Z2 != 0 GOTO L2

[L2] IF X2 != 0 GOTO L3
IF Z2 != 0 GOTO L4

[L3] X2 <- X2 - 1
Y <- Y + 1
IF X2 != 0 GOTO L3

[L4] Z2 <- Z2 + 1
