import random
import time
valor = random.randint(1,5)
print('='*75)
chute = int(input('Chute o valor que a maquina estipoulou de 1 a 5: '))
print('='*75)
print('Processando...')
print('='*75)
time.sleep(3)
print(f'O valor que vc estipulou é {chute} e o da maquina é {valor}')
print('='*75)
if (chute == valor):
    print('Parabens vc acertou')
else:
    print('infelizmente não foi dessa vez')
print('='*75)
