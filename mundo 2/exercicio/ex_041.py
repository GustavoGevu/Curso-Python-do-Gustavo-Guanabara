from datetime import date

nascimento = int(input('Digite o ano que nasceu: '))
ano_atual = date.today().year
idade = ano_atual - nascimento

print(f'Voce como atleta considerando sua idade {idade} é da categoria:', end =' ')

if(idade <= 9):
    print('MIRIM')
elif(idade <=14):
    print('INFANTIL')
elif(idade <= 19):
    print('JUNIOR')
elif(idade <= 25):
    print('SÊNIOR')
else:
    print('MASTER')