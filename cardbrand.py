def identificar_bandeira(numero):
    numero = str(numero)

    if numero.startswith("4") and len(numero) in [13, 16]:
        return "Visa"
    elif numero[:2] in ["51", "52", "53", "54", "55"] and len(numero) == 16:
        return "MasterCard"
    elif numero.startswith(("34", "37")) and len(numero) == 15:
        return "American Express"
    elif numero.startswith("6011") and len(numero) == 16:
        return "Discover"
    else:
        return "Bandeira desconhecida"


cartao = input("Digite o número do cartão: ")
print("Bandeira:", identificar_bandeira(cartao))
