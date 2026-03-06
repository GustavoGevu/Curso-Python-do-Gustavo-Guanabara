import random
import time

valor = random.randint(0,2)

print('Suas opções:\n[0] Pedra\n[1] Papel\n[2] Tesoura')
jogada = int(input('Digite sua jogada: '))

jogadas = ['Pedra', 'Papel', 'Tesoura']

time.sleep(1)
print('JO')
time.sleep(1)
print('KEN')
time.sleep(1)
print('PO !!!')
print('=-'*26)
print(f'Computador Jogou {jogadas[valor]}')
print(f'Jogador Jogou {jogadas[jogada]}')
print('=-'*26)

if(jogada == valor):
    print('Foi um Empate')
elif(jogada == 0 and valor == 1 or jogada == 1 and valor == 2 or jogada == 2 and valor == 0):
    print('O computador venceu!!!')
elif(jogada == 2 and valor == 1 or jogada == 1 and valor == 0 or jogada == 0 and valor == 2):
    print('O Jogador venceu!!!')


