BASES = {"1": ("Binário", 2), "2": ("Decimal", 10), "3": ("Hexadecimal", 16)}
 
 
def converter(valor: str, base_origem: int, base_destino: int) -> str:
    n = int(valor.strip(), base_origem)
    if base_destino == 2:
        resultado = format(n, "b")
        if base_origem == 16:
            digitos = valor.strip().lower().removeprefix("0x")
            resultado = resultado.zfill(len(digitos) * 4)
        return resultado
    if base_destino == 16:
        return format(n, "X")
    return str(n)
 
 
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
        except ValueError:
            print("\nNúmero inválido para a base escolhida.")
 
        if input("\nConverter outro? (s/n): ").strip().lower() != "s":
            break
 
 
if __name__ == "__main__":
    main()