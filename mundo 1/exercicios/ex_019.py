from random import randint
alunos = []
for i in range(4):
    nome = input('Digite o nome do aluno: ')
    alunos.append(nome)
sorteado = randint(0,3)
print(f'Valors sorteado: {sorteado}')
print(f'O aluno sorteado é {alunos[sorteado]}')
