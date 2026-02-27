valor_1 = int(input('Digite o primeiro valor: '))
while True:
    valor_2 = int(input('Digite o segundo valor: '))
    if(valor_1 == valor_2):
        print('Lamento informe valores diferentes')
    if(valor_1 != valor_2):
        break
while True:
    valor_3 = int(input('Digite o terceiro valor: '))
    if(valor_3 == valor_2 or valor_3 == valor_1):
        print('Lamento informe valores diferentes')
    if(valor_3 != valor_2 and valor_3 != valor_1):
        break   

if(valor_1 > valor_2 and valor_1 > valor_3):
    print(f'O valor {valor_1} é o maior')
elif(valor_2 > valor_1 and valor_2 > valor_3):
    print(f'O valor {valor_2} é o maior')
else:
    print(f'O valor {valor_3} é o maior')

if(valor_1 < valor_2 and valor_1 < valor_3):
    print(f'O valor {valor_1} é o menor')
elif(valor_2 < valor_1 and valor_2 < valor_3):
    print(f'O valor {valor_2} é o menor')
else:
    print(f'O valor {valor_3} é o menor')

