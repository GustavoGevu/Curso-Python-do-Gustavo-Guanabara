numero_1 = int(input('Digite um numero: '))
numero_2 = int(input('Digite mais um numero: '))

if(numero_1 > numero_2):
    print(f'O numero {numero_1} é maior que o numero {numero_2}')
elif(numero_2 > numero_1):
    print(f'O numero {numero_2} é maior que o numero {numero_1}')
else:
    print(f'O numero {numero_2} é igual ao numero {numero_1}')