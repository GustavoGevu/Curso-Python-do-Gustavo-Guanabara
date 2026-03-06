numero = int(input('Digite um valor inteiro par ser convertido: '))
print('Escolha uma das opções abaixo para o conversor:\n[1] para Binario\n[2] para Octal\n[3] para Hexadecimal')
conversor = int(input('Digite o numero da conversão que quer convereter :'))

if (conversor == 1):
    print(f'O numero {numero} em binario fica {bin(numero)[2:]}')

elif (conversor == 2):
    print(f'O numero {numero} em binario fica {oct(numero)[2:]}')

elif (conversor == 3):
    print(f'O numero {numero} em binario fica {hex(numero)[2:]}')

else:
    print('não foi possivel indentificar a base de conversão desejada')


''''' outro jeito de fazer o codigo
numero = int(input('Digite um valor inteiro par ser convertido: '))
print('Escolha uma das opções abaixo para o conversor:\n[1] para Binario\n[2] para Octal\n[1] para Hexadecimal')
conversor = input('Digite B para binario, O para Octal, H para Hexadecimal, para sabermos a base de conversão que quer :').upper()

if (conversor == 1):
    valor = []
    while(numero > 0):
        temporario = numero % 2
        valor.append(temporario)
        numero = numero // 2
    invertida = valor[::-1]

    for i in invertida:
        print(i, end=' ')

elif (conversor == 2):
    valor = []
    while(numero > 0):
        temporario = numero % 8
        valor.append(temporario)
        numero = numero // 8
    invertida = valor[::-1]

    for i in invertida:
        print(i, end=' ')

elif (conversor == 3):
    valor = []
    while(numero > 0):
        temporario = numero % 16
        if(temporario == 10):
            temporario = 'A'
        elif(temporario == 11):
            temporario = 'B'
        elif(temporario == 12):
            temporario = 'C'
        elif(temporario == 13):
            temporario = 'D'
        elif(temporario == 14):
            temporario = 'E'
        elif(temporario == 15):
            temporario = 'F'
        valor.append(temporario)
        numero = numero // 16
    invertida = valor[::-1]

    for i in invertida:
        print(i, end=' ')    

else:
    print('não foi possivel indentificar a base de conversão desejada')
'''''
