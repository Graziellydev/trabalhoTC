# Interpretador da Linguagem L

Projeto da atividade de Teoria da Computacao. O interpretador foi escrito em Python e executa arquivos de programa com a sintaxe da Linguagem L.

## Comandos aceitos

- `V <- V + 1`: incrementa uma variavel.
- `V <- V - 1`: decrementa uma variavel. Como as variaveis sao nao-negativas, decrementar zero mantem o valor em zero.
- `IF V != 0 GOTO L`: se `V` for diferente de zero, desvia para o comando marcado com `[L]`.

As variaveis de entrada sao `X1`, `X2`, `X3` etc.; as locais sao `Z1`, `Z2` etc.; e a saida e `Y`. Variaveis ainda nao inicializadas comecam em zero. Tambem sao aceitos `X` como apelido de `X1` e `Z` como apelido de `Z1`.

## Como executar

Na pasta `trabalhoTC-main`, execute:

```bash
python main.py exemplos/adicao.l 7 5
python main.py exemplos/multiplicacao.l 7 5
```

A primeira entrada vira `X1`, a segunda vira `X2`, e assim por diante. A resposta e exibida em `Y`.

Para acompanhar o estado das variaveis depois de cada instrucao:

```bash
python main.py exemplos/adicao.l -v 7 5
```

## Programas de exemplo

- `exemplos/adicao.l`: soma `X1 + X2` em `Y`. As entradas sao consumidas e ficam em zero ao final.
- `exemplos/multiplicacao.l`: multiplica `X1 * X2` em `Y`. As entradas sao preservadas ao final; `Z1` e usado como contador temporario e retorna a zero.

Os dois programas funcionam tambem quando uma ou ambas as entradas sao zero. `Z2` e inicializada com um e usada como condicao sempre verdadeira. Isso permite simular um salto incondicional usando apenas o comando condicional disponivel na linguagem.

## Testes 

Os testes verificam soma e multiplicacao com entradas positivas e zero, preservacao das entradas na multiplicacao, rotulos repetidos/inexistentes, entradas invalidas, limite de execucao e o exemplo original `teste1.l`.

## Estrutura

```text
trabalhoTC-main/
|-- main.py
|-- README.md
|-- exemplos/
|   |-- adicao.l
|   `-- multiplicacao.l
`-- testes/
    |-- teste1.l
```
