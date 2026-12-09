import re #importa a biblioteca de expressão regular, a gente vai usar para validar os padrões das entradas(sintaxe, no geral)
import sys #sem esse import teriamos que usar input, com o sys dá pra ler os argumentos direto do terminal

def ler_entradas(argv):
    args = argv[1:] #só vê o que foi passado após o nome do arquivo (os proprios args)

    arquivo_programa = args[0]
    restante = args[1:]

    modo_snapshot = "-v" in restante #recebe true se tiver o -v no comando...
    restante = [a for a in restante if a != "-v"] #pega apenas os argumentos ( valor das var)
    variaveis = {"Y": 0} 

    for indice, token in enumerate(restante, start=1):
        if not token.isdigit():
            raise ValueError(
                f"Entrada inválida '{token}': os valores devem ser inteiros não-negativos."
            )
        variaveis[f"X{indice}"] = int(token) #só converte o texto para int e salva as variaveis com o indic certo.

    if "X1" in variaveis:
        variaveis["X"] = variaveis["X1"] #padroniza

    return arquivo_programa, modo_snapshot, variaveis #devolve o que é importante

def obter_valor(variaveis, nome): #salva as variaveis e se for x ou z vai ser padronizado se não passou pela função de ajuste.
    if nome == "X":
        nome = "X1"
    elif nome == "Z":
        nome = "Z1"
    return variaveis.get(nome, 0)


def definir_valor_naonegativo(variaveis, nome, valor):
    if nome == "X":
        nome = "X1"
    elif nome == "Z":
        nome = "Z1"

    if valor < 0:
        valor = 0

    variaveis[nome] = valor

    if nome == "X1":
        variaveis["X"] = valor


PADRAO_VARIAVEL = r"(Y|X\d*|Z\d*)" #padroniza variaveis, sempre maiusculo, mas com numero opcional.
PADRAO_ROTULO = r"[A-Z]\d*" #padroniza os rotulos ( ou blocos), sempre maisculo entre colchete e os numeros opcionais.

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

def carregar_programa(caminho_arquivo):
    instrucoes = []
    rotulos = {}

    with open(caminho_arquivo, "r", encoding="utf-8-sig") as arq:
        linhas = arq.readlines()
    for num_linha, linha_bruta in enumerate(linhas, start=1):
        linha = linha_bruta.split("#", 1)[0].strip()
        if not linha:
            continue
        expressao_inteira = REGEX_LINHA.match(linha)
        if not expressao_inteira:
            raise SyntaxError(f"Linha {num_linha} inválida: '{linha_bruta.strip()}'")
        rotulo = expressao_inteira.group("rotulo")
        comando = expressao_inteira.group("comando").strip()

        if rotulo and rotulo not in rotulos:
            rotulos[rotulo] = len(instrucoes)

        atribuicao_completa = REGEX_ATRIBUICAO.match(comando)
        if_completo = REGEX_IF.match(comando)

        if atribuicao_completa and (ajustar_variavel(atribuicao_completa.group("var")) == ajustar_variavel(atribuicao_completa.group("origem"))):
            nome_var = ajustar_variavel(atribuicao_completa.group("var"))
            op = atribuicao_completa.group("op")
            if op is None:
                tipo = "NOP"
            elif "+" in op:
                tipo = "INCR"
            else:
                tipo = "DECR"
            instrucoes.append({"tipo": tipo, "var": nome_var, "texto": linha})
        elif if_completo:
            instrucoes.append({
                "tipo": "IF",
                "var": ajustar_variavel(if_completo.group("var")),
                "destino": if_completo.group("destino"),
                "texto": linha,
            })

        else:
            raise SyntaxError(
                f"Comando inválido na linha {num_linha}: '{linha_bruta.strip()}'"
            )

    return instrucoes, rotulos

def ajustar_variavel(letra_Var):
    if letra_Var == "X":
        return "X1"
    if letra_Var == "Z":
        return "Z1"
    return letra_Var

def formatar_snapshot(variaveis):
    def chave(nome):
        ordem = {"X": 0, "Y": 1, "Z": 2}
        return (ordem.get(nome[0], 3), int(nome[1:]) if nome[1:].isdigit() else 0)

    pares = []
    for nome in sorted(variaveis, key=chave):
        if nome != "X":
            pares.append(f"{nome}={variaveis[nome]}")
    return ", ".join(pares)


def executar_instrucao(instrucao, rotulos, n_instr, total_instrucoes, variaveis):
    tipo = instrucao["tipo"]
    var = instrucao["var"]
    valor = obter_valor(variaveis, var)
    definir_valor_naonegativo(variaveis, var, valor)

    if tipo == "INCR":
        definir_valor_naonegativo(variaveis, var, valor + 1)
        return n_instr + 1
    if tipo == "DECR":
        if valor > 0:
            definir_valor_naonegativo(variaveis, var, valor - 1)
        return n_instr + 1
    if tipo == "NOP":
        return n_instr + 1

    if tipo == "IF":
        if valor != 0:
            return rotulos.get(instrucao["destino"], total_instrucoes)
        return n_instr + 1

    return n_instr + 1

def executar_programa(instrucoes, rotulos, variaveis, modo_snapshot=False): #false só pra retornar apenas o Y, se não for passado o parâmetro da snapshot...
    n_instr = 0
    total = len(instrucoes)

    if modo_snapshot:
        print(f"Snapshot inicial:   {formatar_snapshot(variaveis)}")

    while 0 <= n_instr < total:
        inst = instrucoes[n_instr]
        linha_num = n_instr + 1
        n_instr = executar_instrucao(inst, rotulos, n_instr, total, variaveis)

        if modo_snapshot:
            print(f"Snapshot linha {linha_num}: {inst['texto']}:  {formatar_snapshot(variaveis)}")

    return obter_valor(variaveis, "Y")

def main():
    try:
        arquivo, modo_snapshot, variaveis = ler_entradas(sys.argv)
        instrucoes, rotulos = carregar_programa(arquivo)
        resultado = executar_programa(instrucoes, rotulos, variaveis, modo_snapshot)
        print(f"Saída Y = {resultado}")

    except FileNotFoundError:
        print(f"Erro: arquivo '{sys.argv[1]}' não encontrado.")
        sys.exit(1)
    except (ValueError, SyntaxError) as erro:
        print(f"Erro: {erro}")
        sys.exit(1)


if __name__ == "__main__":
    main()