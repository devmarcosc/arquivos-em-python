import math

def fatorial():
    numero = float(input(f'digite um número: '))
    resultado = math.factorial(numero)
    print(f'o fatorial de {numero} é: {resultado:.2f}')

def raiz_quadrada():
    numero = float(input(f'digite um número: '))
    resultado = math.sqrt(numero)
    print(f'a raiz quadrada de {numero} é: {resultado:.2f}')

def potência():
    numero = float(input(f'digite um número: '))
    resultado = math.pow(numero)
    print(f'a potência de {numero} é: {resultado:.2f}')
     

def mostrar_menu():
    while True:
        print('\n---- MENU DE OPERAÇÕES ----')
        print('1. raiz quadrada')
        print('2. potência')
        print('3. fatorial')

        opcao = input('escolha uma opção: ')

        if opcao == '1':
            raiz_quadrada()
        elif opcao == '2':
            potência()
        elif opcao == '3':
            fatorial()
        else:
            ('opção inválida! tente novamente.')

mostrar_menu()