from datetime import date

ano_nascimento = int(input('Digite o ano que nasceu: '))
ano_atual = date.today().year
idade = ano_atual-ano_nascimento

print(f'Quem nasceu em {ano_nascimento}, tem {idade} no ano de {ano_atual}')

if(idade < 18):
    print(f'Ainda faltam {18-idade} anos para ser alistado')
    print(f'Seu alistamento sera em {ano_nascimento+18}')
elif(idade == 18):
    print(f'Se não passou o alistamento é esse ano que voce se alista')
else:
    print(f'Ja passou o alistamento, se não se alistou resolva logo, e se já, o pior ja passou')
    print(f'Seu alistamento foi em {ano_nascimento+18}')
