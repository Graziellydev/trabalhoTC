# Interpretador da Linguagem L

Projeto da atividade de Teoria da Computação. O interpretador foi escrito em Python e executa arquivos de programa com a sintaxe da Linguagem L.

## Comandos aceitos

- `V <- V + 1`: incrementa uma variável.
- `V <- V - 1`: decrementa uma variável. Como as variáveis são não-negativas, decrementar zero mantem o valor em zero.
- `IF V != 0 GOTO L`: se `V` for diferente de zero, desvia para o comando marcado com `[L]`.

As variáveis de entrada são `X1`, `X2`, `X3` etc.; as locais são `Z1`, `Z2` etc.; e a saida é `Y`. Variáveis ainda não inicializadas começam em zero. Tambem são aceitos `X` como apelido de `X1` e `Z` como apelido de `Z1`.

## Como executar

Na pasta `trabalhoTC-main`, execute:

```bash
python main.py exemplos/adicao.l 7 5
python main.py exemplos/multiplicacao.l 7 5
```

A primeira entrada vira `X1`, a segunda vira `X2`, e assim por diante. A resposta e exibida em `Y`.

Para acompanhar o estado das variáveis depois de cada instrução:

```bash
python main.py exemplos/adicao.l -v 7 5
```

## Programas de exemplo

- `exemplos/adicao.l`: soma `X1 + X2` em `Y`. As entradas são consumidas e ficam em zero ao final.
- `exemplos/multiplicacao.l`: multiplica `X1 * X2` em `Y`. As entradas são preservadas ao final; `Z1` e usado como contador temporário e retorna a zero.

Os dois programas funcionam também quando uma ou ambas as entradas são zero. `Z2` e inicializada com um e usada como condição sempre verdadeira. Isso permite simular um salto incondicional usando apenas o comando condicional disponível na linguagem.

## Testes 

Os testes verificam soma e multiplicação com entradas positivas e zero, preservação das entradas na multiplicação, entradas inválidas e demais testes.

## Estrutura

```text
trabalhoTC-main/
|-- main.py
|-- README.md
|-- exemplos/
|   |-- adicao.l
|   `-- multiplicacao.l
`-- testes/
    |-- rt_inexist.l
    |-- rt_inexist2.l
    |-- teste1.l
    |-- teste2.l
    |-- teste_rt.l
    |-- teste_rt2.l
```
