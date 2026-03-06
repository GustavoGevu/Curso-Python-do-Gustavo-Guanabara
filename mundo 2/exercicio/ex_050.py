valor = 0
contado = 0
for i in range(0,6):
    temporario = int(input('digite um numero: '))
    if((temporario % 2) == 0):
        contado += 1
        valor += temporario
print(f'voce informou {contado} numeros pares e o resultado foi {valor}')