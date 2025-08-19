# #### try-except e if

# 21: Conversor de Temperatura
# try:

#     celsius = float(input('Insira a temperatura em Celsius: '))

#     fah = (9/5) * celsius + 32
#     kelvin = celsius + 273.15

#     print(f'Temperatura em fahrenheit é {fah}')
#     print(f'Temperatura em kelvin é {kelvin}:.2f')

# except ValueError:
#     print('Digite um numero valido.')
# except Exception as e:
#     print(e)

    
# 22: Verificador de Palíndromo

# string = input('Insert your word: ')

# if isinstance(string, str):
#     # s = "malayalam"  # string

#     i,j = 0, len(string) - 1  # two pointers

#     is_palindrome = True  # assume palindrome
#     while i < j:
#         if string[i] != string[j]:  # mismatch found
#             is_palindrome = False
#             break
#         i += 1
#         j -= 1

#     if is_palindrome:
#         print("It is palindrome") 
#     else:
#         print("It is not palindrome")
# else:
#     print('Invalid value, please insert a word or a phrase.')


# 23: Calculadora Simples

# try:

#     numero_1 = float(input('Inserir um numero: '))
#     numero_2 = float(input('Inserir outro numero: '))
#     operador = input('Inserir qual operacao deseja fazer: ')
#     resultado = 0

#     if operador == '+':
#         resultado = numero_1 + numero_2
#     elif operador == '-':
#         resultado = numero_1 - numero_2
#     elif operador == '*':
#         resultado = numero_1 * numero_2
#     elif operador == '/' and numero_2 != 0:
#         resultado = numero_1 / numero_2
#     else:
#         print('Operacao nao reconhecida ou divisao por zero')
#     print(f'Resultado eh: {resultado}')

# except ValueError:
#     print('Valor inserido nao é valido')

# except Exception as e:
#     print(e)



# 24: Classificador de Números
# try:
#     num = int(input('Insira um numero: '))

#     if num > 0:
#         print('Positivo')
#     elif num <0:
#         print('Negativo')
#     else:
#         print('Zero')

#     if num % 2 == 0:
#         print('Numero é par')
#     else:
#         print('Numero é impar')
# except Exception as e:
#     print(e)

# 25: Conversão de Tipo com Validação

lista_nums = input('Digite uma lista de numeros separados por virgula:\n')
nums_str = lista_nums.split(',')
nums_int = []

try:
        
    for num in nums_str:
        nums_int.append(int(num.strip()))
    print('Lista de numeros inteiros:\n', nums_int)
except ValueError:
    print('Parece que algum valor nao é um numero')