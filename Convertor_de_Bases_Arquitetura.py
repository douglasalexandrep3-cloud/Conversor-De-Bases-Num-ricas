DIGITOS = "0123456789ABCDEF"
BASES = {"1": ("Binário", 2), "2": ("Decimal", 10), "3": ("Hexadecimal", 16)}
PREFIXOS = {2: "0B", 10: "", 16: "0X"}


def para_decimal(texto: str, base: int) -> int:
    """Converte um número escrito em 'base' para decimal (método posicional)."""
    texto = texto.strip().upper()
    if texto == "":
        raise ValueError("Entrada vazia.")

    negativo = texto[0] == "-"
    if negativo:
        texto = texto[1:]

    prefixo = PREFIXOS[base]
    if prefixo and texto.startswith(prefixo):
        texto = texto[len(prefixo):]
    if texto == "":
        raise ValueError("Entrada vazia.")

    resultado = 0
    for caractere in texto:
        valor = DIGITOS.find(caractere)
        if valor == -1 or valor >= base:
            raise ValueError(f"Dígito '{caractere}' inválido para a base {base}.")
        resultado = resultado * base + valor

    return -resultado if negativo else resultado


def de_decimal(numero: int, base: int) -> str:
    """Converte um decimal para 'base' (método das divisões sucessivas)."""
    if numero == 0:
        return "0"

    negativo = numero < 0
    if negativo:
        numero = -numero

    resultado = ""
    while numero > 0:
        resto = numero % base
        resultado = DIGITOS[resto] + resultado
        numero = numero // base

    return "-" + resultado if negativo else resultado


def converter(texto: str, base_origem: int, base_destino: int) -> str:
    decimal = para_decimal(texto, base_origem)
    resultado = de_decimal(decimal, base_destino)

    # Hexadecimal -> binário: cada dígito hex ocupa 4 bits (mantém zeros à esquerda)
    if base_origem == 16 and base_destino == 2:
        limpo = texto.strip().upper()
        if limpo.startswith("0X"):
            limpo = limpo[2:]
        if limpo[0] != "-":
            while len(resultado) < len(limpo) * 4:
                resultado = "0" + resultado

    return resultado


def escolher_base(mensagem: str) -> int:
    while True:
        print(mensagem)
        for chave, (nome, _) in BASES.items():
            print(f"  {chave} - {nome}")
        opcao = input("Opção: ").strip()
        if opcao in BASES:
            return BASES[opcao][1]
        print("Opção inválida.\n")


def main():
    while True:
        base_origem = escolher_base("\nBase do número que você vai digitar:")
        valor = input("Digite o número: ")
        base_destino = escolher_base("\nConverter para qual base?")

        try:
            print("\nResultado:", converter(valor, base_origem, base_destino))
        except ValueError as erro:
            print("\nErro:", erro)

        if input("\nConverter outro? (s/n): ").strip().lower() != "s":
            break


if __name__ == "__main__":
    main()
