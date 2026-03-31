def calcular_media(prod, quali, pont):
    return (prod + quali + pont) / 3

def classificar(media):
    if media >= 8:
        return 'Excelente'
    elif media >= 6:
        return 'Bom'
    else:
        return 'Crítico'   

def avaliar_funcionarios():
    total = 0
    exc = 0
    bom = 0
    crit = 0
    melhorNome = ''
    melhorMedia = -1

    while True:
        nome = input('Nome do funcionário: ')
        if nome == 'fim':
            break
        prod = float(input('Produtividade: '))
        quali = float(input('Qualidade: '))
        pont = float(input('Pontualidade: '))
       
        media = calcular_media(prod, quali, pont)
        categoria = classificar(media)
        print(f'{nome}, média {media}, {categoria}')

        total += 1
        if categoria == 'Excelente':
            exc += 1
        elif categoria == 'Crítico':
            crit += 1

            if media > melhorMedia:
                melhorMedia = media
                melhorNome = nome

            if total == 0:
                print('Nenhum funcionário avaliado')
                return
            print('*' * 20)
            print('Relatório final')
            print('*' * 20)
            print(f'Total de funcionários: {total}')
            print(f'Funcionários excelentes: {exc}')
            print(f'Funcionários bons: {bom}')
            print(f'Funcionários críticos: {crit}')
            print(f'Melhor funcionário: {melhorNome}')
            print(f'Média do melhor funcionário: {melhorMedia}')
            
            





        

              

            
           
       
      
