def ehPrimo(n):
    if n < 2:
        return False
    for i in range (2, n):
        if n % i == 0:
            return False
    return True

valor = int(input('Digite um número: '))
if ehPrimo(valor):
    print('Número primo')
else:
    print('Número não é primo')
    