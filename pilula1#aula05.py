def validarSenha(senha):
    if len(senha) <8:
        return 'Senha deve conter no mínino 8 caracteres'
    temNumero = False
    temMaiuscula = False
    for c in senha:
        if c == ' ':
            return 'Senha não pode conter espaços'
        if c>= '0' and c<= '9':
            temNumero = True
        if c>= 'A' and c<= 'Z':
            temMaiuscula = True
    if not temNumero:
        return 'Senha invalida, deve conter ao menos um número'
    if not temMaiuscula:
        return 'Senha invalida, deve conter ao menos uma letra maiúscula'
    return 'Senha válida'
        
#main
senha = input('Digite a senha: ')
print(validarSenha(senha))
