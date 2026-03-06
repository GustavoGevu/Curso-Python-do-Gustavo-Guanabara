peso = float(input(f'Digite o peso da 1º Pessoa: '))
maior = peso
menor = maior
for i in range(2,6):
    peso = float(input(f'Digite o peso da {i}º Pessoa: '))
    if(maior < peso):
        maior = peso
    elif(menor > peso):
        menor = peso

print(f'A pessoa mais pesada pesa {maior} Kg.\nE a mais leve pesa {menor} Kg')


    
