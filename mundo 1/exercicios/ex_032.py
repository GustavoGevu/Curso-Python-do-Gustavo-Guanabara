from datetime import date
ano = int(input('Digite o ano para ver se é bixesto: '))
if (ano == 0):
    ano = date.today().year
if(ano % 4 == 0):
    if(ano % 100 != 0):
        print(f'O ano de {ano} é bixesto')
    elif(ano % 100 == 0):
        if(ano % 400 == 0):
           print(f'O ano de {ano} é bixesto')
        else:
           print(f'O ano de {ano} não é bixesto')
else:
    print(f'O ano de {ano} não é bixesto')
    