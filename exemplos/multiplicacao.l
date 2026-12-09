Z2 <- Z2 + 1

[L5] IF X1 != 0 GOTO L6
IF Z2 != 0 GOTO L7

[L6] X1 <- X1 - 1
Z3 <- Z3 + 1
Z4 <- Z4 + 1
IF X1 != 0 GOTO L6

[L7] IF Z4 != 0 GOTO L8
IF Z2 != 0 GOTO L10

[L8] Z4 <- Z4 - 1
X1 <- X1 + 1
IF Z4 != 0 GOTO L8

[L10] IF Z3 != 0 GOTO L11
IF Z2 != 0 GOTO L13

[L11] IF X2 != 0 GOTO L12
IF Z2 != 0 GOTO L13

[L12] X2 <- X2 - 1
Y <- Y + 1
Z1 <- Z1 + 1
IF X2 != 0 GOTO L12

[L9] Z1 <- Z1 - 1
X2 <- X2 + 1
IF Z1 != 0 GOTO L9

Z3 <- Z3 - 1
IF Z3 != 0 GOTO L10

[L13] Z2 <- Z2 + 1