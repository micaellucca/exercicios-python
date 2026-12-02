numero = int(input("insira seu número: "))

if numero < 0:
    print("insira um número maior que 0")
else:
    print("--- ESCOLHA A BASE DE CONVERSÃO ---")
    print("hexadecimal[1]")
    print("binário[2]")
    print("octal[3]")
    print("\n")

    escolha = int(input("digite a escolha:"))
    if escolha < 1 or escolha > 3:
        print("escolha uma das opções")
    elif escolha == 1:
        print(f"hexadecimal é {hex(numero)}")
    elif escolha == 2:
        print(f"binário é {bin(numero)}")
    else:
        print(f"octal é {oct(numero)}")