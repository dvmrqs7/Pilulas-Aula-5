def simularCrescimento(populacao, taxa, limite):
    anos = 0 
    while populacao < limite:
        populacao = populacao * (1+ taxa)
        anos += 1
    return anos

#main
p = float(input('Digite a população inicial: '))
t = float(input('Digite a taxa de crescimento em %:'))
l = float(input('Digite o limite de população: '))

print(f'Anos = {simularCrescimento(p,t,l)}')
