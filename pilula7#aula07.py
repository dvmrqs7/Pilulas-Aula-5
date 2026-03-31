def menu():
    while True:
        op = int(input('MENU\n 1 - Soma \n 2 - Média \n 3 - Sair'))
        if op == 3:
            break
        n1 = float(input('Digite o primeiro número: '))
        n2 = float(input('Digite o segundo número: '))
        if op == 1:
            print(f'Soma = {n1 + n2} = {n1 + n2}')
        elif op == 2:
            print(f'Media de {n1} e {n2} = {(n1 + n2) / 2}')
        else:
            print('Opção inválida')
            


menu()