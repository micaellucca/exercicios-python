valor_casa = input("qual o valor da casa?: ").replace(",", ".")
valor_casa = float(valor_casa)
salario = input("qual o salário do comprador?: ").replace(",",".")
salario = float(salario)
tempo_pagamento = int(input("em quanto tempo quer pagar?: "))

if valor_casa <= 0 or salario <= 0 or tempo_pagamento <= 0:
    print("você inseriu valor menor que 0")
else:
    prestacao_mensal = valor_casa / (tempo_pagamento * 12)
    porcentagem_salario = 0.3 * salario
    print(f"para pagar a casa de {valor_casa} em {tempo_pagamento} anos, a prestação será de R${prestacao_mensal:.2f}")
    if prestacao_mensal > porcentagem_salario:
        print("emprestimo NEGADO")
    else:
        print("emprestimo PERMITIDO")
