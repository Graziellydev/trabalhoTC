import re #importa a biblioteca de expressão regular, a gente vai usar para validar os padrões das entradas(sintaxe, no geral)
import sys #sem esse import teriamos que usar input, com o sys dá pra ler os argumentos direto do terminal

#lê as entradas informadas pelo usuário e prepara as variáveis iniciais.
def ler_entradas(argv):
    args = argv[1:]
    if not args:
        raise ValueError(
            "Uso: python main.py arquivo.l [-v] X1 X2 ..."
        )

    arquivo_programa = args[0]
    restante = args[1:]
    modo_snapshot = "-v" in restante
    restante = [arg for arg in restante if arg != "-v"]

    variaveis = {"Y": 0} #seta Y inicial igual a 0, e depois vai setar os X1, X2, etc, de acordo com o que o usuário passar na entrada.
    for indice, token in enumerate(restante, start=1):
        if not token.isdigit():
            raise ValueError(
                f"Entrada invalida '{token}': os valores devem ser inteiros nao-negativos."
            )
        variaveis[f"X{indice}"] = int(token)

    if "X1" in variaveis:
        variaveis["X"] = variaveis["X1"] #guarda o valor de X1 em X, para usar a variável X como referência.

    return arquivo_programa, modo_snapshot, variaveis


#obtém o valor atual de uma variável.
def obter_valor(variaveis, nome):
    return variaveis.get(ajustar_variavel(nome), 0)


#atualiza o valor de uma variável, impedindo que ele fique negativo.
def definir_valor_naonegativo(variaveis, nome, valor):
    nome = ajustar_variavel(nome)
    variaveis[nome] = max(0, valor)
    if nome == "X1":
        variaveis["X"] = variaveis[nome]


PADRAO_VARIAVEL = r"(Y|X\d*|Z\d*)" #padroniza variaveis, sempre maiusculo, mas com numero opcional.
PADRAO_ROTULO = r"[A-Z]+\d*" #padroniza os rotulos, sempre maisculo entre colchete e os numeros opcionais.
#esse + é para permitir ter mais de uma letra no rotulo, nos arquivos de teste sempre retornava erro quando
#algum rotulo no teste tinha mais de uma letra.

REGEX_LINHA = re.compile(
    rf"^(?:\[(?P<rotulo>{PADRAO_ROTULO})\])?\s*(?P<comando>.+)$" #padroniza a linha, com rotulo opcional e comando obrigatorio, com espacos opcionais entre eles.
    #o ? serve para tornar o rotulo opcional na linha (já que é linha)
)
REGEX_ATRIBUICAO = re.compile(
    rf"^(?P<var>{PADRAO_VARIAVEL})\s*<-\s*(?P<origem>{PADRAO_VARIAVEL})\s*(?P<op>[+-]\s*1)?$" #padroniza a atribuicao, com variavel, operador de atribuicao, origem e um operador opcional.
    #o ? serve para tornar o operador opcional na linha. o +1 e -1 sao dois diferentes,e então os dois são opcionais, 
    #e se tiverem na entrada tem que vir com o 1, e nao so o + ou - (ja que o regex ja padroniza o 1).
)
REGEX_IF = re.compile(
    rf"^IF\s+(?P<var>{PADRAO_VARIAVEL})\s*!=\s*0\s+GOTO\s+(?P<destino>{PADRAO_ROTULO})$" #padroniza o IF, com a variavel, operador de comparacao, valor e o proprio rotulo de destino que eu já fiz o regex.
    #valido IF com a variavel, depois != 0, go to e o destino (rotulo).
)


