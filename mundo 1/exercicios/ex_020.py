from random import shuffle
alunos = []
for i in range(4):
    nome = str(input('Digite o nome do aluno: '))
    alunos.append(nome)

shuffle(alunos)
print(alunos)
for g in range(0,4,1):
    print(f'O {g+1} aluno é {alunos[g]}')
