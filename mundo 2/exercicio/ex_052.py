numero = int(input('Digite um numero inteiro para checarmos se é primo: '))
cont = 0
if numero <= 1:
    print('Não é primo')
else:
    for i in range(2, (numero // 2) + 1):
        if numero % i == 0:
            cont += 1

if cont == 0:
    print('Primo')
else:
    print('Não é primo')