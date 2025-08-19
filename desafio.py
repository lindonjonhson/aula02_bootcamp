try:

    nome = input('Digite seu nome: ')

    if nome.isdigit():
        print('Nome invalido')
        exit()
    elif len(nome) == 0:
        print('Voce nao digitou nada')
        exit()
    elif nome.isspace():
        print('Voce digitou so espaco')
        exit()

    salario = float(input('Digite seu salario: '))

    if salario < 1:
        print('Voce digitou um valor invalido')
        exit()

    bonus = float(input('Digite seu bonus: '))

    if bonus < 0:
        print('Voce digitou um valor invalido')
        exit()

    calculo = 1000+salario*bonus

    print(calculo)

except ValueError:
    print('Parece que voce inseriu um valor nao valido')