# lava jato

lavagens = ['1- lavagem simples 30R$', '2- lavagem completa 50R$', '3- enceramento 80R$', '4- higienização interna 100R$']
tipo_de_veiculo = [' (carro/moto) ']

placas = []
servicos_vendidos = []
veiculos_vendidos = []
valores_unitarios = []
totais_vendas = []
quantidades = []

# cadastro de vendas
def cadastrar_venda():
    print('\n--- CADASTRO DE VENDAS ---')

    print('\nserviços disponiveis:')
    for item in lavagens:
        print(item)

    print('\ntipos de veiculo:')
    for item in tipo_de_veiculo:
        print(item)

    servico = input('lavagem desejada: ')
    veiculo = input('qual seu veiculo: ')
    placa = input('qual sua placa: ')
    qtd = int(input('quantidade vendida: '))
    preco = float(input('valor unitário R$: '))

    total_item = qtd * preco

    servicos_vendidos.append(servico)
    veiculos_vendidos.append(veiculo)
    placas.append(placa)
    valores_unitarios.append(preco)
    quantidades.append(qtd)
    totais_vendas.append(total_item)

    print(f'venda de {servico} registrada com sucesso!')


# resumo de vendas
def exibir_resumo():
    if not totais_vendas:
        print('\nnenhuma venda registrada ainda.')
        return

    faturamento_total = sum(totais_vendas)

    print('\n--- RESUMO FINANCEIRO ---')
    print(f'faturamento do dia: R$ {faturamento_total:.2f}')
    print(f'total de vendas registradas: {len(totais_vendas)}')

    print('\n--- DETALHES DAS VENDAS ---')
    for i in range(len(totais_vendas)):
        print(f'''
venda {i+1}
serviço: {servicos_vendidos[i]}
veiculo: {veiculos_vendidos[i]}
placa: {placas[i]}
quantidade: {quantidades[i]}
valor unitario: R$ {valores_unitarios[i]:.2f}
total: R$ {totais_vendas[i]:.2f}
''')


# menu
def mostrar_menu():
    while True:
        print('\n--- SISTEMA DE VENDAS ---')
        print('1. cadastrar venda')
        print('2. exibir resumo de vendas')
        print('3. encerrar sistema')

        opcao = input('escolha uma opção: ')

        if opcao == '1':
            cadastrar_venda()
        elif opcao == '2':
            exibir_resumo()
        elif opcao == '3':
            print('encerrando o sistema...')
            break
        else:
            print('opção inválida! tente novamente.')


# ponto de entrada do programa
mostrar_menu()