#carrega o arquivo e transforma as linhas em instruções que o programa consegue executar.
def carregar_programa(caminho_arquivo):
    instrucoes = []
    rotulos = {}

    with open(caminho_arquivo, "r", encoding="utf-8-sig") as arquivo:
        linhas = arquivo.readlines()

    for num_linha, linha_bruta in enumerate(linhas, start=1):
        linha = linha_bruta.strip() # Lê apenas a linha bruta sem remover comentários com '#'.
        if not linha:
            continue

        expressao = REGEX_LINHA.match(linha)
        if not expressao:
            raise SyntaxError(f"Linha {num_linha} invalida: '{linha_bruta.strip()}'")

        rotulo = expressao.group("rotulo")
        comando = expressao.group("comando").strip()

        #rotulo guarda a posicao da instrucao para onde um GOTO pode saltar.
        if rotulo:
            if rotulo in rotulos: # Impede que o mesmo rótulo seja declarado mais de uma vez no programa.
                raise SyntaxError(f"Rotulo duplicado '[{rotulo}]' na linha {num_linha}.")
            rotulos[rotulo] = len(instrucoes)

        atribuicao = REGEX_ATRIBUICAO.match(comando)
        condicional = REGEX_IF.match(comando)

        if atribuicao:
            destino = ajustar_variavel(atribuicao.group("var"))
            origem = ajustar_variavel(atribuicao.group("origem"))
            if destino != origem:
                raise SyntaxError(
                    f"Atribuicao invalida na linha {num_linha}: a variavel antes e depois de '<-' deve ser a mesma."
                )

            operador = atribuicao.group("op")
            if operador is None:
                tipo = "auto_atribuicao"
            elif "+" in operador:
                tipo = "INCR"
            else:
                tipo = "DECR"
            instrucoes.append({"tipo": tipo, "var": destino, "texto": linha})

        elif condicional:
            destino = condicional.group("destino")
            instrucoes.append({
                "tipo": "IF",
                "var": ajustar_variavel(condicional.group("var")),
                "destino": destino,
                "texto": linha,
            })
        else:
            raise SyntaxError(f"Comando invalido na linha {num_linha}: '{linha_bruta.strip()}'")

    return instrucoes, rotulos


#padroniza os nomes das variáveis X e Z.
def ajustar_variavel(nome):
    if nome == "X":
        return "X1"
    if nome == "Z":
        return "Z1"
    return nome


#organiza as variáveis em um formato para mostrar no terminal.
def formatar_snapshot(variaveis):
    def chave(nome):
        ordem = {"X": 0, "Y": 1, "Z": 2}
        return (ordem.get(nome[0], 3), int(nome[1:]) if nome[1:].isdigit() else 0)

    pares = []
    for nome in sorted(variaveis, key=chave):
        if nome != "X":
            pares.append(f"{nome}={variaveis[nome]}")
    return ", ".join(pares)


#executa uma instrução da linguagem L.
def executar_instrucao(instrucao, rotulos, indice, total_instrucoes, variaveis):
    tipo = instrucao["tipo"]
    var = instrucao.get("var")
    valor = obter_valor(variaveis, var) if var else 0

    if tipo == "INCR":
        definir_valor_naonegativo(variaveis, var, valor + 1)
    elif tipo == "DECR":
        if valor > 0:
            definir_valor_naonegativo(variaveis, var, valor - 1)
    elif tipo == "auto_atribuicao": #v <- v n faz nada
        pass
    elif tipo == "IF" and valor != 0:
        return rotulos.get(instrucao["destino"], total_instrucoes) # Se o rótulo não existir, salta para o fim e encerra o programa.

    return indice + 1


#executa as instruções do programa até chegar ao final.
def executar_programa(instrucoes, rotulos, variaveis, modo_snapshot=False): #false só pra retornar apenas o Y, se não for passado o parâmetro da snapshot...
    indice = 0 # pos da instrução na lista de rotulos
    total = len(instrucoes)

    if modo_snapshot:
        print(f"Snapshot inicial:   {formatar_snapshot(variaveis)}")

    while 0 <= indice < total:
        instrucao = instrucoes[indice]
        numero_instrucao = indice + 1
        indice = executar_instrucao(
            instrucao, rotulos, indice, total, variaveis
        )

        if modo_snapshot:
            print(
                f"Snapshot instrucao {numero_instrucao}: {instrucao['texto']}:  "
                f"{formatar_snapshot(variaveis)}"
            )

    return obter_valor(variaveis, "Y")


#coordena a leitura das entradas, o carregamento e a execução do programa.
def main():
    arquivo = None
    try:
        arquivo, modo_snapshot, variaveis = ler_entradas(sys.argv)
        instrucoes, rotulos = carregar_programa(arquivo)
        resultado = executar_programa(
            instrucoes, rotulos, variaveis, modo_snapshot
        )
        print(f"Saida Y = {resultado}")
    except FileNotFoundError:
        print(f"Erro: arquivo '{arquivo or (sys.argv[1] if len(sys.argv) > 1 else '')}' nao encontrado.")
        sys.exit(1)
    except (ValueError, SyntaxError) as erro:
        print(f"Erro: {erro}")
        sys.exit(1)


#inicia o programa quando o arquivo é executado diretamente.
if __name__ == "__main__":
    main()