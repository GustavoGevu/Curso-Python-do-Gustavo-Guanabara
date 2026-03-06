import datetime
maior = 0
menor = 0
for i in range(1,8):
    nascimento = int(input(f'Em que ano a {i}º Pessoa nasceu: '))
    if((datetime.date.today().year - nascimento) >= 18):
        maior += 1
    else:
        menor += 1

print(f'Ao todo tivemos {maior} pessoas maior de idade.\nE tivemos {menor} menores de idade')

    
