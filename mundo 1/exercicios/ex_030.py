import time
print('-=-'*20)
numero = int(input('Digite um numero: '))
print('-=-'*20)
print('Processando...')
print('-=-'*20)
time.sleep(2)
if(numero % 2 == 0):
    print(f'O seu valor {numero} é par')
else:
    print(f'O seu valor {numero} é impar')
print('-=-'*20)
