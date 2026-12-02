num_a = int(input("digite o número A: "))
num_b = int(input("digite o número B: "))

if num_a > num_b:
    print(f"o número {num_a} é maior que {num_b}")
elif num_b > num_a:
    print(f"o número {num_b} é maior que {num_a}")
else:
    print("os dois números são iguais")