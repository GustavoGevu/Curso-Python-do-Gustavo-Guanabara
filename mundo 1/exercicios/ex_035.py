a = int(input('Digite o primeiro lado: '))
b = int(input('Digite o segundo lado: '))
c = int(input('Digite o terceiro lado: '))

if (a > b and a > c):
    maior_lado = a
    outros_lados = b+c
elif (b > a and b > c):
    maior_lado = b
    outros_lados = a+c
else:
    maior_lado = c
    outros_lados = b+a


if(maior_lado < outros_lados):
    print(f'é possivel formar um triangulo com as dimensões {a},{b},{c}')
else:
    print(f'Não é possivel formar um triangulo com as dimensões {a},{b},{c}')

